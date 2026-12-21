# ZAQERIS/ZQN-12B

## Resumen

ZQN-12B es un modelo de lenguaje causal solo de texto publicado por ZAQERIS AI (grupo de investigación independiente con sede en El Cairo, Egipto). No se trata de un modelo entrenado desde cero: es un ajuste fino de `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B` (a su vez derivado de Qwen2.5-14B) al que se han añadido adaptadores de bajo rango DVMU, un bloque residual LTBDD de 21,02 M de parámetros antes de `lm_head`, un pre-normalizador de prompts basado en reglas y una compresión propietaria denominada ZAQERIS M3-GPTQ.

El modelo mantiene la arquitectura densa de 48 capas del modelo base (d_model = 5120, intermediate_size = 13824, 40 cabezas de consulta y 8 de KV, head_dim = 128) con una ventana de contexto nativa de 131 072 tokens, ampliable a 262 144 mediante YaRN. Su interés principal reside en la combinación de razonamiento bilingüe árabe-inglés, un esquema de compresión agresivo (3,2484 bits por peso, 6,479 GiB en disco) y mecanismos deterministas de autocorrección y deliberación incluidos en el código de modelado.

La nomenclatura "12B" es histórica: el núcleo denso conserva los 14,77 B de parámetros del modelo base, y el total físico asciende a 15,55 B. El modelo se distribuye bajo licencia Apache 2.0 para las adiciones de ZAQERIS, con los términos MIT y Apache 2.0 de los modelos upstream vigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen2.5-14B: 48 capas, d_model 5120, intermediate_size 13824, 40 cabezas de consulta / 8 de KV, head_dim 128) con adaptadores DVMU de bajo rango y bloque residual LTBDD |
| Parametros totales | 15 546 031 104 (15,55 B): 14,77 B de núcleo denso + 0,75 B de adaptadores DVMU + 21,02 M de LTBDD |
| Parametros activos | No aplica (modelo denso; la etiqueta "elastic-moe" aparece en los tags pero la model card describe un núcleo denso) |
| Longitud de contexto | 131 072 tokens nativos (128K); 262 144 tokens (256K) extendidos mediante YaRN con m_scale = 1,069315 |
| Tipos de cuantizacion | ZAQERIS M3-GPTQ (3x8b 8D RVQ + Block-Hadamard g=128 + OBQ salience 0,5 % / 0,4 % en lm_head + Block-8 Cholesky + normalización por filas), 3,2484 bpw; embed_tokens en INT8 con offload a CPU; adaptadores DVMU en INT4 G64 |
| Idiomas soportados | Árabe (ar), inglés (en) y multilingüe (según metadatos del Hub) |
| Licencia | Apache 2.0 para las adiciones de ZAQERIS; MIT (DeepSeek) y Apache 2.0 (Qwen) para los componentes upstream |
| Formato de pesos | Safetensors (5 shards, 6 957 289 320 bytes, 6,479 GiB); requiere `custom_code` y `trust_remote_code` |
| Tokenizador | Qwen2 BPE del modelo base (vocab_size = 152 064), con tokens especiales estándar, incluidas etiquetas think |
| Tamano del repositorio | 10,1 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-14B (finetune) |

## Arquitectura y entrenamiento

ZQN-12B parte de DeepSeek-R1-Distill-Qwen-14B, un transformer causal denso de 48 capas derivado de Qwen2.5-14B. Sobre esa base, ZAQERIS AI añade tres componentes: adaptadores de bajo rango DVMU (0,75 B de parámetros), un bloque residual de cuello de botella LTBDD de 21,02 M de parámetros situado antes de `lm_head` que actúa como motor de deliberación, y un pre-normalizador de prompts basado en reglas que incluye una tabla `COMMON_CORRECTIONS`, una regla de corrección de sufijo `خ->ك` y mecanismos de rechazo de cadenas corruptas. Este último se probó con 10/10 aciertos en un fichero de pruebas unitarias de 10 casos.

