# qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed

## Resumen

Qwen4-35B-A3B-QAT-QWP-Mixed es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario qwegnai bajo licencia Apache 2.0. Se trata de un empaquetado en formato propietario QWP1 (contenedores QNGRAM v3) que solo carga en el runtime Qwegn, una herramienta orientada a Apple Silicon (M1-M6) sin dependencias de Python ni C en tiempo de ejecucion. El modelo base es un transformer hibrido MoE de 40 capas con 35B parametros totales y aproximadamente 3B activos por token, disenado para tareas de imagen-texto-a-texto con razonamiento y contexto de hasta 1M tokens.

La relevancia de esta ficha radica en que el autor aplica Quantization-Aware Training (QAT) por etapas sobre los expertos enrutados del MoE, combinando una trunk densa en HQ8_G32 con expertos en HQ4_G64, y reporta una reduccion del 62,1% en la divergencia KL respecto al BF16 original en comparacion con el PTQ estandar. Los benchmarks declarados por el autor muestran cero regresiones frente al modelo stock en todas las familias evaluadas, con 289/372 aciertos agregados frente a 271/372.

Es importante subrayar que toda la informacion tecnica proviene de la model card del autor y no ha sido verificada de forma independiente. El formato QWP1 no es safetensors, GGUF ni MLX, lo que limita severamente su portabilidad fuera del ecosistema Qwegn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (30 capas Gated DeltaNet + 10 capas QSA con Key-Pool comprimido, 4 ramas Hyper-Connections, ViT Qwen4, MTP nativo) |
| Parametros totales | 36.342.803.056 (backbone + ViT + MTP); 33.017.561.088 en expertos enrutados 3D |
| Parametros activos | 256 expertos enrutados con 8+1 activos por token (aprox. 3B activos, segun nomenclatura A3B) |
| Longitud de contexto | 1.000.000 tokens (maximo declarado) |
| Tipos de cuantizacion | HQ8_G32 (dense trunk, lm_head, MTP), HQ4_G64 (expertos enrutados), BF16 (norms, embeddings, routers, vision), VQ2_G32 (tabla PLE QNGRAM v3); 5,10 bpw efectivos |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 + QNGRAM v3 (propietario de Qwegn; no es safetensors, GGUF ni MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE hibrido de 40 capas que combina 30 capas Gated DeltaNet con gating sigmoide y 10 capas QSA (Query-Key Self-Attention con pool de claves comprimido), 256 expertos enrutados con 8+1 activos, Hyper-Connections de 4 ramas con hc_lowrank=256, una capa PLE (ple_layer_ids=[2]), MTP nativo de 1 paso y un ViT Qwen4 para entrada de imagen. El contexto maximo es de 1M tokens.

El proceso de cuantizacion aplicado por qwegnai es un QAT por etapas entrenado con Qwegn-Gym. En la etapa 1 se congela la trunk densa en BF16 exacto y se cuantiza a HQ8_G32 (2D) con SQNR de 46,85 dB y coseno de pesos de 0,999989, mientras que los 33,02B de pesos de expertos enrutados 3D se optimizan mediante SplitBlockOptimizer con SGD por region de confianza RMS por experto (expert_lr_cap = 5e-4, 36 pasos por capa, 64 filas estratificadas por 512 tokens, pico de 16,01 GiB en Metal UMA), con 0/40 reversiones. El autor declara que detenerse tras la etapa 1 elimina el olvido por cambio de dominio que si aparece con una etapa 2 de LoRA. La exportacion se realiza en una sola pasada desde BF16 original + actualizaciones FP32 de expertos, sin doble cuantizacion. El checkpoint ocupa 32,480 GiB en total (21,581 GiB de model.qwp + 10,900 GiB de tabla PLE ngram.bin).

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking y respuestas directas (el autor reporta 12.311 tokens Thinking y 6.582 Direct en el conjunto de evaluacion).
- Procesamiento de imagen y texto (pipeline image-text-to-text, ViT Qwen4 integrado).
- Generacion de codigo: el autor reporta 94,5% / 90,9%+ en EvalPlus HumanEval.
- Razonamiento matematico y STEM: 83,0% en MMLU-Pro-100 y 76,7% en GPQA-30 segun la model card.
- Seguimiento de instrucciones: 77,26% en IFEval completo (N=541).
- Capacidades multilingues limitadas a ingles y chino.
- Contexto largo de hasta 1M tokens.
- Decodificacion especulativa mediante el pack complementario DFlash2 (Split-KV/NAX block-diffusion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagen y texto: el contexto de 1M tokens permite procesar informes, contratos o expedientes completos junto con capturas o diagramas en una sola pasada, sin trocear el contenido.
- Generacion de codigo en pipelines de CI/CD: el rendimiento declarado en HumanEval (94,5% / 90,9%+) y el modo thinking lo hacen adecuado para tareas de sintesis y revision de codigo, siempre que se integre a traves del runtime Qwegn.
- Razonamiento STEM asistido: con 83,0% en MMLU-Pro-100 y 76,7% en GPQA-30, puede emplearse en entornos de investigacion para borradores de derivaciones y comprobacion de hipotesis, con supervision humana.
- Atencion al cliente bilingue ingles-chino: el modelo cubre ambos idiomas y puede mantener conversaciones multi-turno con contexto largo, aunque no se declaran capacidades en castellano.
- Procesamiento de imagenes tecnicas: gracias al ViT Qwen4, puede extraer informacion de diagramas, capturas de pantalla o figuras cientificas y combinarla con texto en la misma respuesta.
- Evaluacion de calidad de cuantizaciones: el pack sirve como referencia para estudiar el impacto de QAT mixto (HQ8 + HQ4) frente a PTQ, ya que el autor publica metricas de KL, coseno y PPL frente al BF16 original.
- Despliegue local en Apple Silicon: orientado a equipos M1-M6, permite ejecutar un MoE de 35B con 32,48 GiB de pesos en memoria unificada sin dependencias de Python ni C en tiempo de ejecucion.

## Benchmarks y rendimiento

Los datos siguientes provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Stock PTQ (QWP_4) | V1 QAT (HQ4_G64) | Mixed QAT (este pack) |
|---|---|---|---|
| Forward KL vs BF16 | 0,06800 | 0,07554 | 0,02576 |
| Top-1 agreement con BF16 | 92,25% | 91,80% | 95,52% |
| Top-5 agreement con BF16 | 99,65% | 99,56% | 99,86% |
| Coseno estado final (mean / p05) | 0,9214 / 0,8329 | 0,9159 / 0,8177 | 0,9619 / 0,9003 |
| PPL en held-out (BF16 = 2,0185) | 2,0824 (+3,17%) | 2,0176 | 2,0195 (+0,05%) |
| MMLU-Pro-100 | 76,0% (con Stage-2 LoRA) | no disponible | 83,0% |
| GPQA-30 | 70,0% (con Stage-2 LoRA) | no disponible | 76,7% |
| EvalPlus HumanEval | no disponible | no disponible | 94,5% / 90,9%+ |
| IFEval (N=541) | no disponible | no disponible | 77,26% |
| Core-92 | 71/92 | no disponible | 69/92 (vs 66/92 con Stage-2) |
| Agregado grand total | 271/372 | no disponible | 289/372 |
| Respuestas detenidas en llmprobe | no disponible | no disponible | 0/242 |

El autor tambien reporta latencias del pack complementario QWP_4 (5.676 tok/s prefill, 424,3-433,0 tok/s especulativo) y del pack DFlash2 (199,0 tok/s en codigo greedy con tau=3,54, 229,4 tok/s en GPU estocastico T=1,0 con tau=4,71), pero no se publican cifras de latencia especificas para este pack Mixed.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 32,480 GiB para los pesos en formato QWP1 (21,581 GiB de model.qwp + 10,900 GiB de ngram.bin), mas overhead de activaciones y cache KV para contexto largo.
- Plataforma objetivo: Apple Silicon M1-M6 con Metal 4 y aceleracion NAX; el runtime Qwegn v0.48.0+ (verificado en v0.52.1) no requiere Python ni C en tiempo de ejecucion.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; el formato QWP1 solo carga en Qwegn y el autor no documenta soporte CUDA.
- GPU de consumo: no aplicable en el sentido habitual; el modelo esta pensado para memoria unificada de Apple Silicon, no para GPUs discretas de consumo.
- Opciones de despliegue: exclusivamente Qwegn (CLI y servidor HTTP); no compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: no se publican cifras especificas para este pack; los packs complementarios QWP_4 y DFlash2 ofrecen las cifras citadas en la seccion anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-QWP-Mixed (este) | 35B totales / ~3B activos | 1M | QWP1 (Qwegn) | Apache 2.0 | Hugging Face, solo runtime Qwegn |
| Qwen4-35B-A3B (BF16 original) | 35B totales / ~3B activos | 1M | safetensors | Apache 2.0 | Hugging Face, amplio soporte |
| Qwen4-35B-A3B-QWP_4 (stock PTQ) | 35B totales / ~3B activos | 1M | QWP1 (Qwegn) | Apache 2.0 | Hugging Face, solo Qwegn |
| Qwen4-35B-A3B-QAT-QWP_4 (V1 QAT) | 35B totales / ~3B activos | 1M | QWP1 (Qwegn) | Apache 2.0 | Hugging Face, solo Qwegn |

La comparativa con modelos de otros fabricantes (por ejemplo, alternativas MoE de rango similar) no esta disponible en la informacion proporcionada. La diferencia clave frente al BF16 original y al PTQ stock es la fidelidad medida en KL y PPL, a costa de un formato propietario y un ecosistema de despliegue muy restringido.

## Limitaciones y advertencias

- Formato propietario: QWP1 + QNGRAM v3 solo carga en Qwegn; no es compatible con safetensors, GGUF, MLX, vLLM, llama.cpp, Ollama ni TGI.
- Plataforma restringida: orientado a Apple Silicon M1-M6; no se documenta soporte para CUDA ni ROCm.
- Idiomas: solo ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- Datos no verificados: todas las metricas (KL, PPL, MMLU-Pro, GPQA, HumanEval, IFEval, Core-92) provienen de la model card del autor y no han sido replicadas de forma independiente.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM, el modelo puede generar contenido incorrecto, especialmente en dominios STEM y contexto muy largo.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad ni seguridad en la informacion proporcionada.
- Tool calling y agentes: no se confirma soporte explicito en la model card; conviene validarlo antes de usarlo en produccion.
- Contexto de 1M tokens: no se aportan mediciones de degradacion a contextos extremos ni de coste de cache KV.
- Licencia Apache 2.0: permite uso comercial, pero la dependencia del runtime Qwegn y de sus contenedores propios puede condicionar la portabilidad y el mantenimiento a largo plazo.
- Madurez: el repositorio tiene 52 descargas y 0 likes, con creacion en diciembre de 2026; se trata de un artefacto reciente y de nicho, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack complementario QWP_4: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Pack DFlash2: https://huggingface.co/qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4
- Repositorio del runtime Qwegn: https://github.com/qwegnai/qwegn
- Documentacion de cuantizacion Qwegn: https://github.com/qwegnai/qwegn/blob/main/docs/quantization.md
