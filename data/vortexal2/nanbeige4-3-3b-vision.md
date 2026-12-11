# Vortexal2/Nanbeige4.3-3B-Vision

## Resumen

Nanbeige4.3-3B-Vision es un adaptador multimodal que dota de capacidad visual al modelo de lenguaje Nanbeige4.3-3B sin modificar sus pesos. Lo desarrolla Vortexal2 y se publica bajo licencia Apache 2.0. La propuesta es economicamente interesante: en lugar de reentrenar o sustituir el modelo base, se acopla un codificador visual SigLIP 2 (so400m-patch16-naflex) mediante un conector de solo 23,6 millones de parametros, entrenado sobre el dataset FineVision. El resultado son 4.590.819.232 parametros totales en formato safetensors, con pesos tambien en GGUF para su uso directo en llama.cpp.

El modelo resuelve el problema de anadir percepcion visual a un LLM pequeno con un coste de entrenamiento minimo (una sola noche de entrenamiento del conector, segun el autor). Es relevante para quienes despliegan en local o en hardware modesto: la version cuantizada Q4_K_M ocupa 2,8 GB y el proyector visual otros 0,8 GB, lo que permite inferencia multimodal en GPU de consumo. La ventana de contexto practica recomendada en los ejemplos es de 16.384 tokens.

La contrapartida es que se trata de una preview: el propio autor advierte que el modelo capta la idea general de la imagen pero falla en detalles, cuenta mal, lee poco texto y puede inventar o repetirse en descripciones largas. En su evaluacion de 180 preguntas retenidas obtiene un 30,6 % de acierto estricto, frente al 0 % del modelo base sin imagen, una cifra modesta que refleja el caracter experimental del lanzamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (Nanbeige4.3-3B) + codificador visual SigLIP 2 (so400m-patch16-naflex) + conector de 23,6 M de parametros |
| Parametros totales | 4.590.819.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en los ejemplos de despliegue (llama.cpp); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q6_K, Q8_0; proyector visual en F16 y F32; safetensors en bfloat16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es un ensamblaje de tres piezas: el LLM Nanbeige4.3-3B congelado bit a bit, el codificador visual SigLIP 2 so400m-patch16-naflex y un conector de 23,6 millones de parametros que proyecta las representaciones visuales al espacio del modelo de lenguaje. Solo se entreno el conector, por lo que el comportamiento de texto, el uso de herramientas y el modo de razonamiento (etiquetas think) son identicos a los del modelo base. Las imagenes se tokenizan en 64-256 tokens visuales y se admiten formas arbitrarias de hasta aproximadamente 512 x 512 pixeles.

El entrenamiento uso el dataset HuggingFaceM4/FineVision y se documento en 1.000 pasos, con mejoras sostenidas hasta el final (14,4 % de acierto global a los 39 pasos, 19,4 % a los 500, 25,6 % a los 750 y 30,6 % a los 1.000). El autor senala que las puntuaciones seguian subiendo al detener el entrenamiento. Una innovacion tecnica destacable es que la implementacion de `generate` en transformers incorpora un bucle propio con cache KV que separa los dos pasos del modelo base por sus capas, porque la cache integrada del modelo original mezcla ambas pasadas y corrompe la decodificacion con cache. En llama.cpp se recomienda desactivar el modo de razonamiento (`enable_thinking: false`) durante el uso con imagenes, ya que el conector se entreno y evaluo en esa configuracion.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Nanbeige4.3-3B, sin cambios.
- Comprension de imagenes: descripcion de escenas y objetos principales, con soporte de una imagen por mensaje.
- Preguntas y respuestas visuales basicas (VQA) sobre fotos de uso cotidiano.
- Lectura de texto en imagenes (TextVQA), con rendimiento limitado segun los resultados publicados.
- Conteo de objetos (TallyQA), con errores frecuentes en escenarios con varios elementos.
- Uso de herramientas y function calling, heredado intacto del modelo base.
- Modo de razonamiento con etiquetas think, disponible pero no probado con imagenes.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Clasificacion y etiquetado asistido de imagenes en catalogos: el modelo puede describir el objeto o escena principal de una foto para generar metadatos preliminares, con revision humana dado su caracter de preview.
- Moderacion de contenido visual en flujos de bajo riesgo: como primera pasada para detectar la tematica general de una imagen antes de un modelo mas capable, aprovechando su bajo coste de despliegue en 2,8 GB.
- Prototipado de asistentes multimodales en local: con llama.cpp y el fichero Q4_K_M mas el proyector F16 se puede montar un servidor compatible con la API de OpenAI en una GPU de consumo y validar la experiencia de usuario.
- Extraccion de informacion de fotos de producto: preguntas dirigidas del tipo "que objeto aparece" o "de que color es" para poblar fichas simples, aceptando la tasa de error documentada.
- Educacion y accesibilidad: descripcion breve de imagenes para lectores de pantalla en entornos controlados, siempre con supervision por las limitaciones de detalle y el riesgo de invencion.
- Investigacion sobre adaptadores visuales eficientes: el modelo sirve como referencia reproducible de como un conector de 23,6 M de parametros transforma un LLM de 3B en multimodal, con curvas de entrenamiento publicadas.
- Integracion en pipelines de agentes: al conservar el tool calling del modelo base, puede encadenarse con herramientas externas en tareas donde la imagen sea un dato de entrada adicional.

