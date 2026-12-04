// Lightweight API server for the smartphone competitor analysis project.
// Run with: node node.js

const http = require('node:http');
const { URL } = require('node:url');

const phones = [
	{
		id: 'phone-1',
		brand: 'Apple',
		model: 'iPhone 15',
		price: 799,
		currency: 'USD',
		specs: { display: '6.1-inch OLED', storage: '128 GB', ram: '6 GB', battery: '3349 mAh', camera: '48 MP' },
	},
	{
		id: 'phone-2',
		brand: 'Samsung',
		model: 'Galaxy S24',
		price: 799,
		currency: 'USD',
		specs: { display: '6.2-inch AMOLED', storage: '128 GB', ram: '8 GB', battery: '4000 mAh', camera: '50 MP' },
	},
	{
		id: 'phone-3',
		brand: 'Google',
		model: 'Pixel 8',
		price: 699,
		currency: 'USD',
		specs: { display: '6.2-inch OLED', storage: '128 GB', ram: '8 GB', battery: '4575 mAh', camera: '50 MP' },
	},
];

const corsHeaders = {
	'Access-Control-Allow-Origin': '*',
	'Access-Control-Allow-Methods': 'GET, OPTIONS',
	'Access-Control-Allow-Headers': 'Content-Type',
};

function sendJson(response, statusCode, data) {
	response.writeHead(statusCode, {
		...corsHeaders,
		'Content-Type': 'application/json; charset=utf-8',
	});
	response.end(JSON.stringify(data));
}

const server = http.createServer((request, response) => {
	if (request.method === 'OPTIONS') {
		response.writeHead(204, corsHeaders);
		return response.end();
	}

	const url = new URL(request.url, `http://${request.headers.host || 'localhost'}`);

	if (request.method !== 'GET') {
		return sendJson(response, 405, { error: 'Method not allowed' });
	}

	if (url.pathname === '/api/phones') {
		const search = (url.searchParams.get('search') || '').toLowerCase();
		const brand = (url.searchParams.get('brand') || '').toLowerCase();
		const results = phones.filter((phone) => {
			const matchesSearch = `${phone.brand} ${phone.model}`.toLowerCase().includes(search);
			const matchesBrand = !brand || phone.brand.toLowerCase() === brand;
			return matchesSearch && matchesBrand;
		});
		return sendJson(response, 200, results);
	}

	if (url.pathname === '/api/compare') {
		const ids = (url.searchParams.get('ids') || '').split(',').filter(Boolean);
		if (ids.length < 2) {
			return sendJson(response, 400, { error: 'Provide at least two phone IDs using ?ids=phone-1,phone-2' });
		}

		const comparison = ids.map((id) => phones.find((phone) => phone.id === id));
		if (comparison.some((phone) => !phone)) {
			return sendJson(response, 404, { error: 'One or more phone IDs were not found' });
		}
		return sendJson(response, 200, comparison);
	}

	return sendJson(response, 404, { error: 'Not found', endpoints: ['/api/phones', '/api/compare?ids=phone-1,phone-2'] });
});

const port = Number(process.env.PORT) || 3000;
server.listen(port, () => {
	console.log(`Smartphone analysis API running at http://localhost:${port}`);
});
