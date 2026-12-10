# OneScience-Group/ScaleAdaptiveCM

## Resumen

ScaleAdaptiveCM es un modelo generativo de reduccion de escala (downscaling) probabilistica para campos de precipitacion de modelos del sistema Tierra (ESM). Desarrollado por equipos del Potsdam Institute for Climate Impact Research, la Technical University of Munich, la Nanjing University of Information Science and Technology y colaboradores, el metodo se publico en *Nature Machine Intelligence* (DOI: 10.1038/s42256-025-00980-5). El modelo transforma campos gruesos de precipitacion de 60×96 celdas en ensembles de alta resolucion de 240×384 celdas mediante un modelo de consistencia de un solo paso.

La relevancia del modelo reside en su enfoque de muestreo en una sola evaluacion de red por miembro del ensemble, lo que reduce drasticamente el coste computacional frente a modelos de difusion iterativos. Ademas, el ruido de entrada escala de forma controlable, permitiendo ajustar la cantidad de estructura de gran escala que se conserva y la de pequena escala que se genera, lo que habilita analisis de incertidumbre y validacion de ingenieria local.

El repositorio de Hugging Face es una reproduccion de ingenieria independiente de las especificaciones publicas, no una distribucion oficial de pesos del paper. No incluye pesos entrenados cargables y los datos sinteticos incluidos sirven unicamente para validacion de ingenieria, no para reproducir el rendimiento del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de consistencia (consistency model) generativo, muestreo de un solo paso |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de campos espaciales, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y codigo; el modelo opera sobre datos numericos) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio no incluye pesos; checkpoints en `.pt` generados por entrenamiento propio) |

## Arquitectura y entrenamiento

ScaleAdaptiveCM emplea un modelo de consistencia que aprende a mapear directamente ruido y campo grueso a una muestra de alta resolucion en una sola evaluacion de red. El protocolo de resolucion es fijo: entrada de 60×96 celdas y salida de 240×384 celdas, manteniendo una relacion de downscaling de factor cuatro. El ruido de entrada se escala de forma guiada para controlar la estructura de gran escala retenida y la de pequena escala generada, lo que permite generar ensembles probabilistas con dispersion controlable.

Segun la model card, el paper entrena con precipitacion diaria de ERA5 (1940-2018) en la rejilla objetivo de 240×384 y evalua con simulaciones de POEM, GFDL-ESM4 y SpeedyWeather.jl en rejilla nativa de 60×96. El repositorio de Hugging Face no incluye los pesos oficiales ni los datos reales de ERA5/ESM: proporciona un generador de datos sinteticos (`scripts/fake_data.py`) con patrones de ITCZ, sistemas meteorologicos y estructura intermitente de pequena escala, disenado solo para validar el pipeline de entrenamiento, inferencia y evaluacion. El entrenamiento por defecto reduce muestras, ancho de red y epocas sin alterar el protocolo 60×96 → 240×384. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se empleo RLHF o DPO (no aplicable en este dominio).

## Capacidades

- Downscaling probabilistico de precipitacion: convierte campos gruesos de ESM en ensembles de alta resolucion de 240×384.
- Generacion en un solo paso: una evaluacion de red por miembro del ensemble, sin muestreo iterativo.
- Control de escala mediante ruido: ajuste de la estructura de gran escala conservada y de la pequena escala generada.
- Generacion de ensembles con media y dispersion explotables para analisis de incertidumbre.
- Evaluacion integrada de metricas: MAE, RMSE, correlacion de gran escala, error de espectro de potencia y CRPS de ensemble.
- Entrenamiento distribuido multi-GPU mediante `torchrun` (hasta 8 procesos por nodo en el ejemplo).
- Ejecucion en GPU, DCU (con DTK 25.04.2 o superior) y CPU para validacion de conectividad con configuracion reducida.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de texto, vision o audio: es un modelo numerico de campos climaticos.

## Casos de uso

