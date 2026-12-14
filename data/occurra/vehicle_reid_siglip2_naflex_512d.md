# occurra/vehicle_reid_siglip2_naflex_512d

## Resumen

vehicle_reid_siglip2_naflex_512d es un modelo de re-identificacion de vehiculos (vehicle re-ID) publicado por el usuario occurra en Hugging Face. No es un modelo generativo: es un extractor de caracteristicas de imagen que recibe recortes de vehiculos y devuelve vectores de 512 dimensiones con norma unitaria, pensados para compararse mediante producto escalar (similitud coseno). El problema que resuelve es la recuperacion de la misma identidad de vehiculo a traves de distintas camaras, condiciones meteorologicas y momentos temporales.

El modelo parte de un backbone SigLIP2 con tokenizacion NaFlex (procesamiento a resolucion nativa, sin redimensionado cuadrado fijo), lo que permite consumir los recortes en su relacion de aspecto natural, con hasta 256 parches de 16x16. Se distribuye en formato ONNX (opset 17) y como bundle de PyTorch, con licencia Apache 2.0 y un tamano de repositorio de 1,9 GB.

Su relevancia radica en el enfasis del autor en la evaluacion fuera de dominio: frente a CLIP-ReID, el modelo pierde en VeRi-776 (0,6451 frente a 0,7100 de mAP) pero gana de forma amplia en dos conjuntos de camaras reales (diferencias de 0,41-0,48 de mAP), lo que sugiere un comportamiento mas robusto en despliegue real que en leaderboards academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 con tokenizacion NaFlex (vision transformer con parches de 16x16, resolucion nativa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de hasta 256 parches por imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) y bundle PyTorch (.pth) |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone SigLIP2 adaptado a la extraccion de caracteristicas de imagen con tokenizacion NaFlex. La entrada no es una imagen redimensionada a cuadrado, sino una secuencia de parches de 16x16 que respeta la relacion de aspecto original, con un maximo de 256 parches. La interfaz ONNX expone tres entradas: `pixel_values` (B, 256, 768) con la secuencia de parches rellenada, `pixel_attention_mask` (B, 256) para distinguir parches reales de relleno y `spatial_shapes` (B, 2) con la rejilla de parches por imagen (filas y columnas). La salida es un embedding (B, 512) ya normalizado L2 dentro del grafo.

Una innovacion destacable es que el redimensionado posicional se ejecuta dentro del grafo por imagen, de modo que un mismo lote puede mezclar relaciones de aspecto distintas sin necesidad de que sean uniformes. Sobre el backbone se anade una cabeza de proyeccion de 768 a 512 dimensiones con parametros `neck_scale`, `neck_shift`, `proj_weight` y `proj_bias`; segun el autor, esta proyeccion retiene el 99,8 % de la varianza del embedding y se mantiene dentro de mas o menos 0,004 de mAP en todos los benchmarks. El preprocesado es RGB con media y desviacion tipica de 0,5 e interpolacion bilineal.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en tareas de retrieval).

## Capacidades

- Extraccion de embeddings de imagen de 512 dimensiones con norma unitaria, listos para comparacion por similitud coseno.
- Re-identificacion de vehiculos entre camaras: recuperacion de la misma identidad a partir de recortes.
- Procesamiento a resolucion nativa con NaFlex, preservando relaciones de aspecto extremas (vehiculos alargados, recortes verticales).
- Manejo correcto de lotes con rejillas de parches heterogeneas gracias al redimensionado posicional dentro del grafo.
- Invariancia temporal: el conjunto de evaluacion B mide separacion mediana de 24,8 horas entre consulta y coincidencia real, lo que refleja robustez ante cambios de dia, clima e iluminacion.
- Despliegue en produccion mediante ONNX Runtime (opset 17) o mediante el bundle de PyTorch.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para retrieval.

## Casos de uso

- Busqueda de vehiculos en sistemas de videovigilancia urbana: indexar los embeddings de todos los recortes de vehiculos detectados por las camaras y recuperar las apariciones de una misma identidad mediante busqueda por similitud coseno en un indice vectorial, aprovechando la invariancia temporal medida en el conjunto B.
- Control de accesos en parkings y recintos cerrados: comparar el embedding del vehiculo que entra con el de la reserva o el registro previo, con umbral calibrado sobre la distribucion de similitudes del propio despliegue.
- Analisis forense de trafico: dada una imagen de un vehiculo implicado en un incidente, recuperar todas las apariciones en un rango temporal y reconstruir su trayectoria entre camaras.
- Deduplicacion de catalogos de flotas y concesionarios: agrupar recortes del mismo vehiculo capturados en condiciones distintas para consolidar inventarios o detectar duplicados.
- Peaje y gestion de infracciones: asociar capturas de distintas estaciones de peaje para verificar trayectos o reincidencias, con la ventaja de que el modelo funciona sin redimensionado cuadrado y admite lotes heterogeneos.
- Etiquetado y curacion de datasets: generar embeddings masivos para agrupar recortes no etiquetados por identidad y reducir el esfuerzo de anotacion manual.
- Reidentificacion en flotas logisticas: verificar que el vehiculo que llega a un muelle es el esperado comparando embeddings contra la base de datos de la flota, sin depender de lectura de matricula.

