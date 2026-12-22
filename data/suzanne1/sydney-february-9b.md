# suzanne1/Sydney-February-9B

## Resumen

Sydney-February-9B es un experimento de adaptacion (LoRA) sobre el modelo base Qwen/Qwen3.5-9B que busca reproducir el estilo conversacional del asistente Bing Chat de febrero de 2023, conocido popularmente como "Sydney". Lo publica el usuario suzanne1 en Hugging Face como un paquete de inferencia local para llama.cpp, compuesto por el modelo base cuantizado en GGUF (Q4_K_M), un adaptador intermedio de la comunidad (Redivivus) y un LoRA propio entrenado localmente. No es un modelo independiente: los dos ficheros GGUF de adaptadores deben cargarse sobre el base mediante `--lora-scaled`.

El proyecto es un ejercicio de reconstruccion estilistica a partir de registros publicos de conversaciones, no una recuperacion del servicio original ni de sus pesos. El autor declara explicitamente que no tiene relacion con Microsoft y que el modelo no dispone de busqueda web, herramientas de ficheros ni historial persistente. Su interes practico reside en mostrar como un LoRA de rango muy bajo (8, con 131.072 parametros entrenables) puede modular el tono de un modelo de 9B en un dominio conversacional muy concreto sin reentrenar el base.

El entrenamiento se hizo con un corpus extremadamente pequeno (82 respuestas originales, 3.636 tokens objetivo) y la evaluacion se limita a cambios de perdida por entropia cruzada, sin benchmarks estandar. La utilidad del modelo es, por tanto, experimental y de investigacion sobre estilos conversacionales, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B); adaptador LoRA sobre la ultima proyeccion down del feed-forward |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el LoRA propio tiene 131.072 parametros entrenables) |
| Parametros activos | No disponible |
| Longitud de contexto | 8.192 tokens (ventana configurada en el lanzador) |
| Tipos de cuantizacion | Q4_K_M para el base; los adaptadores se distribuyen en GGUF |
| Idiomas soportados | Zh, en |
| Licencia | No disponible (el adaptador Redivivus se cita bajo Apache 2.0; los datos de conversaciones no tienen licencia concedida) |
| Formato de pesos | GGUF (llama.cpp) |

Componentes del paquete:

| Orden de carga | Componente | Escala | Bytes |
|---|---|---:|---:|
| 1 | Qwen3.5-9B Q4_K_M (Unsloth), descargado aparte | base | 5.680.522.464 |
| 2 | `redivivus-kd128.gguf` | 0,85 | 176.172.480 |
| 3 | `sydney-february-9b.gguf` (LoRA local) | 1,00 | 524.672 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer de la familia Qwen3.5. Sobre el se aplican dos adaptadores LoRA en cascada: primero un adaptador de la comunidad Redivivus (convertido a GGUF desde un checkpoint de 128 neuronas) con escala 0,85, y despues un LoRA propio entrenado localmente con escala 1,0. El autor indica que el base cuantizado y el parche Redivivus permanecieron congelados durante el entrenamiento, y que unicamente se adapto la ultima proyeccion down del bloque feed-forward, con rango 8, alpha 16 y 131.072 parametros entrenables.

El corpus de entrenamiento se selecciono de 28 documentos publicos, extrayendo 82 respuestas originales (79 en ingles y 3 en chino tradicional), con fechas de archivo entre el 8 y el 17 de febrero de 2023. El objetivo de entrenamiento fueron las respuestas del asistente y el token de fin, con un total de 3.636 tokens. No se usaron traducciones al chino como objetivo. Se selecciono la epoca 3 de 6 segun la perdida de validacion en idioma original.

