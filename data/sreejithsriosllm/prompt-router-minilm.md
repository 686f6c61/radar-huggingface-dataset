# sreejithsriosllm/prompt-router-minilm

## Resumen

Prompt Router (MiniLM, 22M) es un clasificador de texto pequeno desarrollado por el usuario sreejithsriosllm que decide a que nivel de computo debe enrutarse un prompt: modelo en dispositivo (Apple on-device, 4K de contexto), Private Cloud Compute (32K de contexto, con razonamiento) o un modelo frontier en la nube. El modelo resuelve el problema de enrutamiento de coste-calidad en aplicaciones que combinan inferencia local y remota, decidiendo dinamicamente que tier es suficiente para cada peticion.

Tecnicamente es un fine-tuning de sentence-transformers/all-MiniLM-L6-v2 (un transformer BERT de 22,7 millones de parametros) sobre 15.998 prompts de primer turno extraidos de WildChat-1M y Dolly-15k, con etiquetas suaves generadas por Qwen3-4B-Instruct-2507 leyendo una rubrica de enrutamiento. El modelo lee la entrada en formato `len {bucket} | {prompt}`, truncada a 128 tokens, y produce una distribucion de probabilidad sobre tres etiquetas.

Su relevancia actual radica en que es un componente de infraestructura para arquitecturas de inferencia hibrida (local + nube), con artefactos listos para produccion en ONNX (incluida variante INT8) y CoreML (iOS 17+), lo que permite ejecutarlo en el propio telefono con latencia minima. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (MiniLM-L6, 6 capas) para clasificacion de texto |
| Parametros totales | 22.714.371 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (entrada truncada) |
| Tipos de cuantizacion | INT8 (variante ONNX y CoreML); safetensors en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (router.onnx, router_int8.onnx), CoreML (.mlpackage, incl. INT8) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de sentence-transformers/all-MiniLM-L6-v2, un transformer BERT de 6 capas y 22,7 millones de parametros, adaptado como clasificador de tres clases (on_device, pcc, frontier). La entrada se construye como `len {bucket} | {prompt}`, donde el bucket refleja el recuento de palabras del prompt (xs <8, s <30, m <120, l <500, xl <2000, xxl) y la secuencia completa se trunca a 128 tokens. La salida es una distribucion softmax sobre las tres etiquetas.

El entrenamiento uso 15.998 prompts de primer turno de WildChat-1M (ODC-BY) y Dolly-15k (CC BY-SA 3.0). Las etiquetas son suaves: se obtuvieron haciendo que Qwen3-4B-Instruct-2507 leyera una rubrica de enrutamiento y devolviera las probabilidades de A/B/C como siguiente token. El estudiante se entreno con entropia cruzada sobre esas etiquetas suaves durante 4 epocas. La innovacion practica es la regla de decision con umbrales calibrados (frontier si p[frontier] >= 0.075; pcc si la suma pcc+frontier >= 0.600; en otro caso on_device), ajustados para que como maximo el 8% de los prompts de validacion se enruten a un tier mas debil que el elegido por el profesor, al minimo coste relativo (on_device 0.0, pcc 1.0, frontier 6.0).

## Capacidades

- Clasificacion de prompts en tres categorias de enrutamiento: on_device, pcc y frontier.
- Estimacion implicita de dificultad mediante la incorporacion del bucket de longitud en la entrada.
- Ejecucion en dispositivo: artefactos CoreML para iOS 17+ (entradas fijas 1x128 int32, salida `probs`) y ONNX Runtime para Android, servidor y web.
- Inferencia de baja latencia gracias al tamano reducido (22M de parametros) y a las variantes INT8.
- Integracion con Transformers mediante `pipeline("text-classification", ...)`.
- Salida de probabilidades calibradas que permite aplicar umbrales personalizados segun coste y calidad.
- No soporta tool calling, agentes, vision ni audio: es exclusivamente un clasificador de enrutamiento.

## Casos de uso

