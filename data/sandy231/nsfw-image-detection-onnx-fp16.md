# Sandy231/nsfw-image-detection-onnx-fp16

## Resumen

`Sandy231/nsfw-image-detection-onnx-fp16` es una conversion a formato ONNX en precision fp16 del clasificador de imagenes `Falconsai/nsfw_image_detection`, un Vision Transformer (ViT) de tipo base entrenado para distinguir entre contenido seguro (`normal`) y contenido para adultos (`nsfw`). El autor de la conversion es el usuario Sandy231, que no tiene vinculacion con Falconsai, el desarrollador original del modelo. La relevancia del artefacto no esta en el modelo en si, sino en el empaquetado: pesos en fp16 y grafo ONNX pensados para ejecutarse en el navegador mediante ONNX Runtime Web con WebGPU, lo que permite filtrado de seguridad completamente en el dispositivo.

El caso de uso declarado es el Sovereign Browser, que lo emplea como capa de seguridad local: cada imagen generada en el navegador se clasifica antes de mostrarse al usuario. El repositorio ocupa 0,2 GB, la licencia es Apache-2.0 (heredada del original) y el modelo base reporta una exactitud de evaluacion de 0,980375 sobre datos propios del desarrollador original. No es un modelo generativo ni un LLM: es un clasificador binario de imagenes de 224x224 pixeles.

La ficha se centra en lo que realmente aporta este artefacto: una alternativa desplegable en cliente, sin servidor, para moderacion visual, con las limitaciones propias de un clasificador binario y de una conversion no re-evaluada por su autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) base, clasificacion de imagenes |
| Parametros totales | no disponible (el modelo base ViT base ronda los 86 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224 x 224 x 3) |
| Tipos de cuantizacion | fp16 (pesos); entradas y salidas en fp32 |
| Idiomas soportados | no aplica (clasificacion visual, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp16) |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Entrada | `pixel_values`, float32, [batch, 3, 224, 224] |
| Preprocesado | redimensionar a 224 x 224 bilineal, escalar a [0, 1], normalizar con media 0,5 y desviacion 0,5 por canal |
| Salida | `logits`, float32, [batch, 2]; etiqueta 0 = `normal`, 1 = `nsfw` |
| Revision del modelo base | `96cb0d0342c7afb80cab76ecc58b265fa44da256` |
| Tamano del repositorio | 0,2 GB |
| Integridad | fichero `SHA256SUMS` con el hash SHA-256 de cada archivo |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Vision Transformer de tipo base, el mismo del modelo `Falconsai/nsfw_image_detection`. La imagen se divide en parches, se proyecta a una secuencia de embeddings y se procesa con bloques de atencion multi-cabeza; la cabeza de clasificacion produce dos logits (`normal` y `nsfw`). La conversion de Sandy231 no modifica la arquitectura: solo cambia el formato (PyTorch a ONNX) y la precision de los pesos (fp32 a fp16), manteniendo entradas y salidas en fp32. Segun la model card, los cambios son exclusivamente de formato y precision.

No se dispone de informacion detallada sobre el dataset de entrenamiento original mas alla de lo que declara la model card del modelo base: unos 80.000 imagenes en el conjunto de entrenamiento, de origen propietario, y una exactitud de evaluacion de 0,980375 sobre datos de evaluacion propios del desarrollador. No se especifica el numero de tokens (no aplica), la composicion exacta del dataset ni si hubo etapas de ajuste fino adicionales. La conversion tampoco ha sido re-evaluada por su autor: la unica verificacion publicada es que, sobre entradas sinteticas fijas, la probabilidad `nsfw` de esta conversion difiere de la del modelo PyTorch en fp32 como maximo 6,1e-6, lo que confirma la fidelidad numerica de la conversion pero no su exactitud real.

## Capacidades

