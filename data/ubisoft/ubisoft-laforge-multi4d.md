# Ubisoft/ubisoft-laforge-multi4D

## Resumen

Multi4D - FaceSnap no es un modelo de lenguaje, sino un conjunto de datos de referencia (benchmark) para captura de rendimiento facial 3D/4D en tiempo real. Lo publica Ubisoft La Forge, el laboratorio de investigación de Ubisoft, como material de apoyo del artículo "FaceSnap: Real-Time Personalized Lightstage Facial Performance Capture" (arXiv:2608.31033). El dataset se construye sobre Multiface (arXiv:2207.11243) y proporciona escaneos de malla por fotograma de seis sujetos ejecutando la misma secuencia de rango de movimiento facial.

El conjunto contiene 8.004 fotogramas en total, reconstruidos con RealityScan a partir de entre 28 y 38 vistas de cámara del rig de Multiface. Cada fotograma incluye la malla cruda en PLY con coordenadas UV por vértice (del orden de 240.000 a 260.000 vértices), la calibración del rig de cámaras y una textura difusa. Su relevancia radica en que ofrece una referencia cuantitativa y reproducible para evaluar métodos de captura facial volumétrica, con una métrica de error punto-superficie (P2S) definida en el repositorio de código asociado.

El repositorio ocupa 47,7 GB y se distribuye en 28 fragmentos comprimidos. No incluye pesos de red neuronal ni pipeline de inferencia: es un dataset de evaluación, no un modelo entrenado. La licencia es la Ubisoft Machine Learning License (Research-Only - Copyleft), restringida a uso académico y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (dataset de mallas faciales 4D, no modelo neuronal) |
| Parametros totales | no aplica |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | ubisoft-ml-license-research-only-copyleft (solo investigación, sin uso comercial) |
| Formato de pesos | no aplica; datos en PLY binario, JSON de calibración y JPG de textura |
| Sujetos | 6 (Acteur2643814, Acteur8870559, Acteur5372021, Acteur6795937, Acteur7889059, Acteur2914589) |
| Fotogramas totales | 8.004 |
| Camaras por sujeto | entre 28 y 38 |
| Vertices por malla | ~240.000–260.000 |
| Tamano del repositorio | 47,7 GB (28 fragmentos tar.xz) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal en este repositorio: Multi4D es un benchmark de datos. Cada fotograma se ha reconstruido con RealityScan a partir de las vistas multivista de Multiface, generando una malla cruda con UV por vértice, junto con la calibración del rig de cámaras (constante para la toma) y una textura difusa por fotograma. Los seis sujetos ejecutan la misma secuencia de rango de movimiento, lo que permite comparar el comportamiento de un método de captura entre identidades bajo un protocolo idéntico.

La innovación metodológica asociada al dataset (descrita en el artículo FaceSnap) es el uso de esta secuencia común como referencia de evaluación de rango de movimiento, junto con la métrica punto-superficie (P2S) implementada en el repositorio de GitHub. No se documentan en la información disponible detalles sobre procesos de entrenamiento, RLHF/DPO ni técnicas de decodificación, porque el artefacto publicado es únicamente el conjunto de datos de evaluación.

## Capacidades

- Proporciona mallas faciales 4D por fotograma (geometría con UV) para seis sujetos bajo una secuencia de rango de movimiento común.
- Incluye calibración de cámaras por toma, lo que permite renderizar los fotogramas desde cualquier vista del rig.
- Incluye texturas difusas por fotograma para visualización texturizada o con sombreado plano.
- Sirve como referencia para calcular el error punto-superficie (P2S) de métodos de captura facial.
- Permite comparar la reconstrucción entre identidades y entre fotogramas de una misma secuencia.
- Descarga reanudable y selección por sujeto mediante `--include`, lo que facilita evaluaciones parciales.
- No ofrece generación de texto, código, visión artificial genérica, tool calling ni razonamiento multi-paso: no es un modelo generativo.

## Casos de uso

