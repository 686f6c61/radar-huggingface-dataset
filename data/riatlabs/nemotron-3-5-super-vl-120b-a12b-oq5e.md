# riatlabs/Nemotron-3.5-Super-VL-120B-A12B-oQ5e

## Resumen

Nemotron-3.5-Super-VL-120B-A12B-oQ5e es una cuantizacion mixta de 5/8 bits del modelo multimodal nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16, publicada por el usuario riatlabs con la herramienta oQ de oMLX. El modelo original es un modelo de tipo `nemotron_h_omni` de NVIDIA, orientado a tareas de image-text-to-text (vision y lenguaje), con arquitectura hibrida que combina capas de atencion con modulos SSM (state space model), segun se deduce de las proyecciones SSM `in_proj`/`out_proj` mencionadas en la model card. El nombre indica 120B de parametros totales y 12B activos (configuracion MoE), aunque la informacion disponible no detalla el numero de expertos ni la composicion exacta del MoE.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamano en Apple Silicon con memoria unificada de 256 GB, gracias a la cuantizacion a 5 bits con 274 matrices preservadas a 8 bits. El repositorio ocupa 87,7 GB en disco en 16 shards de safetensors y se distribuye en formato MLX, no en GGUF ni safetensors standard para vLLM. La model card documenta pruebas de humo y evaluaciones parciales (LiveCodeBench v6, tool calls, respuestas en aleman) realizadas sobre un M5 Ultra con 256 GB.

