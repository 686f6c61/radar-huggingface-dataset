# ZAQERIS/ZAQION-12B

## Resumen

ZAQION-12B (denominado internamente ZQN-12B) es un modelo de lenguaje causal de tipo texto desarrollado por ZAQERIS AI, un grupo independiente de investigación con sede en El Cairo. No se ha entrenado desde cero: parte de DeepSeek-R1-Distill-Qwen-14B (MIT), derivado a su vez de Qwen2.5-14B (Apache-2.0), y le añade adaptadores de bajo rango DVMU, un bloque residual LTBDD antes de la cabeza de salida, un pre-normalizador de prompts basado en reglas y una compresión propietaria denominada ZAQERIS M3-GPTQ.

El modelo mantiene la arquitectura densa de 48 capas del backbone original (d_model 5120, intermediate_size 13824, 40 cabezas de consulta y 8 de clave/valor, head_dim 128) con 14,77B de parámetros en el núcleo denso y unos 0,78B adicionales aportados por ZAQERIS, para un total físico de 15,55B. La compresión M3-GPTQ (3,2484 bits por peso) reduce el repositorio a 6,48 GiB en cinco shards de safetensors. Soporta 131.072 tokens de contexto nativo y hasta 262.144 mediante YaRN.

Su relevancia radica en la combinación de razonamiento bilingüe árabe-inglés con formato de etiquetas think, soporte de llamadas a herramientas en marcado XML y una huella de disco reducida que facilita el despliegue en entornos con VRAM limitada. No obstante, las puntuaciones de benchmarks publicadas por el autor son modestas (15,24% en HumanEval, 19,00% en GSM8K), lo que lo sitúa como un checkpoint temprano de investigación más que como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (48 capas, Qwen2.5-14B) con adaptadores DVMU y bloque residual LTBDD |
| Parámetros totales | 15.546.031.104 (15,55B): 14,77B núcleo denso + 0,75B DVMU + 21,02M LTBDD |
| Parámetros activos | No aplica (modelo denso; la etiqueta "elastic-moe" aparece en los tags pero no se describe implementación MoE en la model card) |
| Longitud de contexto | 131.072 tokens nativo; 262.144 extendido vía YaRN (m_scale = 1,069315) |
| Tipos de cuantización | ZAQERIS M3-GPTQ (3,2484 bpw): 3x8b RVQ 8D + Block-Hadamard g=128 + OBQ salience 0,5% (0,4% en lm_head) + Block-8 Cholesky + normalización por filas; embed_tokens en INT8 con offload a CPU; adaptadores DVMU en INT4 G64 |
| Idiomas soportados | Árabe, inglés y multilingüe |
| Licencia | Apache-2.0 para las adiciones de ZAQERIS; MIT (DeepSeek) y Apache-2.0 (Qwen) para el modelo base |
| Formato de pesos | Safetensors (5 shards, 6,48 GiB / 6.957.289.320 bytes) |

## Arquitectura y entrenamiento

ZAQION-12B es un transformer causal denso que hereda íntegramente la estructura de DeepSeek-R1-Distill-Qwen-14B: 48 capas, dimensión de modelo 5120, dimensión intermedia 13824, 40 cabezas de consulta con 8 cabezas KV (GQA) y head_dim 128. El tokenizador es el Qwen2 BPE original con vocab_size 152.064 y los tokens especiales estándar del modelo base (etiquetas think incluidas). Sobre ese backbone, ZAQERIS añade tres componentes: adaptadores de bajo rango DVMU (0,75B), un bloque residual de cuello de botella LTBDD de 21,02M parámetros situado antes de lm_head, y un pre-normalizador de prompts basado en reglas (tabla COMMON_CORRECTIONS, regla de corrección de sufijo خ→ك y disparadores de rechazo de cadenas mezcladas).

No se ha realizado entrenamiento desde cero. La model card corrige explícitamente una versión anterior que afirmaba lo contrario. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO sobre el modelo base. La innovación técnica principal es la compresión M3-GPTQ, que combina cuantización vectorial residual (RVQ 3x8b en 8 dimensiones), transformada de Hadamard por bloques, selección de saliencia OBQ, descomposición de Cholesky por bloques de 8 y normalización por filas, alcanzando 3,2484 bpw con un footprint de 6,48 GiB.

## Capacidades

- Generación de texto causal en árabe e inglés con formato de razonamiento paso a paso mediante etiquetas think.
- Razonamiento matemático y generación de código (etiquetas reasoning, math y code en el repositorio).
- Llamadas a herramientas estructuradas en marcado XML compacto (`<call .../>` y `<plan ...>`) interpretables por un orquestador externo o por el toolbox local incluido.
- Toolbox local opcional con herramientas `sh`, `linux_diag`, `read_file`, `write_file` y `search`; navegador, correo, búsqueda web y multimedia requieren orquestador externo.
- Motor de autocorrección determinista basado en reglas y tabla de búsqueda (probado 10/10 en su fichero de pruebas de 10 casos).
- Motor de deliberación LTBDD como bloque residual previo a la cabeza de salida.
- Robustez frente a erratas (tag typo-robustness) y razonamiento dialéctico multi-agente (tags dialectical-reasoning, multi-agent).
- Capacidad multilingüe declarada, aunque el soporte documentado se centra en árabe e inglés.

## Casos de uso

