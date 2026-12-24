# srinath-j/Qwen3-1.7B-Wordle-SFT

## Resumen
Qwen3-1.7B-Wordle-SFT es un ajuste fino (SFT) del modelo Qwen/Qwen3-1.7B, publicado por el usuario srinath-j en Hugging Face. El modelo nace de un ejercicio de entrenamiento supervisado con TRL 1.16.0 sobre el dataset srinath-j/wordle-tool-calls-sft, orientado a que un LLM de 1.700 millones de parametros aprenda a resolver una partida de Wordle mediante llamadas a herramientas (tool calls) en formato conversacional.

Su relevancia es practica para quienes investigan el ajuste fino de modelos pequenos y las capacidades de agentes: combina una arquitectura de tipo transformer denso de solo 1,7B de parametros con un dataset especializado en interaccion paso a paso, lo que permite ejecutar pruebas de razonamiento multi-turno con llamadas a funciones en hardware de consumo (una GPU con pocos gigabytes de memoria, segun cuantizacion).

El repositorio ocupa 10,3 GB (pesos completos en safetensors, 1.720.574.976 parametros), pero no documenta licencia, idiomas ni cuantizaciones propias; la informacion disponible sobre el modelo proviene casi exclusivamente del README generado por Trainer y de los metadatos del Hub. No incluye resultados de benchmarks ni una descripcion de la composicion del dataset mas alla de su nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers (modelo base Qwen3, transformer denso) |
| Parametros totales | 1.720.574.976 (aprox. 1,72B) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen3-1.7B maneja hasta 32.768 tokens; dato no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible en el repo; al ser un modelo de 1,7B en safetensors, se puede cuantizar a GGUF/AWQ/INT8/INT4 con herramientas externas (no documentado por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (campo `license` marcado como "license" sin especificar) |
| Formato de pesos | safetensors (repo de 10,3 GB, incluye pesos separados y archivos de configuración; sin GGUF publicado) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino supervisado (SFT) de Qwen/Qwen3-1.7B, un transformer denso con 1.720.574.976 parametros, seguido de un ajuste con TRL 1.16.0. La libreria del Hub indica `transformers` y `text-generation`, con soporte de chat (`conversational`) y compatibilidad con `text-generation-inference` y endpoints. Al derivar de Qwen3, hereda el esquema de razonamiento del modelo base (etiquetas think) y el formato de mensajes conversacional con roles; sin embargo, la model card no especifica si el ajuste preservo ni recalibro el modo de razonamiento.

El entrenamiento se realizo sobre el dataset srinath-j/wordle-tool-calls-sft, cuyos contenidos y proceso de generacion no se detallan en la informacion disponible. Por el nombre, se trata de trazas de partidas de Wordle convertidas en llamadas a herramientas (cada intento es una tool call con la palabra propuesta y la respuesta de retroalimentacion), lo que convierte al modelo en un caso de estudio de SFT para agentes con herramientas en contexto conversacional. El repositorio incluye un Space de Trackio asociado (`openenv-wordle-static-b58c89`) y los tags `hf_jobs` y `trackio`, lo que sugiere que el entrenamiento se ejecuto en la infraestructura de trabajos de Hugging Face. No se reportan datos sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades
- Generacion de texto conversacional (pipeline `text-generation` con formato de chat).
- Ajuste especifico para tareas de Wordle mediante tool calling paso a paso.
- Llamadas a funciones/herramientas en contexto de juego (intentos, retroalimentacion, estado de la partida), segun la orientacion del dataset.
- Razonamiento multi-turno y seguimiento de estado a lo largo de una conversacion (heredado del ajuste por intervalos).
- Razonamiento con etiquetas think (heredado del modelo base; no confirmado en la tarjeta).
- No se documentan capacidades de vision, audio, agentes genericos de codigo ni matematicas avanzadas; su optimizacion es para una tarea especifica.
- Capacidades multilingues no documentadas (el dataset es en ingles por el topico, pero la tarjeta no lo declara).

## Casos de uso
- Demo educativa de agentes con herramientas: integrar el modelo en un bucle de juego de Wordle donde el LLM proponga palabras y reciba retroalimentacion, para ensenar como funciona un ciclo de tool calling en modelos pequenos.
- Evaluacion de SFT en modelos de 1,7B: usar el modelo como particion de control en experimentos de ajuste fino, midiendo cuantas partidas de Wordle resuelve frente al Qwen3-1.7B base.
- Prototipado rapido de asistentes con estado: al estar entrenado con trazas multi-turno, sirve como plantilla para disenar conversaciones donde el modelo debe recordar intentos previos y seguir reglas de juego.
- Despliegue en GPU de consumo para pruebas de inferencia: con 1,7B de parametros puede ejecutarse en una RTX 3060/4060 con cuantizacion INT4/INT8, o en CPU via llama.cpp tras conversion a GGUF (no publicada en el repo), util para talleres y pruebas offline.
- Benchmark de tool calling especializado: servir como base para comparar tasas de exito en llamadas a funciones validas (formato JSON) frente a otros modelos de la misma familia.
- Investigacion sobre sobreajuste a tareas: analizar si el ajuste mejora el desempeno en Wordle a costa de degradar capacidades generales de conversacion, comparando con Qwen3-1.7B original.
- Entrega de servicios de text-generation-inference (TGI): el tag `endpoints_compatible` indica que puede servirse en infraestructura de Hugging Face Endpoints para pruebas internas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos del Hub incluyen metricas de MMLU, HumanEval, GSM8K ni tasas de exito en Wordle.

## Requisitos de hardware
- VRAM estimada: aproximadamente 3,4-3,6 GB en bf16/fp16 (pesos de 1,72B parametros a 2 bytes); ~1,8-2 GB en INT8; ~1-1,2 GB en INT4, sin contar cache KV.
- GPU recomendadas: cualquier GPU de 8 GB o mas (RTX 3060/4060, RTX 4070) para fp16 con contexto moderado; A10G, L4 o A100/H100 si se necesitan lotes grandes y latencia baja.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o mas con cuantizacion; en fp16 bastan 8 GB.
- Opciones de despliegue: `transformers` (`pipeline`), `text-generation-inference` (tag `endpoints_compatible`), `vLLM` (compatible con Qwen3 en general), `llama.cpp`/`Ollama` solo tras conversion a GGUF, que no esta publicada en el repositorio.
- Latencia y throughput: no disponibles (el autor no publica mediciones); en una RTX 4090 con 1,7B en fp16 cabe esperar decenas de tokens por segundo, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| srinath-j/Qwen3-1.7B-Wordle-SFT | 1,72B | no disponible | SFT para Wordle con tool calls | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-1.7B | 1,72B | 32.768 tokens (modelo base) | Uso general, razonamiento, chat | Apache-2.0 (segun el modelo base) | Hugging Face, muy descargado |
| Qwen3-0.6B | 0,6B | 32.768 tokens (modelo base) | Uso general, ligero | Apache-2.0 | Hugging Face |
| Gemma 3 1B | 1,0B | no disponible en esta ficha | Uso general | Gemma Terms of Use | Hugging Face |

La comparativa muestra que el valor de este modelo no esta en el tamano ni en la disponibilidad general, sino en estar ajustado a una tarea concreta: frente al Qwen3-1.7B base pierde generalidad pero gana una especializacion en Wordle y tool calling, a costa de una licencia y trazabilidad no documentadas.

## Limitaciones y advertencias
- Licencia no especificada: el campo de licencia del Hub no contiene un identificador valido, por lo que el uso comercial no esta autorizado de forma explicita y debe consultarse con el autor; hereda, ademas, las condiciones de Qwen3 (Apache-2.0 en el base).
- Sesgos conocidos: no documentados; al entrenarse sobre un dataset de Wordle en ingles, el sesgo hacia ese dominio y vocabulario es alto.
- Riesgo de alucinacion: en modelos pequenos ajustados con SFT sobre una tarea concreta, el riesgo de generar llamadas a herramientas invalidas o palabras que no cumplen la retroalimentacion es alto; no hay evaluacion publicada.
- Limitaciones de contexto e idioma: la tarjeta no declara idiomas ni ventana; el ajuste puede haber degradado el rendimiento en tareas generales y multilingues del base.
- Caveat de produccion: 0 descargas y 0 likes, sin benchmarks, sin datos de entrenamiento detallados y repo de 10,3 GB (posible duplicacion de pesos en varios formatos); no se recomienda su uso en produccion sin evaluacion propia.
- Etiquetas think: el modelo base las usa; no se confirma que este ajuste las conserve o las emita correctamente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/srinath-j/Qwen3-1.7B-Wordle-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/srinath-j/wordle-tool-calls-sft
- Space de seguimiento (Trackio): https://huggingface.co/spaces/srinath-j/openenv-wordle-static-b58c89
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Documentacion de Qwen3 (referencia del modelo base): se puede consultar en la ficha de Qwen/Qwen3-1.7B (no se proporciona URL adicional en la informacion disponible)
