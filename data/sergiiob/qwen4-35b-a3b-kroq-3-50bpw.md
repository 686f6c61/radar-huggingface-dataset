# SergiioB/Qwen4-35B-A3B-KroQ-3.50bpw

## Resumen

Qwen4-35B-A3B-KroQ-3.50bpw es una conversión cuantizada del modelo multimodal Qwen4-35B-A3B (Qwen/Qwen4-35B-A3B), un transformer MoE con pipeline image-text-to-text, publicada por SergiioB bajo licencia Apache-2.0. La cuantización aplica el esquema KroQ (Kronecker-Fisher Quantization) a 3,50 bits por peso, manteniendo en BF16 sin pérdida los embeddings, el codificador visual y los pesos de hiperconexión (HC).

El checkpoint ocupa 20,2 GB en el repositorio del Hub, con un tamaño NoEmb (sin embeddings) de 16,51 GB (15,37 GiB) y un checkpoint de texto total de 17,52 GB incluyendo embed_tokens en BF16 (1,017 GB). El objetivo declarado es caber en una única GPU de 24 GB o 32 GB con margen para caché KV de contexto largo, algo relevante para desplegar un MoE multimodal de 35B parámetros totales en hardware de gama profesional o consumer de gama alta.

Su relevancia radica en dos factores: por un lado, la cuantización a 3,50 bpw con pérdida de fidelidad medida contra el modelo BF16 mediante KL forward de 35,24 mnat y una tasa de acuerdo top-1 con el profesor del 93,97 %; por otro, su integración con el runtime xe-serve v0.20.0+, orientado a Intel Arc Pro B70 (XPU), lo que lo convierte en una opción poco habitual para despliegue en aceleradores Intel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (pipeline image-text-to-text), con hiperconexiones (HC), codificador visual y embeddings en BF16 |
| Parametros totales | 10.695.530.038 (según metadatos del Hub; el nombre del repo indica 35B-A3B) |
| Parametros activos | no disponible (el nombre del repo sugiere ~3B activos, sin confirmación en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KroQ 3,50 bpw (KRQ1 + KRZ1); atención en INT8-g128; embeddings, visión y HC en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato propietario KroQ/KRQ1/KRZ1 interpretado por xe-serve) |

## Arquitectura y entrenamiento

La arquitectura heredada del modelo base es un transformer MoE multimodal con torre de visión, embeddings de entrada y pesos de hiperconexión (hyper-connections). KroQ cuantiza únicamente el bloque de texto: los expertos enrutados del MoE se comprimen con KRQ1 asignando presupuesto por experto mediante MCKP, la lm_head se cuantiza con KRZ1 (Zipf 5,0 bpw, LDLQ en bloques de 256) y la atención se mantiene en INT8-g128. Las matrices de router no se modifican y los tensores passthrough (embeddings, norms, routers, visión y HC) son byte-idénticos por SHA-256 al origen BF16.

El proceso de cuantización emplea calibración en 6 dominios con ventana de 64K y solapamiento cero de 8-gramas con el conjunto de evaluación, seguido de un pulido forward-KL con nulospace de EOS. No se documenta en la ficha el entrenamiento original del modelo base (composición del dataset, número de tokens, uso de RLHF o DPO): no disponible. El recipiente de runtime es xe-serve v0.20.0+ y el cuantizador es SergiioB/kroq, ambos con licencia Apache-2.0.

## Capacidades

- Generación de texto multimodal image-text-to-text (el pipeline declarado es image-text-to-text).
- Razonamiento sobre dominios wiki, código, matemáticas, JSON, español y chat: la evaluación cubre esos 6 dominios.
- Generación de código y matemáticas con calidad medida frente a BF16 (KL forward de 46,42 mnat en code y 15,80 mnat en math).
- Salida estructurada en JSON.
- Conversación multi-turno (dominio chat evaluado, KL 22,19 mnat).
- Soporte multilingüe limitado a lo que habilite el modelo base (no detallado; no disponible).
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Modo thinking / etiquetas think: no disponible.
- Visión: el codificador visual se conserva en BF16 sin pérdida, por lo que la entrada de imagen se mantiene operativa.

## Casos de uso

