# prteek/sparse-panel-demo

## Resumen

`prteek/sparse-panel-demo` es un modelo de series temporales en formato de panel (panel data) desarrollado por el usuario prteek para estimar un "nivel prevalente" suavizado en ubicaciones con observaciones diarias ruidosas, huecos largos y series completamente ausentes. No se trata de un modelo de lenguaje ni de un transformer generativo: es una red neuronal pequena en PyTorch que aprende, para cada ubicacion y dia, un nivel latente suave de hasta dos magnitudes relacionadas simultaneamente (por defecto PM2.5 y PM10). El repositorio contiene el codigo y la receta de entrenamiento, no pesos preentrenados.

La relevancia del modelo es metodologica: aborda el problema de la imputacion y suavizado en paneles dispersos mediante una formulacion que combina embeddings de ubicacion (con retroceso a nivel de area), una base temporal de funciones gaussianas fijas y una perdida de verosimilitud gaussiana enmascarada con penalizacion de curvatura. Fue desarrollado para el articulo de blog "Smooth Levels from Sparse, Gappy Panels" y alimenta el Space de demostracion del mismo autor.

Al ser un modelo especifico de panel, sus embeddings y base temporal solo aplican al panel y rango de fechas con el que se ajusta. El ajuste sobre los datos de referencia (12 estaciones, cuatro anos de Pekin) tarda unos segundos en CPU. La licencia es CC BY 4.0 y el modelo se distribuye como codigo fuente, no como artefacto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward (MLP de 2 capas ocultas de 64 unidades con SiLU) con embeddings de ubicacion y base temporal gaussiana fija; dos cabezas lineales de salida |
| Parametros totales | no disponible (depende del numero de areas y estaciones del panel; el articulo no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; cubre el rango de fechas del panel de ajuste (en el ejemplo, cuatro anos de datos diarios) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos; el modelo se entrena en el panel del usuario) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no aplica; el repositorio contiene codigo Python (`model.py`, `example.py`), no pesos entrenados |

## Arquitectura y entrenamiento

La red codifica cada fila (ubicacion x dia) como la concatenacion de un embedding de 8 dimensiones por area, un offset por estacion inicializado cerca de cero y penalizado con L2, y una base temporal compuesta por funciones gaussianas fijas con centros separados cada `w` dias (30 por defecto). Sobre esa representacion se aplica un tronco compartido de dos capas de 64 unidades con activacion SiLU y dos cabezas lineales, una por magnitud objetivo. El offset por estacion permite que una estacion con pocos datos retroceda hacia el comportamiento de su area.

La perdida es una verosimilitud gaussiana negativa enmascarada: cada valor observado es una media de `n` lecturas con varianza `sigma_j^2 / n + tau_j^2`, con `sigma_j` y `tau_j` aprendidos por objetivo, y se promedia solo sobre celdas observadas (un objetivo ausente se enmascara, no se elimina). Se anaden una penalizacion de curvatura (segunda diferencia sobre la serie predicha de cada ubicacion en toda la rejilla de dias, observada o no) que fuerza suavidad a traves de los huecos, y una penalizacion L2 sobre los offsets de estacion. El entrenamiento es Adam en lote completo con schedule coseno de tasa de aprendizaje (5e-3), weight decay 1e-4, 100 pasos y semilla 0; los hiperparametros se eligieron por validacion cruzada con look-ahead en el articulo de blog.

Incluye dos opciones desactivadas por defecto: correccion de sesgo por desigualdad de Jensen (`jensen: True`, que aprende `b` por objetivo con tasa propia `b_lr` de 0.05) y pesos por fila (`fit(..., weights=...)`), que con pesos Exp(1) aleatorios sobre varios ajustes produce un ensemble tipo bootstrap para bandas de confianza.

## Capacidades

- Estimacion de nivel latente suavizado para cada ubicacion y dia, incluidas celdas no observadas.
- Modelado conjunto de dos magnitudes relacionadas (por defecto PM2.5 y PM10), de modo que un dia con solo un objetivo observado entrena las representaciones compartidas.
- Manejo nativo de datos faltantes: series completas ausentes y huecos largos, con retroceso de estacion a area.
- Ponderacion de observaciones por numero de lecturas (`n`) detras de cada media diaria.
- Correccion opcional del sesgo de escala logaritmica mediante el parametro `jensen`.
- Generacion de bandas de confianza mediante ensemble bootstrap con pesos aleatorios por fila.
- Ajuste rapido en CPU (unos segundos en el panel de referencia de 12 estaciones y cuatro anos).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es un modelo estadistico de panel.

## Casos de uso

