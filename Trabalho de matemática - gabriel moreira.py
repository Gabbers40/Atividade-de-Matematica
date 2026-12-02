def calcular_sac(valor, taxa, meses):
    saldo = valor
    amortizacao = valor / meses
    print(f"\n--- Tabela SAC ---")
    print(f"{'Mês':<6} | {'Saldo Devedor':<15} | {'Amortização':<15} | {'Juros':<10} | {'Prestação':<10}")
    print("-" * 65)
    print(f"{0:<6} | {saldo:<15.2f} | {'-':<15} | {'-':<10} | {'-':<10}")
    
    total_prestacao = 0
    total_juros = 0
    for t in range(1, meses + 1):
        juros = saldo * taxa
        prestacao = amortizacao + juros
        saldo -= amortizacao
        if saldo < 0:
            saldo = 0
        total_prestacao += prestacao
        total_juros += juros
        print(f"{t:<6} | {saldo:<15.2f} | {amortizacao:<15.2f} | {juros:<10.2f} | {prestacao:<10.2f}")
    print("-" * 65)
    print(f"Total Juros: R$ {total_juros:.2f} | Total Pago: R$ {total_prestacao:.2f}\n")

def calcular_price(valor, taxa, meses):
    saldo = valor
    prestacao = valor * (taxa * (1 + taxa)**meses) / ((1 + taxa)**meses - 1)
    print(f"\n--- Tabela Price ---")
    print(f"{'Mês':<6} | {'Saldo Devedor':<15} | {'Amortização':<15} | {'Juros':<10} | {'Prestação':<10}")
    print("-" * 65)
    print(f"{0:<6} | {saldo:<15.2f} | {'-':<15} | {'-':<10} | {'-':<10}")
    
    total_prestacao = 0
    total_juros = 0
    for t in range(1, meses + 1):
        juros = saldo * taxa
        amortizacao = prestacao - juros
        saldo -= amortizacao
        if t == meses and saldo != 0:
            amortizacao += saldo
            prestacao = amortizacao + juros
            saldo = 0
        total_prestacao += prestacao
        total_juros += juros
        print(f"{t:<6} | {saldo:<15.2f} | {amortizacao:<15.2f} | {juros:<10.2f} | {prestacao:<10.2f}")
    print("-" * 65)
    print(f"Total Juros: R$ {total_juros:.2f} | Total Pago: R$ {total_prestacao:.2f}\n")

def calcular_sam(valor, taxa, meses):
    saldo_sac = valor
    amort_sac = valor / meses
    saldo_price = valor
    prest_price = valor * (taxa * (1 + taxa)**meses) / ((1 + taxa)**meses - 1)
    
    print(f"\n--- Tabela SAM (Sistema de Amortização Misto) ---")
    print(f"{'Mês':<6} | {'Saldo Devedor':<15} | {'Amortização':<15} | {'Juros':<10} | {'Prestação':<10}")
    print("-" * 65)
    print(f"{0:<6} | {valor:<15.2f} | {'-':<15} | {'-':<10} | {'-':<10}")
    
    saldo = valor
    total_prestacao = 0
    total_juros = 0
    for t in range(1, meses + 1):
        juros = saldo * taxa
        prest_sac = amort_sac + (saldo_sac * taxa)
        saldo_sac -= amort_sac
        
        juros_price = saldo_price * taxa
        amort_price = prest_price - juros_price
        saldo_price -= amort_price
        
        prestacao = (prest_sac + prest_price) / 2
        amortizacao = prestacao - juros
        saldo -= amortizacao
        if t == meses and saldo != 0:
            saldo = 0
        total_prestacao += prestacao
        total_juros += juros
        print(f"{t:<6} | {saldo:<15.2f} | {amortizacao:<15.2f} | {juros:<10.2f} | {prestacao:<10.2f}")
    print("-" * 65)
    print(f"Total Juros: R$ {total_juros:.2f} | Total Pago: R$ {total_prestacao:.2f}\n")

def calcular_americano(valor, taxa, meses):
    saldo = valor
    print(f"\n--- Tabela Sistema Americano ---")
    print(f"{'Mês':<6} | {'Saldo Devedor':<15} | {'Amortização':<15} | {'Juros':<10} | {'Prestação':<10}")
    print("-" * 65)
    print(f"{0:<6} | {saldo:<15.2f} | {'-':<15} | {'-':<10} | {'-':<10}")
    
    total_prestacao = 0
    total_juros = 0
    for t in range(1, meses + 1):
        juros = saldo * taxa
        if t == meses:
            amortizacao = saldo
            prestacao = amortizacao + juros
            saldo = 0
        else:
            amortizacao = 0
            prestacao = juros
        total_prestacao += prestacao
        total_juros += juros
        print(f"{t:<6} | {saldo:<15.2f} | {amortizacao:<15.2f} | {juros:<10.2f} | {prestacao:<10.2f}")
    print("-" * 65)
    print(f"Total Juros: R$ {total_juros:.2f} | Total Pago: R$ {total_prestacao:.2f}\n")

