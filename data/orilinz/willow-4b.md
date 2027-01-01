# OrilinZ/Willow-4B

## Resumen

Willow-4B es un checkpoint intermedio de un modelo multimodal de 4.547.291.949 parametros publicado por la organizacion Hypervolve (repositorio en el Hub bajo el usuario OrilinZ) y generado por su sistema autonomo de investigacion M-RSI Researcher. El modelo no es un generador de texto conversacional al uso: su tarea es responder varias preguntas sobre un mismo texto o imagen en un unico forward pass, eligiendo entre opciones, asignando valoraciones y devolviendo cajas delimitadoras (grounding). El pipeline declarado en el Hub es `feature-extraction` y el modelo se carga con codigo propio (`custom-code`).

El checkpoint se obtuvo mezclando los pesos completos de dos modelos parentales en una proporcion 75 % / 25 % y aplicando despues un ajuste fino de 512 actualizaciones de optimizador sobre 2.048 ejemplos distintos (872 de texto y 1.176 multimodales). El entrenamiento actualizo las cabezas de decision y de localization, las capas de lenguaje 16 a 31, los bloques de vision 16 a 23 y el fusionador visual, de modo que las representaciones visuales y las capas que las consumen se adaptan conjuntamente.

Su relevancia practica esta en el Decision Index 0.4.1, donde figura con 55,84 en Text Full (con desglose Same Skills 59,27 y New Domains 39,35) y 69,06 en Vision Full. Es un modelo pequeno de investigacion, con 142 descargas y 2 likes en el momento de redactar esta ficha, y su valor es el de un artefacto experimental bien documentado mas que el de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal con backbone compartido y cabezas de decision y grounding; detalles internos (tipo de transformer, fusionador visual) no disponibles |
| Parametros totales | 4.547.291.949 (segun metadatos del Hub; el nombre del modelo indica 4B) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors; tamano del repo 18,2 GB) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

La model card describe un backbone multimodal con dos cabezas que comparten representacion: una cabeza de decision (seleccion entre opciones, asignacion de ratings) y una cabeza de grounding (devolucion de cajas delimitadoras). El modelo puede resolver varias preguntas sobre la misma entrada en un solo forward pass. No se especifica el tipo de backbone de lenguaje ni el codificador visual, ni el numero de capas total: los unicos indices concretos son las capas de lenguaje 16-31, los bloques de vision 16-23 y el fusionador visual, que son precisamente los modulos actualizados durante el ajuste.

El proceso de desarrollo lo controla el M-RSI Researcher de Hypervolve, que selecciona checkpoints parentales, ajusta el equilibrio de datos de texto y vision y prueba estrategias de entrenamiento y de mezcla. Willow-4B es el resultado de mezclar pesos de dos padres al 75 %/25 % y afinar el checkpoint resultante durante 512 actualizaciones de optimizador sobre 2.048 ejemplos distintos (872 de texto, 1.176 multimodales). Segun la documentacion del autor, el desarrollo empleo puntuaciones visibles del Decision Index para seleccionar modelos y uno de los dos padres tuvo una etapa de entrenamiento con coincidencias exactas verificadas con 407 peticiones de texto y 410 de vision de los conjuntos Public; la comprobacion de solapamiento de la fase final no encontro identidades exactas estado-pregunta frente a las 140.178 peticiones de texto y 12.210 de vision del panel Public, pero el propio autor advierte de que no mide casi duplicados ni exposicion previa de pretraining. No se documentan RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Respuesta multiple en un solo forward pass: varias preguntas sobre el mismo texto o imagen sin reenviar la entrada.
- Seleccion entre opciones (multiple choice) sobre textos e imagenes.
- Asignacion de valoraciones (ratings) sobre estados o contenido multimodal.
- Grounding visual: devuelve cajas delimitadoras.
- Procesamiento de texto y de vision de forma conjunta.
- Capacidad de decision orientada a agentes: el autor la enmarca como "decision-making".
- No se documenta soporte de tool calling, function calling ni modo "thinking" (etiquetas think), ni capacidades de audio.

