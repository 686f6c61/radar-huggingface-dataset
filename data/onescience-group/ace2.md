# OneScience-Group/ACE2

## Resumen

ACE2 es un modelo de emulación atmosférica global desarrollado por equipos del Allen Institute for AI, el Geophysical Fluid Dynamics Laboratory (GFDL) y colaboradores, y distribuido en Hugging Face por OneScience-Group. El modelo simula de forma autorregresiva la atmósfera global a intervalos de seis horas a partir de estados atmosféricos y forzamiento externo (como la temperatura superficial del mar), con correcciones físicas duras sobre los presupuestos de masa de aire seco y de humedad. Está diseñado para reproducir tanto variabilidad subestacional como respuestas decadales, cubriendo escalas desde la predicción meteorológica hasta la estadística climática de largo plazo.

La arquitectura se basa en un operador neuronal de Fourier esférico (spherical Fourier neural operator, SFNO) que aprende transiciones atmosféricas globales sobre una rejilla de un grado. El modelo trabaja con 50 canales de estado en ocho niveles verticales y una resolución espacial de 180×360. La innovación principal es la incorporación de correcciones físicas duras que garantizan la conservación de masa de aire seco y el cierre del presupuesto global de humedad tras cada paso autorregresivo.

Este repositorio de Hugging Face es una reproducción de ingeniería independiente de las especificaciones públicas del ACE2, no el checkpoint oficial del paper. Incluye código de entrenamiento, inferencia y evaluación con un conjunto de datos sintético reducido para validación de ingeniería, y no reclama compatibilidad con los pesos oficiales del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spherical Fourier neural operator (SFNO) con correcciones fisicas duras |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (emulacion autorregresiva de 6 h por paso; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y codigo) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch checkpoint (.pt); pesos oficiales del paper en https://doi.org/10.57967/hf/5377 |

## Arquitectura y entrenamiento

ACE2 emplea un operador neuronal de Fourier esférico que aprende la transicion de estados atmosfericos globales sobre una rejilla de un grado (180×360) con 50 canales y ocho niveles verticales. El modelo opera de forma autorregresiva en pasos de seis horas, tomando como entrada el estado atmosferico global y forzamiento externo variable en el tiempo, como la temperatura superficial del mar. Tras cada paso se aplican correcciones fisicas duras que imponen la conservacion de la masa de aire seco y el cierre del presupuesto global de humedad.

Segun la model card, el paper original entrena modelos separados sobre reanalisis ERA5 y sobre simulaciones historicas del modelo SHiELD. El objetivo de entrenamiento es un MSE autorregresivo a dos pasos de seis horas, seguido de las correcciones fisicas. Este repositorio concreto usa un conjunto de datos sintetico reducido que conserva las dimensiones reales `[N,T,50,180,360]`, la rejilla, los canales, los niveles y la relacion temporal de seis horas, pero reduce el numero de muestras, la escala del modelo y las epocas. La configuracion por defecto reduce la anchura del SFNO y los modos espectrales sin alterar las dimensiones de datos ni el objetivo a dos pasos.

## Capacidades

- Emulacion atmosferica global autorregresiva a intervalos de seis horas sobre rejilla de un grado.
- Simulacion de variabilidad climatica subestacional y de respuestas forzadas a escala decadal.
- Aplicacion de correcciones fisicas duras: conservacion de masa de aire seco y cierre del presupuesto global de humedad.
- Generacion de estados atmosfericos a plazos de 6, 12 y 18 horas con correccion fisica en cada paso.
- Evaluacion con RMSE ponderado por latitud, R² de media global, skill frente a persistencia y errores de cierre de masa y humedad.
- Entrenamiento distribuido multi-GPU mediante `torchrun`.
- Soporte de ejecucion en GPU y en DCU (aceleradores domesticos) con DTK 25.04.2 o superior.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM; es un modelo cientifico de emulacion fisica.

## Casos de uso

- Emulacion atmosferica global: ejecutar pronosticos autorregresivos de seis horas sobre una rejilla de un grado para generar trayectorias atmosfericas de corto y medio plazo sin resolver las ecuaciones primitivas.
- Simulacion fisicamente restringida: validar que las correcciones duras mantienen la conservacion de masa de aire seco y el cierre del presupuesto global de humedad a lo largo de la integracion.
- Validacion de ingenieria local: comprobar el pipeline completo con datos sinteticos estructurados de 50 canales, ocho niveles y rejilla 180×360 antes de escalar a datos reales.
- Investigacion climatica de largo plazo: analizar estadisticas climaticas y respuestas forzadas (por ejemplo, ante cambios en la temperatura superficial del mar) mediante integraciones prolongadas.
- Entrenamiento distribuido en cluster: validar flujos de trabajo de entrenamiento multi-GPU y gestion de checkpoints con `torchrun` en ocho procesos por nodo.
- Evaluacion comparativa de emuladores: usar las metricas incluidas (RMSE ponderado por latitud, R² global, skill frente a persistencia) para comparar el emulador con lineas base.
- Prototipado en hardware no NVIDIA: ejecutar entrenamiento e inferencia en DCU con el entorno `onescience[earth-dcu]` para entornos con aceleradores domesticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados sobre datos sinteticos validan unicamente la ingenieria y no representan el rendimiento formal del paper. El paper asociado (doi:10.1038/s41612-025-01090-0) contiene los resultados oficiales, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- Se recomienda GPU o DCU para entrenamiento e inferencia; la CPU solo sirve para validacion de conectividad con la configuracion de muestra pequena por defecto.
- Para DCU se requiere DTK 25.04.2 o superior (o la version recomendada por OneScience para el cluster en uso).
- Entorno GPU: Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12` y `gxx_linux-64=12`, e instalacion de `onescience[earth-gpu]`.
- Entorno DCU: Python 3.11 e instalacion de `onescience[earth-dcu]`.
- Entrenamiento multi-GPU documentado con `torchrun --nproc_per_node=8 --nnodes=1`.
- VRAM estimada para inferencia: no disponible.
- GPU concretas recomendadas (A100, H100, RTX 4090, etc.): no disponibles en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros emuladores atmosfericos comparables (por ejemplo, GraphCast, FourCastNet o Pangu-Weather) ni cifras de rendimiento de ACE2 que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Este repositorio es una reproduccion de ingenieria independiente, no el checkpoint oficial del paper; no reclama compatibilidad con los pesos oficiales (https://doi.org/10.57967/hf/5377).
- El conjunto de datos incluido es sintetico y reducido; no representa las distribuciones ni la escala oficiales de ERA5 o SHiELD.
- Los resultados de evaluacion sobre datos sinteticos validan solo la ingenieria y no deben interpretarse como rendimiento cientifico real.
- El modelo esta orientado a emulacion atmosferica; no es un modelo de lenguaje y no soporta generacion de texto, codigo, tool calling ni agentes.
- Idioma de documentacion y codigo: ingles.
- Riesgo de alucinacion en el sentido de los LLM: no aplica; el riesgo relevante es la deriva fisica en integraciones autorregresivas largas, mitigada parcialmente por las correcciones duras.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el usuario debe verificar la licencia de los datos de entrenamiento y de los pesos oficiales del paper antes de un despliegue en produccion.
- La configuracion por defecto reduce anchura del SFNO, modos espectrales y epocas, por lo que la capacidad del modelo incluido es inferior a la del modelo descrito en el paper.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/ACE2
- Paper (DOI): https://doi.org/10.1038/s41612-025-01090-0
- Checkpoint oficial ACE2-ERA5 (DOI): https://doi.org/10.57967/hf/5377
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- OneCode (entorno de programacion AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