def calcular_alemao(valor, taxa, meses):
    juros_inicial = valor * taxa
    prest_constante = valor * (taxa * (1 + taxa)**meses) / ((1 + taxa)**meses - 1)
    
    print(f"\n--- Tabela Sistema Alemão ---")
    print(f"Juros pagos antecipadamente (Mês 0): R$ {juros_inicial:.2f}")
    print(f"{'Mês':<6} | {'Saldo Devedor':<15} | {'Amortização':<15} | {'Juros':<10} | {'Prestação':<10}")
    print("-" * 65)
    print(f"{0:<6} | {valor:<15.2f} | {'-':<15} | {juros_inicial:<10.2f} | {juros_inicial:<10.2f}")
    
    saldo = valor
    total_prestacao = juros_inicial
    total_juros = juros_inicial
    
    for t in range(1, meses + 1):
        juros = saldo * taxa
        amortizacao = prest_constante - juros
        saldo -= amortizacao
        if t == meses and saldo != 0:
            amortizacao += saldo
            prest_constante = amortizacao + juros
            saldo = 0
        total_prestacao += prest_constante
        total_juros += juros
        print(f"{t:<6} | {saldo:<15.2f} | {amortizacao:<15.2f} | {juros:<10.2f} | {prest_constante:<10.2f}")
    print("-" * 65)
    print(f"Total Juros: R$ {total_juros:.2f} | Total Pago: R$ {total_prestacao:.2f}\n")

def calcular_variavel(valor, taxa, meses):
    print(f"\n--- Tabela Pagamentos Variáveis ---")
    amortizacoes = []
    soma_amort = 0
    for t in range(1, meses + 1):
        while True:
            try:
                val = float(input(f"Informe o valor da amortização para o mês {t}: "))
                if val < 0:
                    print("O valor não pode ser negativo.")
                    continue
                if soma_amort + val > valor and t < meses:
                    print(f"Aviso: essa amortização ultrapassa o saldo devedor restante ({valor - soma_amort:.2f}).")
                amortizacoes.append(val)
                soma_amort += val
                break
            except ValueError:
                print("Digite um valor numérico válido.")
                
    saldo = valor
    print(f"\n{'Mês':<6} | {'Saldo Devedor':<15} | {'Amortização':<15} | {'Juros':<10} | {'Prestação':<10}")
    print("-" * 65)
    print(f"{0:<6} | {saldo:<15.2f} | {'-':<15} | {'-':<10} | {'-':<10}")
    
    total_prestacao = 0
    total_juros = 0
    for t in range(1, meses + 1):
        juros = saldo * taxa
        amortizacao = amortizacoes[t-1]
        if saldo - amortizacao < 0:
            amortizacao = saldo
        prestacao = amortizacao + juros
        saldo -= amortizacao
        if saldo < 0:
            saldo = 0
        total_prestacao += prestacao
        total_juros += juros
        print(f"{t:<6} | {saldo:<15.2f} | {amortizacao:<15.2f} | {juros:<10.2f} | {prestacao:<10.2f}")
    print("-" * 65)
    print(f"Total Juros: R$ {total_juros:.2f} | Total Pago: R$ {total_prestacao:.2f}\n")

def main():
    while True:
        print("=== SIMULADOR DE SISTEMAS DE AMORTIZAÇÃO ===")
        while True:
            try:
                valor = float(input("Digite o valor da dívida (R$): "))
                if valor <= 0:
                    print("O valor deve ser maior que zero.")
                    continue
                break
            except ValueError:
                print("Entrada inválida. Digite um número.")
                
        while True:
            try:
                taxa_pct = float(input("Digite a taxa de juros mensal (% ao mês): "))
                if taxa_pct < 0:
                    print("A taxa não pode ser negativa.")
                    continue
                taxa = taxa_pct / 100
                break
            except ValueError:
                print("Entrada inválida. Digite um número.")
                
        while True:
            try:
                meses = int(input("Digite o tempo de pagamento em meses inteiros: "))
                if meses <= 0:
                    print("O tempo deve ser maior que zero.")
                    continue
                break
            except ValueError:
                print("Entrada inválida. Digite um número inteiro.")
                
        print("\nCalculando os sistemas de amortização...")
        calcular_sac(valor, taxa, meses)
        calcular_price(valor, taxa, meses)
        calcular_sam(valor, taxa, meses)
        calcular_americano(valor, taxa, meses)
        calcular_alemao(valor, taxa, meses)
        
        resp = input("Deseja calcular o sistema de pagamentos variáveis? (s/n): ").strip().lower()
        if resp == 's':
            calcular_variavel(valor, taxa, meses)
            
        denovo = input("Deseja realizar novos cálculos? (s/n): ").strip().lower()
        if denovo != 's':
            print("Encerrando o programa.")
            break

if __name__ == "__main__":
    main()