## Casos de uso

- Moderacion de contenido multimodal: dado un texto acompanado de imagenes, el modelo puede devolver en un solo paso la etiqueta de la categoria y la valoracion de gravedad, ademas de las cajas de la region relevante.
- Triaje de documentos escaneados: eleccion categorica sobre un formulario mas localizacion del campo que justifica la decision, util cuando la latencia importa porque se evita repetir el forward por pregunta.
- Verificacion de recibos y albaranes: el ejemplo de Office Agent de la familia Samara-4B (conciliar cabeceras de columnas con cifras de un estado financiero, sumar gastos de tres recibos) es directamente aplicable a pipelines de back office.
- Revision de calidad de video: la capacidad de grounding y seleccion multi-pregunta encaja con tareas de anotacion masiva de clips (caso Video Cut del Playground de Samara-4B, con seleccion de planos y puntos de corte).
- Evaluacion de politicas de imagen: asignacion de ratings a lotes de imagenes para clasificar contenido dudoso antes de revision humana.
- Agentes de simulacion o juegos: el demo Boomerang Arena de Samara-4B muestra un modelo de decision que sigue oponentes y elige entre atacar, esquivar o recuperar el boomerang; aplicable a entornos por turnos con observaciones visuales.
- Investigacion en modelos de decision: como checkpoint intermedio documentado en una linea de busqueda autonoma (26 lineas experimentales y 96 checkpoints congelados en el estudio de Samara-4B), sirve para reproducir estrategias de mezcla de pesos y fine-tuning selectivo de capas.

## Benchmarks y rendimiento

Datos publicados en el Decision Index 0.4.1 (leaderboard oficial, fecha 2026-12-31). No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks convencionales.

| Panel | Full | Public | Componentes privados |
|---|---:|---:|---|
| Text | 55,84 | 70,31 | Same Skills 59,27 · New Domains 39,35 |
| Vision | 69,06 | 77,11 | Private 61,00 |

La puntuacion Text Full combina Same Skills (60 %) y New Domains (40 %); la Vision Full pondera por igual Public y Private. La ejecucion original v0.3 del panel Public obtuvo 70,31 en Text y 77,05 en Vision, con 140.178 peticiones de texto y 12.210 de vision completadas. No se dispone de comparativas con otros modelos en este leaderboard en la informacion proporcionada.

## Requisitos de hardware