La compresión se realiza con ZAQERIS M3-GPTQ, una técnica propietaria que combina cuantización vectorial residual (3x8b 8D RVQ), transformadas Block-Hadamard con grupo 128, selección de saliencia OBQ (0,5 %, y 0,4 % en `lm_head`), descomposición de Cholesky por bloques de 8 y normalización por filas, alcanzando 3,2484 bpw. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO sobre el ajuste fino. Tampoco se documenta el proceso de calibración de la cuantización.

## Capacidades

- Generación de texto y razonamiento paso a paso en árabe e inglés, con formato de razonamiento mediante etiquetas think.
- Razonamiento matemático y generación de código (heredados del ajuste fino de DeepSeek-R1 sobre Qwen2.5-14B).
- Llamada a herramientas mediante marcado XML estructurado (`<call .../>` y `<plan ...>`), parseable por un host externo o por el toolbox local incluido.
- Toolbox local opcional con herramientas `sh`, `linux_diag`, `read_file`, `write_file` y `search`; las herramientas de navegador, correo, búsqueda web y medios requieren un orquestador externo.
- Motor de autocorrección determinista basado en reglas y tablas de búsqueda, orientado a robustez frente a erratas en la entrada.
- Motor de deliberación LTBDD integrado en el código de modelado.
- Soporte multilingüe declarado en los metadatos, aunque la model card solo documenta capacidades efectivas en árabe e inglés.
- Capacidad de agente multi-paso mediante el marcado de planificación y llamadas a herramientas.

## Casos de uso

- Atención al cliente en árabe e inglés: el modelo puede mantener conversaciones multi-turno con hasta 131 072 tokens de contexto nativo, lo que permite incluir historiales largos y documentación de producto sin truncar.
- Asistentes de razonamiento matemático en educación: el formato de razonamiento con etiquetas think permite mostrar el desarrollo paso a paso, útil en tutorización y generación de explicaciones verificables.
- Generación de código asistida en entornos con recursos limitados: con 6,479 GiB en disco y cuantización de 3,2484 bpw, el modelo cabe en GPUs de consumo de gama alta, lo que facilita su despliegue en estaciones de trabajo de desarrollo.
- Agentes locales con acceso a ficheros y shell: el marcado `<call .../>` y el toolbox local (`read_file`, `write_file`, `search`, `sh`, `linux_diag`) permiten construir agentes de automatización de tareas en máquinas locales sin orquestador externo para esas herramientas.
- Normalización y corrección de entradas en árabe: el pre-normalizador basado en reglas y la tabla `COMMON_CORRECTIONS` son adecuados para pipelines de preprocesado de texto árabe con erratas frecuentes.
- Procesamiento de documentos largos bilingües: la extensión YaRN a 262 144 tokens permite resumir o extraer información de contratos, informes o expedientes extensos en árabe e inglés.
- Investigación sobre compresión de modelos: el modelo sirve como referencia reproducible de la técnica M3-GPTQ para estudiar el impacto de la cuantización a 3,2484 bpw en tareas de razonamiento.

## Benchmarks y rendimiento

La model card reporta resultados parciales de la etapa 3 con la referencia de 40 capas:

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval | 15,24 % | Referencia de 40 capas, etapa 3 |
| GSM8K | 19,00 % | 100 tareas |

