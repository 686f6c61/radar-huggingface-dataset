# nokkela-ai/Qwen3.8-Flash-Next-GSQ-RCO-GGUF

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-GGUF es una familia de cuantizaciones GGUF no uniformes del modelo multimodal Qwen3.8-Flash-Next, publicada por nokkela-ai como copia independiente del repositorio original de ISTA-DASLab. El modelo base es un transformer disperso de tipo mixture-of-experts (MoE) con 512 expertos enrutados por capa a lo largo de 48 capas, de los cuales 10 se activan por token, y con capacidades de vision e imagen-texto. El repositorio resuelve el problema de desplegar un modelo de casi 177.000 millones de parametros en hardware modesto mediante cuantizacion mixta guiada por sensibilidad por tensor.

La innovacion principal es el uso combinado de GSQ (Gumbel-Softmax Quantization), que aprende asignaciones de rejilla y escalas por grupo, y RCO (Riemannian Constrained Optimization), que asigna un tipo de cuantizacion distinto a cada tensor bajo una restriccion estricta de tamano total. El resultado son ficheros GGUF estandar que funcionan sin modificaciones en llama.cpp, Ollama y LM Studio, con tamanos que van de 66,4 GB a 83,6 GB y anchos de bit efectivos de 2,40 a 3,50 bpw.

Es relevante ahora porque demuestra que un MoE multimodal de gran escala puede comprimirse hasta 2,4 bits por peso manteniendo calidad competitiva, y porque incluye el proyector de vision en BF16 (mmproj) para uso multimodal completo, algo poco habitual en releases de cuantizacion agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso, 48 capas, 512 expertos enrutados por capa (10 activos por token), con proyector de vision |
| Parametros totales | 176.943.899.520 (aprox. 176,9 mil millones) |
| Parametros activos | 10 de 512 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 (2,40 bpw), IQ2_XS (2,50 bpw), IQ3_XXS (3,00 bpw), IQ3_S (3,50 bpw); tabla de n-gram en IQ4_NL fija; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por variante; mmproj separado en BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con mezcla de expertos dispersa: 48 capas, cada una con 512 expertos enrutados y 10 activos por token. Los expertos enrutados concentran aproximadamente el 95 % de los pesos sujetos a busqueda de cuantizacion. Ademas, el modelo incluye una tabla de embeddings n-gram por capa (`per_layer_token_embd`) de 51,2 mil millones de parametros, que es una tabla de consulta y no una matriz de multiplicacion, por lo que se mantiene fija en IQ4_NL (4,5 bpw) en todas las variantes y queda excluida de la busqueda de precision. El modelo incorpora un proyector de vision en BF16 para tareas de imagen-texto.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). La innovacion tecnica de esta release es el pipeline de cuantizacion: GSQ realiza cuantizacion escalar post-entrenamiento aprendiendo conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion de Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits. RCO asigna uno de K tipos de cuantizacion a cada uno de los N tensores bajo una restriccion de presupuesto total, reformulada como una variedad riemanniana suave en el espacio de logits, lo que permite optimizar directamente sobre la perdida de tarea con la restriccion de tamano exacta. La asignacion es por capa (no por experto, algo que GGUF no puede expresar).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision incluido en BF16.
- Razonamiento matematico: la variante IQ3_XXS iguala al modelo base en AIME25 segun la model card.
- Capacidades de codigo: existe una variante especializada publicada aparte (GSQ-RCO-Coder) que retiene 256 de los 512 expertos enrutados por capa a 1,89 bpw efectivos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue multimodal en servidores con una sola GPU de 80 GB: la variante IQ3_S (83,6 GB) o IQ3_XXS (75,8 GB) cabe en una A100/H100 de 80 GB con offload parcial, permitiendo procesar imagenes y texto en un unico endpoint.
- Analisis de documentos con imagenes: el proyector de vision BF16 permite extraer informacion de capturas, diagramas o formularios combinados con texto, usando la variante Q2_0 (66,4 GB) para minimizar huella de memoria.
- Experimentacion e investigacion en cuantizacion: la release permite reproducir y comparar el comportamiento de GSQ y RCO sobre un MoE de 512 expertos, con cuatro puntos de operacion (2,40 a 3,50 bpw) y curvas de calidad frente a ancho de bit.
- Inferencia local en estaciones de trabajo con multiples GPU consumer: la variante Q2_0 (66,4 GB) puede repartirse entre dos o tres RTX 4090 (24 GB cada una) mediante llama.cpp u Ollama con offload por capas.
- Razonamiento matematico en produccion: la variante IQ3_XXS mantiene el rendimiento del base en AIME25, adecuada para pipelines de resolucion de problemas con validacion posterior.
- Prototipado rapido con LM Studio u Ollama: al ser GGUF estandar, se puede cargar sin codigo adicional para evaluar calidad antes de invertir en infraestructura mayor.
- Generacion de codigo asistida: mediante la variante Coder publicada por separado (58,4 GB), util para entornos con VRAM limitada que necesiten completado y explicacion de codigo.