- Pesos en safetensors: 4.547.291.949 parametros y un repositorio de 18,2 GB, lo que corresponde a pesos en precision de 32 bits (~18 GB) o a un empaquetado con originales de 32 bits; en bf16/fp16 serian ~9,1 GB.
- VRAM estimada para inferencia: no disponible como dato oficial. En bf16, el ajuste de pesos y grafos de activacion para texto y vision suele situar este tamano en el rango de 12-16 GB de VRAM; en cuantizacion a 8 bits, en torno a 6-8 GB; a 4 bits, en torno a 4-6 GB. Son estimaciones derivadas del nombre y el tamano del modelo, no cifras publicadas por el autor.
- GPU recomendadas: no disponibles. Por tamano, modelos de esta clase se ejecutan en RTX 4090 (24 GB) sin cuantizar en bf16 con margen para procesamiento de imagen; para despliegue en produccion se seleccionaria A100 o H100 si se necesita concurrencia.
- GPU de consumo: cabe en GPUs consumer de 16 GB o mas si se cuantiza, con el caveat de que el modelo usa `custom_code` y la cuantizacion no esta validada por el autor.
- Opciones de despliegue: dado que la libreria es transformers con codigo propio, no se garantiza compatibilidad con vLLM, TGI, llama.cpp u Ollama; el Hub no publica archivos GGUF ni cuantizaciones. La via directa es `transformers` con `trust_remote_code=True`.
- Latencia y throughput: no disponibles. El diseno de "varias preguntas por forward pass" reduce el numero de pasadas respecto a un enfoque pregunta a pregunta, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de modelos comparables evaluados en el Decision Index en la informacion proporcionada. La referencia interna mas directa es Samara-4B, del mismo programa de investigacion y usado en el Playground, pero no se publican sus puntuaciones side by side en este material.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Willow-4B | 4.547.291.949 | No disponible | No disponible | Hub (OrilinZ/Willow-4B), 142 descargas | Checkpoint intermedio M-RSI; Text Full 55,84 · Vision Full 69,06 |
| Samara-4B | No disponible | No disponible | No disponible | Hub (hypervolve-ai/Samara-4B) | Usado en los demos y en el Playground del proyecto |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no se puede asumir permiso para uso comercial; hay que contactar con el autor antes de integrarlo en producto.
- Idiomas no declarados: no hay garantia de soporte de castellano ni de otros idiomas distintos del que se usara en el desarrollo.
- No es un generador de texto general: su tarea es decision (seleccion, rating) y grounding; usarlo como chatbot o generador abierto daria resultados fuera de distribucion.
- Brecha entre paneles: 59,27 en Same Skills frente a 39,35 en New Domains en texto; el modelo pierde 20 puntos al salir de los dominios vistos, lo que indica escasa generalizacion.
- Sobreajuste al leaderboard: el autor afirma que el desarrollo uso puntuaciones visibles del Decision Index para seleccionar modelos y que uno de los padres tuvo coincidencias exactas con 407 peticiones de texto y 410 de vision del panel Public; las cifras Public estan por tanto contaminadas y no deben leerse como rendimiento limpio.
- Filtrado de duplicados limitado: la comprobacion del autor no mide casi duplicados ni exposicion previa de pretraining, de modo que no se puede descartar fuga adicional.
- Codigo propio: la carga requiere `custom_code`, con el riesgo de seguridad y mantenimiento que implica ejecutar codigo del repositorio; no hay garantia de soporte en frameworks de inferencia estandar.
- Sin cuantizaciones oficiales ni datos de contexto: el despliegue en produccion exige validar por cuenta propia memoria, latencia y longitud maxima de entrada.
- Riesgo de alucinacion: no hay informacion sobre tasas de acierto fuera de Decision Index; en tareas abiertas de texto o vision no se dispone de evaluacion.
- Sesgos: no disponibles. No se ha publicado analisis de sesgos demograficos ni de robustez multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrilinZ/Willow-4B
- Hypervolve: https://hypervolve.ai/
- Blog tecnico del M-RSI: https://hypervolve.ai/research/m-rsi
- Estudio de Samara-4B: https://hypervolve.ai/research/m-rsi#samara
- Playground interactivo: https://huggingface.co/spaces/hypervolve-ai/Samara-4B-Playground
- Entrada en el Decision Index (modelo willow-4b-adc0a49): https://multimodalart-jev-decision-index.static.hf.space/index.html?model=willow-4b-adc0a49
- Resultados de texto del Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/283911ef15a51189f1e4d31f7d9dfeba6b45622f/data/v03.json
- Resultados de vision del Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/283911ef15a51189f1e4d31f7d9dfeba6b45622f/data/vision.json
- PR de la ejecucion Public v0.3: https://github.com/apolinario/decision-index/pull/604
- Replay de la busqueda M-RSI: https://hypervolve.ai/publication/downstream-evolve/decision-model/release-replay.html?v=autoplay-2&legend=compact
- Modelo Samara-4B: https://huggingface.co/hypervolve-ai/Samara-4B
- Demo Boomerang Arena: https://hypervolve.ai/arena/boomerang/
- Demo Video Cut: https://hypervolve-ai-samara-4b-playground.static.hf.space/playgrounds/decision-model/demos/cut/index.html?lang=en
- Demo Office Agent: https://hypervolve-ai-samara-4b-playground.static.hf.space/playgrounds/decision-model/workspace/index.html?office=receiving&lang=en
