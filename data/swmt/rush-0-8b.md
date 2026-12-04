# swmt/Rush-0.8B

## Resumen

Rush-0.8B es un modelo de lenguaje de voz (speech-language model) nativo full-duplex de 0,8 mil millones de parametros, desarrollado por el usuario swmt como parte de la familia Rush. Se construye sobre el backbone de texto congelado Qwen3.5-0.8B y anade un adaptador residual DualFFN que le permite procesar audio de entrada y generar respuestas habladas manteniendo intactas las capacidades de texto del modelo base (el autor reporta `pure_text_max_abs_diff == 0.0`).

El modelo esta pensado para despliegue en el borde (edge), dado su tamano reducido, y comparte la misma arquitectura que Rush-0.3B, el modelo lider de la version v0.1.0 de la familia. Esta publicacion corresponde a los pesos de la etapa P1+DAPO (paso 500) con frontend `qwen3_asr` y 24 capas DualFFN.

Es relevante porque aborda el habla full-duplex (escucha y habla simultaneamente) con un modelo por debajo de los mil millones de parametros, un regimen poco cubierto en la literatura y atractivo para asistentes de voz locales. No obstante, la model card advierte de que el adaptador no es un modelo autonomo y requiere el backbone Qwen3.5-0.8B y el codificador Qwen3-ASR de 185M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador residual DualFFN (24 capas DualFFN) sobre backbone Qwen3.5-0.8B congelado; frontend ASR Qwen3-ASR de 185M congelado |
| Parametros totales | 0,8B (backbone) + adaptador DualFFN (82 tensores) + codificador ASR de 185M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`dualffn_adapter.safetensors`) y checkpoint PyTorch (`dualffn_08b_stage_p1_dapo_ckpt.pt`) |

## Arquitectura y entrenamiento

Rush-0.8B emplea una arquitectura residual DualFFN: el backbone de texto Qwen3.5-0.8B permanece congelado y sobre el se monta un adaptador compuesto por 24 MLPs de audio, un proyector, un proyector de hablante y 12 filas de embedding duplex (82 tensores en total). La entrada de audio se procesa mediante un codificador Qwen3-ASR de 185M de parametros, tambien congelado, configurado como frontend `qwen3_asr`. El diseno full-duplex permite gestionar flujos simultaneos de escucha y habla, una capacidad que los modelos de voz por turnos no ofrecen de forma nativa.

El checkpoint publicado corresponde a la etapa P1+DAPO, paso 500, de la version v0.1.0. DAPO hace referencia a un algoritmo de optimizacion por preferencias (variante de RL) aplicado sobre una etapa previa P1. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni la configuracion exacta del RL, por lo que esos datos no estan disponibles. Esta version concreta no incluye el estado de `FastReflexHead`, un componente presente en otras variantes de la familia.

## Capacidades

- Procesamiento de voz full-duplex: entrada y salida de audio simultaneas, orientado a interaccion conversacional en tiempo real.
- Generacion de respuestas habladas ademas de texto, gracias al adaptador DualFFN sobre el backbone.
- Conservacion exacta de las capacidades de texto del modelo base (`pure_text_max_abs_diff == 0.0`), lo que permite usar Rush-0.8B como sustituto directo de Qwen3.5-0.8B en tareas puramente textuales.
- Soporte bilingue: ingles y chino.
- Capacidad de modelado de hablante mediante proyector de hablante dedicado.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso especifico para el adaptador; estas capacidades dependerian del backbone Qwen3.5-0.8B, no confirmadas en la informacion disponible.
- No se documenta vision, audio de entrada distinto de voz ni modo thinking.

## Casos de uso