## Benchmarks y rendimiento

La model card incluye una figura (task average vs bit-width) pero no publica una tabla numerica de resultados por benchmark. Los unicos datos cualitativos explicitos son:

| Variante | Afirmacion de la model card |
|---|---|
| IQ3_XXS (3,00 bpw) | Iguala al modelo base en AIME25 |
| IQ3_S (3,50 bpw) | Iguala o supera al modelo base en todas las tareas evaluadas |
| Q2_0 (2,40 bpw) | La mas rapida; evita formatos de tabla de consulta |
| IQ2_XS (2,50 bpw) | La mas pequena con calidad equivalente |

No se han publicado resultados numericos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas overhead de contexto y cache KV. Q2_0: ~66,4 GB; IQ2_XS: ~68,0 GB; IQ3_XXS: ~75,8 GB; IQ3_S: ~83,6 GB. El mmproj BF16 anade varios GB adicionales para uso multimodal.
- GPU recomendadas: A100 80 GB o H100 80 GB para las variantes IQ3_XXS e IQ3_S (con offload parcial si se anade contexto largo); A100 40 GB en configuracion multi-GPU o con offload a CPU para Q2_0 e IQ2_XS.
- GPU consumer: no cabe en una sola RTX 4090 (24 GB). Requiere reparto entre 3-4 RTX 4090/3090 o configuracion con offload a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (soporte nativo GGUF, sin modificaciones). vLLM y TGI no soportan GGUF de forma nativa para este formato, por lo que no son opciones directas.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo indica que Q2_0 es la variante mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (base) | 176,9 mil millones | no disponible | Apache 2.0 | safetensors | Referencia de calidad; requiere BF16 y ~350 GB de VRAM |
| Qwen3.8-Flash-Next-GSQ-RCO (esta release) | 176,9 mil millones | no disponible | Apache 2.0 | GGUF | 66,4-83,6 GB; cuantizacion mixta por tensor |
| Qwen3.8-Flash-Next-GSQ-RCO-Coder | 176,9 mil millones (256 expertos retenidos) | no disponible | Apache 2.0 | GGUF | 58,4 GB a 1,89 bpw; especializado en codigo |
| Qwen3.8-27B GSQ-RCO | no disponible | no disponible | Apache 2.0 | GGUF | Modelo menor de la misma familia de cuantizacion |

No se dispone de datos de rendimiento numericos para comparar directamente con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion a 2,40-2,50 bpw puede degradar tareas no evaluadas; la model card solo garantiza paridad con el base en AIME25 (IQ3_XXS) y en el conjunto de tareas evaluadas (IQ3_S).
- La asignacion de precision es por capa y no por experto, lo que limita la granularidad de la optimizacion en los expertos enrutados.
- La tabla de embeddings n-gram (51,2 mil millones de parametros) consume 28,8 GB fijos en todas las variantes, lo que impide reducir el tamano minimo por debajo de ~66 GB.
- No se proporciona informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.8-Flash-Next por si anaden restricciones adicionales.
- El uso multimodal requiere cargar el mmproj BF16 por separado, lo que anade VRAM y complejidad de despliegue.
- No se documentan resultados de tool calling ni de agentes, por lo que no se debe asumir su funcionamiento en produccion sin validacion propia.
- Este repositorio es una copia independiente (fork) de ISTA-DASLab; para trazabilidad conviene consultar el repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokkela-ai/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Repositorio original (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Variante Coder: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
