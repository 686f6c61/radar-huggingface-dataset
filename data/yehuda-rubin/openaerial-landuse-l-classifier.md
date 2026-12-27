# Yehuda-Rubin/OpenAerial-LandUse-L-Classifier

## Resumen

OpenAerial-LandUse-L-Classifier es un modelo de clasificación de imágenes de teledetección desarrollado por Yehuda Rubin (OpenAerialAI) que asigna un parche RGB de satélite a una de diez categorías de uso del suelo definidas en el conjunto EuroSAT: AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River y SeaLake. Se distribuye como un checkpoint completo de `transformers` que combina un encoder DINOv2 congelado grande (aproximadamente 304 millones de parámetros totales) y una cabeza lineal de clasificación entrenada, junto con el procesador de imágenes, de modo que se puede usar directamente con el pipeline `image-classification` sin descargar el encoder por separado ni escribir código propio.

El modelo parte del encoder Yehuda-Rubin/OpenAerial-LandUse-L y resuelve una tarea acotada pero habitual en flujos de análisis geoespacial: etiquetar automáticamente recortes de 64 × 64 píxeles a 10 m por píxel (unos 640 × 640 m de terreno) procedentes de imagen Sentinel-2 en color real. Su relevancia práctica reside en que reporta un 98,06 % de precisión top-1 sobre el split de test por defecto de TorchGeo (5.295 aciertos de 5.400 imágenes) y en que, al estar empaquetado como modelo estándar de `transformers` bajo licencia Apache 2.0, se integra en pipelines existentes con una llamada a `pipeline()`.

