# tysirai/RAD-DINO

## Resumen

RAD-DINO es un codificador de imágenes de radiografía de tórax desarrollado originalmente por Microsoft Research y redistribuido en el Hub de Hugging Face por el usuario tysirai bajo el identificador `tysirai/RAD-DINO`. El modelo transforma una radiografía de tórax en un vector de características de 768 dimensiones (token de clase tras la última normalización de capa), pensado para servir como base de clasificadores mediante una sonda lineal. Se entrenó con el paradigma de autoaprendizaje DINOv2, sin etiquetas, sobre 882.775 radiografías de tórax procedentes de MIMIC-CXR, CheXpert, NIH ChestX-ray14, PadChest y BRAX.

El modelo resuelve el problema de obtener representaciones visuales útiles en el dominio médico sin depender de supervisión textual ni de anotaciones manuales, lo que facilita tareas posteriores como clasificación de patologías, recuperación de casos similares o agrupamiento no supervisado. Su relevancia actual radica en que reproduce con fidelidad exacta (diferencia 0.0e+00 en el conjunto de fidelidad) los pesos del modelo original `microsoft/rad-dino`, empaquetados en un formato propio de la librería `tysirai` y con un tamaño de repositorio de 0,3 GB y 86.580.480 parámetros.

La ficha se basa en los metadatos del Hub y en la model card proporcionada; no se dispone de información sobre benchmarks de rendimiento ni de detalles de entrenamiento más allá de los indicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con autoaprendizaje DINOv2; no se detalla el número de capas ni la dimensión de parche |
| Parametros totales | 86.580.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | MIT para los pesos; Apache-2.0 para el código; datos de entrenamiento con licencias mixtas |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un codificador de imágenes basado en Vision Transformer entrenado con el método DINOv2, un paradigma de autoaprendizaje que no requiere etiquetas ni pares imagen-texto. La entrada es una imagen RGB redimensionada por su lado corto a 518 píxeles con interpolación bicúbica de PIL, recortada centralmente a 518 x 518 y normalizada con media 0,5307 y desviación estándar 0,2583, siguiendo el procesador de imágenes del repositorio original. La salida es el token de clase tras la última normalización de capa, un vector de 768 valores que constituye el embedding de la imagen.

El entrenamiento se realizó sobre 882.775 radiografías de tórax procedentes de MIMIC-CXR, CheXpert, NIH ChestX-ray14 (las 112.120 imágenes, incluida la partición de test oficial), PadChest y BRAX. Al no emplearse etiquetas, no se aplicaron técnicas de RLHF ni DPO. La model card advierte explícitamente de que, al incluir la partición de test de NIH ChestX-ray14 en el preentrenamiento, las puntuaciones obtenidas sobre ese conjunto no son comparables con las de un codificador que nunca haya visto esas imágenes. La fidelidad respecto al modelo original `microsoft/rad-dino` (commit 110cbc18) es exacta: diferencia de 0,0e+00 en el conjunto de fidelidad, con tolerancia `atol` de 0,001 y `rtol` de 0 para la salida `features`.

## Capacidades

- Extracción de embeddings de imágenes de radiografía de tórax: devuelve un vector de 768 dimensiones por imagen.
- Clasificación de patologías mediante sonda lineal: el embedding del token de clase está pensado para alimentar un clasificador entrenado con pocas etiquetas (receta `probe/1`).
- Recuperación de imágenes similares y agrupamiento no supervisado a partir de la distancia entre embeddings.
- Procesamiento por lotes: la salida tiene forma `Tensor(B, F)`, donde B es el tamaño del lote y F el número de características.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües, al ser un codificador puramente visual.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio.

## Casos de uso

