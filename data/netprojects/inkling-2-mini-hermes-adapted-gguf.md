# netprojects/Inkling-2-Mini-hermes-adapted-GGUF

## Resumen

Inkling 2 Mini Hermes-adapted es un modelo multimodal de tipo image-text-to-text derivado del modelo base Inkling 2 Mini, publicado por el colectivo Harness Hub y adaptado mediante un LoRA de tipo "Hermes" que posteriormente se fusiona (merge) con los pesos base. Esta ficha corresponde concretamente a la cuantización GGUF publicada por el usuario netprojects, que convierte la versión Q8_0 fusionada de Harness Hub en tres variantes de menor precisión (Q3_K_M, Q4_K_M y Q5_K_M) para su uso en llama.cpp.

El modelo cuenta con 26.070.385.152 parámetros totales (aproximadamente 26.000 millones), lo que lo sitúa en la gama de modelos medianos-grandes aptos para despliegue en una sola GPU de 24-80 GB según cuantización. Mantiene capacidad de entrada de imagen y texto, e incorpora un proyector visual BF16 independiente (mmproj) que no ha sido cuantizado.

Su relevancia actual radica en que ofrece una vía práctica de ejecutar un modelo multimodal de 26B en hardware de consumo mediante cuantizaciones K-quant, con licencia Apache-2.0 que permite uso comercial. No obstante, la model card advierte explícitamente de que las pruebas realizadas se limitan a un fixture visual local y que el rendimiento en tool calling, contexto largo y benchmarks de agente no ha sido validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no especificada en la informacion proporcionada) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M (GGUF); proyector visual BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual mmproj BF16 |
| Modelo base | harness-hub/Inkling-2-Mini-hermes-adapted (merge de LoRA Hermes sobre Inkling 2 Mini) |
| Origen del GGUF | Requantizacion del Q8_0 fusionado de Harness Hub, no de BF16 directo |
| Tamano del repo | 51.7 GB |
| Libreria | gguf |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Inkling 2 Mini en la documentacion proporcionada. Se sabe que se trata de un modelo multimodal que procesa imagen y texto (pipeline image-text-to-text) y que emplea un proyector visual separado en formato BF16 (mmproj-Inkling-2-Mini-BF16.gguf), lo que sugiere una arquitectura del tipo vision encoder + proyector + decoder de lenguaje, habitual en modelos multimodales.