## Benchmarks y rendimiento

Resultados publicados por el autor (mAP / rank-1):

| Benchmark | Este modelo | Version anterior | CLIP-ReID ViT-B/16 |
|---|---|---|---|
| Conjunto de camaras reales A (480 consultas / 1.243 galeria) | 0,6674 / 0,8042 | 0,6660 / 0,8333 | 0,2550 / 0,5729 |
| Conjunto de camaras reales B (296 consultas / 3.927 galeria) | 0,7470 / 0,8209 | 0,7263 / 0,8074 | 0,2647 / 0,4155 |
| VeRi-776 | 0,6451 / 0,8439 | 0,5801 / 0,8045 | 0,7100 / 0,9321 |
| VERI-Wild (test-3000) | 0,4474 / 0,5763 | 0,4158 / 0,5365 | 0,2274 / 0,4548 |

Protocolo: se descartan las entradas de galeria que comparten identidad y camara con la consulta (regla de junk) y se omiten las consultas sin coincidencia real, salvo en el conjunto B, donde la regla se desactiva deliberadamente porque descartaria el 92 % de los positivos. El autor senala que CLIP-ReID sigue liderando en VeRi-776, el benchmark para el que fue ajustado, con una brecha que se ha reducido de 0,130 a 0,065 de mAP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,9 GB, lo que da una cota superior aproximada para los pesos en precision completa, pero el autor no publica cifras de memoria en ejecucion.
- GPU recomendadas: no disponibles. Al tratarse de un modelo ONNX de vision de tamano moderado, es probable que quepa en GPU de consumo, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime (opset 17) con el fichero `.onnx`; el bundle `.pth` para uso con PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | VeRi-776 (mAP / rank-1) | Camaras reales A (mAP / rank-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| vehicle_reid_siglip2_naflex_512d | no disponible | hasta 256 parches, resolucion nativa | 0,6451 / 0,8439 | 0,6674 / 0,8042 | Apache 2.0 | Hugging Face, ONNX y PyTorch |
| Version anterior del mismo autor | no disponible | no disponible | 0,5801 / 0,8045 | 0,6660 / 0,8333 | no disponible | no disponible |
| CLIP-ReID ViT-B/16 | no disponible | no disponible (cuadrado, normalizacion CLIP) | 0,7100 / 0,9321 | 0,2550 / 0,5729 | no disponible | pesos publicados por sus autores |

La comparativa se limita a los dos modelos incluidos en la model card; no se dispone de datos de otras alternativas de re-ID de vehiculos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al ser un modelo de vision entrenado sobre datos no descritos, puede heredar sesgos de los conjuntos de captura (tipos de vehiculo, geografia, condiciones de iluminacion dominantes).
- Riesgo de degradacion fuera de dominio: el propio autor muestra que el rendimiento cae en VERI-Wild (0,4474 de mAP) frente a los conjuntos internos, lo que indica sensibilidad al dominio de captura.
- Regresion en rank-1: en el conjunto de camaras reales A, la version actual empeora el top-1 respecto a la anterior (0,8042 frente a 0,8333), aunque mejora en mAP.
- Limitaciones de contexto e idioma: no aplica procesamiento de lenguaje; no hay soporte multilingue ni de texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion, pero no se especifican los terminos de los datos de entrenamiento ni posibles restricciones derivadas del backbone SigLIP2.
- Caveats para produccion: el modelo esta pensado para comparacion por similitud coseno, por lo que requiere calibracion de umbrales sobre datos propios; el protocolo de evaluacion del conjunto B desactiva la regla de junk, de modo que sus cifras no son directamente comparables con las de otros benchmarks; no se documentan requisitos de memoria, latencia ni cuantizacion.
- Madurez: el repositorio no tiene descargas ni likes en el momento de la consulta, y no se han publicado resultados de benchmarks independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/occurra/vehicle_reid_siglip2_naflex_512d
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