- Clasificacion binaria de imagenes en dos clases: `normal` y `nsfw`.
- Deteccion de contenido para adultos en imagenes de 224 x 224 pixeles.
- Inferencia en el navegador mediante ONNX Runtime Web con WebGPU, sin envio de datos a un servidor.
- Ejecucion en dispositivo (on-device), adecuada para entornos con requisitos de privacidad.
- Integracion como capa de seguridad previa a la visualizacion de imagenes generadas localmente.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision descriptiva, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderacion en navegador para generacion de imagenes local: el Sovereign Browser clasifica cada imagen generada antes de mostrarla; si el modelo no puede ejecutarse, la imagen se rechaza, lo que convierte al clasificador en un punto de control obligatorio dentro del pipeline de visualizacion.
- Filtrado en aplicaciones web de editores de imagen o avatares: al ejecutarse en ONNX Runtime Web, permite validar subidas o generaciones en el propio cliente sin coste de servidor ni exposicion de imagenes a terceros.
- Herramientas de moderacion para comunidades pequenas: un foro o chat puede incorporar el modelo como primera barrera automatica antes de la revision humana, reduciendo el volumen de imagenes que llegan a los moderadores.
- Kioscos o aplicaciones de escritorio con requisitos de privacidad: el modelo puede empaquetarse en apps Electron o similares para filtrar contenido sin conexion, ya que no requiere llamadas a API externas.
- Pre-filtrado en pipelines de curacion de datasets: descartar imagenes potencialmente no aptas antes de un proceso de etiquetado manual, como paso de triaje barato y local.
- Control parental en navegadores o sistemas de escritorio: clasificacion de imagenes renderizadas o descargadas para bloquear contenido para adultos en entornos gestionados.
- Verificacion de integridad en despliegues: el fichero `SHA256SUMS` permite validar que los pesos desplegados no han sido alterados, util en entornos con requisitos de cadena de suministro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversion. La model card del modelo base reporta `eval_accuracy` de 0,980375 sobre datos de evaluacion propios del desarrollador original, pero no se aportan metricas desagregadas (precision, recall, F1 por clase) ni resultados sobre conjuntos publicos. La unica metrica verificable de la conversion es la desviacion numerica maxima respecto a PyTorch fp32: 6,1e-6 en la probabilidad `nsfw` sobre entradas sinteticas fijas.

| Metrica | Valor | Fuente |
|---|---|---|
| Exactitud de evaluacion (modelo base) | 0,980375 | model card de Falconsai (datos propios, no verificables) |
| Desviacion maxima vs PyTorch fp32 | 6,1e-6 | model card de esta conversion (entradas sinteticas) |
| Precision / recall / F1 | no disponible | no publicado |
| Benchmarks en conjuntos publicos | no disponible | no publicado |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos fp16 y un ViT base, el modelo es muy ligero (del orden de decenas de MB de pesos), apto para ejecucion en navegador.
- GPU recomendadas: cualquier GPU con soporte de WebGPU en el navegador (integradas modernas incluidas); en servidor, GPUs de gama baja o incluso CPU son suficientes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo reciente, y tambien en CPU.
- Opciones de despliegue: ONNX Runtime Web (WebGPU) es el destino declarado; tambien puede ejecutarse con ONNX Runtime en servidor, en Python o en C++, y potencialmente con otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles. Al ser un clasificador pequeno ejecutado en cliente, la latencia esperada es baja, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sandy231/nsfw-image-detection-onnx-fp16 | no disponible (ViT base) | imagen 224 x 224 | Apache-2.0 | ONNX fp16 | Conversion para navegador; no re-evaluado |
| Falconsai/nsfw_image_detection | no disponible (ViT base) | imagen 224 x 224 | Apache-2.0 | PyTorch (safetensors) | Modelo original; exactitud reportada 0,980375 |
| Clasificadores NSFW basados en ResNet o CLIP | no disponible | variable | variable | variable | No se dispone de datos verificables en la informacion proporcionada |

La comparativa se limita al modelo original, del que esta conversion deriva directamente. No se dispone de datos de benchmarks comparables con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Un clasificador puede dejar pasar imagenes no seguras o marcar como no seguras imagenes seguras; es una capa de seguridad, no una garantia.
- La exactitud de 0,980375 procede de datos de evaluacion propios del desarrollador original y no ha sido verificada de forma independiente; la conversion no ha sido re-evaluada.
- El modelo solo distingue dos clases (`normal` y `nsfw`); no categoriza tipos de contenido ni distingue gravedad.
- Entrada fija de 224 x 224: el reescalado puede perder detalle en imagenes grandes o con contenido pequeno.
- No hay informacion sobre sesgos demograficos, culturales o de otro tipo en el modelo base ni en la conversion.
- Riesgo de falsos negativos en contenido sutil o estilizado (ilustraciones, anime, imagenes parcialmente censuradas), no cuantificado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el `NOTICE.txt`; la conversion no esta afiliada ni respaldada por Falconsai.
- El repositorio esta marcado como `not-for-all-anchored` (etiqueta `not-for-all-audiences`), lo que refleja la naturaleza del contenido que clasifica.
- Para produccion, conviene combinarlo con otras capas (filtrado de prompts, revision humana) y monitorizar la tasa de falsos positivos y negativos en el dominio concreto de uso.
- Al ejecutarse en cliente, el modelo puede ser eludido o desactivado por un usuario con control del entorno; el Sovereign Browser mitiga esto rechazando mostrar la imagen si la comprobacion no puede ejecutarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sandy231/nsfw-image-detection-onnx-fp16
- Modelo base: https://huggingface.co/Falconsai/nsfw_image_detection
- Revision del modelo base: `96cb0d0342c7afb80cab76ecc58b265fa44da256`
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
