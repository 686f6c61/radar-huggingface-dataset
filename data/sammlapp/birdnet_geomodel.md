# sammlapp/BirdNET_GeoModel

## Resumen

BirdNET Geomodel V3.0.2 es un modelo geoespacial de predicción de ocurrencia de especies desarrollado por el equipo de BirdNET (Cornell Lab of Ornithology y Chemnitz University of Technology). No es un modelo de lenguaje: dada una coordenada (latitud, longitud) y una semana del año, predice la probabilidad de presencia de 12.012 especies de cinco clases animales. Se usa como post-filtro de detecciones acústicas de BirdNET, descartando falsos positivos que corresponden a especies imposibles en esa localización y época.

El modelo es extremadamente compacto (7,1 MB en FP16, 14,7 MB en FP32) y se distribuye en formato ONNX, lo que permite ejecutarlo en CPU, dispositivos embebidos o junto a sensores acústicos de campo. Su relevancia radica en que mejora la precisión de los pipelines de monitorización bioacústica a un coste computacional mínimo.

La versión V3.0.2 amplía la cobertura taxonómica respecto a versiones anteriores (aves, mamíferos, insectos, anfibios y reptiles) y se publica bajo licencia CC BY-SA 4.0, con restricciones de uso adicionales recogidas en el fichero de licencia del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo geoespacial de ocurrencia; no es un transformer de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada fija de 3 valores: latitud, longitud, semana) |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16 |
| Idiomas soportados | no aplica (salida de etiquetas en codigo de especie, nombre cientifico y nombre comun en ingles) |
| Licencia | CC BY-SA 4.0 (la model card menciona tambien MIT para el codigo del proyecto; consultar MODEL_LICENSE.txt) |
| Formato de pesos | ONNX |
| Entrada | float32, shape [1, 3]: latitud [-90, 90], longitud [-180, 180], semana [1, 48] |
| Salida | 12.012 scores float32 de ocurrencia por especie |
| Especies cubiertas | 12.012 (11.157 aves, 1.087 mamiferos, 566 insectos, 540 anfibios, 11 reptiles) |
| Tamano | 7,1 MB (FP16), 14,7 MB (FP32) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el procedimiento de entrenamiento. Se describe como un modelo de ocurrencia espacio-temporal que mapea una terna (latitud, longitud, semana) a un vector de 12.012 puntuaciones de presencia. La granularidad temporal es el año BirdNET de 48 semanas (4 semanas por mes), lo que permite capturar estacionalidad migratoria y de reproduccion.

No se especifican en la informacion disponible el volumen de datos de entrenamiento (registros de ocurrencia, fuentes como eBird u observaciones acusticas), ni si se emplearon tecnicas de regularizacion espacial o validacion cruzada geografica. El repositorio de origen (birdnet-team/geomodel) es la referencia para detalles metodologicos y el paper asociado.

## Capacidades

- Prediccion de ocurrencia de especies para una localizacion y semana del año dadas.
- Cobertura de 12.012 especies en cinco clases animales (aves, mamiferos, insectos, anfibios, reptiles).
- Post-filtrado de detecciones acusticas de BirdNET para reducir falsos positivos.
- Ejecucion en CPU y dispositivos de bajos recursos gracias a su tamano reducido y formato ONNX.
- Inferencia por lotes sobre listas de coordenadas y semanas.
- Salida indexada alineada con el fichero de etiquetas TSV (codigo de especie, nombre cientifico, nombre comun).
- No soporta tool calling, agentes, generacion de texto ni capacidades multimodales.

## Casos de uso

- Post-filtrado de detecciones acusticas: tras ejecutar BirdNET sobre grabaciones de campo, se consulta el geomodel con la ubicacion del sensor y la semana de grabacion para descartar especies improbables, reduciendo falsos positivos en inventarios automaticos.
- Despliegue en sensores de campo: con 7,1 MB en FP16 y runtime ONNX, el modelo puede ejecutarse en dispositivos embebidos o Raspberry Pi junto al clasificador acustico, sin conexion a internet.
- Validacion de listados de especies: comprobar si una lista de especies observadas es plausible para una localizacion y fecha, util en revisiones de calidad de datos de ciencia ciudadana.
- Priorizacion de muestreo: identificar que especies son esperables en una zona y epoca para diseñar protocolos de monitorizacion y esfuerzo de muestreo.
- Analisis de series temporales acusticas: filtrar detecciones a lo largo de un año para estudiar patrones migratorios o fenologicos por especie y region.
- Educacion y divulgacion: consultar rapidamente que especies pueden encontrarse en un lugar y momento dados como herramienta de apoyo en actividades de campo.
- Integracion en pipelines de investigacion: como etapa ligera de preprocesado en flujos que combinan clasificacion acustica, metadatos espaciales y bases de ocurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: practicamente despreciable; el modelo FP16 ocupa 7,1 MB y el FP32 14,7 MB.
- GPU: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) lo ejecutaria con latencia minima, pero es innecesaria.
- Consumer GPU: cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Despliegue: runtime ONNX (onnxruntime) en CPU o GPU; compatible con Python, C++, dispositivos embebidos y contenedores ligeros.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en el orden de microsegundos a milisegundos por muestra en CPU, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Especies | Entrada | Formato | Licencia |
|---|---|---|---|---|---|
| BirdNET Geomodel V3.0.2 | Ocurrencia espacio-temporal | 12.012 | lat, lon, semana | ONNX | CC BY-SA 4.0 |
| BirdNET-Geomodel (tphakala) | Ocurrencia espacio-temporal | no disponible | no disponible | no disponible | no disponible |
| BirdNET clasificador acustico | Clasificacion de audio | aves (principalmente) | audio | TFLite/ONNX | no disponible |

La informacion disponible no permite una comparacion cuantitativa de rendimiento con alternativas. El modelo de tphakala referenciado en la model card es una distribucion previa del mismo modelo base.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts conversacionales.
- La resolucion espacial y temporal es gruesa (coordenada puntual y semana del año); no modela microhabitat ni condiciones meteorologicas.
- Las puntuaciones son probabilidades de ocurrencia esperada, no confirmaciones de presencia; pueden producirse falsos negativos en especies raras o infrarrepresentadas.
- Cobertura taxonomica desigual: 11.157 aves frente a solo 11 reptiles, lo que limita su utilidad fuera de la ornitologia.
- Sesgos potenciales derivados de la distribucion del esfuerzo de observacion (ciencia ciudadana), con mayor densidad en Norteamerica y Europa.
- La licencia CC BY-SA 4.0 impone atribucion y compartir igual; el fichero MODEL_LICENSE.txt recoge usos prohibidos (caza furtiva, aplicaciones militares). Verificar compatibilidad antes de uso comercial.
- La model card mezcla referencias a licencia MIT (proyecto) y CC BY-SA 4.0 (modelo); conviene consultar el repositorio de origen para aclarar terminos.
- No se documentan en la informacion disponible los datos de entrenamiento ni validaciones, lo que dificulta evaluar su robustez en regiones poco muestreadas.

## Enlaces

- Hugging Face: https://huggingface.co/sammlapp/BirdNET_GeoModel
- Repositorio de origen: https://github.com/birdnet-team/geomodel
- Release v3.0.2: https://github.com/birdnet-team/geomodel/releases/tag/v3.0.2
- Proyecto BirdNET: https://birdnet.cornell.edu/
- Distribucion previa referenciada: https://huggingface.co/tphakala/BirdNET-Geomodel/
