# phumiii/catscan-pet-reid-dinov2-small

## Resumen

CatScan pet re-identification (DINOv2-small, fine-tuned, run 3) es un modelo de extraccion de caracteristicas de imagen derivado de `facebook/dinov2-small` y ajustado por el usuario phumiii para una tarea concreta: determinar si dos fotografias muestran la misma mascota (perro o gato). El modelo produce un embedding de 384 dimensiones a partir del `pooler_output`, que se normaliza L2 y se compara mediante similitud coseno para decidir si dos imagenes corresponden al mismo animal.

El ajuste se aplica sobre los dos ultimos bloques del transformer ViT de DINOv2, entrenados con una combinacion de ArcFace y anchor loss sobre datos de re-identificacion de perros. El modelo se distribuye en formato ONNX (fp32 y fp16) para su uso con transformers.js, lo que permite ejecutar la inferencia en el navegador o en entornos JavaScript sin backend Python. Su relevancia practica reside en habilitar funcionalidades de reencuentro de mascotas perdidas en aplicaciones web ligeras, con un modelo de apenas 0,1 GB de repositorio y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2-small, ajuste fino de los 2 ultimos bloques |
| Parametros totales | no disponible (repo de 0,1 GB; el modelo base DINOv2-small ronda 22 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, resolucion no especificada) |
| Tipos de cuantizacion | fp32 y fp16 (archivos ONNX); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` fp32, `onnx/model_fp16.onnx` fp16) para transformers.js |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small`, un Vision Transformer auto-supervisado de Meta, y ajusta unicamente los dos ultimos bloques del backbone. La cabeza de entrenamiento combina ArcFace (margen angular para separar identidades) con anchor loss, una configuracion habitual en tareas de verificacion y re-identificacion de individuos. El embedding utilizable es el `pooler_output` de 384 numeros, que debe normalizarse L2 antes de calcular la similitud coseno entre dos imagenes.

Los datos de entrenamiento proceden de dos conjuntos publicos con licencia CC BY 4.0: DogFaceNet (Mougeot et al., PRICAI 2019) y Sibetan (Dias Ribeiro Neto et al., Ecological Informatics, 2025), ambos orientados a verificacion y re-identificacion de perros. No se usaron fotos de usuarios para el entrenamiento; la evaluacion se realizo sobre un conjunto privado pequeno de publicaciones reales de mascotas perdidas y encontradas, solo como test. El modelo se exporta a ONNX en fp32 y fp16 para su ejecucion con transformers.js.

## Capacidades

- Extraccion de embeddings de imagen de 384 dimensiones (`pooler_output`), normalizables L2.
- Verificacion de identidad entre dos imagenes mediante similitud coseno.
- Re-identificacion de perros (entrenado especificamente para perros); los tags declaran tambien gatos, aunque el entrenamiento descrito se centra en perros.
- Ejecucion en navegador o en JavaScript mediante transformers.js y ONNX.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision generativa, audio ni capacidades multilingues.

## Casos de uso

- Reencuentro de mascotas perdidas en aplicaciones web: el modelo genera un embedding de la foto de un animal encontrado y lo compara por similitud coseno con los embeddings de mascotas reportadas como perdidas, priorizando candidatos para revision humana.
- Clasificacion de avisos en un tablon comunitario: al subir una foto, el sistema calcula el embedding y agrupa automaticamente avisos de "perdido" y "encontrado" que probablemente correspondan al mismo animal.
- Inferencia en el cliente con transformers.js: al distribuirse en ONNX fp16, la comparacion de embeddings puede ejecutarse en el navegador, reduciendo el envio de fotos a un servidor y los costes de backend.
- Filtrado previo en refugios y protectoras: al ingresar un animal, se compara su embedding con los registros historicos para detectar reingresos de animales ya fichados.
- Moderacion y deduplicacion de imagenes de mascotas: deteccion de publicaciones duplicadas del mismo animal en una plataforma mediante umbral de similitud coseno.
- Prototipado rapido de sistemas de re-identificacion: al ser un ajuste ligero de DINOv2-small con licencia Apache-2.0, sirve como linea base reproducible antes de invertir en modelos mayores o datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que la evaluacion se realizo sobre un conjunto privado pequeno de publicaciones reales de mascotas perdidas y encontradas, sin cifras publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; el repositorio completo ocupa 0,1 GB y el modelo base DINOv2-small ronda 22 M de parametros, por lo que la inferencia cabe holgadamente en menos de 1 GB en fp32 y aun menos en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU para cargas por lotes pequenas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU; el formato ONNX fp16 esta pensado para ejecucion ligera en navegador.
- Opciones de despliegue: transformers.js (via ONNX Runtime Web) es el entorno previsto; tambien puede ejecutarse con ONNX Runtime en Python/C++ o convertirse a otros formatos, aunque no se documentan recetas oficiales.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phumiii/catscan-pet-reid-dinov2-small | no disponible (base DINOv2-small ~22 M) | imagen (resolucion no especificada) | Re-identificacion de mascotas (embedding 384-d) | Apache-2.0 | Hugging Face, ONNX para transformers.js |
| facebook/dinov2-small | ~22 M | imagen | Extraccion de caracteristicas generica | Apache-2.0 | Hugging Face, ampliamente soportado |
| Modelos de re-identificacion de perros basados en DogFaceNet | no disponible | imagen | Verificacion/re-identificacion de perros | no disponible | Repositorios academicos |

El modelo de CatScan se diferencia de DINOv2-small generico por el ajuste especifico con ArcFace y anchor loss sobre datos de perros, lo que deberia mejorar la separacion de identidades individuales frente al embedding generico. Frente a propuestas academicas como DogFaceNet, ofrece un artefacto listo para produccion web en ONNX y licencia Apache-2.0, aunque con evaluacion publica limitada.

## Limitaciones y advertencias

- Evaluado sobre muy pocos animales; las puntuaciones son similitudes, no prueba de identidad, y la model card recomienda que una persona confirme siempre cualquier coincidencia.
- Sesgo hacia perros: el entrenamiento descrito usa exclusivamente datasets de perros (DogFaceNet y Sibetan), por lo que el rendimiento en gatos, declarado en los tags, no esta respaldado por datos publicados.
- Riesgo de falsos positivos y negativos en similitud coseno: no se documenta umbral recomendado ni metricas de precision/recall.
- Sin datos de sesgo por raza, iluminacion, angulo o calidad de imagen; los datasets de origen incluyen camaras trampa y entornos no controlados, pero no se reporta su impacto.
- Los datos de entrenamiento son CC BY 4.0 y exigen atribucion; debe conservarse el credito a DogFaceNet y Sibetan en productos derivados.
- Licencia Apache-2.0 del modelo y del base DINOv2 permite uso comercial, pero no se ofrecen garantias ni soporte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad ni mantenimiento demostrado.
- No apto para tareas fuera de extraccion de caracteristicas de imagen; no genera texto ni ejecuta razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phumiii/catscan-pet-reid-dinov2-small
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Aplicacion CatScan: https://see-you-again-app.vercel.app
- Paper DogFaceNet (PRICAI 2019): G. Mougeot, D. Li, S. Jia, "A Deep Learning Approach for Dog Face Verification and Recognition"
- Paper Sibetan (Ecological Informatics, 2025): https://doi.org/10.1016/j.ecoinf.2025.103547