Es importante senalar que esta no es una publicacion oficial de NVIDIA: es una cuantizacion de terceros. La licencia declarada es openmdw-1.1 (licencia de pesos abiertos de NVIDIA), y el modelo soporta seis idiomas: ingles, espanol, frances, aleman, italiano y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer + SSM (`model_type`: nemotron_h_omni), multimodal con vision tower |
| Parametros totales | 120B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | 12B (segun denominacion del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit afino con group size 64; 274 matrices en 8 bits; vision tower sin cuantizar |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (license_name: openmdw-1.1; license: other) |
| Formato de pesos | MLX safetensors (16 shards, 87,7 GB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `nemotron_h_omni`, un modelo hibrido que combina atencion con modulos SSM (state space model) y proyecciones de tipo MoE (la cuantizacion menciona proyecciones de expertos compartidos "shared-expert" y proyecciones latentes). El modelo es multimodal: incorpora un vision tower que en esta cuantizacion se mantiene sin cuantizar (sin escalas de cuantizacion), y la pipeline declarada es image-text-to-text. La model card de la cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si el modelo base uso RLHF o DPO; y remite a la model card original de NVIDIA para esos datos.

La cuantizacion se realizo con oMLX 0.8.5, nivel oQ 5 en modo enhanced ("oQ5e"), sobre la revision `fb0ee0bc6b3f70342afd8d84cb80dbadbaa8a1fe` del modelo BF16. Se aplico una matriz de importancia calibrada con el conjunto `oqe_code_multilingual`, longitud de secuencia 512, recoleccion adaptativa (de 128 a 352 muestras para cubrir mas expertos), con 353 de 353 entradas aplicadas. Se mantuvieron a 8 bits las embeddings, `lm_head`, las proyecciones de atencion q/k/v/o, las proyecciones SSM `in_proj`/`out_proj`, y las proyecciones de expertos compartidos y latentes. Un detalle tecnico importante: la cuantizacion **no incluye la cabeza MTP** (multi-token prediction) que si trae el modelo BF16 original, por lo que no es posible usar decodificacion especulativa con esa cabeza; la propia model card indica que oMLX 0.8.6 registro el modelo como incompatible con MTP (`mtp_heads=False`).

## Capacidades

- Generacion de texto multimodal: procesa imagenes y texto (verificado en prueba de humo con una imagen de dos mitades de color, identificada correctamente).
- Razonamiento con modo thinking: todas las peticiones de la prueba de humo generaron tokens de razonamiento (entre 57 y 593 tokens por respuesta), activado mediante etiquetas think.
- Codigo: resolvio 48 de 69 problemas de un subconjunto fijo de LiveCodeBench v6 (26/45 dificiles, 22/24 medios); en la prueba de humo genero una funcion `is_prime` que paso 8 de 8 casos.
- Matematicas: aritmetica correcta en la prueba de humo (347 × 29 = 10063).
- Tool calling y function calling: soporta llamadas simples, paralelas y tareas de agente; en la evaluacion de 37 casos × 3 ejecuciones paso 102 de 111.
- Salida JSON estructurada: 18 de 18 casos superados en la evaluacion de tool calls/JSON.
- Capacidades de agente multi-turno: 54 de 63 ejecuciones superadas en tareas de agente con uno o mas turnos.
- Multilingue: respuestas en aleman sin contaminacion por scripts no latinos ni palabras inglesas insertadas (26.795 palabras revisadas automaticamente); soporta en, es, fr, de, it, ja.
- Nota: no se menciona soporte de audio en la informacion disponible.

## Casos de uso

- Analisis de documentos con imagenes en escritorio local: el modelo permite procesar capturas, diagramas o paginas escaneadas junto a texto en un flujo image-text-to-text sin salir del Mac. Aprovecha la ventana de contexto y la cuantizacion 5-bit para caber en 256 GB de memoria unificada.
- Asistente de programacion con tool calling: integrado en un IDE o CLI que invoque herramientas via function calling; la evaluacion muestra 102/111 ejecuciones correctas en llamadas simples, paralelas y agentes, y buen rendimiento en LiveCodeBench (48/69).
- Generacion de codigo con razonamiento extendido: en tareas complejas (hasta 49.152 tokens de salida incluyendo razonamiento), suficiente para problemas de programacion competitiva o debugging profundo, aunque el throughput (~60 tok/s en M5 Ultra) limita la iteracion interactiva.
- Automatizacion de respuestas JSON para pipelines: 18/18 casos JSON superados; util para extraer datos estructurados de entradas multimodales en procesos batch.
- Atencion al cliente multilingue en Europa: soporte de es, fr, de, it, en y ja, con calidad verificada parcialmente en aleman; adecuado para despliegues on-premise en Mac con requisitos de privacidad.
- Agentes autónomos multi-turno: 54/63 ejecuciones superadas en tareas de agente; util como backend de un orquestador que requiera llamadas encadenadas a herramientas, con la advertencia de que 9 de 111 fallos se concentraron en 4 tareas de agente.
- Investigacion sobre cuantizacion de MoE en Apple Silicon: el propio repositorio documenta el proceso (oQ level 5, calibracion con `oqe_code_multilingual`) y sirve como referencia reproducible para otros proyectos.

## Benchmarks y rendimiento

Los siguientes resultados provienen de la model card del cuantizador, ejecutados el 24 de diciembre de 2026 sobre oMLX 0.8.8 (con kernels NAX), Apple M5 Ultra 256 GB, macOS 27.3, thinking activado, temperatura 1.0, top_p 0.95 y sin decodificacion especulativa.

| Prueba | Resultado | Detalles |
|---|---|---|
| LiveCodeBench v6 (subconjunto fijo de 69 problemas, 45 dificiles, 24 medios, 1 ejecucion, semilla 42, limite 49.152 tokens) | 48 de 69 resueltos | 26/45 dificiles, 22/24 medios; 15 de los 21 fallos alcanzaron el limite de salida; media de 25.076 tokens de salida por problema |
| Tool calls y JSON (37 casos × 3 ejecuciones = 111) | 102 de 111 superados | Llamadas simples 24/24, paralelas 3/3, sin llamada necesaria 3/3, JSON 18/18, tareas de agente 54/63; los 9 fallos se concentran en 4 tareas de agente |
| Respuestas en aleman (50 prompts, 2 semillas) | Sin caracteres CJK, cirilicos, arabes ni palabras inglesas insertadas en 26.795 palabras | Verificacion automatica de la respuesta final; no se evaluo contenido ni gramatica |

Prueba de humo (26 de diciembre de 2026, oMLX 0.8.8, M5 Ultra 256 GB, 1 peticion por comprobacion, n=1):

| Comprobacion | Resultado | Time to first token | Decode |
|---|---|---|---|
| Carga + primera respuesta | ok (carga 8,31 s) | 9,14 s | 59,05 tok/s |
| Imagen (mitad izquierda roja, derecha azul) | correcto | 1,00 s | 60,12 tok/s |
| Aritmetica (347 × 29) | correcto (10063) | 0,22 s | 60,16 tok/s |
| Codigo Python (`is_prime`) | 8/8 casos pasan | 0,23 s | 60,36 tok/s |
| Respuesta en aleman | aleman, sin CJK | 0,24 s | 60,49 tok/s |
| Tool call | `get_weather({"city": "Graz"})`, finish reason `tool_calls` | 0,35 s | 59,85 tok/s |
| Prompt largo (9.514 tokens, cache frio) | prefill 2.196,3 tok/s; salida limitada a 512 tokens, todo razonamiento | 4,33 s | 59,44 tok/s |

Decode mediano en las 7 peticiones: 60,12 tok/s (rango 59,05-60,49). No se han publicado resultados de benchmarks oficiales de NVIDIA en la informacion disponible; los datos de rendimiento anteriores miden cuantizacion y velocidad, no calidad frente a otros modelos. La model card advierte explicitamente que la prueba de humo es de una sola peticion por comprobacion y no es una evaluacion de calidad.

## Requisitos de hardware

- Memoria: la model card indica 81,91 GiB para el modelo cargado (oMLX lo muestra como "GB") y un pico de 92 GiB de huella de proceso con prompts de hasta 9.514 tokens, sin swap. Se requiere, por tanto, un Mac con al menos 128 GB de memoria unificada en la practica; el autor lo probo en un M5 Ultra con 256 GB (96 % de memoria libre al inicio).
- GPU recomendadas: Apple Silicon con arquitectura M5 y kernels NAX; el autor lo probo en M5 Ultra 256 GB. Con Apple Silicon de generaciones anteriores (oMLX 0.8.6 sin kernels NAX) la prueba de humo tambien paso, con prefill de 864,0 tok/s y 11,01 s hasta el primer token en el prompt largo; el decode fue similar (mediana 60,35 tok/s).
- No cabe en GPU consumer convencionales (RTX 4090 de 24 GB, etc.): el modelo cargado ocupa ~82 GiB.
- Opciones de despliegue: unicamente MLX via oMLX, segun la informacion disponible (formato safetensors MLX con `library: mlx`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI con estos pesos.
- Latencia y throughput: decode ~60 tok/s; prefill 2.196,3 tok/s con kernels NAX (864,0 tok/s sin NAX); time to first token 0,22-4,33 s segun prompt. Carga inicial 8,31 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Super-VL-120B-A12B-oQ5e (este) | 120B totales / 12B activos | no disponible | LiveCodeBench 48/69; tool calls 102/111 | openmdw-1.1 | HF, MLX safetensors, 87,7 GB |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | 120B / 12B | no disponible | no disponible | openmdw-1.1 | HF, BF16, incluye cabeza MTP |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa contrastable en la informacion disponible es el modelo BF16 original, que conserva los parametros de precision completa y la cabeza MTP (decodificacion especulativa), pero no se documentan datos de rendimiento del BF16 en la ficha.

## Limitaciones y advertencias

- No es una publicacion oficial de NVIDIA: es una cuantizacion de terceros (riatlabs) en el contexto del proyecto RECOMPUTE-AI; cualquier problema de seguridad, sesgo o calidad debe consultarse en la model card original.
- Perdida de la cabeza MTP: no fue incluida en la cuantizacion, por lo que no hay decodificacion especulativa con MTP; oMLX lo detecta como incompatible.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es un riesgo inherente a modelos de este tamano y no hay evaluacion de calidad global que lo descarte.
- Fallos en tareas de agente: 9 de 111 ejecuciones fallaron, concentradas en 4 tareas; uno de los fallos corresponde a un error de servidor (`incomplete_tool_call`) al escribir literalmente etiquetas de tool call en el texto.
- Conocimiento y contexto: la longitud de contexto no esta documentada en la informacion disponible; las pruebas alcanzan 9.514 tokens sin problemas, pero no se puede extrapolar.
- Idiomas: la evaluacion multilingue se limito al aleman con verificacion automatica (sin gradacion de contenido ni gramatica); no hay evaluacion de es, fr, it o ja.
- Licencia: openmdw-1.1 (`license: other`); consultar terminos en https://openmdw.ai/license/1-1/ antes de uso comercial. La model card no aclara restricciones adicionales.
- Requisitos de hardware muy elevados: no apto para GPU consumer; solo Apple Silicon de alta memoria.
- Advertencia de la propia model card: los resultados son una prueba de humo (n=1 por comprobacion) y una evaluacion parcial con una sola ejecucion, no una evaluacion completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/riatlabs/Nemotron-3.5-Super-VL-120B-A12B-oQ5e
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Herramienta oMLX (oQ quantizer): https://github.com/jundot/omlx