- Imputacion de series de calidad del aire: ajustar el modelo al panel de estaciones de una ciudad para obtener una estimacion diaria de PM2.5 y PM10 en cada estacion, incluidos los dias sin lectura, aprovechando la suavidad temporal y el retroceso a area.
- Reconstruccion de series historicas con huecos: cuando una estacion estuvo fuera de servicio durante meses, el modelo rellena el nivel prevalente a partir de la base temporal y de las estaciones vecinas de su area.
- Armonizacion de paneles multi-fuente: combinar mediciones de redes de sensores oficiales y de bajo coste con distinto numero de lecturas por media, usando el parametro `n` para ponderar cada observacion segun su fiabilidad.
- Analisis de tendencias a largo plazo: obtener una curva de nivel suavizada por estacion para estudiar tendencias estacionales o interanuales sin que el ruido diario domine la senal.
- Deteccion de anomalias por residuo: comparar la observacion diaria con el nivel predicho por el modelo; desviaciones grandes respecto a la banda de confianza bootstrap pueden senalar episodios de contaminacion o fallos de sensor.
- Generacion de bandas de incertidumbre para informes: ejecutar varios ajustes con pesos Exp(1) aleatorios y escalar la dispersion del ensemble para producir intervalos de confianza calibrados.
- Prototipado metodologico en docencia o investigacion: el codigo es compacto (`model.py` y `example.py`) y se ejecuta tal cual sobre un panel sintetico, lo que facilita experimentar con penalizaciones de curvatura y espaciados de la base temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas numericas; unicamente menciona que, en el articulo de blog, un GAM de efectos mixtos con suavidad fijada manualmente rinde igual o mejor que esta red.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo se entrena y predice en CPU con un consumo de memoria que crece con el tamano del panel (entrenamiento en lote completo y penalizacion sobre toda la rejilla ubicacion x dia).
- GPU recomendadas: no se especifican; el ajuste de referencia (12 estaciones, cuatro anos) tarda unos segundos en CPU, por lo que no requiere acelerador.
- Cabe en GPU de consumo: si, aunque no es necesario; cualquier GPU moderna puede ejecutarlo, pero el cuello de botella es la memoria del panel, no la potencia de calculo.
- Opciones de despliegue: ejecucion directa con PyTorch (`model.py`), sin integracion documentada con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; el autor solo indica que el ajuste de referencia tarda unos segundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prteek/sparse-panel-demo | MLP con embeddings y base temporal gaussiana | no disponible | Panel y rango de fechas de ajuste | CC BY 4.0 | Codigo en Hugging Face |
| GAM de efectos mixtos (referencia del articulo) | Modelo aditivo generalizado | no aplica | Panel y rango de fechas de ajuste | no disponible | Implementacion externa, no incluida en el repo |
| Media movil sobre datos completos | Metodo estadistico simple | no aplica | Serie por estacion | no aplica | Trivial de implementar |

La model card senala explicitamente que el GAM de efectos mixtos con suavidad fijada manualmente es una alternativa solida que rinde igual o mejor. No se dispone de datos para comparar con otros modelos neuronales de imputacion de paneles.

## Limitaciones y advertencias

- No transferible: los embeddings de ubicacion y la base temporal son especificos de un panel y rango de fechas; hay que reajustar para nuevas ubicaciones o fechas.
- La suavidad es una decision de diseno: la validacion cruzada contra lecturas ruidosas tiende a infra-suavizar, por lo que `rough` y `spacing` deben tratarse como elecciones sobre el grado de suavizado deseado.
- Sesgo de escala logaritmica: al ajustarse sobre logaritmos de medias con pocas lecturas, el nivel queda por defecto ligeramente por debajo de una media movil de datos completos (desigualdad de Jensen); hay que activar `jensen` para corregirlo.
- Memoria: el entrenamiento es en lote completo y la penalizacion cubre toda la rejilla ubicacion x dia, por lo que el consumo de memoria crece con el tamano del panel.
- No incluye pesos entrenados: el repositorio solo contiene codigo y receta; cualquier uso requiere ajustar el modelo al panel propio.
- Sin capacidades de lenguaje, vision ni agentes; no es adecuado para tareas fuera del modelado de paneles de series temporales.
- Licencia CC BY 4.0: permite uso comercial con atribucion; conviene revisar los terminos de los datos de origen (Beijing Multi-Site Air Quality, tambien CC BY 4.0) si se redistribuyen resultados.
- Riesgo de sobreajuste en estaciones con muy pocos datos, mitigado solo parcialmente por el retroceso al area y la penalizacion L2 sobre offsets.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prteek/sparse-panel-demo
- Dataset de demostracion: https://huggingface.co/datasets/prteek/sparse-panel-demo
- Space de demostracion: https://huggingface.co/spaces/prteek/sparse-panel-demo
- Articulo de blog: https://huggingface.co/blog/prteek/sparse-panel-modelling
- Dataset original Beijing Multi-Site Air Quality (UCI): https://doi.org/10.24432/C5RK5G
