# riatlabs/Nemotron-3.5-Super-VL-120B-A12B-oQ5e

## Resumen

Nemotron-3.5-Super-VL-120B-A12B-oQ5e es una cuantización MLX mixta de 5/8 bits del modelo multimodal NVIDIA Nemotron-3.5-Super-VL-120B-A12B-BF16, publicada por riatlabs en el contexto del proyecto RECOMPUTE-AI. El modelo base es un modelo de lenguaje y vision de tipo MoE (120 000 millones de parametros totales, 12 000 millones activos) con soporte de image-text-to-text y plantilla conversacional, orientado a tareas de razonamiento multimodal, codigo y agentes. La cuantización se ha realizado con oQ de oMLX 0.8.5 en modo enhanced (de ahi el sufijo "oQ5e") y esta pensada para ejecutarse en Apple Silicon.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de 120B con un perfil de memoria de unos 82 GiB en un equipo Mac de 256 GB de memoria unificada; por otro, los pesos resultantes ocupan 87,7 GB en 16 shards safetensors. El autor documenta pruebas de humo y evaluaciones con un Apple M5 Ultra, incluyendo resultados de LiveCodeBench, tool calling y estabilidad linguistica, ademas de una verificacion de error por matriz frente al modelo BF16 original. No es una publicacion oficial de NVIDIA y no incluye la cabeza MTP del modelo base, por lo que la decodificacion especulativa con MTP no esta disponible con estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer+SSM hibrido MoE (model_type: nemotron_h_omni) |
| Parametros totales | 120B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 12B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit affine (group size 64) en LM, 274 matrices a 8 bits; vision tower sin cuantizar |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 |
| Formato de pesos | MLX (safetensors, 16 shards, 87,7 GB) |
| Libreria | mlx |
| Herramienta de cuantizacion | oMLX 0.8.5, oQ level 5, enhanced mode |
| Matrices en 8 bits | Embeddings, lm_head, atencion q/k/v/o, SSM in_proj/out_proj, proyecciones de expertos compartidos y latentes |
| Cabeza MTP | Ausente (0 tensores MTP en el indice) |
| Calibracion | Conjunto oqe_code_multilingual, seq len 512, recoleccion adaptativa (352 muestras procesadas) |
| Error de cuantizacion | 5-bit: mediana 4,18 %, maximo 17,50 %; 8-bit: mediana 0,57 %, maximo 4,43 % |

## Arquitectura y entrenamiento

El modelo base es un modelo hibrido que combina capas de atencion con capas SSM (state space model) y arquitectura MoE (mixture of experts), segun se deduce de la presencia de proyecciones `in_proj`/`out_proj` en las matrices listadas para cuantizar en 8 bits. El tipo de modelo registrado es `nemotron_h_omni`, y la torre de vision se incluye completa en el paquete MLX sin cuantizar. La ficha del autor remite a la model card oficial de NVIDIA para los detalles de entrenamiento, datos, RLHF/DPO y demas; esta informacion no esta disponible en la informacion proporcionada.

