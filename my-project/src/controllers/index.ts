export class IndexController {
    public getIndex(req, res) {
        res.send('Welcome to the Index!');
    }

    public getData(req, res) {
        // Logic to retrieve data
        res.json({ message: 'Data retrieved successfully!' });
    }

    public postData(req, res) {
        // Logic to handle data submission
        res.status(201).json({ message: 'Data submitted successfully!' });
    }
}