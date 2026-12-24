# victoria-lpt/roman-anomaly-explorer

## Resumen
Roman Anomaly Explorer es un conjunto de modelos de visión por computador orientados a la detección no supervisada de anomalías en imágenes del futuro telescopio espacial Nancy Grace Roman. Lo desarrolla victoria-lpt y se publica bajo licencia MIT. El componente principal es un codificador SimCLR de 1,2 millones de parámetros que transforma recortes (cutouts) de 64×64 píxeles en un vector de 256 dimensiones, entrenado sobre 25.841 recortes reales de 28 imágenes del sondeo F158 (programa 1400) obtenidas de MAST.

El problema que resuelve es el triaje de fuentes astronómicas: en lugar de inspeccionar visualmente millones de objetos, el sistema ordena cada fuente según su rareza respecto a un catálogo de referencia. El modelo se distribuye junto con un clasificador de artefactos (rayos cósmicos, columnas calientes, picos de difracción, trazas) y versiones ONNX listas para integrarse en pipelines de inferencia. Es relevante porque el Roman Space Telescope producirá volúmenes de datos muy superiores a los de misiones anteriores y necesita métodos de filtrado automático que funcionen sin etiquetas.

El repositorio ocupa 0,1 GB e incluye los pesos en PyTorch y ONNX, 50.000 embeddings de referencia simulados y el umbral de deriva. No se especifica ventana de contexto ni idiomas, ya que es un modelo puramente de extracción de características de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet pequeña entrenada con SimCLR (aprendizaje contrastivo auto-supervisado) |
| Parametros totales | 1,2 M (codificador de anomalías) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: recortes de imagen 64×64 píxeles) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX) |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |

## Arquitectura y entrenamiento
El codificador de anomalías es una ResNet pequeña de 1,2 millones de parámetros entrenada con SimCLR sobre 25.841 recortes de 64×64 píxeles procedentes de 28 imágenes reales del sondeo F158 del programa 1400 (MAST). El entrenamiento se realizó en CPU, sin etiquetas, aplicando las aumentaciones habituales de SimCLR. Se reservaron 6 imágenes de validación y 6 de test, procedentes de regiones del cielo distintas. La puntuación de anomalía se define como la distancia coseno media a los 10 vecinos más cercanos en el espacio de embeddings.

El codificador de artefactos comparte arquitectura y se entrenó con exposiciones simuladas H158 de OpenUniverse 2024 (152 exposiciones), aplicando únicamente aumentaciones plausibles para el telescopio: rotación, posición, profundidad, «seeing» y brillo. Sobre él se entrena un MLP clasificador con artefactos inyectados, que distingue entre limpio, rayo cósmico, traza, columna caliente y pico de difracción. Los modelos ONNX incluyen directamente el estiramiento asinh(x / 3) / 4 que los codificadores PyTorch esperan recibir aplicado previamente.

## Capacidades
- Extracción de características de imagen astronómica: convierte un recorte de 64×64 píxeles en un vector de 256 dimensiones.
- Detección de anomalías no supervisada mediante distancia coseno a los k vecinos más cercanos en el espacio de embeddings.
- Clasificación de artefactos instrumentales en cinco clases: imagen limpia, rayo cósmico, traza, columna caliente y pico de difracción.
- Estimación de deriva (drift) entre los objetos reales observados y los de referencia simulados.
- Clasificación estrella/galaxia a partir de los embeddings de referencia (concordancia del 98 % con el catálogo simulado completo).
- Integración en pipelines mediante ONNX Runtime, con modelos que aceptan recortes crudos.
- Descarga cautelada de pesos por ancho de banda en la herramienta oficial (aproximadamente 40 MB).
- No soporta texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Triaje automático de nuevas observaciones de MAST: la herramienta `roman-explorer monitor` descarga imágenes nuevas y puntúa cada fuente por rareza, lo que permite priorizar revisiones visuales sobre unos pocos cientos de candidatos en lugar de miles de objetos.
- Detección temprana de físicas inusuales: la puntuación de anomalía destaca fusiones de galaxias, arcos gravitacionales y fuentes puntuales superpuestas a galaxias, que pueden revisarse manualmente para futuras caracterizaciones.
- Control de calidad del pipeline de imágenes: el clasificador de artefactos separa rayos cósmicos, trazas y columnas calientes, útil para decidir qué recortes descartar antes del procesado fotométrico.
- Búsqueda por similitud astronómica: con los embeddings de 256 dimensiones se pueden construir índices vectoriales para recuperar objetos morfológicamente parecidos a una consulta dada.
- Monitorización de deriva en producción: el umbral de deriva sobre las 50.000 referencia simuladas permite detectar cambios en la distribución de los datos de entrada (42 % de deriva en las primeras siete imágenes, concentrada en un campo estelar denso).
- Prototipado en GPU de consumo y CPU: con 1,2 M de parámetros y modelos ONNX, cabe en entornos de investigación modestos, incluyendo ejemplos interactivos en Hugging Face Spaces.
- Integración en un flujo científico reproducible: mediante la CLI `uv run roman-explorer` y la API ONNX, se puede encadenar descarga, inferencia y catalogación en cuadernos o scripts de análisis.