- Downscaling probabilistico de precipitacion: dado un campo grueso de 60×96 procedente de un ESM, generar un ensemble de 240×384 para analisis de extremos y planificacion hidrologica; el muestreo de un paso hace viable generar decenas de miembros en tiempos reducidos.
- Analisis de incertidumbre climatica: usar la dispersion del ensemble para cuantificar la incertidumbre en la estructura de pequena escala generada, con CRPS como metrica de calibracion.
- Validacion de ingenieria de pipelines AI4S: ejecutar el flujo completo (datos sinteticos, entrenamiento, inferencia, metricas y visualizacion) en entornos ModelScope u OneCode antes de escalar a datos reales.
- Entrenamiento distribuido en clusters: validar el workflow de checkpoints y entrenamiento multi-GPU con `torchrun` sobre GPUs o DCUs antes de lanzar campanas con datos de ERA5.
- Adaptacion a resoluciones de estudio: ajustar el ruido de escala para conservar la estructura de gran escala de un ESM concreto y generar solo la pequena escala necesaria para la validacion local.
- Comparacion de ESM: aplicar el mismo modelo a salidas de POEM, GFDL-ESM4 y SpeedyWeather.jl para comparar la consistencia estadistica de sus campos de precipitacion tras el downscaling.
- Docencia y prototipado: usar el generador de datos sinteticos para demostrar el funcionamiento de modelos de consistencia en downscaling sin necesidad de acceso a ERA5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el paper (DOI: 10.1038/s42256-025-00980-5) como fuente de evaluacion, pero no reproduce cifras de MAE, RMSE, CRPS ni correlacion de gran escala. El repositorio permite calcular estas metricas sobre datos propios mediante `scripts/result.py`, pero los resultados dependen de los datos y del entrenamiento local.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamano del modelo ni el consumo de memoria).
- GPU o DCU recomendadas por la model card; CPU valida solo para comprobacion de conectividad con configuracion de muestra pequena.
- DCU: requiere DTK 25.04.2 o superior (o la version recomendada por OneScience para el cluster).
- Entorno GPU: Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12` y `gxx_linux-64=12`; instalacion via `pip install onescience[earth-gpu]`.
- Entorno DCU: `pip install onescience[earth-dcu]`.
- Despliegue: scripts de entrenamiento (`scripts/train.py`), inferencia (`scripts/inference.py`) y evaluacion (`scripts/result.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Latencia y throughput estimados: no disponibles; el muestreo de un paso por miembro es la unica indicacion cualitativa de eficiencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de downscaling probabilistico con sus especificaciones, y no se dispone de datos de rendimiento para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio no incluye pesos oficiales entrenados; el paper no proporciona pesos cargables directamente y no hay archivos bajo `weight/`.
- Los datos sinteticos de `scripts/fake_data.py` validan solo la ingenieria: no representan las distribuciones de ERA5 o de los ESM, ni la escala de entrenamiento, ni el rendimiento del paper.
- El protocolo de resolucion esta fijado a 60×96 → 240×384; no se documenta soporte para otras rejillas o factores de escala.
- Dominio restringido a precipitacion; no es un modelo de texto y no admite tool calling, agentes ni razonamiento multi-paso.
- Idioma de la documentacion en ingles; no hay soporte multilingue relevante.
- Licencia apache-2.0 para el codigo del repositorio, pero el uso de pesos oficiales y datos queda sujeto a las licencias de sus proyectos respectivos.
- Riesgo de sobreajuste a los datos de entrenamiento local si se usa el pipeline por defecto (muestras, ancho de red y epocas reducidos).
- No se documentan sesgos especificos, pero al ser un modelo climatico cualquier uso en produccion requiere validacion contra observaciones reales antes de tomar decisiones.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/ScaleAdaptiveCM
- Paper: https://doi.org/10.1038/s42256-025-00980-5
- OneCode (entorno de prueba): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneSkills en GitHub: https://github.com/onescience-ai/oneskills
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
