const API_BASE_URL = '/api';

const api = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json'
    }
});

api.interceptors.request.use(config => {
    const token = localStorage.getItem('access_token');
    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
}, error => {
    return Promise.reject(error);
});

api.interceptors.response.use(response => {
    return response;
}, async error => {
    const originalRequest = error.config;
    if (error.response.status === 401 && !originalRequest._retry) {
        originalRequest._retry = true;
        const refreshToken = localStorage.getItem('refresh_token');
        if (refreshToken) {
            try {
                const response = await axios.post(`${API_BASE_URL}/token/refresh/`, { refresh: refreshToken });
                localStorage.setItem('access_token', response.data.access);
                api.defaults.headers.common['Authorization'] = `Bearer ${response.data.access}`;
                return api(originalRequest);
            } catch (err) {
                localStorage.removeItem('access_token');
                localStorage.removeItem('refresh_token');
                window.location.href = '/login/';
            }
        }
    }
    return Promise.reject(error);
});

const AuthService = {
    login: async (username, password) => {
        const response = await api.post('/login/', { username, password });
        localStorage.setItem('access_token', response.data.access);
        localStorage.setItem('refresh_token', response.data.refresh);
        return response.data;
    },
    register: async (userData) => {
        return await api.post('/register/', userData);
    },
    logout: () => {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        window.location.href = '/login/';
    },
    getProfile: async () => {
        return await api.get('/profile/');
    },
    changePassword: async (data) => {
        return await api.post('/change-password/', data);
    }
};

const FormService = {
    getForms: async () => await api.get('/forms/'),
    getForm: async (id) => await api.get(`/forms/${id}/`),
    createForm: async (data) => await api.post('/forms/', data),
    updateForm: async (id, data) => await api.put(`/forms/${id}/`, data),
    deleteForm: async (id) => await api.delete(`/forms/${id}/`),
    addField: async (formId, fieldData) => await api.post(`/forms/${formId}/fields/`, fieldData),
    updateField: async (fieldId, fieldData) => await api.put(`/fields/${fieldId}/`, fieldData),
    deleteField: async (fieldId) => await api.delete(`/fields/${fieldId}/`),
    reorderFields: async (formId, fieldIds) => await api.patch(`/forms/${formId}/fields/reorder/`, { field_ids: fieldIds })
};

const EmployeeService = {
    getEmployees: async (filters = {}) => {
        const query = new URLSearchParams(filters).toString();
        return await api.get(`/employees/${query ? '?' + query : ''}`);
    },
    getEmployee: async (id) => await api.get(`/employees/${id}/`),
    createEmployee: async (data) => await api.post('/employees/', data),
    updateEmployee: async (id, data) => await api.put(`/employees/${id}/`, data),
    deleteEmployee: async (id) => await api.delete(`/employees/${id}/`)
};