## Benchmarks y rendimiento

Evaluacion del autor sobre 180 preguntas retenidas (60 de VQAv2, 60 de TextVQA y 60 de TallyQA), decodificacion greedy, Q8_0 con vision F16 en llama.cpp. La coincidencia es estricta tras normalizar mayusculas, puntuacion y articulos.

| Modelo | VQAv2 | TextVQA | TallyQA | Global |
|---|---|---|---|---|
| Nanbeige4.3-3B sin imagen | 0 % | 0 % | 0 % | 0 % |
| Este modelo, 39 pasos | 23,3 % | 6,7 % | 13,3 % | 14,4 % |
| Este modelo, 500 pasos | 35,0 % | 10,0 % | 13,3 % | 19,4 % |
| Este modelo, 750 pasos | 38,3 % | 6,7 % | 31,7 % | 25,6 % |
| Este modelo, 1.000 pasos (release) | 41,7 % | 13,3 % | 36,7 % | 30,6 % |

El autor indica que modelos de vision de este tamano disenados especificamente obtienen puntuaciones muy superiores. No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 3,6 GB con Q4_K_M (2,8 GB) mas proyector F16 (0,8 GB); unos 4,5 GB con Q6_K; unos 5,2 GB con Q8_0; aproximadamente 9,2 GB en safetensors bfloat16.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para cuantizaciones GGUF; A100 o H100 para despliegues en bfloat16 con mayor concurrencia.
- Cabe en GPU de consumo: si, por ejemplo RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 y superiores; el autor midio unos 0,3 s por imagen y respuesta corta con Q8_0 y vision F16 en una NVIDIA DGX Spark.
- Opciones de despliegue: llama.cpp (llama-server, probado con el build e571a69 del 10 de diciembre de 2026), transformers 5.24 con `trust_remote_code=True`, y servidores compatibles con la API de OpenAI a traves de llama-server. Soporte en vLLM, TGI u Ollama no disponible.
- Throughput y latencia: no se han publicado cifras de tokens por segundo; solo el dato de 0,3 s por imagen y respuesta corta en el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Vision | 4,59 B (3B LLM + 0,4B vision + conector) | 16.384 en ejemplos | Si, SigLIP 2 | Apache 2.0 | Hugging Face, GGUF |
| Nanbeige4.3-3B (base) | ~3 B | no disponible | No | Apache 2.0 | Hugging Face |
| Modelos VLM de ~3-4B especializados | no disponible | no disponible | Si | no disponible | no disponible |

El autor afirma que los modelos de vision de este tamano disenados especificamente superan ampliamente sus resultados, pero no se proporcionan nombres ni cifras concretas en la informacion disponible. La comparacion mas solida es contra el propio modelo base: sin imagen obtiene 0 % en las 180 preguntas y con el adaptador alcanza el 30,6 %.

## Limitaciones y advertencias

- Version preview: el autor advierte que capta la idea general pero falla en detalles, omite elementos, cuenta mal y lee poco texto.
- En descripciones largas puede inventar detalles o repetirse; riesgo de alucinacion relevante.
- Rendimiento bajo en lectura de texto en imagenes (13,3 % en TextVQA) y en conteo (36,7 % en TallyQA).
- Una sola imagen por mensaje funciona mejor; es la configuracion de entrenamiento.
- El modo de razonamiento (etiquetas think) no se ha probado con imagenes; se recomienda desactivarlo.
- Solo declara soporte de ingles; el comportamiento en castellano no esta documentado.
- El conector se entreno solo 1.000 pasos y las metricas seguian mejorando al detenerse, por lo que el techo del modelo no esta alcanzado.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental y la baja precision desaconsejan su uso en produccion sin evaluacion propia y supervision humana.
- Requiere `trust_remote_code=True` en transformers por el codigo personalizado del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vortexal2/Nanbeige4.3-3B-Vision
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficiales del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Codificador visual SigLIP 2: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceM4/FineVision
