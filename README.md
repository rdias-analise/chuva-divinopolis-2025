# Análise da Chuva em Divinópolis/MG - 2025

 # Objetivo
Caracterizar a chuva de 2025 em Divinópolis/MG a partir de dados do INMET e identificar falhas de registro da estação, avaliando o impacto para monitoramento e alertas de defesa civil.

 # Fonte de dados
**INMET** - estação de DIVINÓPOLIS A564, dados horários de precipitação (mm), ano de 2025.

 # Tratamento dos dados
**1.** Leitura dos dados horários (CSV do INMET) e tratamento de valores vazios ('' '').
**2.** Soma das observações horárias para gerar a série diária (365 dias).
**3.** Remoção da linha de total ("Total Resultado") gerada na tabela dinâmica.
**4.** Conversão da coluna de data para `datetime` e agrupamento mensal.

Ferramentas: Python (Pandas), LibreOffice Calc, Power BI.

 # Limitações
**Falha na estação:** sem registro de qualquer dado na estação citada de 05/06/2025 14:00 a 16/09/2025 14:00.
Na série diária: dias 06/06 a 15/09 ficaram sem dados (NaN).
Dias 05/06 e 16/09 têm registros parciais.
Os valores de julho e agosto aparecem como 0 no gráfico devido a ausência de dado, não por ausência de chuva.

 # Resultados principais 
**Total anual (INMET):** 1065,4 mm
Mês mais chuvoso: janeiro (387,0 mm)
Dia mais chuvoso: 15/01/2025 (118,8 mm)



Meses com falha: junho (parcial), julho (sem dado), agosto (sem dado), setembro (parcial)
Meses mais chuvosos: jan (387,0), nov ( 229,4), dez (137,2)
