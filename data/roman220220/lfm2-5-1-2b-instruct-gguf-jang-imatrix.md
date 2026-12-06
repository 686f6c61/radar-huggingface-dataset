# roman220220/LFM2.5-1.2B-Instruct-GGUF-jang-imatrix

## Resumen

LFM2.5-1.2B-Instruct-GGUF-jang-imatrix es una cuantizacion GGUF del modelo LFM2.5-1.2B-Instruct desarrollado por Liquid AI, publicada por el usuario roman220220 (IPSupport LLC). El modelo base es un modelo de chat de 1.2B parametros disenado para ejecucion en dispositivo ("on-device") que emplea una arquitectura hibrida: 10 de sus 16 capas usan convoluciones cortas con compuerta ("gated short convolutions") y las 6 restantes usan atencion completa GQA con QK-layernorm. Esta version cuantizada aplica una asignacion de bits mixta (JANG-mixed) junto con una importance matrix (imatrix) calculada sobre un corpus amplio, con el objetivo de preservar la calidad del modelo original reduciendo drasticamente el tamano del archivo.

El resultado es un unico archivo GGUF de 0.84 GB frente a los 2.34 GB del modelo en F16, con un incremento de perplejidad en wikitext-2 de solo el 1.1% (de 17.87 a 18.07). Esta pensado para su uso con llama.cpp, Ollama y el runtime LLMTray en Windows y macOS, lo que lo convierte en una opcion practica para desplegar un modelo conversacional de 1.2B en hardware de consumo, CPU o GPUs modestas.

La relevancia de esta ficha radica en que muestra una tecnica de cuantizacion selectiva que va mas alla del `Q4_K_M` estandar: asigna mayor precision a las capas de atencion y a los embeddings, y menor a las proyecciones feed-forward, manteniendo las convoluciones en un punto intermedio. Es un ejemplo util de como la asignacion de bits por tipo de tensor puede mejorar la relacion calidad/tamano en modelos hibridos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 10 capas de convolucion corta con compuerta + 6 capas de atencion completa GQA con QK-layernorm |
| Parametros totales | 1.170.340.608 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con mezcla JANG: Q8_0 (atencion y embeddings), Q6_K (proyecciones de convolucion), Q4_K_M (feed-forward), F32 (kernels de convolucion y normas) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp), con Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo base LFM2.5-1.2B-Instruct de Liquid AI emplea una arquitectura hibrida que combina dos mecanismos: 10 de las 16 capas utilizan convoluciones cortas con compuerta (gated short convolutions), mientras que las 6 restantes emplean atencion completa con Grouped Query Attention (GQA) y QK-layernorm. Esta combinacion busca reducir el coste computacional de la atencion en la mayoria de capas manteniendo capacidad de modelado global en una minoria. Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y si se aplicaron tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada.

La cuantizacion realizada por roman220220 introduce dos innovaciones sobre un `Q4_K_M` estandar. Primero, calcula una importance matrix con `llama-imatrix` sobre 200 fragmentos del corpus `calibration_datav3` de bartowski (codigo, prosa, datos factuales y contenido multilingue), ejecutado en una RTX 4090. Segundo, aplica una asignacion de precision por tipo de tensor: las 6 capas de atencion completa y los embeddings (atados a la cabeza de salida) se mantienen en Q8_0; las proyecciones de entrada y salida de las convoluciones cortas pasan a Q6_K; las proyecciones feed-forward (gate, up, down) de las 16 capas usan el preset base Q4_K_M; y los kernels de convolucion (3 taps) y las normas se mantienen en F32 sin tocar. El pipeline utilizado esta documentado en el repositorio `rromenskyi/quant-ternary`, en el script `lfm2-quant/poc/lfm2_gguf_pipeline.sh`.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a chat.
- Razonamiento basico y respuesta a instrucciones, segun el modelo base Instruct.
- Generacion de codigo y procesamiento de prosa, dado que el corpus de calibracion incluye codigo.
- Soporte de tool calling / function calling a traves de la plantilla de chat jinja del modelo (se recomienda usar `--jinja` en llama.cpp para evitar que los tokens de herramienta se filtren como texto plano).
- Capacidades multilingues: el corpus de calibracion incluye contenido multilingue, aunque los idiomas concretos soportados no estan disponibles.
- Ejecucion local en CPU, GPU y ARM64 mediante llama.cpp, Ollama y LLMTray.
- Compatibilidad con endpoints compatibles con OpenAI a traves de LLMTray.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido ("thinking mode") en la informacion disponible.

## Casos de uso

