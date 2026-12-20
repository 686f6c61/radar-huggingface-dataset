# OmarAlaaeldein/cellgemma-e4b-neuronal

## Resumen

CellGemma-E4B-Neuronal es un adaptador LoRA de 4 bits (NF4 QLoRA) sobre el modelo base `google/cellgemma-e4b`, publicado por Omar Alaaeldein. Su objetivo es la prediccion de respuestas transcripcionales a perturbaciones geneticas (CRISPRi/KO y CRISPRa) en neuronas humanas, astrocitos, microglia y organoides cerebrales 3D. El adaptador se entrenO sobre un corpus de Perturb-seq neural humano deduplicado (719 perfiles de entrenamiento, 73 de validacion y 134 de test bloqueado) con separacion estricta del 0 % de genes perturbados entre particiones.

El modelo hereda la arquitectura de Gemma 4 E4B (42 capas, vocabulario de 282 000 tokens) y se distribuye como adaptador PEFT en safetensors de 0,2 GB. No es conversacional: predice residuales de expresion especificos de la perturbacion respecto a una linea base de desplazamiento de cohorte. Ademas del flujo autoregresivo estandar (`+GENE / -GENE` con un `ExpressionDecoder` de etapa 2), el repositorio incluye `predict.py` para una lectura continua en una sola pasada (`H + log P(+g) - log P(-g)` sobre 17 458 genes de token unico), unas 33 veces mas rapida (~3,4 s por perfil en una GPU de 8 GB) y con mejor correlacion genetica aguas abajo que la decodificacion autoregresiva de 512 tokens.

