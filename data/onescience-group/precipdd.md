# OneScience-Group/PrecipDD

## Resumen

PrecipDD es un modelo de aprendizaje profundo explicable desarrollado por investigadores del Ulsan National Institute of Science and Technology (UNIST), la Pohang University of Science and Technology (POSTECH) y otras instituciones colaboradoras, y distribuido en Hugging Face a traves de la organizacion OneScience-Group. Su funcion no es generar texto, sino estimar la anomalia anual de temperatura media global en superficie (AGMT, por sus siglas en ingles) a partir de mapas diarios globales de anomalia de precipitacion, con el objetivo de detectar huellas antropogenicas del cambio climatico en el regimen de precipitaciones.

El modelo emplea una red convolucional que preserva fielmente las dimensiones espaciales de la entrada (una rejilla latitud-longitud de 55x160) y se entreno con datos diarios de precipitacion y temperatura de 80 miembros del CESM2 Large Ensemble, cubriendo el periodo 1850-2100. Esta asociado al articulo publicado en Nature (DOI 10.1038/s41586-023-06474-x), titulado "Anthropogenic fingerprints in daily precipitation revealed by deep learning".

Su relevancia actual reside en que demuestra que las senales de calentamiento antropogenico son detectables en campos de precipitacion diaria mediante aprendizaje convolucional, y anade analisis de tiempo de emergencia y de interpretabilidad (mapas de sensibilidad por oclusion) para identificar las regiones geograficas mas influyentes. Es importante senalar que el repositorio no incluye pesos oficiales del articulo: solo proporciona el codigo y un conjunto de datos sintetico para validacion de ingenieria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional que preserva dimensiones (dimension-faithful CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: mapa diario global de 55x160 celdas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (.pt); no se incluyen pesos oficiales en el repositorio |

## Arquitectura y entrenamiento

PrecipDD se basa en una red convolucional disenada para mantener la fidelidad dimensional de la entrada: recibe un mapa normalizado de anomalia de precipitacion diaria sobre una rejilla latitud-longitud de 55x160 y produce una regresion escalar de la AGMT. El modelo se entreno con datos diarios de precipitacion y temperatura media global anual de 80 miembros del CESM2 Large Ensemble entre 1850 y 2100. El entrenamiento emplea el optimizador Adam, funcion de perdida MAE y regularizacion L2 (weight decay), con miembros de ensamble inicializados de forma independiente. En inferencia, las estimaciones de AGMT se promedian entre los miembros del ensamble.

La innovacion principal no esta en la arquitectura en si, sino en el uso de aprendizaje convolucional para extraer senales espaciales de calentamiento a partir de la precipitacion, complementado con analisis de tiempo de emergencia (fraccion de dias con AGMT predicha por encima del umbral de 0,42 grados Celsius de variabilidad interna) y con mapas de sensibilidad por oclusion de 7x7 para interpretar que regiones contribuyen a la prediccion. El repositorio incluye un conjunto de datos sintetico que conserva las dimensiones espaciales, la normalizacion de anomalias y la senal dependiente del calentamiento, pero reduce muestras, miembros de ensamble y epocas; estos datos sirven solo para validacion de ingenieria y no representan la distribucion oficial del CESM2 Large Ensemble ni el entrenamiento a escala del articulo.

## Capacidades

- Regresion de AGMT: estima la anomalia anual de temperatura media global a partir de un unico mapa diario normalizado de precipitacion global.
- Deteccion de dias de emergencia: calcula la fraccion de dias cuya AGMT predicha supera el umbral de 0,42 grados Celsius de variabilidad interna definido en el articulo.
- Analisis de tendencias: computa tendencias de AGMT y de dias de emergencia a lo largo del tiempo.
- Interpretabilidad: genera mapas de sensibilidad por oclusion de 7x7 para identificar regiones influyentes en la prediccion.
- Evaluacion estadistica: calcula correlacion de Pearson y RMSE diarios y anuales.
- Entrenamiento distribuido: soporta entrenamiento multi-GPU mediante torchrun.
- Ejecucion en plataformas OneScience: validacion de datos, entrenamiento, inferencia y evaluacion en ModelScope o OneCode.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues; es un modelo cientifico de regresion, no un modelo de lenguaje.

## Casos de uso

- Deteccion de huellas antropogenicas: introducir mapas diarios de precipitacion de un reanalisis o de un modelo climatico y obtener una estimacion de AGMT que permita atribuir el cambio observado a forzamiento antropogenico.
- Analisis de tiempo de emergencia: calcular la fraccion de dias en que la senal de calentamiento supera la variabilidad interna (0,42 grados Celsius) para determinar cuando emerge la senal en un escenario climatico concreto.
- Estudios de atribucion climatica: comparar tendencias de AGMT predichas entre distintos periodos o escenarios para apoyar analisis de atribucion en publicaciones cientificas.
- Interpretabilidad regional: usar los mapas de sensibilidad por oclusion de 7x7 para identificar que regiones geograficas contribuyen mas a la deteccion de la senal de calentamiento, guiando estudios regionales.
- Validacion de pipelines de ciencia de datos climaticos: emplear el conjunto sintetico incluido para verificar la generacion de datos, el entrenamiento, la inferencia y la evaluacion antes de escalar a datos reales.
- Formacion y docencia: usar el repositorio como ejemplo practico de aprendizaje profundo explicable aplicado a ciencias de la Tierra en cursos de AI4S.
- Pruebas de infraestructura de computo: validar flujos de entrenamiento distribuido con torchrun en clusters GPU o DCU (con DTK 25.04.2 o superior) antes de lanzar experimentos a mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye pesos oficiales del articulo y las metricas del conjunto sintetico solo validan el funcionamiento de ingenieria, no el rendimiento formal del modelo descrito en la publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es una CNN de regresion sobre mapas de 55x160, por lo que la huella de memoria es reducida en comparacion con modelos de lenguaje, pero no se especifica una cifra.
- GPU recomendadas: se recomienda GPU o DCU; no se detallan modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no se especifica, aunque el reducido tamano de la entrada y la naturaleza convolucional sugieren que podria ejecutarse en GPU de consumo; dato no confirmado en la informacion disponible.
- CPU: valida para comprobaciones de conectividad con la configuracion de muestra pequena por defecto.
- DCU: requiere DTK 25.04.2 o superior, o la version recomendada por OneScience para el cluster en uso.
- Opciones de despliegue: scripts de Python del repositorio (train.py, inference.py, result.py), torchrun para multi-GPU y entorno OneScience (extras earth-gpu o earth-dcu) instalado via pip.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (deteccion de huellas climaticas mediante aprendizaje profundo sobre precipitacion diaria) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No se incluyen pesos oficiales del articulo: los checkpoints deben entrenarse localmente y los resultados del conjunto sintetico no representan el rendimiento del modelo publicado.
- El conjunto de datos incluido es sintetico y reducido (menos muestras, miembros de ensamble y epocas); no reproduce la distribucion del CESM2 Large Ensemble.
- El modelo esta entrenado exclusivamente con datos del CESM2 Large Ensemble; su aplicacion a observaciones reales o a otros modelos climaticos requiere validacion adicional.
- Riesgo de extrapolacion: al ser un modelo de regresion entrenado en un rango temporal y de escenarios concreto, las predicciones fuera de ese dominio pueden ser poco fiables.
- Dependencia de la normalizacion: la entrada debe seguir el esquema de normalizacion de anomalias del articulo; desviaciones pueden degradar las estimaciones.
- Idioma: documentacion y etiquetas solo en ingles.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero no se ofrece garantia alguna sobre idoneidad cientifica.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni agentes; cualquier uso en esos ambitos seria inadecuado.
- Sin datos publicados de sesgos, latencia o throughput en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/PrecipDD
- Articulo en Nature: https://doi.org/10.1038/s41586-023-06474-x
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills OneScience en Gitee: https://gitee.com/onescience-ai/oneskills
- Plataforma OneCode (prueba de programacion AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