- Evaluación de métodos de captura facial volumétrica: usar las mallas de referencia para medir el error P2S de un pipeline propio de reconstrucción y comparar con los resultados del artículo FaceSnap.
- Validación de seguimiento de malla (mesh tracking): comparar la deformación temporal por fotograma entre sujetos que ejecutan la misma secuencia para detectar fallos de seguimiento en gestos extremos.
- Desarrollo de avatares faciales en tiempo real: emplear las mallas y texturas como material de calibración y prueba para sistemas de rigging o blendshapes en motores de juego.
- Investigación en reconstrucción multivista: reutilizar la calibración de cámaras y las vistas de Multiface para reproducir experimentos de fotogrametría con RealityScan u otras herramientas.
- Benchmarking de compresión o simplificación de malla: las mallas de ~250.000 vértices permiten medir la degradación geométrica de técnicas de decimación o codificación.
- Formación y docencia en gráficos por computador: el dataset sirve como ejemplo real de escaneo facial 4D con textura y calibración para prácticas de renderizado y análisis geométrico.
- Estudio de expresividad y rango de movimiento: la secuencia común permite analizar la variabilidad de la deformación facial entre seis identidades distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es en sí mismo el benchmark; las cifras de error P2S del artículo FaceSnap no se incluyen en la información proporcionada y no deben inferirse.

## Requisitos de hardware

- Almacenamiento: 47,7 GB para el repositorio completo; conviene reservar espacio adicional para la extracción de los 28 fragmentos tar.xz (los archivos comprimidos y extraídos coexisten durante la descompresión).
- Memoria RAM: no disponible de forma oficial; el procesamiento de mallas de ~250.000 vértices por fotograma requiere memoria proporcional al número de fotogramas cargados simultáneamente.
- GPU: no aplica para el consumo del dataset; el renderizado y la evaluación P2S dependen de las herramientas del repositorio de GitHub y de la librería gráfica que se utilice.
- Cabe en cualquier equipo consumer para almacenamiento y descarga; el cuello de botella es el disco, no la GPU.
- Despliegue: descarga mediante `huggingface_hub` (`hf download` o `snapshot_download`); extracción con `tar -xJf` en Linux/macOS o PowerShell en Windows.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Conjunto de datos | Sujetos | Fotogramas | Camaras | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Multi4D - FaceSnap | 6 | 8.004 | 28–38 | Research-only copyleft | Hugging Face (47,7 GB) |
| Multiface | no disponible en la informacion | no disponible | no disponible | propia de Multiface (Meta) | GitHub facebookresearch/multiface |
| Otros benchmarks faciales 4D | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros benchmarks de captura facial 4D no está disponible en la información proporcionada. Multiface es la fuente de las vistas originales y mantiene sus propios términos de licencia, que se aplican en cascada sobre las mallas derivadas.

## Limitaciones y advertencias

- Licencia estrictamente de investigación: la Ubisoft Machine Learning License (Research-Only - Copyleft) prohíbe el uso comercial; cualquier despliegue en producto requiere autorización expresa.
- Las mallas de referencia derivan de Multiface, que impone sus propios términos de licencia; es necesario cumplir ambas licencias de forma acumulativa.
- Solo seis sujetos y una única secuencia de rango de movimiento: la cobertura de identidades, etnias, edades y expresiones es reducida y no representa la diversidad poblacional.
- Dataset de evaluación, no de entrenamiento: no debe presentarse como modelo ni usarse para inferencia generativa.
- El sesgo de los datos viene determinado por el rig de Multiface y por las condiciones de captura del lightstage; los resultados pueden no generalizar a captura en exteriores o con hardware distinto.
- La reconstrucción con RealityScan introduce un error propio que condiciona la referencia; el artículo original documenta la metodología, pero las cifras no están en la información disponible.
- El volumen de 47,7 GB y los 28 fragmentos exigen planificación de almacenamiento y tiempo de descompresión.
- No hay información sobre mantenimiento, versionado ni soporte del repositorio más allá de la fecha de actualización indicada.

## Enlaces

- Hugging Face: https://huggingface.co/Ubisoft/ubisoft-laforge-multi4D
- Página del proyecto FaceSnap: https://ubisoft-laforge.github.io/character/facesnap/
- Artículo FaceSnap (arXiv): https://arxiv.org/abs/2608.31033
- Código FaceSnap: https://github.com/ubisoft/ubisoft-laforge-facesnap
- Licencia: https://github.com/ubisoft/ubisoft-laforge-facesnap/blob/main/LICENSE.txt
- Artículo Multiface (arXiv): https://arxiv.org/abs/2207.11243
- Repositorio Multiface: https://github.com/facebookresearch/multiface
- RealityScan: https://www.realityscan.com/