Es un modelo de clasificación global de imagen, no de detección ni de segmentación: no produce cajas delimitadoras, máscaras de píxeles ni recuentos de objetos, y devuelve una única clase dominante por imagen. Está orientado a investigación y a prototipado, y su transferencia a nuevas geografías, sensores, estaciones o resoluciones no ha sido validada según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 (Vision Transformer) para clasificación de imagen (`Dinov2ForImageClassification`) con encoder congelado y cabeza lineal |
| Parametros totales | 304.389.130 (según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 224 × 224 píxeles tras preprocesado) |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos en safetensors sin versiones cuantizadas) |
| Idiomas soportados | No disponible (modelo de imagen; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`; tamaño del repositorio 1,2 GB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura estándar `Dinov2ForImageClassification` de `transformers`, que concatena el token CLS final y la media de los tokens de parche del encoder DINOv2 para formar un vector de 2.048 valores y lo pasa por una cabeza de clasificación. Sobre esa representación se entrenó una regresión logística multinomial, con las características divididas por 32 y esa constante plegada en los pesos del clasificador. El encoder se mantuvo congelado: sus parámetros son idénticos a los de la revisión `7bc9e5532999e681a7640817db889c465c32e5b8` del modelo base Yehuda-Rubin/OpenAerial-LandUse-L, y el checkpoint exportado incluye ya el procesador de imágenes.

El entrenamiento de la cabeza se realizó con el conjunto torchgeo/eurosat (EuroSAT_RGB). Según la model card, se ajustó primero sobre 16.200 imágenes de entrenamiento, se seleccionó la fuerza de regularización sobre 5.400 imágenes de validación y después se reentrenó sobre las 21.600 imágenes de entrenamiento y validación combinadas; el conjunto de test no se usó ni para el ajuste ni para la selección de hiperparámetros. No se indica en la información disponible el número de épocas, la tasa de aprendizaje ni si se emplearon técnicas de aumento de datos.

El preprocesado redimensiona la imagen RGB a 224 × 224 con interpolación bilineal, reescala a [0, 1] y aplica normalización ImageNet. La model card advierte explícitamente de que no se debe normalizar manualmente antes de usar el pipeline, y de que las métricas publicadas corresponden al clasificador sobre JPEG, por lo que no son directamente comparables con las del benchmark original del encoder, que usó bandas RGB de imagen multiespectral con normalización específica del conjunto, token CLS normalizado y otra sonda lineal.

## Capacidades

- Clasificación de imagen RGB de satélite en diez categorías de uso del suelo de EuroSAT (AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River, SeaLake).
- Predicción con puntuaciones ordenadas: el pipeline devuelve pares etiqueta-puntuación; `top_k=10` devuelve todas las categorías.
- Inferencia directa con `transformers` (`pipeline("image-classification")`), compatible con endpoints del Hub (`endpoints_compatible`).
- Procesador de imágenes incluido en el repositorio, sin necesidad de descarga separada del encoder.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador de imagen).
- Sin capacidades multilingües ni de generación de texto; no procesa lenguaje natural.
- No produce detección de objetos, cajas, máscaras de píxeles ni recuentos; una imagen recibe una única clase dominante.
- Diseñado para parches RGB de 64 × 64 píxeles a 10 m por píxel (aproximadamente 640 × 640 m), como los de EuroSAT_RGB.

## Casos de uso

- Etiquetado masivo de recortes Sentinel-2 en color real: pasar lotes de parches JPEG o PNG de 64 × 64 píxeles por el pipeline para asignar una clase de uso del suelo a cada recorte y construir inventarios rápidos de cobertura, aprovechando el 98,06 % de precisión top-1 reportado sobre el split de test de EuroSAT.
- Control de calidad de conjuntos de datos de teledetección: usar el modelo como etiquetador de referencia para detectar imágenes mal etiquetadas o anómalas en un corpus propio antes de entrenar otro modelo supervisado.
- Filtrado y enrutado de escenas: clasificar previamente parches candidatos para descartar agua (SeaLake, River) o separar zonas urbanas (Residential, Industrial) antes de aplicar etapas más costosas de segmentación o detección.
- Monitorización de cambios gruesos entre adquisiciones: ejecutar el clasificador sobre recortes de la misma zona en dos fechas y comparar la etiqueta dominante para señalar transiciones como Pasture a AnnualCrop o Forest a Residential, siempre que la transferencia temporal se valide en el caso concreto.
- Prototipado e investigación en teledetección: servir de línea base reproducible para comparar enfoques de clasificación de uso del suelo sobre EuroSAT, dado que el checkpoint es estándar de `transformers` y la licencia Apache 2.0 permite redistribución y modificación.
- Clasificación de teselas en pipelines de datos geoespaciales: integrar la llamada al pipeline en procesos batch que leen teselas de un almacén tipo COG o GeoTIFF, recortan parches de 640 × 640 m y registran la etiqueta y la puntuación por parche en una tabla de resultados.
- Análisis exploratorio de cobertura en cuadernos de investigación: para estudios preliminares donde no se requiere una segmentación fina, obtener la clase dominante de cada parche con un `top_k` y revisar las puntuaciones como indicador aproximado de confianza.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de la propia model card, medidos sobre el clasificador JPEG exportado con el split por defecto de TorchGeo:

| Dato | Imagenes de test | Correctas | Precision top-1 |
|---|---:|---:|---:|
| EuroSAT_RGB JPEG, split por defecto de TorchGeo | 5.400 | 5.295 | 98,06 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, F1 por clase o matrices de confusión desglosadas) en la información disponible, más allá de la remisión a `results.json` y a la matriz de confusión enlazados desde la model card. La model card advierte de que estos resultados no son directamente comparables con los del benchmark original del encoder.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,3 GB para pesos en fp32 (1,2 GB de repositorio), más memoria de activaciones para la imagen de entrada; no se han publicado mediciones específicas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para ejecución en fp32 o con menos memoria si se convierte el modelo a fp16 o bf16; tarjetas de gama alta como A100, H100 o RTX 4090 quedan holgadamente sobredimensionadas para un ViT de ~304 millones de parámetros en clasificación.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual con 2 GB o más de VRAM; también es viable en CPU para lotes pequeños, aunque sin cifras de latencia publicadas.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, servidores compatibles con endpoints del Hub, y exportación habitual del encoder a ONNX o TensorRT si se necesita optimizar inferencia; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI porque el modelo no es de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenAerial-LandUse-L-Classifier | DINOv2 con cabeza lineal | 304.389.130 | Imagen 224 × 224 tras preprocesado | 98,06 % top-1 en EuroSAT_RGB test | Apache 2.0 | Hub de Hugging Face, `transformers` |
| Yehuda-Rubin/OpenAerial-LandUse-L (modelo base) | DINOv2 | No disponible | Imagen | No disponible en la información proporcionada | No disponible | Hub de Hugging Face (modelo base del anterior) |
| Clasificadores de uso del suelo entrenados desde cero sobre EuroSAT | CNN pequeñas | No disponible | Parches RGB de 64 × 64 | No disponible en la información proporcionada | No disponible | Literatura de EuroSAT |

No se dispone en la información proporcionada de un benchmark conjunto con alternativas comparables, por lo que la comparación cuantitativa directa no está disponible. La model card advierte que sus métricas no son directamente comparables con las del benchmark original del encoder.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está entrenado y evaluado sobre EuroSAT_RGB; la transferencia a nuevas geografías, sensores, estaciones del año o resoluciones no ha sido establecida por el autor.
- Los splits de EuroSAT pueden contener localizaciones cercanas, por lo que las métricas pueden sobreestimar el rendimiento en datos verdaderamente independientes.
- No es un modelo de detección ni de segmentación: no devuelve cajas, máscaras de píxeles ni recuentos de objetos, y una escena mixta recibe una sola clase dominante.
- Escenas más grandes que un parche se redimensionan como una única imagen si se pasan completas; hay que recortarlas antes de clasificar.
- Las puntuaciones devueltas son valores softmax y pueden estar sobreconfiadas según la propia model card; conviene no interpretarlas como probabilidades calibradas.
- Entrada restringida a imagen RGB: no usar datos de radar ni valores multiespectrales en bruto.
- No se debe aplicar normalización manual antes de invocar el pipeline, porque el procesador incluido ya reescala y normaliza con estadísticas de ImageNet; hacerlo deja la entrada fuera de distribución.
- Riesgo de alucinación en sentido estricto no aplica por ser un clasificador, pero sí existe riesgo de asignar una clase errónea con confianza alta en imágenes fuera del dominio de entrenamiento.
- Uso previsto de investigación según el autor; cualquier despliegue en producción requiere validación propia sobre el dominio objetivo, sobre todo si se usa para decisiones sobre terreno o cobertura.
- La licencia Apache 2.0 permite uso comercial y modificación, pero se deben mantener los avisos de atribución que se indican en el archivo NOTICE, con créditos a DINOv2, UC Merced, EuroSAT y Copernicus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yehuda-Rubin/OpenAerial-LandUse-L-Classifier
- Modelo base: https://huggingface.co/Yehuda-Rubin/OpenAerial-LandUse-L
- Dataset EuroSAT (TorchGeo): https://huggingface.co/datasets/torchgeo/eurosat
- Splits de TorchGeo para EuroSAT: https://huggingface.co/datasets/torchgeo/eurosat/tree/1ce6f1bfb56db63fd91b6ecc466ea67f2509774c
- EuroSAT_RGB (Zenodo): https://doi.org/10.5281/zenodo.7711810
- Resultados y matriz de confusión: https://huggingface.co/Yehuda-Rubin/OpenAerial-LandUse-L-Classifier/blob/main/results.json
- Licencia: https://huggingface.co/Yehuda-Rubin/OpenAerial-LandUse-L-Classifier/blob/main/LICENSE
- Avisos de atribución: https://huggingface.co/Yehuda-Rubin/OpenAerial-LandUse-L-Classifier/blob/main/NOTICE