## Benchmarks y rendimiento
Resultados publicados en la model card. La métrica principal es AUROC de anomalía, evaluada sobre cielo reservado e inyectando anomalías conocidas (fusiones, arcos, fuentes puntuales sobre galaxias) a distintos niveles de intensidad. Se muestra la media ± desviación estándar de 3 semillas cuando están disponibles.

| Metodo | Imagenes reales | Imagenes simuladas |
|---|---:|---:|
| Codificador entrenado con imagenes reales | 0,756 ± 0,001 | 0,786 ± 0,002 |
| Codificador entrenado con imagenes simuladas | 0,732 ± 0,004 | 0,760 ± 0,007 |
| PCA + vecinos mas cercanos | 0,662 | 0,665 |
| Codificador sin entrenar | 0,576 | 0,577 |

Notas adicionales:

- El codificador publicado (semilla 2, la mejor en validación) obtiene 0,757 en imágenes reales. Entre los 100 objetos mejor clasificados de las imágenes reales, cuando se mezclan anomalías inyectadas con objetos normales, 75 son anomalías inyectadas.
- El clasificador de artefactos alcanza un macro-F1 de 0,70 en imágenes simuladas.
- Detección de fuente puntual sobre galaxia: AUROC de 0,60.

## Requisitos de hardware
- Inferencia en CPU: viable, dado que el entrenamiento se realizó íntegramente en CPU y el codificador tiene 1,2 M de parámetros; el coste por recorte de 64×64 es muy bajo.
- VRAM estimada: no disponible en la información proporcionada, pero por el tamaño del modelo (1,2 M de parámetros) el uso de memoria es mínimo, del orden de decenas de megas, compatible con cualquier GPU de consumo.
- GPUs recomendadas: no se especifican; por tamaño, cualquier GPU NVIDIA consumer (por ejemplo, RTX 3090, RTX 4090) sirve con holgura. No hay indicios de que se requieran A100 o H100.
- Despliegue: PyTorch y ONNX Runtime. La CLI oficial (`uv run roman-explorer serve --catalog real`, `monitor`, `download-models`) facilita la ejecución. También hay una demo en Hugging Face Spaces.
- Latencia y throughput: no disponibles en la información proporcionada.
- Modelos ONNX: aceptan recortes crudos, sin preprocesado adicional, lo que simplifica el despliegue en entornos sin PyTorch.

## Comparativa con modelos similares
No se dispone de comparativas publicadas frente a otros modelos de detección de anomalías astronómicas. Como referencia, el propio autor incluye dos alternativas dentro del mismo benchmark:

| Metodo | Tipo | AUROC reales | AUROC simulados | Licencia |
|---|---|---:|---:|---|
| Roman Anomaly Explorer (codificador real) | SimCLR / ResNet | 0,756 | 0,786 | MIT |
| Codificador entrenado con imagenes simuladas | SimCLR / ResNet | 0,732 | 0,760 | MIT |
| PCA + vecinos mas cercanos | Baseline clasico | 0,662 | 0,665 | n/a |
| Codificador sin entrenar | Baseline | 0,576 | 0,577 | n/a |

## Limitaciones y advertencias
- Las anomalías de test son artificiales y el conjunto real cubre solo 6 imágenes de un único programa y filtro. En imágenes reales de otras condiciones, el autor indica que el ranking no es claramente mejor que el del modelo entrenado con imágenes simuladas.
- Detección limitada de fuentes puntuales sobre galaxias: AUROC de 0,60.
- Deriva entre datos reales y simulados: 42 % en las primeras siete imágenes, concentrado en un campo estelar denso. Parte de esa deriva se debe a la diferencia entre datos reales y simulados, ya que el codificador de anomalías no vio imágenes simuladas durante el entrenamiento.
- El clasificador de artefactos no transfiere a imágenes reales: etiqueta como rayos cósmicos muchas estrellas normales, por lo que la herramienta no usa sus etiquetas en ese dominio. Además, sobre el benchmark simulado marca como artefacto aproximadamente la mitad de las anomalías inyectadas.
- Los rankings son sugerencias para revisión visual, no descubrimientos confirmados.
- Uso comercial permitido por la licencia MIT, pero las imágenes utilizadas (MAST y OpenUniverse 2024) son datos públicos de NASA; conviene revisar los términos de atribución si se redistribuyen datos originales.
- No hay información sobre sesgos más allá de las advertencias anteriores.
- No es un modelo de texto: no soporta idiomas, conversación ni tool calling.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/victoria-lpt/roman-anomaly-explorer
- Repositorio del proyecto: https://github.com/victoria-lpt/roman-anomaly-explorer
- Demo interactiva: https://huggingface.co/spaces/victoria-lpt/roman-anomaly-explorer
- MAST (datos reales): https://mast.stsci.edu/
- OpenUniverse 2024 (datos simulados): https://irsa.ipac.caltech.edu/data/theory/openuniverse2024/overview.html
