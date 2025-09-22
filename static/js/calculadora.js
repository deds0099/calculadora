// Funções de formatação
function formatarMoeda(valor) {
    return new Intl.NumberFormat('pt-BR', {
        style: 'currency',
        currency: 'BRL'
    }).format(valor);
}

function formatarPeso(valor) {
    return new Intl.NumberFormat('pt-BR', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    }).format(valor) + ' kg';
}

function formatarPercentual(valor) {
    return new Intl.NumberFormat('pt-BR', {
        style: 'percent',
        minimumFractionDigits: 1,
        maximumFractionDigits: 1
    }).format(valor / 100);
}

// Função principal de cálculo
function calcularSimulacao(dados) {
    const { quantidade, pesoInicial, pesoFinalEstimado, periodoEngorda, percentualConsumo, precoRacao, precoCarne, valorAnimais } = dados;
    
    // 1. Peso total inicial dos animais
    const pesoTotalInicial = quantidade * pesoInicial;
    
    // 2. Consumo total de ração (percentual definido do peso vivo total por dia)
    const consumoDiarioRacao = pesoTotalInicial * (percentualConsumo / 100);
    const consumoTotalRacao = consumoDiarioRacao * periodoEngorda;
    
    // 3. Custo total da ração
    const custoTotalRacao = consumoTotalRacao * precoRacao;
    
    // 4. Peso total final estimado dos animais
    const pesoTotalFinalEstimado = quantidade * pesoFinalEstimado;
    
    // 5. Receita bruta (peso total final estimado × preço da carne)
    const receitaBruta = pesoTotalFinalEstimado * precoCarne;
    
    // 6. Custo total (ração + animais)
    const custoTotal = custoTotalRacao + valorAnimais;
    
    // 7. Lucro estimado (receita bruta – custo total)
    const lucroEstimado = receitaBruta - custoTotal;
    
    // Margem de lucro
    const margemLucro = receitaBruta > 0 ? (lucroEstimado / receitaBruta) * 100 : 0;
    
    return {
        pesoTotalInicial,
        pesoTotalFinalEstimado,
        consumoDiarioRacao,
        consumoTotalRacao,
        custoTotalRacao,
        valorAnimais,
        custoTotal,
        receitaBruta,
        lucroEstimado,
        margemLucro
    };
}

// Função para animar os números
function animarNumero(elemento, valorFinal, formatter) {
    const valorInicial = 0;
    const duracao = 1000; // 1 segundo
    const incremento = 50; // 50ms por frame
    const passos = duracao / incremento;
    const incrementoValor = valorFinal / passos;
    
    let valorAtual = valorInicial;
    let passo = 0;
    
    const intervalo = setInterval(() => {
        passo++;
        valorAtual += incrementoValor;
        
        if (passo >= passos) {
            valorAtual = valorFinal;
            clearInterval(intervalo);
        }
        
        elemento.textContent = formatter(valorAtual);
    }, incremento);
}

// Função para exibir os resultados
function exibirResultados(resultados) {
    const resultadosSection = document.getElementById('resultados');
    
    // Elementos dos resultados
    const pesoTotalEl = document.getElementById('pesoTotal');
    const consumoRacaoEl = document.getElementById('consumoRacao');
    const custoRacaoEl = document.getElementById('custoRacao');
    const custoAnimaisEl = document.getElementById('custoAnimais');
    const receitaBrutaEl = document.getElementById('receitaBruta');
    const lucroEstimadoEl = document.getElementById('lucroEstimado');
    const margemLucroEl = document.getElementById('margemLucro');
    
    // Elementos do resumo
    const summaryReceitaEl = document.getElementById('summaryReceita');
    const summaryCustoRacaoEl = document.getElementById('summaryCustoRacao');
    const summaryCustoAnimaisEl = document.getElementById('summaryCustoAnimais');
    const summaryCustoTotalEl = document.getElementById('summaryCustoTotal');
    const summaryLucroEl = document.getElementById('summaryLucro');
    
    // Exibir a seção de resultados
    resultadosSection.style.display = 'block';
    
    // Scroll suave para os resultados
    resultadosSection.scrollIntoView({ 
        behavior: 'smooth',
        block: 'start'
    });
    
    // Animar os números
    setTimeout(() => {
        animarNumero(pesoTotalEl, resultados.pesoTotalInicial, formatarPeso);
        animarNumero(consumoRacaoEl, resultados.consumoTotalRacao, formatarPeso);
        animarNumero(custoRacaoEl, resultados.custoTotalRacao, formatarMoeda);
        animarNumero(custoAnimaisEl, resultados.valorAnimais, formatarMoeda);
        animarNumero(receitaBrutaEl, resultados.receitaBruta, formatarMoeda);
        animarNumero(lucroEstimadoEl, resultados.lucroEstimado, formatarMoeda);
        
        // Resumo
        animarNumero(summaryReceitaEl, resultados.receitaBruta, formatarMoeda);
        animarNumero(summaryCustoRacaoEl, resultados.custoTotalRacao, formatarMoeda);
        animarNumero(summaryCustoAnimaisEl, resultados.valorAnimais, formatarMoeda);
        animarNumero(summaryCustoTotalEl, resultados.custoTotal, formatarMoeda);
        animarNumero(summaryLucroEl, resultados.lucroEstimado, formatarMoeda);
        
        // Margem de lucro (sem animação, apenas exibe)
        setTimeout(() => {
            if (resultados.lucroEstimado >= 0) {
                margemLucroEl.textContent = `Margem: ${formatarPercentual(resultados.margemLucro)}`;
                margemLucroEl.style.color = '#4CAF50';
            } else {
                margemLucroEl.textContent = 'Prejuízo';
                margemLucroEl.style.color = '#f44336';
            }
        }, 500);
        
    }, 200);
    
    // Aplicar cores condicionais para lucro/prejuízo
    const lucroCard = lucroEstimadoEl.closest('.result-card');
    if (resultados.lucroEstimado >= 0) {
        lucroCard.style.background = 'linear-gradient(135deg, #4CAF50, #45a049)';
    } else {
        lucroCard.style.background = 'linear-gradient(135deg, #f44336, #d32f2f)';
    }
}

