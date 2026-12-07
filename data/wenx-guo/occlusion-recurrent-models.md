# wenx-guo/occlusion-recurrent-models

## Resumen

El repositorio `wenx-guo/occlusion-recurrent-models` es un paquete de investigacion publicado por wenx-guo que agrupa conjuntos de datos y checkpoints de redes neuronales convolucionales recurrentes (RCNN) entrenadas para estudiar el reconocimiento visual de objetos parcialmente ocluidos. El trabajo se enmarca en neurociencia computacional: los modelos se entrenaron para identificar las dos categorias de objeto presentes en escenas sinteticas donde un objeto tapa parcialmente a otro, y sus representaciones internas se compararon con respuestas registradas en corteza visual de macacos.

No se trata de un modelo de lenguaje generativo, sino de un conjunto de diez checkpoints de clasificacion de imagenes (PyTorch Lightning `.ckpt`) que operan sobre entradas de 96 x 96 RGB y emiten puntuaciones para 82 categorias de objeto a lo largo de varios pasos temporales. El repositorio incluye ademas el dataset de recortes de objetos (10.565 PNG en 82 carpetas), 20.000 imagenes de test sinteticas (512 x 512) y metadatos de las tres particiones (480.000 entrenamiento, 20.000 validacion, 20.000 test).

Su relevancia es cientifica y metodologica: ofrece un banco reproducible para estudiar recurrencia (conexiones laterales, feedback top-down, combinaciones y conexiones auto-recurrentes con rampa) en tareas de reconocimiento bajo oclusion, con licencia CC BY 4.0 para los checkpoints y los metadatos originales. El repositorio ocupa 4,9 GB y no incluye las imagenes renderizadas de entrenamiento ni de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional recurrente (cuatro variantes de recurrencia: BL lateral, BT top-down, BLT combinada, BR auto-recurrente con rampa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 96 x 96 RGB; procesamiento en pasos temporales) |
| Tipos de cuantizacion | no disponible (checkpoints en formato PyTorch Lightning `.ckpt`) |
| Idiomas soportados | no disponible (tarea de vision, sin componente linguistico) |
| Licencia | CC BY 4.0 (checkpoints y metadatos originales) |
| Formato de pesos | PyTorch Lightning `.ckpt` |

## Arquitectura y entrenamiento

Los diez checkpoints corresponden a cuatro tipos de recurrencia sobre una base convolucional: BL (conexiones laterales dentro de las capas), BT (feedback top-down), BLT (combinacion de lateral y top-down) y BR (conexiones auto-recurrentes con rampa). Cada modelo recibe una imagen de 96 x 96 RGB y produce, a lo largo de pasos temporales sucesivos, una puntuacion para cada una de las 82 categorias de objeto presentes en el dataset. El nombre de cada fichero identifica la variante, la epoca de entrenamiento y la puntuacion de validacion usada para seleccionar el checkpoint.

El entrenamiento se realizo sobre 480.000 escenas sinteticas generadas a partir de recortes de objeto, con 20.000 de validacion y 20.000 de test. La tarea consiste en identificar ambas categorias en escenas donde dos recortes de categorias distintas se solapan sobre un fondo uniforme. Los ejemplares de test y las parejas de categorias se reservaron durante el entrenamiento, de modo que la evaluacion mide generalizacion a combinaciones no vistas. No se especifican en la informacion disponible el numero de tokens (no aplica), la composicion exacta del dataset mas alla de las fuentes (MS COCO, Pixabay y listados de productos de Amazon), ni si se emplearon tecnicas de RLHF o DPO (no procede en esta tarea).

## Capacidades