Su relevancia radica en que demuestra adaptacion de dominio en un modelo biologico de gran tamano entrenado en una unica GPU de consumo (RTX 3070 Laptop de 8 GB) y publica evaluacion con test bloqueado por genes no vistos y transferencia externa entre laboratorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Gemma 4 E4B (transformer, 42 capas, vocabulario de 282 000 tokens) |
| Parametros totales | No disponible (adaptador LoRA: r=32, alpha=64, dropout=0.05, sobre atencion, MLP y PLE) |
| Parametros activos | No disponible (el modelo base no se declara como MoE en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (QLoRA); checkpoint bf16 LoRA anunciado como proximo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/cellgemma-e4b`, un transformer de 42 capas y vocabulario de 282 000 tokens. El entrenamiento usa QLoRA en 4 bits NF4 con rango 32, alpha 64 y dropout 0,05, actualizando modulos de atencion, MLP y PLE. Se ejecuto en una unica GPU NVIDIA RTX 3070 Laptop de 8 GB. El autor indica que se publicara un checkpoint LoRA en bf16 de precision completa.

El corpus de entrenamiento es Perturb-seq neural humano multiestudio y deduplicado, con 719 perfiles de entrenamiento, 73 de validacion y 134 de test bloqueado. La particion mantiene un 0 % de solapamiento de genes perturbados entre entrenamiento, validacion, test bloqueado y benchmarks externos de otros laboratorios. Las modalidades de perturbacion cubiertas son `Gene knockdown:` (CRISPRi/KO) y `Gene activation:` (CRISPRa). Como innovacion tecnica, el repositorio aporta una ruta de lectura continua en una sola pasada que evita la decodificacion autoregresiva de 512 tokens, con una aceleracion de 33x y mejor correlacion aguas abajo.

## Capacidades

- Prediccion de residuales de expresion genetica especificos de perturbacion respecto a una linea base de desplazamiento de cohorte.
- Modelado de perturbaciones por knockdown (`Gene knockdown:`, CRISPRi/KO) y activacion (`Gene activation:`, CRISPRa).
- Adaptacion a tipos celulares neurales humanos: neuronas, astrocitos, microglia y organoides cerebrales 3D.
- Generacion autoregresiva PEFT estandar con marcadores `+GENE / -GENE` y `ExpressionDecoder` de etapa 2.
- Lectura continua en una sola pasada (`H + log P(+g) - log P(-g)`) sobre 17 458 genes de token unico mediante `predict.py`.
- Modo hibrido con BioKernel (integracion con BrainSpan y conocimiento biologico) para mejorar la prediccion.
- No es un modelo conversacional: no se declara soporte de chat, tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponible.

## Casos de uso

- Priorizacion de genes en cribados CRISPR: el modelo predice el residual de expresion de cada perturbacion y permite ordenar genes candidatos antes de validacion experimental, usando la lectura continua para evaluar miles de perfiles en minutos.
- Analisis de Perturb-seq en neuronas humanas: dado un perfil de cohorte y una perturbacion, estima la respuesta transcripcional esperada y la compara con la observada para detectar perturbaciones con fenotipo atipico.
- Estudios de organoides cerebrales: aplica el adaptador a datos de organoides 3D para predecir respuestas a knockdown o activacion de genes de neurodesarrollo, como se evaluo en el conjunto externo GSE85417 con CHD8 frente al control negativo MYC.
- Transferencia entre laboratorios: el modelo muestra transferencia a neuronas LUHMES del estudio Lalli2020 con genes no vistos en entrenamiento, lo que lo hace util para predecir respuestas en lineas celulares externas antes de generar datos propios.
- Integracion en pipelines bioinformaticos: `predict.py` expone una API de lectura continua que se puede insertar en flujos de analisis de expresion para generar puntuaciones de respuesta por gen sin decodificacion autoregresiva.
- Modelado hibrido con conocimiento biologico: combinado con BioKernel (BrainSpan y grafos de conocimiento), mejora la correlacion en genes aguas abajo, util para estudios mecanisticos de regulacion genica en cerebro.
- Evaluacion de hipotesis de perturbacion en microglia y astrocitos: permite estimar respuestas transcriptionales en tipos celulares gliales incluidos en el entrenamiento para priorizar experimentos de validacion.

## Benchmarks y rendimiento

Evaluacion en test bloqueado de genes no vistos (n = 134 perfiles, 84 genes no vistos, 15 estudios independientes de cerebro humano). Metricas: elevacion de Pearson sobre la linea base `MeanShift` (`ΔfullP`) y correlacion residual (`resid_r`) en genes puramente aguas abajo (gen perturbado excluido) y transcriptoma completo, con pruebas nulas de permutacion de 500 permutaciones (`shuf_p`).

| Modelo | Todos los genes DN `ΔfullP` (`resid_r`) | Top-400 DEGs DN `ΔfullP` (`resid_r`) | DN `shuf_p` | Transcriptoma completo `ΔfullP` | Full `p_w` |
|---|---|---|---|---|---|
| Zero-Shot `google/cellgemma-e4b` (continuo) | +0.00246 (+0.072) | +0.00383 (+0.099) | 0.226 / 0.112 (n.s.) | +0.00884 | 1.1e-4 |
| 4-View BrainSpan + KG BioKernel | +0.00442 (+0.079) | +0.00766 (+0.111) | 0.006 / 0.004 | +0.01068 | 7.9e-5 |
| CellGemma-E4B-Neuronal (LLM independiente) | +0.00355 (+0.081) | +0.00575 (+0.115, p_w=0.020) | 0.106 / 0.076 | +0.00995 | 1.2e-5 |
| CellGemma-E4B-Neuronal (hibrido + BioKernel) | +0.00670 (+0.094) | +0.01221 (+0.131, p_w=0.008) | 0.008 / 0.006 | +0.01298 | 3.6e-5 |

- Significacion pareada (n = 134): el modelo independiente supera al zero-shot en genes puramente aguas abajo (+0.00109, 59,0 % de victorias, p_w = 0.0042); el hibrido supera tanto al zero-shot (+0.00424, p_w = 0.0027) como al BioKernel BrainSpan/KG (+0.00228, p_w = 0.0313).
- Transferencia externa entre laboratorios (Lalli2020, neuronas LUHMES, n = 11 genes no vistos, 0 % de solapamiento): el modelo independiente en log-odds continuo alcanza +0.00689 de elevacion en genes aguas abajo (81,8 % de victorias, p_w = 0.0186, r = +0.0704) frente a -0.00367 del zero-shot; el hibrido en transcriptoma completo alcanza +0.02567 (81,8 % de victorias, p_w = 0.0098).
- Organoide masivo externo (GSE85417, CHD8 frente a control negativo MYC): el modelo independiente fue el unico con mayor correlacion en CHD8 (r_sig = +0.0952) que en MYC (r_sig = +0.0697).

## Requisitos de hardware

- VRAM estimada: el adaptador se entrenO y evalua en una GPU de 8 GB con cuantizacion 4-bit NF4; el checkpoint bf16 completo requeriria aproximadamente 22 GB o mas segun la nota del autor (`precision="auto"` usa bf16 en GPU de >=22 GB y 4-bit NF4 en 8 GB).
- GPU recomendadas: RTX 3070 Laptop (8 GB) como minimo documentado; GPU de 22 GB o mas (por ejemplo A100, H100 o RTX 4090) para bf16.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con cuantizacion NF4.
- Opciones de despliegue: transformers + peft + bitsandbytes (carga 4-bit NF4); el script `predict.py` del repositorio para lectura continua; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~3,4 s por perfil en una GPU de 8 GB con lectura continua, unas 33 veces mas rapido que la decodificacion autoregresiva de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (DN `ΔfullP`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `google/cellgemma-e4b` (zero-shot) | Gemma 4 E4B | No disponible | +0.00246 | Apache 2.0 | Hugging Face |
| 4-View BrainSpan + KG BioKernel | No disponible | No disponible | +0.00442 | No disponible | No disponible |
| CellGemma-E4B-Neuronal (independiente) | Adaptador LoRA sobre E4B | No disponible | +0.00355 | Apache 2.0 | Hugging Face |
| CellGemma-E4B-Neuronal (hibrido + BioKernel) | Adaptador LoRA sobre E4B | No disponible | +0.00670 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo estrictamente no conversacional: no debe usarse como asistente general ni para tareas de chat.
- Predice residuales respecto a una linea base de desplazamiento de cohorte; los valores absolutos de expresion no son directamente interpretables sin esa referencia.
- El adaptador publicado es 4-bit NF4 QLoRA; el checkpoint bf16 completo aun no estaba disponible en el momento de la ficha.
- La evaluacion se limita a datos de cerebro humano (neuronas, astrocitos, microglia, organoides) y perturbaciones CRISPRi/KO y CRISPRa; no se declara generalizacion a otros tejidos, especies o modalidades de perturbacion.
- La separacion por genes no vistos reduce el riesgo de fuga, pero el tamano de test es reducido (134 perfiles, 84 genes) y la transferencia externa se evalua con n = 11 genes.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible.
- Idiomas soportados y longitud de contexto: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales del modelo base en la informacion proporcionada.
- El rendimiento depende del modo de lectura: la decodificacion autoregresiva de 512 tokens es sustancialmente peor y mas lenta que la lectura continua recomendada.

## Enlaces

- Hugging Face: https://huggingface.co/OmarAlaaeldein/cellgemma-e4b-neuronal
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Script de prediccion: `predict.py` incluido en el repositorio del adaptador
- Paper, blog o demo: no disponibles en la informacion proporcionada