// Função para validar os dados do formulário
function validarFormulario(dados) {
    const erros = [];
    
    if (!dados.quantidade || dados.quantidade <= 0) {
        erros.push('Quantidade de animais deve ser maior que zero');
    }
    
    if (!dados.pesoInicial || dados.pesoInicial <= 0) {
        erros.push('Peso inicial deve ser maior que zero');
    }
    
    if (!dados.pesoFinalEstimado || dados.pesoFinalEstimado <= 0) {
        erros.push('Peso final estimado deve ser maior que zero');
    }
    
    if (dados.pesoFinalEstimado && dados.pesoInicial && dados.pesoFinalEstimado <= dados.pesoInicial) {
        erros.push('Peso final estimado deve ser maior que o peso inicial');
    }
    
    if (!dados.periodoEngorda || dados.periodoEngorda <= 0) {
        erros.push('Período de engorda deve ser maior que zero');
    }
    
    if (!dados.percentualConsumo || Number.isNaN(dados.percentualConsumo) || dados.percentualConsumo < 0.1 || dados.percentualConsumo > 10) {
        erros.push('Percentual de consumo deve estar entre 0,1% e 10%');
    }
    
    if (!dados.precoRacao || dados.precoRacao <= 0) {
        erros.push('Preço da ração deve ser maior que zero');
    }
    
    if (!dados.precoCarne || dados.precoCarne <= 0) {
        erros.push('Preço da carne deve ser maior que zero');
    }
    
    if (!dados.valorAnimais || dados.valorAnimais <= 0) {
        erros.push('Valor gasto nos animais deve ser maior que zero');
    }
    
    return erros;
}

// Função para exibir erros
function exibirErros(erros) {
    alert('Por favor, corrija os seguintes erros:\n\n' + erros.join('\n'));
}

// Event listener para o formulário
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('simulacaoForm');
    const btnCalcular = form.querySelector('.btn-calculate');
    
    form.addEventListener('submit', function(e) {
        e.preventDefault();
        
        // Coletar dados do formulário
        const dados = {
            quantidade: parseInt(document.getElementById('quantidade').value),
            pesoInicial: parseFloat(document.getElementById('pesoInicial').value),
            pesoFinalEstimado: parseFloat(document.getElementById('pesoFinalEstimado').value),
            periodoEngorda: parseInt(document.getElementById('periodoEngorda').value),
            percentualConsumo: parseFloat(document.getElementById('percentualConsumo').value),
            precoRacao: parseFloat(document.getElementById('precoRacao').value),
            precoCarne: parseFloat(document.getElementById('precoCarne').value),
            valorAnimais: parseFloat(document.getElementById('valorAnimais').value)
        };
        
        // Validar dados
        const erros = validarFormulario(dados);
        if (erros.length > 0) {
            exibirErros(erros);
            return;
        }
        
        // Adicionar estado de loading
        btnCalcular.disabled = true;
        btnCalcular.classList.add('loading');
        btnCalcular.innerHTML = '<i class="fas fa-spinner"></i> Calculando...';
        
        // Simular processamento (para UX)
        setTimeout(() => {
            // Calcular resultados
            const resultados = calcularSimulacao(dados);
            
            // Exibir resultados
            exibirResultados(resultados);
            
            // Remover estado de loading
            btnCalcular.disabled = false;
            btnCalcular.classList.remove('loading');
            btnCalcular.innerHTML = '<i class="fas fa-calculator"></i> Calcular Simulação';
        }, 800);
    });
    
    // Adicionar animações aos cards de resultado
    const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry, index) => {
            if (entry.isIntersecting) {
                entry.target.style.setProperty('--delay', index);
            }
        });
    });
    
    document.querySelectorAll('.result-card').forEach(card => {
        observer.observe(card);
    });
});