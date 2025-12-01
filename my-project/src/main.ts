import express from 'express';
import { IndexController } from './controllers/index';
import { Service } from './services/index';

const app = express();
const port = process.env.PORT || 3000;

// Middleware
app.use(express.json());

// Initialize controllers
const indexController = new IndexController();

// Define routes
app.get('/', indexController.handleHome);
app.get('/api/data', indexController.handleData);

// Start the application
app.listen(port, () => {
    console.log(`Server is running on http://localhost:${port}`);
});