No se han publicado en la información disponible resultados de MMLU, MMLU-Pro, MATH, ni comparativas con el modelo base sin comprimir. Los valores reportados son sustancialmente inferiores a los típicos de DeepSeek-R1-Distill-Qwen-14B, lo que sugiere una degradación significativa asociada al checkpoint temprano o a la compresión, aunque la model card no cuantifica la contribución de cada factor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5-7 GiB para los pesos comprimidos en M3-GPTQ, más la caché KV. Con 131 072 tokens de contexto y 8 cabezas KV de dimensión 128, la caché KV en FP16 ronda los 32 GiB para el contexto completo, por lo que el contexto largo exige GPUs de datacenter o cuantización de la caché.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 128K-256K; RTX 4090 (24 GB) para contextos moderados (decenas de miles de tokens); RTX 3090 o 4080 para contextos cortos.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090 y 4080 para contextos cortos o medios, dado el tamaño comprimido de 6,479 GiB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el modelo usa `custom_code` y `inference: false` en la model card); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato M3-GPTQ propietario probablemente requiera el código de modelado del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZQN-12B | 15,55 B (denso + adaptadores) | 128K nativo / 256K YaRN | Apache 2.0 (adiciones) + MIT/Apache 2.0 upstream | Hugging Face, requiere `trust_remote_code` | Compresión M3-GPTQ a 3,2484 bpw; HumanEval 15,24 %, GSM8K 19,00 % |
| DeepSeek-R1-Distill-Qwen-14B | 14,77 B | 131 072 tokens | MIT | Hugging Face | Modelo base; sin compresión propietaria; benchmarks superiores a los reportados para ZQN-12B |
| Qwen2.5-14B | 14,77 B | 131 072 tokens | Apache 2.0 | Hugging Face | Modelo original upstream; sin ajuste de razonamiento R1 |
| Qwen2.5-14B-Instruct | 14,77 B | 131 072 tokens | Apache 2.0 | Hugging Face | Alternativa instructiva con soporte estándar en vLLM y llama.cpp |

No se dispone de datos de benchmarks del modelo base en la información proporcionada para establecer una comparación numérica directa.

## Limitaciones y advertencias

- Checkpoint temprano: la model card describe el modelo como "Early Checkpoint" con puntuaciones académicas modestas (HumanEval 15,24 %, GSM8K 19,00 %), muy por debajo de lo esperado en un modelo de 14-15 B ajustado para razonamiento.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de alucinación; los benchmarks bajos sugieren fiabilidad limitada en tareas de razonamiento y código.
- Idiomas: solo se documentan capacidades efectivas en árabe e inglés; el soporte multilingüe declarado en los metadatos no está verificado en la model card.
- Licencia: Apache 2.0 para las adiciones de ZAQERIS, pero los términos MIT (DeepSeek) y Apache 2.0 (Qwen) de los modelos upstream siguen aplicando; es necesario revisar las obligaciones de atribución.
- Dependencia de código personalizado: el modelo requiere `trust_remote_code=True` y `custom_code`, lo que implica ejecutar código del repositorio; la model card marca `inference: false`, por lo que el despliegue estándar no está garantizado.
- Formato de cuantización propietario: M3-GPTQ no es compatible con los formatos estándar (GGUF, GPTQ convencional, AWQ), lo que limita las opciones de despliegue y las herramientas de inferencia disponibles.
- Contexto largo: aunque se declara 256K con YaRN, el coste de caché KV en FP16 es elevado y no se documenta el rendimiento real en contextos extensos.
- Toolbox local: las herramientas de navegador, correo, búsqueda web y medios no están implementadas en el toolbox incluido y requieren un orquestador externo.
- Sesgos: no se documentan análisis de sesgos; el entrenamiento bilingüe árabe-inglés puede introducir sesgos específicos de dominio no evaluados.
- Corrección de erratas: el motor de autocorrección se validó con 10/10 en un fichero de 10 casos, una muestra demasiado pequeña para extrapolar robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ZAQERIS/ZQN-12B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Modelo upstream: https://huggingface.co/Qwen/Qwen2.5-14B
- Notebook de inicio rápido y verificación: `notebooks/ZQN_12B_Official_Quickstart_and_Verification.ipynb` (en el repositorio)
- Artículo técnico de M3-GPTQ: `docs/papers/ZAQERIS_M3_GPTQ_PAPER.md` (en el repositorio)
- Referencias arXiv citadas en los tags: arxiv:2501.12948, arxiv:2412.15115