- Despliegue en Intel Arc Pro B70 (32 GB): el checkpoint cabe con holgura para caché KV de contexto largo; encaja en el flujo nativo de xe-serve y permite servir el modelo sin GPU NVIDIA.
- Atención al cliente multimodal multi-turno: la ventana de contexto no está documentada, pero el checklist de evaluación incluyó conversación multi-turno, y la cuantización mantiene 93,97 % de acuerdo top-1 con BF16, suficiente para diálogos de producción con verificación posterior.
- Generación de código integrada en pipelines de CI/CD: el dominio code tiene KL forward de 46,42 mnat (mejor que la variante EXL3 a 3,50 bpw), e integrarlo con un servidor OpenAI-compatible permitiría autocompletar y explicar cambios.
- Salida estructurada en JSON para ETL y validación de contratos: el dominio json tiene KL de 28,48 mnat y es uno de los que mejor conserva fidelidad frente a BF16.
- Procesamiento de documentos con imagen y texto: la torre de visión en BF16 permite hacer OCR multimodal y responder preguntas sobre capturas o páginas escaneadas sin degradar el encoder.
- Investigación en cuantización de MoE: el repositorio incluye recibos de verificación (dequantización KRQ1/KRZ1 exacta a 0-ULP, SHA-256 de passthrough), lo que lo hace útil como objeto de estudio reproducible de métodos Kronecker-Fisher a 3,50 bpw.
- Comparativas de asignación de presupuesto por experto (MCKP): la alineación de 5 tiers (2,50 a 6,25 bpw) permite estudiar el trade-off entre memoria y KL de forma controlada.

## Benchmarks y rendimiento

| Métrica | KroQ-3.50bpw | EXL3-KFC-v2-3.50bpw | Delta (KroQ - EXL3) |
|---|---:|---:|---:|
| Tamaño NoEmb | 16,51 GB | 16,56 GB | -54,43 MB |
| KL forward vs BF16 (mnat) | 35,24 | 34,59 | +0,65 (IC 95 % [-4,48, +4,21], p = 0,130) |
| KL reverse vs BF16 (mnat) | 35,39 | (ver tabla completa) | — |
| Macro PPL (BF16 = 3,2107) | 3,2062 | — | — |
| Acuerdo top-1 | 93,97 % | — | — |
| Deriva EOS agregada (<= 0,15) | 0,0773 (PASS) | 0,152 (FAIL) | — |
| Dominios con EOS PASS | 2/6 (peor 0,634) | — | — |

KL forward por dominio (mnat): wiki 56,31 · code 46,42 · math 15,80 · json 28,48 · es 42,25 · chat 22,19. Frente a EXL3-KFC-v2, KroQ mejora en math (15,80 vs 33,47), code (46,42 vs 48,81) y json (28,48 vs 31,50), y empeora en wiki (56,31 vs 43,18) y es (42,25 vs 31,09). El estudio declara empate estadístico global con EXL3-KFC-v2-3.50 (p = 0,130) y con FITQ 2.0-3.75 (34,10 mnat, p = 0,065).

Evaluación realizada sobre eval6 (3.066 tokens puntuados en 6 dominios) en Intel Arc Pro B70, modo PyTorch XPU BF16-PLE streaming, contra una pasada teacher BF16 compartida. Ruido de repetibilidad: BF16 pass1 || pass2 = 9,1494 mnat, PPL 3,2107. Bootstrap por bloques de 32 (B = 2000, seed = 42) y Wilcoxon bilateral.

Línea completa de tiers KroQ (top-1 / EOS agregada):

| Tier | Tamaño NoEmb | Total con embedding BF16 | KL forward (mnat) | Top-1 | EOS agregada |
|---|---:|---:|---:|---:|---:|
| 2,50 bpw | 11,21 GB | 12,23 GB | 105,01 | 89,37 % | 0,2780 (FAIL) |
| 3,50 bpw (este) | 16,51 GB | 17,52 GB | 35,24 | 93,97 % | 0,0773 (PASS) |
| 4,50 bpw | 20,53 GB | 21,55 GB | 20,87 | 95,53 % | 0,0690 (PASS) |
| 5,40 bpw | 24,27 GB | 25,29 GB | 17,19 | 95,63 % | 0,0419 (PASS) |
| 6,25 bpw | 28,55 GB | 29,57 GB | 15,20 | 95,66 % | 0,0498 (PASS) |