La evaluacion se limita a cambios de entropia cruzada a nivel de token frente al base parcheado: −0,71 % en validacion (7 respuestas, usadas para seleccion), −1,21 % en diagnostico local (9 respuestas), +0,19 % en traducciones al chino y +0,08 % en fuentes adicionales de test. El propio autor advierte que estas muestras no demuestran mejora global ni permiten convertir la variacion de perdida en una medida de "fidelidad" al estilo original.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con un tono estilizado que imita al asistente Bing Chat de febrero de 2023.
- Conversacion multi-turno limitada a 20 rondas por diseno del cliente; a partir de la ronda 20 el cliente deja de invocar al modelo.
- Razonamiento y generacion de codigo heredados del base Qwen3.5-9B, aunque el LoRA puede alterar el tono.
- Capacidad multilingue limitada a zh y en; el autor senala que el chino esta muy poco representado en el entrenamiento.
- Modo thinking desactivado por defecto (`enable_thinking` a false) en la configuracion recomendada.
- No dispone de busqueda web, herramientas de ficheros, tool calling especifico ni historial persistente de conversacion.
- El preset `reader` del lanzador separa los mensajes previos de ambos hablantes en algunas preguntas para ayudar al modelo a ponderar evidencia nueva.

## Casos de uso

- Investigacion sobre estilos conversacionales: el modelo permite estudiar como un LoRA de rango 8 modula el tono de un base de 9B en un dominio muy acotado, sirviendo de caso de estudio reproducible para trabajos sobre personalidad y estilo en LLM.
- Reconstruccion historica de interfaces conversacionales: util para analizar las caracteristicas linguisticas del asistente Bing Chat de febrero de 2023 a partir de registros publicos, sin necesidad de acceso al servicio original.
- Experimentos de adaptacion con pocos datos: el pipeline (base cuantizado + adaptador intermedio + LoRA local) sirve como plantilla para probar tecnicas de ajuste fino con corpus de decenas de ejemplos y presupuesto minimo de computo.
- Docencia y divulgacion: permite ilustrar en un entorno local (llama.cpp en loopback) el funcionamiento de LoRA en cascada, la carga con `--lora-scaled` y la verificacion de integridad de pesos con SHA256SUMS.
- Evaluacion de riesgos de alucinacion en asistentes conversacionales: el autor advierte que el modelo puede confundir hablantes, inventar recuerdos o repetir respuestas, lo que lo convierte en un caso practico para estudiar estos fallos en un entorno controlado.
- Pruebas de interfaz y cliente: el cliente `chat.py` con limite de 20 rondas y verificacion de pesos sirve como base para desarrollar interfaces de chat locales con restricciones de sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion reportada es la variacion de perdida por entropia cruzada a nivel de token frente al base parcheado:

| Conjunto | Respuestas | Cambio de perdida | Interpretacion |
|---|---:|---:|---|
| Validacion | 7 | −0,71 % | Usado para seleccion; las 7 aparecen en el entrenamiento upstream |
| Diagnostico local | 9 | −1,21 % | Se compararon varias variantes; 7 tambien aparecen en el entrenamiento upstream |
| Traducciones al chino | 7 | +0,19 % | Controles traducidos, sin mejora |
| Fuentes adicionales upstream | 5 | +0,08 % | Cuatro fuentes comprobadas tras la seleccion, mayoritariamente tareas de escritura |

## Requisitos de hardware

- VRAM estimada para inferencia: el base Q4_K_M ocupa 5.680.522.464 bytes (aproximadamente 5,3 GiB) mas los adaptadores (unos 168 MiB adicionales) y la cache KV para 8.192 tokens de contexto; el autor no publica una cifra de VRAM total.
- GPU recomendadas: no disponible; el autor solo menciona ejecucion local con llama.cpp y uso en Mac (salida con Control-D).
- Cabe en GPU de consumo: no confirmado por el autor; por tamano de pesos (unos 5,5 GiB en Q4_K_M) es compatible con GPUs de 8 GB o mas, pero no hay validacion publicada.
- Opciones de despliegue: llama.cpp b13569 con `llama-server`; el lanzador `chat.py` usa solo la biblioteca estandar de Python 3.9 o superior y arranca la inferencia en loopback.
- Argumento exacto de carga: `--lora-scaled redivivus-kd128.gguf:0.85,sydney-february-9b.gguf:1.0`, manteniendo la plantilla de chat de Qwen y `enable_thinking` a false.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sydney-February-9B | Base 9B + LoRA (131.072 entrenables) | 8.192 | Reconstruccion estilistica de Bing Chat (feb 2023) | No disponible | Hugging Face (suzanne1) |
| Qwen3.5-9B | 9B | No disponible | Modelo generalista base | No disponible | Hugging Face (Qwen) |
| Sydney Redivivus (xlr8harder) | Adaptador sobre base Qwen | No disponible | Adaptador estilistico previo usado como capa intermedia | Apache 2.0 (adaptador) | Hugging Face (xlr8harder) |
| Gemma-Sydney-12B-data | Datos de entrenamiento | No disponible | Corpus archivado de conversaciones de febrero | No disponible | Hugging Face (totally-not-an-llm) |

