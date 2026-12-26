# Yehuda-Rubin/OpenAerial-LandUse-L

## Resumen

OpenAerial-LandUse-L es la primera version de la serie OpenAerial, publicada por Yehuda-Rubin. Se trata de un codificador de imagenes derivado de DINOv2-Large y adaptado mediante LoRA a imagenes de teledeteccion con vista cenital (aerea y satelital) para tareas de uso del suelo. Convierte una imagen RGB de 224x224 en un vector de 1024 dimensiones mediante su token CLS.

El modelo no es un clasificador completo: no incluye cabeza de clasificacion lista para usar, sino que funciona como extractor de caracteristicas sobre el que hay que ajustar un clasificador lineal (o cualquier otra cabeza) con las clases propias de cada proyecto. Su utilidad principal es reducir el coste de entrenamiento en tareas de clasificacion de cobertura del suelo, ya que las caracteristicas congeladas son directamente linealmente separables en el benchmark utilizado.

La relevancia actual es acotada pero clara: expone una receta sencilla (LoRA de rango 8 sobre un backbone DINOv2-Large, 5 epocas sobre un conjunto pequeno de 1.260 imagenes) y reporta un 98,00% de precision en EuroSAT RGB con un sondeo lineal (linear probe) en caracteristicas congeladas. Sus metadatos indican 0 descargas y 0 likes en el momento de la publicacion, por lo que se trata de un lanzamiento muy reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (DINOv2-Large, facebook/dinov2-large) adaptado con LoRA |
| Parametros totales | 304.368.640 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen 224x224 px; dimension de embedding 1024) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-large` (revision `47b73eefe95e8d44ec3623f8890bd894b6ea2d6c`), un ViT de 304 millones de parametros preentrenado de forma autosupervisada por Meta AI con el objetivo DINOv2. Sobre ese backbone se aplico LoRA de rango 8 en las capas de atencion y MLP, entrenado durante 5 epocas sobre el split de entrenamiento de UC Merced Land Use (1.260 imagenes) y posteriormente fusionado (merged) en los pesos finales. No se indica ajuste con RLHF/DPO, algo esperable en un modelo de vision sin componente generativo.

Detalle tecnico importante: el codificador se entreno con las estadisticas de normalizacion de ImageNet (media `[0.485, 0.456, 0.406]`, desviacion `[0.229, 0.224, 0.225]`), tal como aparece en el ejemplo de uso. Sin embargo, el resultado reportado en EuroSAT se obtuvo estandarizando cada canal con las estadisticas del conjunto evaluado (`bandspec_zscore`). Esa discrepancia entre protocolo de entrenamiento y protocolo de evaluacion debe tenerse en cuenta al reproducir cifras. EuroSAT no se uso para entrenar el codificador, unicamente para evaluacion.

## Capacidades

- Extraccion de caracteristicas de imagenes RGB de vista cenital: devuelve un embedding de 1024 dimensiones por imagen (token CLS).
- Base para clasificacion de uso y cobertura del suelo mediante sondeo lineal o clasificadores ligeros entrenados sobre las caracteristicas congeladas.
- Recuperacion de imagenes por similitud (busqueda de vecinos mas cercanos en espacio de embeddings normalizados L2).
- Agrupamiento (clustering) no supervisado de escenas aereas y satelitales.
- Deteccion de cambios y comparacion entre escenas mediante distancia coseno entre embeddings.
- No dispone de cabeza de clasificacion incluida, ni de generacion de texto, ni de tool calling, ni de razonamiento multietapa.
- No soporta vision-lenguaje ni respuestas en lenguaje natural: su salida es un tensor de caracteristicas.
- Compatible con la libreria `transformers` (`Dinov2Model`) y marcado como `endpoints_compatible` en el Hub.

## Casos de uso

- Clasificacion de cobertura del suelo en produccion: congelar el codificador, extraer embeddings de las imagenes y entrenar una regresion logistica o un MLP pequeno con las clases del cliente (urbano, agricola, bosque, agua, etc.). Es adecuado porque el propio autor demuestra que un sondeo lineal alcanza el 98,00% en EuroSAT RGB.
- Catalogacion y etiquetado de archivos de imagenes aereas: generar embeddings de forma masiva y usar un indice vectorial (FAISS, pgvector) para permitir busquedas del tipo "encuentrame parcelas similares a esta". El coste de inferencia es una pasada de ViT por imagen, sin necesidad de reentrenamiento.
- Monitorizacion de cambios territoriales: calcular la distancia coseno entre el embedding de una misma zona en dos fechas y marcar como candidatas a inspeccion las zonas con deriva alta. La normalizacion L2 del token CLS facilita umbrales comparables entre escenas.
- Agrupamiento exploratorio de imagenes sin etiquetas: aplicar k-means o HDBSCAN sobre los embeddings para descubrir tipologias de uso del suelo en un conjunto no anotado, con posterior revision humana de los clusters.
- Preprocesado para pipelines de vision geoespacial: usar el encoder como extractor congelado dentro de un pipeline mayor (deteccion, segmentacion o regresion) para reducir el coste de entrenamiento frente a un backbone entrenado desde cero.
- Filtrado de calidad y deduplicacion de teselas: detectar imagenes duplicadas o casi duplicadas (por ejemplo, teselas solapadas o reenvios) comparando embeddings con un umbral de similitud coseno, lo que reduce el volumen antes de anotacion o almacenamiento.
- Prototipado rapido en investigacion: validar hipotesis de clasificacion sobre un conjunto nuevo en minutos, con solo ajustar un clasificador lineal, ya que el backbone no requiere reentrenamiento.

## Benchmarks y rendimiento

| Dataset | Protocolo | Precision (test) |
|---|---|---|
| EuroSAT RGB (10 clases, 5.400 imagenes de test) | geo-eval-harness 0.5.0, sondeo lineal sobre caracteristicas congeladas | 98,00% |

Detalles del protocolo reportados por el autor: split por defecto, redimensionado bilineal a 224 px, normalizacion `bandspec_zscore`, token CLS normalizado L2, valor de C elegido entre 40 candidatos sobre validacion y reajuste posterior sobre train y validacion. El autor indica que el resultado es autoinformado (self-reported) y que `results.csv` contiene la salida cruda del harness.

No se han publicado resultados de benchmarks adicionales en la informacion disponible (no hay cifras de UC Merced, AID, RESISC45 ni comparativas con otros backbones).

## Requisitos de hardware

- VRAM estimada para inferencia en float32: el modelo tiene 304 millones de parametros, lo que supone aproximadamente 1,2 GB de pesos en float32, mas activaciones de atencion. En float16/bfloat16 los pesos bajan a unos 0,6 GB.
- Cabe en tarjetas de consumo: una RTX 3090, RTX 4090, RTX 4080 o incluso una RTX 3060 de 12 GB pueden ejecutar inferencia por lotes de imagenes 224x224 sin cuantizacion. En GPUs de 8 GB es viable con lotes pequenos en float16.
- GPU recomendadas para procesamiento por lotes a gran escala (miles o millones de imagenes): A100 40/80 GB, H100 o L40S, donde el cuello de botella sera el ancho de banda de memoria y el numero de lotes concurrentes.
- Opciones de despliegue: `transformers` con `Dinov2Model` (ruta documentada por el autor), exportacion a ONNX o TensorRT para servido optimizado, y servidores de inferencia compatibles con `transformers`. No se publican pesos GGUF ni recetas para llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa, un ViT-Large a 224x224 es un modelo de coste medio-alto por imagen en GPU de consumo, pero no hay cifras medidas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenAerial-LandUse-L | 304.368.640 | Imagen 224x224, embedding 1024 | 98,00% en EuroSAT RGB (sondeo lineal, autoinformado) | apache-2.0 | Hugging Face (`Yehuda-Rubin/OpenAerial-LandUse-L`) |
| facebook/dinov2-large (base) | ~304 M | Imagen 224x224 (admite resoluciones mayores), embedding 1024 | No disponible en esta ficha para EuroSAT | apache-2.0 | Hugging Face (`facebook/dinov2-large`) |
| Otros backbones de teledeteccion (p. ej. variantes de ResNet o ViT afinadas en UC Merced o AID) | No disponible | No disponible | No disponible | No disponible | No disponible |

Nota: la unica comparacion documentada es frente a su modelo base, `facebook/dinov2-large`, del que deriva por ajuste LoRA. No hay datos suficientes en la informacion disponible para comparar cifras con alternativas especificas de teledeteccion.

## Limitaciones y advertencias

- Validado en un unico benchmark (EuroSAT RGB). El propio autor advierte que los splits aleatorios de EuroSAT son mas faciles que los separados geograficamente, por lo que la precision caera en regiones, sensores o resoluciones nuevas.
- El entrenamiento se hizo con solo 1.260 imagenes de UC Merced, un conjunto pequeno y de origen estadounidense (USGS National Map), lo que puede introducir sesgo hacia escenas de ese pais y sensor.
- No incluye cabeza de clasificacion: cualquier uso en produccion exige entrenar y validar un clasificador propio, con el riesgo de sobreajuste si el conjunto de ajuste es pequeno.
- Inconsistencia de protocolo: el modelo se entreno con normalizacion ImageNet, pero la cifra publicada usa normalizacion `bandspec_zscore` por conjunto. Reproducir resultados exige replicar exactamente ese preprocesado.
- No validado para uso operativo ni critico para la seguridad, segun el propio autor.
- No se especifica cuantizacion ni soporte multi-resolucion; el uso documentado es a 224x224, lo que limita detalles finos en imagenes de alta resolucion.
- Riesgo de alucinacion no aplica en sentido estricto (es un extractor de caracteristicas), pero si existe riesgo de predicciones erroneas si el clasificador ajustado se extrapola a dominios visuales distintos.
- Licencia Apache-2.0, permisiva para uso comercial, pero hereda las atribuciones de DINOv2 (Meta AI, Apache-2.0). Los datos de UC Merced se declaran para fines de investigacion y no se redistribuyen; EuroSAT tiene licencia MIT y contiene datos modificados de Copernicus Sentinel.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Yehuda-Rubin/OpenAerial-LandUse-L
- Modelo base DINOv2-Large: https://huggingface.co/facebook/dinov2-large
- Paper DINOv2: https://arxiv.org/abs/2304.07193 (Oquab et al., "DINOv2: Learning Robust Visual Features without Supervision", TMLR 2024)
- Paper EuroSAT: Helber, Bischke, Dengel y Borth, "EuroSAT: A Novel Dataset and Deep Learning Benchmark for Land Use and Land Cover Classification", IEEE JSTARS 12(7), 2019
- Paper UC Merced Land Use: Yang y Newsam, "Bag-of-visual-words and spatial extensions for land-use classification", ACM SIGSPATIAL GIS 2010
- Referencia al componente del repo `satellite_landuse_dinov2.py` (wrapper de geo-eval-harness) y al fichero `results.csv` citados en la model card: disponibles en el repositorio de Hugging Face del modelo.