No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que cabe en una GPU de 24 GB o 32 GB con margen para caché KV de contexto largo; el checkpoint de texto pesa 17,52 GB (16,32 GiB) y el repositorio completo 20,2 GB.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) es el objetivo declarado y donde se tomaron las mediciones; GPUs NVIDIA de 24 GB o más (RTX 4090, RTX 5090, A6000) serían compatibles en términos de memoria, aunque el runtime xe-serve se documenta en XPU.
- Cabe en consumer GPU: sí, en tarjetas de 24 GB o superiores; en 16 GB no está garantizado con el checkpoint tal cual.
- Despliegue: xe-serve v0.20.0+ (runtime del autor). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta ficha, porque el formato KroQ/KRQ1/KRZ1 es propietario.
- Descarga y arranque: `huggingface-cli download SergiioB/Qwen4-35B-A3B-KroQ-3.50bpw --local-dir ./Qwen4-35B-A3B-KroQ-3.50bpw` y `xe-serve --model ./Qwen4-35B-A3B-KroQ-3.50bpw --port 8080`.
- Latencia y throughput: no disponibles. El serving en producción usa una tabla PLE separada (SergiioB/Qwen4-35B-A3B-PLE) cuando está habilitada; los números KL de la model card corresponden a streaming offline BF16-PLE y no a inferencia en vivo.

## Comparativa con modelos similares

| Modelo | Tamaño NoEmb | KL forward vs BF16 | EOS agregada | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-KroQ-3.50bpw | 16,51 GB | 35,24 mnat | 0,0773 (PASS) | Apache-2.0 | Hub de Hugging Face |
| EXL3-KFC-v2-3.50bpw | 16,56 GB | 34,59 mnat | 0,152 (FAIL) | no disponible | comparativa en model card |
| FITQ 2.0-3.75 | no disponible | 34,10 mnat | 0,278 (FAIL 0/6) | no disponible | comparativa en model card |

Frente a EXL3 y FITQ a presupuestos de bits comparables (3,50–3,75 bpw), KroQ es el único que pasa el umbral de deriva EOS <= 0,15 (0,077). Las diferencias de KL global no son estadísticamente significativas (p = 0,130 frente a EXL3, p = 0,065 frente a FITQ), pero KroQ es más fiel en math, code y json, y menos fiel en wiki y español.

## Limitaciones y advertencias

- Idioma: la model card no lista idiomas soportados; el dominio es tiene KL de 42,25 mnat frente a 31,09 mnat de EXL3, es decir, peor fidelidad en español, algo crítico si se despliega en mercados hispanohablantes.
- Dominio wiki: KroQ va por detrás de EXL3 en conocimiento factual (56,31 vs 43,18 mnat), lo que anticipa mayor riesgo de alucinación en preguntas de conocimiento enciclopédico.
- Estabilidad EOS: aunque pasa el umbral agregado, solo 2 de 6 dominios pasan individualmente y el peor caso llega a 0,634; conviene validar por dominio antes de producción.
- Cuantización 3,50 bpw: no es lossless. El acuerdo top-1 con BF16 es 93,97 %, así que el 6 % de los tokens predichos divergen del modelo sin cuantizar; para tareas sensibles se recomienda subir a 4,50 bpw o superior (95,53 % top-1).
- Formato propietario: los pesos requieren xe-serve; no hay conversión documentada a GGUF ni soporte de vLLM, Ollama o TGI, lo que limita la portabilidad y complica migraciones.
- Dependencia de XPU: las métricas de calidad se midieron en Intel Arc Pro B70; inferencia en otras plataformas es posible en memoria, pero su comportamiento no está verificado en la ficha.
- Licencia Apache-2.0 en heredero del modelo base: revisar la licencia y términos del upstream Qwen/Qwen4-35B-A3B antes de uso comercial, aunque este derivado sea Apache-2.0.
- Adopción nula en el Hub en el momento de la ficha (0 descargas, 0 likes) y actualización reciente: el proyecto es de autor individual, conviene auditar el código de xe-serve y kroq antes de producción.
- Cifras no verificadas de forma independiente: todas las métricas son autoevaluadas por el autor en un único conjunto (eval6, 3.066 tokens).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-3.50bpw
- Repositorio del cuantizador kroq: https://github.com/SergiioB/kroq
- Repositorio del runtime xe-serve: https://github.com/SergiioB/xe-serve
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla PLE para serving en vivo: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Tiers de la línea KroQ: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-2.50bpw · https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-4.50bpw · https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-5.40bpw · https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-6.25bpw