- Enrutamiento en asistentes moviles con inferencia hibrida: la app ejecuta primero reglas deterministas (privacidad, modo offline, cuota de PCC, longitud de contexto) y despues este modelo decide si la peticion puede resolverse en el modelo on-device, requiere Private Cloud Compute o necesita un modelo frontier. Es adecuado por su tamano minimo y sus artefactos CoreML/ONNX listos para el telefono.
- Control de costes en productos con cuota de nube: aplicando la regla de decision con umbrales, el modelo reduce el coste al 8,3% respecto a enviar siempre al tier frontier, manteniendo una tasa de infra-enrutamiento del 8%.
- Clasificacion previa en pipelines de servidor: la variante ONNX permite filtrar peticiones antes de llamar a APIs de modelos caros, con una latencia despreciable frente a la inferencia del modelo grande.
- Enrutamiento en aplicaciones web con WebAssembly/ONNX Runtime: el modelo puede ejecutarse en el navegador para decidir si la consulta se resuelve localmente o se envia al backend.
- Segmentacion de trafico por dificultad para monitorizacion: las probabilidades de salida permiten etiquetar lotes de prompts por dificultad estimada y analizar la distribucion de carga entre tiers.
- Base para routers personalizados: al ser un fine-tuning pequeno con licencia Apache 2.0, sirve como punto de partida para reentrenar con etiquetas propias (por ejemplo, ejecutando prompts en cada tier y calificando las respuestas), adaptando los umbrales al coste real de cada despliegue.

## Benchmarks y rendimiento

Resultados en el conjunto de validacion retenido (1.620 prompts), segun la model card:

| Metrica | Valor |
|---|---|
| Concordancia con el profesor (argmax) | 84,6% |
| Concordancia con el profesor (con umbrales) | 84,0% |
| Infra-enrutamiento (tier mas debil que el profesor) | 8,0% |
| Sobre-enrutamiento (tier mas fuerte que el profesor) | 8,0% |
| Coste frente a siempre-frontier | 8,3% |
| Conjunto de sanity check etiquetado a mano (32 prompts) | 62,5% |

Distribucion de enrutamiento: on_device 50%, pcc 50%, frontier 0%.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un generador sino un clasificador de enrutamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (22,7M de parametros, ~91 MB en fp32); aproximadamente 23 MB en INT8.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en telefonos moviles: los artefactos CoreML estan disenados para iOS 17+ y los ONNX para Android y web.
- Opciones de despliegue: Transformers (`pipeline("text-classification")`), ONNX Runtime (Android, servidor, web), CoreML (iOS 17+), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles.
- Latencia y throughput: no se han publicado mediciones concretas en la informacion disponible; por el tamano del modelo y las variantes INT8, se espera latencia de milisegundos en dispositivo, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de enrutamiento de prompts en la documentacion proporcionada. Como referencia del modelo base, all-MiniLM-L6-v2 es un encoder de 22,7M de parametros con contexto de 256 tokens y licencia Apache 2.0; este fine-tuning reduce la entrada a 128 tokens y anade una cabeza de clasificacion de tres clases. No se han encontrado alternativas especificas de routers de prompts con las que comparar parametros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| prompt-router-minilm | 22,7M | 128 tokens | Clasificacion de enrutamiento (3 clases) | Apache 2.0 |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7M | 256 tokens | Embeddings de frases | Apache 2.0 |
| Alternativas de enrutamiento | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las etiquetas provienen de la opinion de un juez LLM (Qwen3-4B) sobre la dificultad del prompt, no de la calidad medida de las respuestas en los modelos de Apple. El propio autor recomienda reetiquetar con prompts propios ejecutados en cada tier y calificando las respuestas.
- Solo ingles: los prompts de WildChat reflejan usuarios de chatbots de 2023-2024 y no necesariamente a los usuarios de una aplicacion concreta.
- Como todo router aprendido, puede ser manipulado por texto adversarial en el prompt; es necesario aplicar presupuestos por usuario.
- La concordancia con el profesor es del 84,6% (argmax) y baja al 62,5% en un conjunto de sanity check etiquetado a mano de solo 32 prompts, lo que sugiere margen de mejora en la calibracion.
- Los umbrales de decision estan calibrados para costes relativos concretos (on_device 0.0, pcc 1.0, frontier 6.0); deben ajustarse al coste y calidad reales de cada despliegue.
- La entrada se trunca a 128 tokens, por lo que prompts muy largos pierden informacion mas alla de ese limite (el bucket de longitud mitiga parcialmente este efecto).
- No es un modelo generativo: no produce respuestas, solo etiquetas de enrutamiento, y no soporta tool calling, agentes, vision ni audio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento tienen sus propias condiciones (ODC-BY y CC BY-SA 3.0) que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sreejithsriosllm/prompt-router-minilm
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset de etiquetas: https://huggingface.co/datasets/sreejithsriosllm/prompt-router-labels
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Modelo profesor Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
