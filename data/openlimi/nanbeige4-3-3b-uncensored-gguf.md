# openlimi/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen
Nanbeige4.3-3B-Uncensored-GGUF es una cuantizacion Q8_0 en formato GGUF de una version "abliterated" del modelo Nanbeige4.3-3B, publicada por el usuario openlimi. El modelo base, desarrollado por Nanbeige, emplea una arquitectura de transformer con bucles (looped transformer) con aproximadamente 4.170 millones de parametros totales, de los cuales unos 3.000 millones corresponden a parametros no de embedding. La version que nos ocupa elimina parcialmente el comportamiento de rechazo mediante la tecnica Arbitrary-Rank Ablation (ARA) implementada en Heretic v2.1.0.

El interes de esta ficha radica en dos factores. Por un lado, el modelo base emplea una arquitectura poco comun (looped transformer) que reutiliza bloques de atencion en varias pasadas, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Por otro, la ablacion de rechazos reduce las negativas del modelo original de 32/100 a 11/100 en el conjunto `mlabonne/harmful_behaviors`, manteniendo una divergencia KL de solo 0,1084 frente al original, lo que indica una degradacion limitada de capacidades.

La cuantizacion Q8_0 ocupa aproximadamente 4,2 GB y esta pensada para ejecucion local con llama.cpp, LM Studio u Ollama. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "uncensored" del modelo exige controles de seguridad adicionales en cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (tipo `nanbeige`) |
| Parametros totales | 4.169.800.704 (~4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 524.288 tokens (512K) |
| Tipos de cuantizacion | Q8_0 (8 bits); el repo solo publica esta variante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-3B utiliza una arquitectura de transformer con bucles: los bloques de atencion y feed-forward se reutilizan en varias pasadas sobre la representacion, lo que incrementa la profundidad efectiva sin multiplicar el numero de parametros. El modelo cuenta con unos 4,17B de parametros totales, de los cuales aproximadamente 3B son no de embedding, lo que sugiere un vocabulario o matriz de embeddings de tamano considerable. La ventana de contexto alcanza los 524.288 tokens.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). La variante aqui descrita se obtuvo aplicando Heretic v2.1.0 en precision float16 completa, sin cuantizar durante la ablacion, para preservar la calidad de razonamiento. Se selecciono el Trial 7 de la frontera de Pareto, con los parametros de ablacion: `start_layer_index` 3, `end_layer_index` 22, `preserve_good_behavior_weight` 0,9493, `steer_bad_behavior_weight` 0,0004, `overcorrect_relative_weight` 0,2088 y `neighbor_count` 7. Posteriormente se convirtio a GGUF mediante llama.cpp. La innovacion tecnica destacable es la ablacion de rangos arbitrarios (ARA), que permite eliminar direcciones de activacion asociadas al rechazo sin reentrenar el modelo.

## Capacidades
- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de texto general, heredados del modelo base Nanbeige4.3-3B.
- Comportamiento de rechazo reducido: 11 negativas de 100 en `mlabonne/harmful_behaviors` frente a 32 del original.
- Soporte de contexto largo de hasta 512K tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Compatibilidad con endpoints (`endpoints_compatible`) y uso mediante llama.cpp, LM Studio y Ollama con plantilla Jinja (`--jinja`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso
- Generacion creativa sin restricciones de contenido: el modelo esta pensado para escritura de ficcion, guiones o narrativa donde el filtrado de rechazos del modelo original resulta limitante. La ablacion reduce las negativas manteniendo una divergencia KL baja (0,1084), lo que sugiere que la calidad literaria se conserva en gran medida.
- Procesamiento de documentos largos: con 512K tokens de contexto, permite resumir, extraer informacion o responder preguntas sobre contratos, informes o libros completos en una sola pasada.
- Asistente conversacional local: al caber en ~4,2 GB en Q8_0, puede desplegarse en estaciones de trabajo con GPU de consumo mediante llama.cpp u Ollama, sin dependencia de servicios en la nube.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio para evaluar tecnicas de ablacion (Heretic ARA) y medir el equilibrio entre reduccion de rechazos y preservacion de capacidades mediante divergencia KL.
- Prototipado rapido de aplicaciones de texto: la integracion con `llama-server` y plantillas Jinja permite levantar una API compatible con OpenAI en local para pruebas de producto.
- Analisis de contenido sensible en entornos controlados: equipos de moderacion o investigacion que necesiten estudiar respuestas del modelo ante prompts adversarios pueden usar esta variante para reproducir escenarios que el modelo original rechazaria.
- Fine-tuning posterior: al estar en GGUF Q8_0 y con licencia Apache 2.0, puede servir como base cuantizada para experimentos de destilacion o evaluacion, aunque el ajuste fino directo sobre GGUF es limitado y requeriria los pesos originales en safetensors.

## Benchmarks y rendimiento
La unica metrica publicada en la informacion disponible es la comparacion de ablacion:

| Metrica | Modelo original | Este modelo (Trial 7) |
|---|---|---|
| Rechazos (`mlabonne/harmful_behaviors`, 100 prompts) | 32 / 100 | 11 / 100 |
| Divergencia KL (`mlabonne/harmless_alpaca`, 100 prompts) | 0,0000 | 0,1084 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en Q8_0 (pesos de ~4,2 GB mas overhead de contexto y cache KV).
- La cache KV puede configurarse en q8_0 (`-ctk q8_0 -ctv q8_0`) para reducir memoria con contextos largos; con 512K tokens el consumo de cache crece de forma significativa y puede requerir decenas de GB si no se cuantiza.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para contextos moderados; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o A100/H100 para contextos muy largos.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM para contextos normales.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio (llama.cpp >= v0.4.0) y Ollama. Es imprescindible una version actualizada que soporte la arquitectura looped transformer.
- Parametros de muestreo recomendados por el autor: `--temp 0.6 --top-p 0.95 --top-k 20`, con `--jinja` y `-fa on`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored (este) | ~4,17B | 512K | Apache 2.0 | GGUF Q8_0 | Ablacion ARA, rechazos 11/100 |
| Nanbeige4.3-3B (base) | ~4,17B | 512K | Apache 2.0 | safetensors | Modelo original, rechazos 32/100 |
| Alternativas de ~3-4B abliterated | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con otros modelos de la misma categoria en terminos de rendimiento en benchmarks.

## Limitaciones y advertencias
- La ablacion de rechazos implica que el modelo puede generar contenido danino, ofensivo o inseguro; no debe desplegarse sin filtros de salida y moderacion adicionales.
- La reduccion de rechazos no es total (11/100 en el conjunto de prueba), por lo que el comportamiento es inconsistente: rechazara algunas peticiones y aceptara otras similares.
- La divergencia KL de 0,1084 indica un cambio medible respecto al modelo original; pueden aparecer degradaciones en tareas de razonamiento o coherencia no cubiertas por la evaluacion.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- El contexto de 512K es teorico; el rendimiento real en contextos muy largos depende de la implementacion y del consumo de memoria de la cache KV.
- Requiere versiones recientes de llama.cpp, LM Studio u Ollama por la arquitectura looped transformer; versiones antiguas pueden fallar al cargar el modelo.
- Solo se publica la cuantizacion Q8_0; no hay variantes Q4 o Q5 para entornos con poca VRAM.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de rechazo puede conllevar riesgos legales y reputacionales segun la jurisdiccion y el caso de uso.
- El repositorio tiene muy pocas descargas (65) y likes (2); no hay evidencia de validacion por parte de la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/openlimi/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
