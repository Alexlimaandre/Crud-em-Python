create database pythonBD;
use pythonBD;

create table vendas(
	cod_prod int primary key auto_increment not null,
    nome_prod varchar(50) not null,
    valor_prod decimal(10,2) not null
);

select * from vendas