- Asistentes de voz locales en dispositivos de borde: con 0,8B de parametros y un adaptador ligero, el modelo puede ejecutarse en hardware de consumo para interaccion por voz sin dependencia de la nube, aprovechando su naturaleza full-duplex.
- Agentes conversacionales telefonicos: la capacidad full-duplex permite gestionar interrupciones y solapamientos del hablante, algo critico en atencion telefonica automatizada.
- Transcripcion y respuesta hablada en un solo paso: el frontend Qwen3-ASR integrado permite transcribir audio y generar respuesta textual o hablada en el mismo pipeline.
- Aplicaciones de accesibilidad: interfaces de voz para usuarios con movilidad reducida, con respuestas habladas generadas localmente y baja latencia esperada por el tamano del modelo.
- Prototipado rapido de sistemas de voz bilingues (ingles-chino): el soporte de ambos idiomas permite construir demos de traduccion o asistencia conversacional sin reentrenar el backbone.
- Investigacion en modelos de voz full-duplex: al ser un adaptador sobre un backbone congelado, sirve como banco de pruebas para estudiar el efecto del adaptador DualFFN sin alterar las capacidades de texto.
- Integracion en pipelines de texto existentes: dado que las capacidades de texto se preservan exactamente, puede sustituir a Qwen3.5-0.8B en aplicaciones ya desplegadas y anadir voz de forma incremental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las tablas de VoiceBench MMSU se encuentran en la pagina de Rush-0.3B y en el Space de demostracion, pero no incluye cifras para Rush-0.8B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un backbone de 0,8B en precision de 16 bits ocupa aproximadamente 1,6 GB de pesos, a lo que hay que sumar el adaptador DualFFN y el codificador ASR de 185M; en cuantizacion de 8 bits el backbone bajaria a unos 0,8 GB, pero el autor no publica cuantizaciones.
- GPU recomendadas: no disponible. Por tamano, el modelo deberia caber en GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no hay confirmacion oficial.
- Cabe en GPU de consumo: probablemente si, dado el tamano, aunque no esta verificado por el autor.
- Opciones de despliegue: el autor remite al repositorio GitHub `Shiyao-Huang/rush` para los loaders; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|---|
| Rush-0.8B | 0,8B + adaptador | no disponible | Si | en, zh | Apache 2.0 | Pesos v0.1.0 publicados |
| Rush-0.3B | 0,3B + adaptador | no disponible | Si | en, zh | Apache 2.0 | Modelo lider v0.1.0, con tablas VoiceBench |
| Qwen3.5-0.8B | 0,8B | no disponible | No (solo texto) | no disponible | Apache 2.0 | Backbone base, ampliamente disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Rush-0.8B con alternativas de la misma categoria; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere el backbone Qwen3.5-0.8B y el codificador Qwen3-ASR de 185M, ambos congelados, ademas de los loaders del repositorio GitHub.
- Esta version no incluye el estado de `FastReflexHead`, presente en otras variantes, lo que puede limitar ciertas funciones de respuesta rapida.
- Solo soporta ingles y chino; no hay soporte documentado de castellano.
- No se publican datos de entrenamiento, benchmarks ni evaluaciones de sesgo, por lo que el riesgo de alucinacion y los sesgos no estan caracterizados.
- El modelo tiene 25 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero se debe cumplir tambien la licencia del modelo base Qwen3.5-0.8B, tambien Apache 2.0.
- Al ser una version v0.1.0 con pesos recien subidos, no se recomienda su uso en produccion sin una evaluacion propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swmt/Rush-0.8B
- Coleccion de la familia Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Rush-0.3B (modelo lider v0.1.0): https://huggingface.co/swmt/Rush-0.3B
- Rush-Jev-0.3B: https://huggingface.co/swmt/Rush-Jev-0.3B
- Rush-Jev-0.8B: https://huggingface.co/swmt/Rush-Jev-0.8B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Space de demostracion: https://huggingface.co/spaces/swmt/rush
- Repositorio de codigo: https://github.com/Shiyao-Huang/rush
- Archivos del modelo: https://huggingface.co/swmt/Rush-0.8B/tree/main
