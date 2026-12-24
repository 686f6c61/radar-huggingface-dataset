# TUM-AVS/NEST

## Resumen

NEST (Uncovering and Nesting Unknown Objects in Open-World Object Detection) es un detector de objetos de mundo abierto desarrollado por el grupo TUM-AVS de la Universidad Tecnica de Munich. Su objetivo es doble: localizar objetos de clases no vistas durante el entrenamiento (unknown objects) y asignarles una categoria de mas alto nivel dentro de una taxonomia de clases, en lugar de limitarse a la etiqueta generica "unknown".

El trabajo introduce dos componentes: un ranker agnostico a la clase que reordena las cajas candidatas para recuperar objetos desconocidos descartados por la seleccion top-k convencional, y un categorizador inspirado en diagramas de Euler que modela regiones jerarquicas de categorias aprendiendo cuanto margen dejar para miembros nunca vistos.

El modelo es relevante porque mejora el recall de objetos desconocidos entre un 3,8 % y un 195,1 % relativo respecto a la mejor linea base en tres benchmarks, manteniendo un rendimiento competitivo en deteccion de clases conocidas. El repositorio publicado ocupa 48,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de mundo abierto con ranker agnostico a la clase y categorizador jerarquico basado en diagramas de Euler; no disponible el detalle exacto del backbone |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 48,5 GB con checkpoints; formato no especificado en la informacion disponible) |

## Arquitectura y entrenamiento

NEST parte de un detector base que, segun el articulo, ya localiza y etiqueta como "unknown" la mayoria de los objetos no vistos, pero los descarta en la seleccion final top-k porque el fondo obtiene puntuaciones mas altas. Sobre esa base se anade un ranker agnostico a la clase que estima la idoneidad de cada caja predicha respecto a un objeto y usa esas puntuaciones para elegir las predicciones finales.

Para la categorizacion, el modelo recurre a diagramas de Euler, donde la region de una categoria contiene las regiones de sus miembros. El categorizador construye la region de cada categoria a partir de las clases conocidas y aprende cuanto espacio dejar para miembros no vistos, lo que permite asignar objetos desconocidos a categorias generales con mayor precision que los metodos jerarquicos existentes. La informacion disponible no detalla el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni el esquema exacto de entrenamiento.

## Capacidades

- Deteccion de objetos en mundo abierto: localiza objetos de clases no cubiertas por las anotaciones de entrenamiento.
- Recuperacion de objetos desconocidos (uncovering): reduce el descarte de cajas "unknown" en la seleccion top-k mediante un ranker agnostico a la clase.
- Categorizacion jerarquica de objetos desconocidos: asigna cada objeto no visto a categorias de mas alto nivel de una taxonomia dada.
- Mantenimiento de deteccion de clases conocidas con rendimiento competitivo frente a las lineas base.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision-lenguaje ni modo thinking.

## Casos de uso

- Sistemas de seguridad para robots moviles: el detector identifica obstaculos de clases no presentes en el dataset de entrenamiento y los clasifica en categorias generales (por ejemplo, "mobiliario" o "vegetacion"), permitiendo politicas de navegacion mas informadas que una logica binaria conocida/desconocido.
- Inspeccion industrial en planta: ante piezas o materiales fuera del catalogo de entrenamiento, NEST recupera los objetos y los asigna a categorias superiores para derivar el aviso al operario adecuado.
- Analisis de imagenes en vehiculos autonomos: la categorizacion jerarquica de objetos desconocidos en carretera permite distinguir tipos generales de obstaculos vistos y priorizar la frenada.
- Gestion de inventario en retail: deteccion de productos no catalogados y agrupacion en categorias generales para generar avisos de catalogo incompleto sin reentrenamiento inmediato.
- Anotacion asistida de datasets: uso del modelo para localizar y pre-categorizar objetos desconocidos en imagenes nuevas antes de la revision humana, reduciendo el coste de etiquetado.
- Vigilancia y analisis forense: deteccion de objetos no contemplados en modelos cerrados con una etiqueta de categoria amplia que facilita el triaje de las alertas.
- Investigacion en deteccion de mundo abierto: replicacion y comparacion de los resultados en los tres benchmarks reportados, gracias a la disponibilidad de checkpoints y codigo bajo Apache 2.0.

## Benchmarks y rendimiento

El resumen del articulo reporta las siguientes mejoras de recall de objetos desconocidos respecto a la linea base mas fuerte (no se publican en la informacion disponible las tablas con cifras absolutas por benchmark):

| Metrica | Resultado reportado |
|---|---|
| Mejora de recall de objetos desconocidos | Entre +3,8 % y +195,1 % relativo frente a la mejor linea base en tres benchmarks |
| Deteccion de clases conocidas | Competitiva frente a las lineas base mencionadas |
| Categorizacion de objetos desconocidos | Mas precisa que los metodos jerarquicos existentes sobre las mismas detecciones |

No se han publicado resultados detallados de benchmarks por dataset en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de checkpoints ocupa 48,5 GB, lo que sugiere requisitos superiores a los de un modelo pequeno, pero la informacion no permite estimar la VRAM de inferencia con rigor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han incluido modelos comparables en la informacion proporcionada. La comparativa de rendimiento se limita a las lineas base citadas en el articulo: el mejor modelo de cada benchmark y los metodos jerarquicos existentes de categorizacion, sin nombres ni cifras concretos en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEST (TUM-AVS) | no disponible | no disponible | +3,8 % a +195,1 % recall de objetos desconocidos frente a la mejor linea base | Apache 2.0 | Checkpoints en Hugging Face y codigo en GitHub |
| Lineas base de los benchmarks | no disponible | no disponible | Referencia de comparacion en el articulo | no disponible | no disponible |
| Metodos jerarquicos de categorizacion | no disponible | no disponible | Superados por el categorizador de NEST | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el articulo no detalla sesgos en la informacion proporcionada.
- Riesgo de alucinacion: el modelo no genera texto; el riesgo equivalente es la asignacion incorrecta de categorias a objetos desconocidos, y no se cuantifica en la informacion disponible.
- Limitaciones de idioma o contexto: no disponible; no se documentan idiomas ni ventanas de contexto porque el modelo es de vision.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de conservar avisos de licencia y patent grant incluido.
- Caveat de reproduccion: el estado del repositorio (0 descargas, 1 like) y la ausencia de detalles de arquitectura, pesos y hardware en la informacion disponible complican la evaluacion practica sin consultar el articulo y el codigo.
- Advertencia de integracion: al no haber especificacion de formato de pesos ni de opciones de despliegue en la informacion disponible, la puesta en produccion requerira revisar el repositorio GitHub y el articulo antes de elegir un runtime de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TUM-AVS/NEST
- Checkpoints: https://huggingface.co/TUM-AVS/NEST/tree/main
- Articulo arXiv: https://arxiv.org/abs/2611.32981v1
- Codigo en GitHub: https://github.com/TUM-AVS/NEST
