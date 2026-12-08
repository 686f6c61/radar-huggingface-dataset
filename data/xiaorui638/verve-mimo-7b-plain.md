# xiaorui638/VERVE-MiMo-7B-plain

## Resumen

VERVE-MiMo-7B-plain es un checkpoint de ajuste fino publicado por Rui Xiao y colaboradores (grupo de Zeynep Akata, ExplainableML) como parte del trabajo VERVE: Verified Visual Search. Se construye sobre el modelo vision-lenguaje MiMo-VL-7B-SFT-2508 de Xiaomi, del que hereda arquitectura, tokenizador, procesador y plantilla de chat, y se entrena con el pipeline VERVE-Train en modo *plain*. El resultado es un modelo image-text-to-text orientado a busqueda visual verificada y razonamiento sobre imagenes.

El modelo resuelve el problema de responder preguntas de opcion multiple sobre contenido visual con mayor fidelidad perceptiva y menor tasa de alucinacion que el backbone original. Con 8.306.217.216 parametros (8,3 mil millones) y pesos en safetensors de aproximadamente 16,6 GB, se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que iguala o supera ligeramente a referencias propietarias como Gemini-3.7-Flash en el benchmark VERVE-MCQ (41,2 frente a 41,5, practicamente empate), manteniendo un tamano manejable para despliegue en una sola GPU de 24 GB con cuantizacion. Es un checkpoint de investigacion con pocas descargas (50) y un solo like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia Qwen2.5-VL, tag `qwen2_5_vl`) |
| Parametros totales | 8.306.217.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,6 GB |
| Modelo base | XiaomiMiMo/MiMo-VL-7B-SFT-2508 |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura es la del backbone MiMo-VL-7B de Xiaomi, un transformer multimodal de la familia Qwen2.5-VL (tag `qwen2_5_vl`) que procesa entradas de imagen y texto y genera texto. El checkpoint conserva integramente la arquitectura, el tokenizador, el procesador y la plantilla de chat del modelo base; el ajuste fino no altera la topologia, solo los pesos.

El entrenamiento se realiza con VERVE-Train en modo *plain*, descrito en el paper VERVE: Verified Visual Search (arXiv:2612.00589, Xiao, Huang, Alaniz y Akata, 2026). El modo *plain* es la variante sin el componente OPSV (el checkpoint hermano VERVE-MiMo-7B-opsv usa ese modo). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos deben consultarse en el paper y el repositorio de codigo.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) y respuesta a preguntas visuales de opcion multiple.
- Razonamiento perceptivo sobre escenas, objetos y atributos visuales, evaluado en ocho benchmarks de percepcion.
- Reduccion de alucinacion visual, medida en seis benchmarks especificos de hallucination.
- Busqueda visual verificada segun el marco VERVE.
- Conversacion multi-turno mediante la plantilla de chat heredada del modelo base.
- Compatibilidad con text-generation-inference y endpoints compatibles (tags del repositorio).
- Capacidades de tool calling, agentes, thinking mode, audio o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Verificacion de respuestas visuales en asistentes de accesibilidad: el modelo describe y responde sobre imagenes con menor tasa de alucinacion (79,4 de media en los seis benchmarks de hallucination), lo que reduce descripciones inventadas de objetos ausentes.
- Moderacion de contenido basada en imagen: clasificar y razonar sobre imagenes en pipelines de revision, aprovechando su rendimiento perceptivo (63,2 de media en ocho benchmarks).
- Evaluacion academica de modelos VLM: servir como checkpoint de referencia en experimentos de busqueda visual verificada y comparativas de alucinacion, dado que el codigo y el paper estan publicados.
- Sistemas de pregunta-respuesta sobre documentacion grafica (capturas, diagramas, formularios): responder preguntas de opcion multiple o abiertas sobre el contenido visual en flujos internos.
- Prototipado de agentes visuales: integrar el modelo en pipelines de transformers o TGI para tareas de inspeccion y descripcion en entornos de desarrollo, gracias a la licencia MIT y al soporte de endpoints compatibles.
- Investigacion sobre ajuste fino multimodal: reutilizar el checkpoint como punto de partida para nuevos entrenamientos, ya que conserva tokenizador, procesador y plantilla de chat del backbone.
- Deteccion temprana de errores en catalogos de producto: comprobar si la imagen coincide con la descripcion textual y senalar discrepancias con menor tasa de falsos positivos por alucinacion.

## Benchmarks y rendimiento

Datos publicados en la model card (precision emparejada en VERVE-MCQ y medias en benchmarks de percepcion y alucinacion):

| Checkpoint | Backbone | Modo | VERVE-MCQ | Percepcion (8 benchmarks) | Alucinacion (6 benchmarks) |
|---|---|---|---|---|---|
| VERVE-MiMo-7B-plain | MiMo-VL-7B | plain | 41,2 | 63,2 | 79,4 |
| VERVE-MiMo-7B-opsv | MiMo-VL-7B | OPSV | 45,0 | 63,7 | 77,7 |
| Gemini-3.7-Flash (referencia) | propietario | no disponible | 41,5 | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: alrededor de 17 GB en precision de 16 bits para los pesos (16,6 GB de repositorio), mas memoria para el procesador de vision y el KV cache; en cuantizacion de 8 bits cabe en torno a 9-10 GB y en 4 bits alrededor de 5-6 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precision completa con lotes grandes; L40S o RTX A6000 (48 GB) para produccion.
- GPU de consumo: cabe en RTX 4090 (24 GB) en 16 bits con contexto moderado, y en RTX 3090/4080 con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles; vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VERVE-MCQ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERVE-MiMo-7B-plain | 8,3 B | no disponible | 41,2 | MIT | Hugging Face |
| VERVE-MiMo-7B-opsv | 8,3 B (mismo backbone) | no disponible | 45,0 | MIT (heredada del repo) | Hugging Face |
| Gemini-3.7-Flash | no disponible | no disponible | 41,5 | propietaria | API de Google |
| MiMo-VL-7B-SFT-2508 (base) | ~7 B (nominal) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

La comparativa con otros VLM de 7-8 B (Qwen2.5-VL-7B, InternVL) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion con muy poca adopcion (50 descargas, 1 like): no hay evidencia de uso en produccion ni reportes de la comunidad.
- La model card no documenta sesgos, composicion del dataset de entrenamiento ni idiomas soportados; el comportamiento fuera del dominio de evaluacion es incierto.
- Riesgo de alucinacion persistente: la media en benchmarks de hallucination es 79,4, no un valor perfecto, y el modo *plain* rinde peor que el modo OPSV en ese eje (79,4 frente a 77,7, donde un valor mas alto indica mejor comportamiento segun la metrica del paper).
- La ventana de contexto no esta publicada; no debe asumirse la del backbone sin verificarla en el repositorio base.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- El rendimiento en VERVE-MCQ (41,2) es una precision de opcion multiple; no implica calidad equivalente en generacion abierta o tareas fuera de los benchmarks evaluados.
- Depende de la plantilla de chat y el procesador del modelo base; cambios en esos componentes pueden degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/xiaorui638/VERVE-MiMo-7B-plain
- Checkpoint hermano (modo OPSV): https://huggingface.co/xiaorui638/VERVE-MiMo-7B-opsv
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-VL-7B-SFT-2508
- Paper: https://huggingface.co/papers/2612.00589
- Pagina del proyecto: https://sean-xr.github.io/verve_project/
- Codigo: https://github.com/ExplainableML/verve
