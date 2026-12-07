create table sales_data(
	id serial primary key,
	order_id int not null,
	product text not null,
	quantity_ordered int not null,
	price_each float not null,
	order_date timestamp not null,
	purchase_address text not null,
	total_amount float not null
)