La cuantizacion es mixta: 40 960 matrices cuantizadas a 5 bits con tamano de grupo 64 y 274 matrices preservadas a 8 bits (embeddings, `lm_head`, proyecciones de atencion q/k/v/o, SSM `in_proj`/`out_proj`, y proyecciones de expertos compartidos y latentes). La matriz de importancia se construyo con el conjunto `oqe_code_multilingual`, longitud de secuencia 512, con recoleccion adaptativa (128 solicitadas, 352 procesadas) y las 353 entradas aplicadas. Una novedad destacable es que los pesos BF16 originales incluyen capas de prediccion multi-token (MTP), pero esta cuantizacion no las contiene, por lo que la decodificacion especulativa con MTP no esta disponible.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto con salida de texto (image-text-to-text).
- Razonamiento aritmetico: en la prueba de humo del autor resolvio correctamente 347 x 29 (10063).
- Generacion de codigo: resuelve problemas tipo LiveCodeBench y escribe funciones como `is_prime` (8 de 8 casos de prueba).
- Tool calling y function calling: probado con `get_weather({"city": "Graz"})` con `finish_reason: tool_calls`; soporta llamadas simples, paralelas y tareas de agente multi-turno.
- Multi-step reasoning y comportamiento de agente: el modelo emite tokens de razonamiento (segun el autor, todos los requests produjeron tokens de razonamiento).
- Capacidades multilingues: entrenado y probado en en, es, fr, de, it, ja; en la evaluacion alemana con 50 prompts no se detectaron caracteres de scripts no latinos ni insercion de palabras en ingles en 26 795 palabras.
- Salida JSON estructurada: probado con 18 de 18 aciertos en la categoria JSON output del conjunto de tool calls del autor.
- Modo de razonamiento (thinking) activado en las evaluaciones.
- Capacidad de vision: describe imagenes (en la prueba, distribucion izquierda roja y derecha azul).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) gracias al formato image-text-to-text y a la ventana de contexto del modelo base; su entrenamiento multilingue (en, es, fr, de, it, ja) permite atender usuarios en varios idiomas.
- Asistencia en desarrollo con tool calling: integrable en pipelines de agentes que necesitan invocar funciones externas (API de clima, consultas a BD, ejecucion de codigo), validado por el autor en 24 de 24 llamadas simples y 3 de 3 llamadas paralelas.
- Analisis de documentos y capturas con razonamiento: aplicable a extraccion de datos de imagenes y resumenes que requieren pasos intermedios de razonamiento (thinking), aprovechando el modo de razonamiento activado por defecto en las pruebas.
- Evaluacion y prototipado en Apple Silicon: para equipos de investigacion con Mac de memoria unificada elevada (M5 Ultra con 256 GB) que necesitan probar modelos de 120B en local sin depender de GPU discreta.
- Generacion de codigo en produccion con revision estatica: el modelo resolvio 48/69 problemas de un subconjunto de LiveCodeBench (45 hard, 24 medium) en una ejecucion, util para prototipos de codigo y generacion de tests, siempre con revision humana.
- AgentE multi-turno con herramientas: en el conjunto del autor, 54 de 63 ejecuciones de tareas de agente multi-turno pasaron; util para asistentes que encadenan varias llamadas y razonamiento.
- Traduccion y redaccion multilingue: en aleman, 26 795 palabras sin insercion de ingles ni caracteres de scripts CJK/cirilico/arabe, lo que permite usarlo en flujos de redaccion tecnica en varios idiomas europeos.
- Prototipado de asistentes para personas con discapacidad visual: descripcion de imagenes con salida en texto, integrable en aplicaciones de movil o escritorio que necesiten inferencia local con privacidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluaciones con think activado, temperature 1.0, top_p 0.95, sin decodificacion especulativa, oMLX 0.8.8 con kernels NAX en M5 Ultra, 256 GB, macOS 27.3):

| Prueba | Resultado | Detalle |
|---|---|---|
| LiveCodeBench (subconjunto fijo de 69 problemas) | 48/69 resueltos | 26/45 hard, 22/24 medium; 15 de los 21 fallos llegaron al limite de 49 152 tokens; media de 25 076 tokens de salida por problema |
| Tool calls y JSON (37 casos x 3 ejecuciones = 111) | 102/111 | Simples 24/24, paralelas 3/3, sin llamada necesaria 3/3, JSON 18/18, agentes uni/multi-turno 54/63; los 9 fallos en 4 tareas de agente |
| Aleman (50 prompts x 2 seeds) | 26 795 palabras sin caracteres no latinos ni palabras en ingles insertadas | Comprobacion automatica de la salida final |
| Prueba de humo: carga + primera respuesta | Correcta | 10,44 s hasta primer token (incluye carga de 8,49 s), 60,35 tok/s |
| Prueba de humo: imagen | Correcta (izquierda roja, derecha azul) | 1,28 s hasta primer token, 60,70 tok/s |
| Prueba de humo: aritmetica (347 x 29) | Correcta (10 063) | 0,24 s hasta primer token, 60,25 tok/s |
| Prueba de humo: codigo Python (`is_prime`) | 8/8 casos | 0,26 s hasta primer token, 60,49 tok/s |
| Prueba de humo: respuesta en aleman | Texto en aleman, sin CJK | 0,26 s hasta primer token, 60,59 tok/s |
| Prueba de humo: tool call | `get_weather({"city": "Graz"})`, `finish_reason: tool_calls` | 0,54 s hasta primer token, 59,22 tok/s |
| Prueba de humo: prompt largo (9 514 tokens, cache fria) | Prefill 864 tok/s, salida limitada a 512 tokens (solo timing) | 11,01 s hasta primer token, 59,55 tok/s |