- Chat local en dispositivos de consumo: el archivo de 0.84 GB permite ejecutar un modelo conversacional en portatiles sin GPU dedicada o con GPUs integradas, usando llama.cpp u Ollama, manteniendo la conversacion en el dispositivo sin enviar datos a la nube.
- Asistente de codigo en el editor: al soportar tool calling mediante la plantilla jinja, puede integrarse en flujos de autocompletado o explicacion de fragmentos de codigo, con la ventaja de que el corpus de calibracion incluye codigo y preserva mejor ese dominio.
- Prototipado rapido de aplicaciones de IA: al exponer una API compatible con OpenAI a traves de LLMTray, sirve como backend local para probar integraciones antes de migrar a modelos mayores o a servicios en la nube.
- Despliegue en entornos con recursos limitados: su tamano reducido y la posibilidad de ejecucion en CPU lo hacen adecuado para dispositivos edge, Raspberry Pi o contenedores con poca memoria, donde un modelo de 7B no cabria.
- Generacion de respuestas en asistentes de atencion al cliente de bajo volumen: el modelo puede gestionar conversaciones multi-turno simples; sin embargo, la longitud de contexto no esta documentada, por lo que conviene validar el limite real antes de usarlo en produccion.
- Educacion y experimentacion con cuantizacion: el repositorio documenta la receta exacta de asignacion de bits e imatrix, lo que lo convierte en un caso de estudio practico para investigadores que quieran replicar la tecnica en otros modelos hibridos.
- Traduccion y procesamiento de texto multilingue ligero: aunque los idiomas no estan listados, el corpus de calibracion multilingue sugiere cierta cobertura; es recomendable evaluar el rendimiento por idioma antes de usarlo en este escenario.

## Benchmarks y rendimiento

La model card proporciona unicamente mediciones de perplejidad en wikitext-2 (40 fragmentos de 512 tokens, `llama-perplexity`), comparando F16 frente a esta cuantizacion con la misma cadena de herramientas GGUF:

| Modelo | Tamano | Perplejidad (wikitext-2) |
|---|---|---|
| F16 | 2.34 GB | 17.87 ± 0.55 |
| Esta cuantizacion (Q4_K_M jang) | 0.84 GB | 18.07 ± 0.55 (+1.1%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un archivo de 0.84 GB, la VRAM necesaria es de aproximadamente 1 GB para los pesos, mas el espacio para el contexto KV; en la practica, entre 1.5 y 2.5 GB dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se ha validado el proceso de cuantizacion en una RTX 4090, aunque para inferencia basta con GPUs mucho menores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050 Ti en adelante, RTX 3050, RTX 4060, etc.) e incluso en GPUs integradas con suficiente memoria compartida.
- Ejecucion en CPU: si, mediante llama.cpp y Ollama; el modelo esta pensado para ejecucion on-device y soporta x64 y ARM64.
- Opciones de despliegue: llama.cpp (`llama-server -m ... -ngl 99 --jinja`), Ollama (mediante el Modelfile incluido), LLMTray para Windows y macOS, y el runtime MLX a traves del hermano `LFM2.5-1.2B-Instruct-gptq-mlx-jang` para macOS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-GGUF-jang-imatrix (este) | 1.17B | No disponible | lfm1.0 | GGUF (0.84 GB) | Cuantizacion JANG + imatrix, PPL 18.07 en wikitext-2 |
| LFM2.5-1.2B-Instruct (base, F16) | 1.17B | No disponible | lfm1.0 | safetensors/bf16 (2.34 GB) | Modelo original de Liquid AI, PPL 17.87 en wikitext-2 |
| LFM2.5-1.2B-Instruct-gptq-mlx-jang | 1.17B | No disponible | lfm1.0 | GPTQ/MLX | Version para macOS con GPTQ, mismo principio de asignacion de bits |
| Modelos comparables de ~1B (p. ej. Llama 3.2 1B, Qwen2.5 1.5B) | ~1-1.5B | No disponible | varía | varía | No se dispone de datos de rendimiento comparativo en la informacion proporcionada |

La comparativa con modelos de otras familias no puede completarse con datos de rendimiento porque no se han publicado benchmarks estandar en la informacion disponible.

## Limitaciones y advertencias

- Es una cuantizacion de terceros: IPSupport LLC no entreno el modelo y no se responsabiliza de sus salidas ni del contenido generado; se distribuye "tal cual", sin garantia de ningun tipo.
- La licencia lfm1.0 (etiquetada como "other") puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE del modelo base antes de desplegarlo en produccion.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de aplicaciones que dependan de ventanas largas.
- Los idiomas soportados no estan listados; el rendimiento fuera del ingles (y posiblemente de otros idiomas del corpus de calibracion) es incierto.
- Riesgo de alucinacion inherente a un modelo de 1.2B: su capacidad de razonamiento y de mantener precision factual es limitada en comparacion con modelos mayores.
- En Ollama no se conoce un RENDERER/PARSER dedicado para LFM2; si los tokens de tool calling se filtran como texto plano, se recomienda usar llama.cpp con `--jinja` como alternativa.
- Esta cuantizacion no incorpora la correccion de Hessian de GPTQ; es una asignacion de bits JANG sobre la rejilla k-quant de llama.cpp, por lo que no debe compararse directamente con la version GPTQ/MLX.
- El modelo base esta disenado para ejecucion on-device y chat; no se documentan capacidades de vision, audio ni agentes complejos de multiples pasos.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/roman220220/LFM2.5-1.2B-Instruct-GGUF-jang-imatrix
- Modelo base en Hugging Face: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Version GPTQ/MLX para macOS: https://huggingface.co/roman220220/LFM2.5-1.2B-Instruct-gptq-mlx-jang
- LLMTray para Windows (repositorio): https://github.com/ipsupport-llc/llmtray-windows
- LLMTray (sitio web): https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- Pipeline de cuantizacion: https://github.com/rromenskyi/quant-ternary
- LLMTray en Microsoft Store: https://apps.microsoft.com/detail/9NPT1456KS29
