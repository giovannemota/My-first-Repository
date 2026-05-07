Valorcompra = float(input("Qual o valor da compra? "));

Valor = Valorcompra;


Vip = input("Você é cliente VIP? (Sim/Não): ");

if Vip == "sim":
        Valor = Valor -(Valor * 0.10);



formapagamento = input("Forma de pagamento (Pix/Cartao): ")
    
if formapagamento == "Pix": 
        Valor = Valor -(Valor * 0.05);


print ("Preço final: R$" + str(Valor));