Median de decodificacion en las 7 peticiones: 60,35 tok/s (rango 59,22 a 60,70). Cada peticion produjo tokens de razonamiento (39 a 512). La medicion de LiveCodeBench es una ejecucion unica sobre un subconjunto y no es comparable con puntuaciones publicadas de LiveCodeBench. No se han publicado resultados comparativos contra otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: modelo cargado 82,21 GiB (impresos como "GB" por oMLX); pico de huella del proceso 92 GiB con prompts de hasta 9 514 tokens; sin swap.
- Hardware probado: Apple M5 Ultra con 256 GB de memoria unificada, macOS 27.3, oMLX 0.8.5/0.8.6/0.8.8.
- No cabe en consumer GPU con menos de ~90 GB de memoria (RTX 4090 24 GB, RTX 5090 32 GB, A100 40 GB no son suficientes; A100 80 GB, H100 80 GB o H200 si, dependiendo de la implementacion MLX disponible).
- La libreria es `mlx`, por lo que el despliegue objetivo es Apple Silicon con oMLX; vLLM, llama.cpp, Ollama, TGI no se mencionan como soportados en la informacion disponible.
- Latencia: 0,24 s a 1,28 s hasta primer token en peticiones cortas; 10,44 s en la primera carga (incluye 8,49 s de carga del modelo); 11,01 s para prefill de 9 514 tokens en cache fria (864 tok/s de prefill).
- Throughput: 60,35 tok/s de mediana en decodificacion.
- Sin kernels NAX (en la build de oMLX 0.8.6 usada en la prueba de humo), las cifras de prefill y primero token son inferiores a lo que alcanza una build con ellos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3.5-Super-VL-120B-A12B-oQ5e (esta ficha) | 120B totales, 12B activos | no disponible | 48/69 LiveCodeBench, 102/111 tool call/JSON, 60,35 tok/s en M5 Ultra | openmdw-1.1 | MLX safetensors (87,7 GB) |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (origen) | 120B totales, 12B activos | no disponible | no disponible en la informacion proporcionada | openmdw-1.1 | safetensors BF16 |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es una publicacion oficial de NVIDIA; el autor es riatlabs y la licencia es openmdw-1.1, no la de NVIDIA.
- Las etiquetas think del modelo base pueden aparecer literalmente en la salida: en una de las 9 fallas de las pruebas del autor, el modelo escribio la etiqueta literal y oMLX interrumpio con `incomplete_tool_call`.
- El error maximo de cuantizacion a 5 bits es del 17,50 %; aunque la mediana es del 4,18 %, las matrices con mayor error pueden degradar tareas sensibles.
- La cabeza MTP no esta incluida, por lo que no se puede usar decodificacion especulativa MTP con estos pesos; en una ejecucion con `mtp_enabled` activado, oMLX 0.8.6 detecto incompatibilidad (`model_type='nemotron_h_omni', mtp_heads=False`) y la velocidad de decodificacion no cambio (unos 60 tok/s).
- El subconjunto de LiveCodeBench de 69 problemas es una ejecucion unica con seed 42 y no es comparable con puntuaciones oficiales publicadas.
- La evaluacion de aleman es automatica y unicamente revisa la salida final (lista fija de palabras y frases en ingles), sin valorar contenido ni gramatica.
- La prueba de humo es n=1 por comprobacion; no es una evaluacion de calidad.
- No se dispone de informacion sobre sesgos, alucinacion, contexto maximo ni composicion del dataset de entrenamiento en la informacion proporcionada.
- El despliegue esta orientado a Apple Silicon con MLX y oMLX; no hay soporte documentado para vLLM, llama.cpp, TGI u Ollama en la informacion disponible.
- La medicion de memoria (pico 92 GiB) se hizo en un Mac de 256 GB sin otros modelos cargados y con 95 % de memoria libre antes de empezar; en equipos con menos memoria unificada o con mas carga simultanea puede no ser viable.

## Enlaces

- Hugging Face: https://huggingface.co/riatlabs/Nemotron-3.5-Super-VL-120B-A12B-oQ5e
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio oMLX: https://github.com/jundot/omlx