El proceso de adaptacion consiste en un LoRA de tipo "Hermes" aplicado sobre el modelo base y posteriormente fusionado en los pesos (lora-merged), dando lugar al checkpoint harness-hub/Inkling-2-Mini-hermes-adapted. La cuantizacion publicada por netprojects parte del Q8_0 fusionado de Harness Hub, no del BF16 original, lo que implica una doble perdida de precision acumulada (BF16 -> Q8_0 -> Q4_K_M/Q5_K_M/Q3_K_M). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat (requiere `--jinja` para aplicar la plantilla de chat en llama.cpp).
- Comprension de imagenes: identificacion de colores y formas verificada en un fixture local con las tres cuantizaciones.
- Capacidad multimodal image-text-to-text (entrada conjunta de imagen y texto).
- Adaptacion de estilo "Hermes", orientada a conversacion e instrucciones.
- Soporte de tool calling en formato GGUF: no validado por el autor de la cuantizacion.
- Razonamiento multi-paso y comportamiento de agente: no validado; los benchmarks de agente del modelo upstream no se han comprobado en esta cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede mantener dialogos de varios turnos combinando texto e imagenes, adecuado para prototipos de asistente personal que requieran privacidad y ejecucion on-premise con llama.cpp.
- Descripcion y analisis de imagenes en pipelines internos: con el proyector visual BF16 y `llama-mtmd-cli`, se puede automatizar el etiquetado o la descripcion de imagenes en lotes sin depender de APIs externas.
- Despliegue en hardware de consumo: la variante Q4_K_M permite ejecutar un modelo de 26B en GPUs de gama alta de consumo, util para laboratorios y desarrolladores individuales que quieran experimentar con modelos multimodales sin infraestructura de datacenter.
- Generacion de codigo asistida: aunque no validado en esta cuantizacion, el modelo base esta orientado a instrucciones y puede emplearse en tareas de generacion y explicacion de codigo, con la cautela de verificar resultados por la falta de benchmarks.
- Investigacion sobre cuantizacion: el repositorio ofrece tres niveles (Q3_K_M, Q4_K_M, Q5_K_M) del mismo checkpoint, lo que permite estudiar el impacto de la precision en tareas multimodales comparando salidas sobre el mismo fixture.
- Base para fine-tuning adicional: al estar en formato GGUF y licencia Apache-2.0, sirve como punto de partida para experimentos de adaptacion o para integrarse en aplicaciones que ya usan llama.cpp como runtime.
- Integracion en aplicaciones de escritorio o edge: el formato GGUF y la compatibilidad con llama.cpp facilitan su inclusion en herramientas locales que necesiten capacidades de vision y lenguaje sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones de benchmarks de agente del modelo upstream no fueron validadas en esta cuantizacion, y que las pruebas realizadas se limitan a un fixture visual local (identificacion correcta de colores y formas) con Q3_K_M, Q4_K_M y Q5_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano del repo (51.7 GB para el conjunto de cuantizaciones) y en los 26B de parametros, Q4_K_M ronda los 16-18 GB de pesos, Q5_K_M los 19-21 GB y Q3_K_M los 12-14 GB, a lo que hay que sumar el proyector visual BF16 y el contexto KV cache (estimaciones no confirmadas por el autor).
- GPU recomendadas: no especificadas en la informacion proporcionada. Por tamano, cabria esperar RTX 4090 (24 GB) para Q4_K_M y Q5_K_M, y GPUs de 16 GB para Q3_K_M, aunque no hay validacion publicada.
- Cabe en GPU de consumo: probablemente si en RTX 4090 y GPUs de 24 GB para Q4_K_M; en GPUs de 16 GB solo Q3_K_M con margen ajustado. No confirmado.
- Opciones de despliegue: llama.cpp (verificado con build 12774 usando `llama-mtmd-cli` y `--jinja`). Compatibilidad con vLLM, Ollama o TGI no indicada.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, el propio modelo base harness-hub/Inkling-2-Mini-hermes-adapted y el checkpoint ggml-org/Inkling-2-Mini-GGUF son las alternativas directas de mayor precision, pero no se dispone de sus especificaciones completas ni de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| netprojects/Inkling-2-Mini-hermes-adapted-GGUF | 26.070.385.152 | no disponible | Apache-2.0 | GGUF (Q3/Q4/Q5) |
| harness-hub/Inkling-2-Mini-hermes-adapted-GGUF | no disponible | no disponible | no disponible | GGUF Q8_0 |
| ggml-org/Inkling-2-Mini-GGUF | no disponible | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- La cuantizacion parte de un Q8_0 ya cuantizado, no del BF16 original: se acumula perdida de precision respecto al modelo de referencia.
- El autor no ha validado tool calling en formato GGUF, ni rendimiento en contexto largo, ni benchmarks de agente. Cualquier uso en produccion que dependa de estas capacidades requiere evaluacion propia.
- Las pruebas de vision se limitan a un unico fixture local (colores y formas); no hay evidencia de robustez en tareas visuales complejas.
- No se dispone de informacion sobre sesgos, idiomas soportados ni calidad multilingue.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks, no puede estimarse su fiabilidad en dominios factuales.
- Requiere una build reciente y compatible de llama.cpp con soporte Inkling y la flag `--jinja` para aplicar la plantilla de chat; versiones antiguas pueden fallar.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el archivo NOTICE para atribuciones y modificaciones del modelo base y del LoRA fusionado.
- El modelo base es una adaptacion LoRA fusionada de origen comunitario (Harness Hub); la trazabilidad del entrenamiento original no esta documentada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-GGUF
- Modelo base fusionado (Harness Hub, Q8_0): https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted-GGUF
- Checkpoint GGUF original de ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Vision projector BF16 referenciado: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF/tree/0bdc580634ceac4c4d921f452777bf44228de9af
