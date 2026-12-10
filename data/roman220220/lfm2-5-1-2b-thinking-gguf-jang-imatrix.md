# roman220220/LFM2.5-1.2B-Thinking-GGUF-jang-imatrix

## Resumen

LFM2.5-1.2B-Thinking-GGUF-jang-imatrix es una cuantizacion GGUF del modelo LFM2.5-1.2B-Thinking de Liquid AI, un modelo de razonamiento de 1.170 millones de parametros disenado para ejecucion en dispositivo. La publica el usuario roman220220 (IPSupport) y no es un modelo original, sino una distribucion optimizada para llama.cpp y Ollama que aplica una asignacion de bits mixta sobre la base Q4_K_M.

El modelo base emplea una arquitectura hibrida: 10 de sus 16 capas usan convoluciones cortas con compuerta (gated short convolutions) y las 6 restantes usan atencion GQA completa con QK-layernorm. Esta pensado para razonar antes de responder, generando primero un bloque de etiquetas think. La cuantizacion resultante ocupa 0.84 GB frente a los 2.34 GB del original en bf16, lo que lo hace apto para equipos de consumo.

Su relevancia actual reside en que demuestra que una cuantizacion bien calibrada (matriz de importancia sobre corpus real y precision mixta por tipo de tensor) permite conservar casi intacta la calidad del modelo original: la perplejidad en wikitext-2 solo sube un 4,3 % respecto a F16, con una reduccion de tamano del 64 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 10 capas de convolucion corta con compuerta + 6 capas de atencion GQA completa con QK-layernorm (16 capas) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta: Q8_0 (atencion y embeddings), Q6_K (proyecciones shortconv), Q4_K_M (feed-forward), F32 (kernels de convolucion y normas) |
| Idiomas soportados | no disponible (la model card menciona corpus multilingue en la calibracion, sin lista de idiomas) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de 16 capas. Diez de ellas sustituyen la atencion por convoluciones cortas con compuerta (shortconv, kernel de 3 taps) con proyecciones de entrada y salida, lo que reduce el coste computacional en secuencias largas. Las otras seis mantienen atencion completa con query-key layernorm y agrupacion de cabezas (GQA). Los embeddings estan atados a la cabeza de salida (tied embeddings). El decodificador es identico al de la variante Instruct, pero entrenado para razonar primero dentro de un bloque de etiquetas think.

La cuantizacion de esta ficha aplica dos tecnicas. Primero, una matriz de importancia (imatrix) calculada con `llama-imatrix` sobre 200 fragmentos del corpus `calibration_datav3` de bartowski, que combina codigo, prosa, datos factuales y contenido multilingue. Segundo, precision mixta JANG: las 6 capas de atencion completa y los embeddings atados se mantienen en Q8_0, las proyecciones de las convoluciones cortas en Q6_K, y el feed-forward en el preset base Q4_K_M. Los kernels de convolucion y las normas quedan en F32 sin tocar. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento previo obligatorio: el modelo abre siempre un bloque de etiquetas think antes de responder.
- Razonamiento multi-paso orientado a tareas de logica y matematicas de complejidad moderada, dado su tamano de 1.2B.
- Generacion de codigo basica, favorecida por la calibracion de la imatrix sobre corpus de codigo.
- Soporte de plantilla de chat Jinja propia de LFM2, aplicable en llama.cpp con `--jinja`.
- Capacidades multilingues: la model card no detalla idiomas, aunque la calibracion incluye contenido multilingue.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Razonamiento local en equipos sin GPU dedicada: con 0.84 GB, el modelo cabe en CPU y en GPUs integradas, permitiendo ejecutar tareas de razonamiento paso a paso en portatiles modestos.
- Asistente de escritorio offline: integrado via Ollama con el Modelfile incluido, sirve para conversaciones privadas sin salida a red, con temperatura 0.05 y top_k 50 recomendados.
- Servidor de API compatible con OpenAI en local: `llama-server` con `--jinja` expone el modelo como endpoint para conectar agentes de codigo y aplicaciones existentes.
- Prototipado de pipelines de razonamiento: util para validar flujos con bloques de pensamiento antes de responder en entornos de desarrollo, dado su bajo coste de despliegue.
- Tareas de extraccion y clasificacion con justificacion: el modo de razonamiento permite obtener la cadena de decision junto al resultado, util para auditoria de clasificadores simples.
- Educacion y demostraciones: su tamano reducido y su licencia LFM1.0 permiten distribuirlo en talleres y entornos de aprendizaje sobre cuantizacion y despliegue local.
- Filtrado y resumen de codigo en pipelines ligeros: la calibracion sobre codigo lo hace razonablemente util para resumir fragmentos o generar comentarios en herramientas de CI de bajo coste.

## Benchmarks y rendimiento

| Metrica | F16 | Esta cuantizacion (Q4_K_M jang) |
|---|---|---|
| Tamano | 2.34 GB | 0.84 GB |
| Perplejidad wikitext-2 (40 x 512 tokens) | 26.79 ± 0.88 | 27.95 ± 0.92 (+4,3 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los pesos en esta cuantizacion; en la practica, 2-3 GB contando contexto y cache KV.
- Cabe en cualquier GPU de consumo con 4 GB o mas; tambien funciona en CPU y en GPUs Intel Arc.
- GPU recomendadas: RTX 4090 (usada para calcular la imatrix), aunque el modelo es ejecutable en GTX 1650, RTX 3050 o inferiores.
- Despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama (via Modelfile incluido) y LLMTray para Windows (x64 y ARM64).
- En macOS se sugiere la variante MLX del mismo autor en lugar de este GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking (original) | 1.17B | no disponible | bf16 (2.34 GB) | lfm1.0 | Hugging Face (LiquidAI) |
| Esta cuantizacion GGUF jang-imatrix | 1.17B | no disponible | GGUF mixta (0.84 GB) | lfm1.0 | Hugging Face (roman220220) |
| Variante GPTQ/MLX del mismo autor | 1.17B | no disponible | GPTQ/MLX | lfm1.0 | Hugging Face (roman220220) |

No se dispone de datos de rendimiento comparativo con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo siempre razona antes de responder: si `max_tokens` no reserva espacio para el bloque de etiquetas think mas la respuesta, la salida puede llegar vacia.
- La perplejidad sube un 4,3 % respecto a F16; en tareas sensibles a precision puede haber degradacion adicional no medida.
- No se conoce un renderer/parser dedicado de LFM2 en Ollama; si los tokens de razonamiento se filtran como texto plano, hay que recurrir a llama.cpp con `--jinja`.
- Licencia LFM1.0: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva estandar.
- Con 1.2B parametros, el riesgo de alucinacion es alto en tareas factuales y el razonamiento complejo es limitado.
- No hay informacion sobre sesgos, contexto maximo ni idiomas soportados; conviene consultar la model card del modelo base.
- La cuantizacion no incorpora la correccion Hessiana de GPTQ; es imatrix mas asignacion de bits, por lo que no debe asumirse equivalencia con la variante GPTQ del mismo autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/LFM2.5-1.2B-Thinking-GGUF-jang-imatrix
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Variante GPTQ/MLX del mismo autor: https://huggingface.co/roman220220/LFM2.5-1.2B-Thinking-gptq-mlx-jang
- LLMTray para Windows: https://github.com/ipsupport-llc/llmtray-windows
- LLMTray (sitio oficial): https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- Pipeline de cuantizacion: https://github.com/rromenskyi/quant-ternary
- LLMTray en Microsoft Store: https://apps.microsoft.com/detail/9NPT1456KS29