- Asistente bilingüe árabe-inglés en atención al cliente: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto nativo, suficiente para hilos largos con historial extenso, y responde en ambos idiomas sin cambiar de modelo.
- Razonamiento matemático asistido en entornos educativos: el formato de etiquetas think permite mostrar el proceso paso a paso al estudiante; es adecuado para prototipos y experimentación, aunque las puntuaciones de GSM8K (19,00%) limitan su uso en evaluación automática de precisión.
- Agente local con herramientas de sistema: el marcado `<call .../>` y el toolbox local (`sh`, `read_file`, `write_file`, `search`, `linux_diag`) permiten construir un agente de diagnóstico y manipulación de ficheros en máquinas Linux sin dependencias de servicios externos.
- Generación de código asistida en pipelines internos: el modelo puede emitir código y llamadas a herramientas parseables por un host; su tamaño comprimido (6,48 GiB) permite desplegarlo en una sola GPU consumer de gama alta para tareas de autocompletado o generación de scripts.
- Investigación en compresión de modelos: el checkpoint sirve como referencia reproducible de la técnica M3-GPTQ (3,2484 bpw) para estudiar el impacto de la cuantización vectorial residual y la transformada de Hadamard en modelos de 14B.
- Procesamiento de documentos largos en árabe: con 262.144 tokens vía YaRN, es adecuado para resumen y extracción de información sobre contratos, informes o corpus legales en árabe que superan la ventana estándar de 128K.
- Corrección ortográfica y normalización de prompts: el pre-normalizador basado en reglas (tabla COMMON_CORRECTIONS y regla خ→ك) puede integrarse como capa previa en pipelines de entrada para textos árabes con erratas frecuentes.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a la referencia Stage-3 de 40 capas:

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval | 15,24% | Referencia Stage-3, 40 capas |
| GSM8K | 19,00% | 100 tareas |

No se han publicado en la información disponible resultados de MMLU, MMLU-Pro, ARC, HellaSwag ni comparativas directas con el modelo base DeepSeek-R1-Distill-Qwen-14B.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,48 GiB en disco; con overhead de activaciones y KV cache para contexto de 128K se recomienda al menos 12-16 GB de VRAM en GPU, o más si se usa el contexto extendido de 256K.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para contexto largo y throughput alto; RTX 4090 (24 GB) es viable para contexto moderado con los pesos M3-GPTQ.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB); en GPUs de 16 GB el contexto útil queda limitado por la KV cache.
- Opciones de despliegue: la model card declara `inference: false` y requiere `custom_code` (librería transformers con código propio); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ZAQION-12B | 15,55B (14,77B denso + 0,78B adaptadores) | 128K nativo / 256K YaRN | Apache-2.0 (adiciones) + MIT/Apache-2.0 (base) | Compresión M3-GPTQ a 3,2484 bpw; 6,48 GiB en disco; HumanEval 15,24%, GSM8K 19,00% |
| DeepSeek-R1-Distill-Qwen-14B | 14,77B | 128K | MIT | Modelo base; sin compresión M3-GPTQ ni adaptadores DVMU/LTBDD; benchmarks oficiales superiores a los reportados aquí |
| Qwen2.5-14B | 14,77B | 128K | Apache-2.0 | Backbone original; sin destilación de razonamiento R1 ni formato think |
| Qwen2.5-7B | 7,6B | 128K | Apache-2.0 | Alternativa de menor tamaño para GPUs consumer; sin capacidades de razonamiento R1 |

La comparativa se limita a los modelos citados en la información disponible; no se han encontrado datos de benchmarks del modelo base en esta ficha para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- Checkpoint temprano: las puntuaciones de HumanEval (15,24%) y GSM8K (19,00%) son bajas para un modelo de 15B y lo hacen inadecuado para producción en tareas de código o matemáticas sin validación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; el modelo hereda los sesgos y errores del modelo base destilado.
- La model card corrige una afirmación anterior incorrecta sobre entrenamiento desde cero; conviene verificar cualquier documentación externa que repita esa afirmación.
- La etiqueta "elastic-moe" aparece en los tags pero la arquitectura descrita es densa; no hay evidencia en la información disponible de implementación MoE.
- Soporte de idiomas limitado a árabe e inglés según la documentación; el rendimiento en otros idiomas no está verificado.
- Requiere `custom_code` y `inference: false` en la configuración del Hub: no funciona con pipelines estándar de transformers sin cargar el código personalizado del repositorio.
- El toolbox local solo implementa `sh`, `linux_diag`, `read_file`, `write_file` y `search`; navegador, correo, búsqueda web y multimedia necesitan orquestador externo.
- Restricciones de licencia: las adiciones de ZAQERIS son Apache-2.0, pero el uso comercial debe respetar también las condiciones MIT de DeepSeek y Apache-2.0 de Qwen del modelo base.
- El nombre "12B" es histórico y no refleja el tamaño real (15,55B), lo que puede causar confusión al planificar requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/ZAQERIS/ZAQION-12B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Backbone original: https://huggingface.co/Qwen/Qwen2.5-14B
- Notebook de inicio rápido y verificación: notebooks/ZQN_12B_Official_Quickstart_and_Verification.ipynb (en el repositorio)
- Paper técnico de M3-GPTQ: docs/papers/ZAQERIS_M3_GPTQ_PAPER.md (en el repositorio)
- Referencias arXiv citadas en los tags: arxiv:2501.12948, arxiv:2412.15115