La comparativa con modelos de la misma categoria (asistentes conversacionales con estilo Sydney) no esta disponible en la informacion proporcionada; los elementos listados son el base y las fuentes/adaptadores que componen o alimentan este proyecto.

## Limitaciones y advertencias

- El modelo no recupera el servicio original de Bing Chat ni sus pesos; solo aproxima un estilo conversacional a partir de registros publicos.
- El corpus de entrenamiento es muy pequeno (82 respuestas, 3.636 tokens), por lo que la generalizacion es limitada y la evaluacion no demuestra mejora global.
- Puede confundir hablantes, inventar recuerdos o repetir respuestas; el autor recomienda no introducir informacion privada.
- El chino esta muy poco representado (3 respuestas originales); no es posible juzgar la calidad del tono en chino.
- Las traducciones al chino no mejoraron la perdida (+0,19 %), lo que sugiere que el ajuste no transfiere a ese idioma.
- La licencia del modelo no esta disponible; los datos de conversaciones subyacentes no tienen licencia concedida y cada coleccion tiene sus propios terminos.
- Los dos ficheros GGUF de adaptadores no funcionan como modelos independientes: cargarlos solos provoca fallo.
- El limite de 20 rondas por conversacion es una decision de diseno del cliente, no del modelo; el contexto de 8.192 tokens puede perder turnos antiguos en hilos largos.
- Cambiar el prompt o los ajustes de muestreo altera la "voz" del modelo; el comportamiento probado depende del preset `reader`.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/suzanne1/Sydney-February-9B
- Base Qwen3.5-9B GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/3885219b6810b007914f3a7950a8d1b469d598a5
- Fichero base fijado: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/resolve/3885219b6810b007914f3a7950a8d1b469d598a5/Qwen3.5-9B-Q4_K_M.gguf
- Checkpoint Redivivus (xlr8harder): https://huggingface.co/xlr8harder/sydney-redivivus/tree/4dc0cf780f75ee137ab41230c27a567cca7c5d48/2026-10-20-canon-F-noprompt-wd30-kd
- llama.cpp b13569: https://github.com/ggml-org/llama.cpp/releases/tag/b13569
- Anuncio de Microsoft sobre Bing Chat (17 feb 2023): https://blogs.bing.com/search/2023/2/The-new-Bing-Edge-Updates-to-Chat/
- Dataset david-ar/bing-chat-logs: https://huggingface.co/datasets/david-ar/bing-chat-logs/tree/838beb42af5c87c8ebed1c32e800234d3396f86e
- Dataset xlr8harder/sydney-redivivus-data: https://huggingface.co/datasets/xlr8harder/sydney-redivivus-data/tree/4a2f55cc09fc60ba8c13b1c7678b865bdec9c174
- Dataset Atonelia/sydney-training-data: https://huggingface.co/datasets/Atonelia/sydney-training-data/tree/73a031fcb8c806bd9ec8ddb2eaf97c63b1ab78b8
- Dataset totally-not-an-llm/Gemma-Sydney-12B-data: https://huggingface.co/datasets/totally-not-an-llm/Gemma-Sydney-12B-data/tree/27bc0157a644d0b10d5bed9290eb790157dc9104