- Clasificación de hallazgos en radiografía de tórax: se extrae el embedding de 768 dimensiones de cada imagen y se entrena una sonda lineal sobre un conjunto etiquetado reducido, aprovechando que el codificador ya ha aprendido representaciones del dominio sin supervisión.
- Sistemas de ayuda al diagnóstico en investigación: el vector de características puede alimentar clasificadores multi-etiqueta para patologías como neumonía, derrame pleural o cardiomegalia, siempre en contexto de investigación y nunca como uso clínico.
- Recuperación de casos similares: indexando los embeddings de un archivo hospitalario se pueden recuperar radiografías con patrones visuales parecidos para revisión por parte de radiólogos.
- Agrupamiento no supervisado de estudios: los embeddings permiten descubrir subgrupos de imágenes con características comunes sin necesidad de etiquetas, útil para curación de datasets.
- Preprocesamiento para pipelines de visión médica: el codificador actúa como extractor de características congelado en arquitecturas posteriores, reduciendo el coste de entrenamiento frente a entrenar desde cero.
- Evaluación de sesgo y cobertura de datasets: al comparar la distribución de embeddings entre subconjuntos (por ejemplo, distintas fuentes como MIMIC-CXR y PadChest) se pueden detectar dominios con representaciones atípicas.
- Filtrado y control de calidad de imágenes: embeddings atípicos pueden señalar radiografías mal etiquetadas, corruptas o fuera de dominio antes de incorporarlas a un conjunto de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como AUC, precisión o exactitud sobre los conjuntos de evaluación de MIMIC-CXR, CheXpert o NIH ChestX-ray14, y advierte de que cualquier puntuación sobre la partición de test de NIH ChestX-ray14 estaría contaminada por la inclusión de esas imágenes en el preentrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 86,6 millones de parámetros en precisión de 32 bits los pesos ocupan aproximadamente 0,35 GB, y en float16 aproximadamente 0,17 GB, a lo que hay que sumar la memoria de activaciones para imágenes de 518 x 518.
- GPU recomendadas: no disponible; por el tamaño del modelo cabe en GPUs de consumo, aunque la resolución de entrada de 518 x 518 eleva el coste de activaciones respecto a modelos de entrada de 224 x 224.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con al menos 4-6 GB de VRAM en float16, aunque no se han publicado mediciones concretas.
- Opciones de despliegue: la model card propone la librería `tysirai` con `tysirai.load("hf://tysirai/RAD-DINO@v2")`; los pesos son safetensors y son compatibles con el modelo original `microsoft/rad-dino` de transformers (`AutoModel` y `AutoImageProcessor`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un codificador de visión y no un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RAD-DINO | 86.580.480 | Imagen 518 x 518, salida de 768 dimensiones | No disponible; fidelidad exacta frente a microsoft/rad-dino | MIT (pesos), Apache-2.0 (código) | Hugging Face, librería tysirai |
| microsoft/rad-dino | No disponible en la informacion proporcionada | Imagen 518 x 518, salida de 768 dimensiones | No disponible | Uso exclusivo en investigación según su README | Hugging Face, transformers |
| Otros codificadores de radiografía de tórax (por ejemplo, basados en CLIP médico) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo original de Microsoft, del que este repositorio es una redistribución con pesos sin cambios y licencia MIT. No se dispone de datos para comparar con otros codificadores médicos.

## Limitaciones y advertencias

- Uso clínico prohibido: la model card indica que RAD-DINO se comparte solo para fines de investigación y no para uso clínico.
- Contaminación del conjunto de test: NIH ChestX-ray14 se incluyó completo en el preentrenamiento, incluida su partición de test oficial, por lo que las métricas sobre ese conjunto están sesgadas al alza.
- Licencia de datos mixta: aunque los pesos son MIT y el código Apache-2.0, los datos de entrenamiento tienen licencias mixtas, lo que puede afectar a la redistribución o al uso comercial derivado.
- Sesgos desconocidos: no se documentan análisis de sesgo por sexo, edad, etnia ni por dispositivo de adquisición, a pesar de que el modelo se entrenó con datos de varias instituciones.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero los clasificadores construidos sobre los embeddings pueden producir falsos positivos y falsos negativos; no se han publicado tasas de error.
- Limitaciones de entrada: el modelo espera imágenes RGB normalizadas con media 0,5307 y desviación estándar 0,2583 y recorte central a 518 x 518; desviarse de ese preprocesamiento degrada la calidad de los embeddings.
- Dependencia de la librería `tysirai`: el ejemplo de uso de la model card emplea una librería propia del publicador; para usar transformers hay que recurrir al modelo original `microsoft/rad-dino`.
- Sin información de cuantización ni de rendimiento en producción: no hay datos publicados sobre latencia, throughput ni comportamiento en GPUs concretas.
- Repositorio con muy poca tracción: 36 descargas y 0 likes en el momento de la consulta, sin señales de mantenimiento más allá de la actualización de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tysirai/RAD-DINO
- Modelo original de Microsoft: https://huggingface.co/microsoft/rad-dino
- Pesos originales: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Artículo: Perez-Garcia et al., "Exploring scalable medical image encoders beyond text supervision", Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
- Conjunto de datos NIH ChestX-ray14 en el Hub: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
