# victoria-lpt/roman-anomaly-explorer

## Resumen

Roman Anomaly Explorer es un conjunto de modelos de visión por computador orientados a la astronomía, publicados por el usuario victoria-lpt, que permiten puntuar imágenes del telescopio espacial Nancy Grace Roman según lo inusuales que resulten. El paquete incluye dos codificadores entrenados con SimCLR (uno con aumentos estándar y otro con aumentos "físicos"), una cabeza clasificadora de artefactos y versiones ONNX de ambos, además de un banco de 50.000 embeddings de referencia simulados y los resultados de evaluación. El modelo resuelve el problema de priorizar fuentes astronómicas candidatas a anomalías en grandes volúmenes de imágenes sin etiquetas, usando aprendizaje autosupervisado y búsqueda de vecinos en el espacio de embeddings.

El codificador principal es una ResNet pequeña de 1,2 millones de parámetros que transforma recortes de 64×64 píxeles en un vector de 256 dimensiones. La puntuación de anomalía se calcula como la distancia coseno media a los 10 objetos ordinarios más cercanos en el espacio de embeddings. El conjunto está pensado para integrarse en la herramienta roman-explorer, que descarga imágenes nuevas de MAST, las puntúa y las ordena. Su relevancia radica en que ofrece un pipeline completo y reproducible para detección de anomalías en datos del Roman Space Telescope antes de que existan observaciones reales en volumen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet pequeña (codificador) + MLP (cabeza de artefactos), entrenada con SimCLR |
| Parámetros totales | 1,2 millones (codificador principal) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 64×64 píxeles) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |

## Arquitectura y entrenamiento

El codificador es una ResNet pequeña entrenada con SimCLR, un método de aprendizaje autosupervisado por contraste, durante 30 épocas en CPU y sin etiquetas. Se entrenaron dos variantes: "standard", con los aumentos habituales de SimCLR, y "physics", con aumentos restringidos a transformaciones que el telescopio puede producir realmente (rotación, posición, profundidad, seeing y brillo). La cabeza clasificadora de artefactos es un MLP pequeño entrenado sobre artefactos inyectados, con cinco clases: limpio, rayo cósmico, trazo, columna caliente y pico de difracción.

Los datos de entrenamiento proceden de 149.519 fuentes extraídas de 152 exposiciones simuladas del WFI del Roman en la banda H158, del conjunto OpenUniverse 2024. Los conjuntos de entrenamiento, validación y test provienen de parches de cielo distintos para evitar fuga de información. La entrada son recortes de una sola banda de 64×64 píxeles en unidades de la sigma del fondo local; los codificadores PyTorch esperan aplicado el estiramiento asinh(x/3)/4, mientras que los modelos ONNX lo incluyen internamente. La puntuación de anomalía es la distancia coseno media a los 10 vecinos ordinarios más cercanos en el espacio de embeddings.

## Capacidades

- Extracción de características de imágenes astronómicas: convierte recortes de 64×64 píxeles en embeddings de 256 dimensiones.
- Detección de anomalías no supervisada mediante distancia coseno a vecinos de referencia.
- Clasificación de artefactos de imagen en cinco categorías (limpio, rayo cósmico, trazo, columna caliente, pico de difracción).
- Inferencia en PyTorch y en ONNX Runtime.
- Suministro de 50.000 embeddings de referencia simulados con etiquetas estrella/galaxia y umbral de deriva.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Priorización de fuentes candidatas a anomalías en imágenes del Roman: el pipeline descarga exposiciones nuevas de MAST, genera recortes de 64×64, calcula embeddings y ordena las fuentes por distancia coseno a los vecinos ordinarios, de modo que los astrónomos revisan primero los objetos más inusuales.
- Monitorización automatizada de archivo: el comando `monitor --images 3` recupera y puntúa imágenes nuevas de forma periódica, útil para detectar eventos transitorios o morfologías raras sin revisión manual.
- Filtrado de artefactos en pipelines de reducción de datos: la cabeza clasificadora separa rayos cósmicos, trazos de satélite y picos de difracción de fuentes reales antes del análisis científico.
- Etiquetado estrella/galaxia asistido: los embeddings de referencia permiten asignar etiquetas con una concordancia del 98 % en objetos reales, lo que sirve como paso previo a clasificadores supervisados.
- Búsqueda por similitud en catálogos astronómicos: los vectores de 256 dimensiones permiten recuperar objetos morfológicamente parecidos mediante búsqueda de vecinos cercanos en bases de datos de recortes.
- Validación de pipelines de simulación: los benchmarks incluidos (AUROC de anomalía y macro-F1 de artefactos) permiten comparar métodos alternativos como PCA más vecinos cercanos o Isolation Forest sobre el mismo conjunto de datos.
- Prototipado en navegador: la demo de Hugging Face Spaces permite probar la puntuación sin instalar nada, útil para evaluar el enfoque antes de desplegarlo.

## Benchmarks y rendimiento

Evaluado sobre una región de cielo simulado reservada, con anomalías conocidas (fusiones, arcos, fuentes puntuales sobre galaxias) y artefactos inyectados a distintas intensidades:

| Método | AUROC de anomalía |
|---|---|
| Codificador con aumentos estándar (3 semillas) | 0,760 ± 0,007 |
| Codificador con aumentos físicos (3 semillas) | 0,682 ± 0,001 |
| PCA + vecinos cercanos | 0,665 |
| PCA + Isolation Forest | 0,649 |
| Codificador sin entrenar | 0,577 |

El codificador publicado (semilla 1) obtiene 0,768 de AUROC y 0,59 de precisión a 100 en la región de test. La cabeza clasificadora de artefactos alcanza un macro-F1 de 0,70.

## Requisitos de hardware

- VRAM estimada: muy baja; el codificador tiene 1,2 millones de parámetros, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier RTX o GPU de datacenter sirve, y el entrenamiento original se hizo en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: PyTorch, ONNX Runtime y la propia herramienta roman-explorer (comandos `download-models`, `monitor` y `serve`).
- Latencia y throughput: no disponible en la información proporcionada.
- Tamaño de descarga de los modelos: aproximadamente 40 MB.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Se trata de un modelo muy específico de detección de anomalías en imágenes astronómicas simuladas del Roman Space Telescope, sin alternativas directas documentadas en la ficha.

## Limitaciones y advertencias

- Entrenado únicamente con imágenes simuladas: en las primeras imágenes reales del Roman, alrededor de un tercio de los objetos quedan fuera de la distribución vista, sobre todo en campos estelares densos; la herramienta informa de esta proporción como deriva.
- El clasificador de artefactos no transfiere a imágenes reales: etiqueta muchas estrellas ordinarias como rayos cósmicos y marca aproximadamente la mitad de las anomalías inyectadas como artefactos en el benchmark.
- Las puntuaciones y rankings son sugerencias para revisión humana, no descubrimientos.
- El modelo no es un modelo de lenguaje: no tiene capacidades de texto, tool calling ni multilingües.
- Licencia MIT, sin restricciones conocidas para uso comercial; las imágenes simuladas de OpenUniverse 2024 y las reales de MAST son datos públicos de la NASA.
- No se dispone de información sobre cuantización, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/victoria-lpt/roman-anomaly-explorer
- Repositorio GitHub: https://github.com/victoria-lpt/roman-anomaly-explorer
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/victoria-lpt/roman-anomaly-explorer
- OpenUniverse 2024: https://irsa.ipac.caltech.edu/data/theory/openuniverse2024/overview.html