- Clasificacion de imagenes en 82 categorias de objeto a partir de entradas de 96 x 96 RGB.
- Reconocimiento de escenas con dos objetos solapados, identificando ambas categorias simultaneamente.
- Procesamiento recurrente en multiples pasos temporales, con integracion de informacion lateral y/o top-down segun la variante.
- Generacion de representaciones internas comparables con respuestas neuronales de corteza visual de macaco (uso cientifico).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso linguistico, vision general de alta resolucion ni capacidades multilingues.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Investigacion en neurociencia computacional: comparar las representaciones internas de los diez checkpoints con los registros neuronales publicados en Zenodo para estudiar que tipo de recurrencia explica mejor las respuestas de corteza visual ante oclusion.
- Estudio de mecanismos de recurrencia: usar las variantes BL, BT, BLT y BR como ablaciones controladas para medir el efecto de cada tipo de conexion recurrente en la precision de reconocimiento bajo solapamiento.
- Benchmark de robustez ante oclusion: emplear las 20.000 imagenes de test y sus metadatos (posiciones, solapamiento, color de fondo) para evaluar modelos de vision alternativos en condiciones controladas de oclusion.
- Generacion de datos sinteticos: reutilizar los 10.565 recortes y el `metadata.csv` para renderizar nuevas escenas de entrenamiento o validacion con parametros de solapamiento ajustables.
- Docencia en vision por computador: ilustrar el diseno de arquitecturas recurrentes convolucionales y la evaluacion con parejas de categorias reservadas.
- Reproducibilidad de experimentos: los checkpoints y metadatos permiten replicar el analisis del paper asociado sin reentrenar los modelos.
- Analisis de representaciones: extraer activaciones por paso temporal para estudiar la dinamica de integracion de evidencia visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de precision, exactitud por categoria ni comparaciones numericas con otros modelos; solo indica que el nombre de cada checkpoint incluye la puntuacion de validacion usada para su seleccion, sin detallar el valor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano de los diez checkpoints no se desglosa, aunque el repositorio completo ocupa 4,9 GB (incluyendo datasets e imagenes de test).
- GPU recomendadas: no especificadas; por el tamano de entrada (96 x 96) y la naturaleza convolucional, cualquier GPU con al menos unos pocos GB de VRAM deberia poder ejecutar la inferencia.
- Cabe en GPU de consumo: previsiblemente si, dado el reducido tamano de entrada, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: carga mediante PyTorch Lightning (formato `.ckpt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de reconocimiento bajo oclusion ni con arquitecturas recurrentes convolucionales alternativas.

## Limitaciones y advertencias

- Modelo de investigacion en vision, no un modelo de lenguaje: no debe evaluarse con criterios de generacion de texto, codigo o razonamiento linguistico.
- Entrada restringida a 96 x 96 RGB y a 82 categorias concretas; no generaliza a dominios visuales fuera de la distribucion de entrenamiento.
- Las imagenes renderizadas de entrenamiento y validacion no se distribuyen; solo el split de test y los recortes de objeto.
- Riesgo de sesgo en los recortes de objeto: provienen de MS COCO, Pixabay y listados de Amazon, con posible sobrerrepresentacion de ciertas categorias o estilos fotograficos.
- La licencia CC BY 4.0 cubre solo los checkpoints y los metadatos originales; las fotografias de terceros incorporadas a los recortes y escenas quedan excluidas y sus permisos de redistribucion no estan resueltos para todos los ejemplares.
- El uso comercial de los checkpoints esta permitido con atribucion, pero el de las imagenes subyacentes depende de los terminos de cada fuente (COCO, Pixabay, Amazon).
- La cita del paper asociado contiene marcadores de posicion sin sustituir; la referencia bibliografica definitiva no esta disponible.
- No se han publicado metricas de rendimiento en la informacion disponible, lo que impide valorar su calidad predictiva sin ejecutar los checkpoints.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wenx-guo/occlusion-recurrent-models
- Datos neuronales (Zenodo): https://doi.org/10.5281/zenodo.24947052
- Codigo (GitHub): https://github.com/wenx-guo/monkey-occlusion-rsvp
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Terminos de COCO: https://cocodataset.org/dataset/termsofuse.htm
- Terminos de Pixabay: https://pixabay.com/service/terms/
