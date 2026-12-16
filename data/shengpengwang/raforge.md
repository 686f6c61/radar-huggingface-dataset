# ShengpengWang/RaForge

## Resumen

RaForge es un modelo de difusion desarrollado por Shengpeng Wang que sintetiza mapas de intensidad radar (rango-azimut) a partir de dos fotogramas consecutivos de ocupacion LiDAR. El problema que resuelve es la generacion de datos radar simulados realistas, una tarea relevante para el desarrollo y validacion de sistemas de conduccion autonoma, donde los sensores radar son costosos de adquirir y anotar en comparacion con LiDAR. El modelo se distribuye como dos checkpoints independientes, uno por sensor radar objetivo: `kradar` (hardware RETINA-4ST) y `radelft` (hardware Texas Instruments MMWCAS-RF-EVM).

La propuesta tecnica es un prior fisico modulado: un kernel de respuesta aprendido en rango y azimut expande los picos dispersos de reflectores LiDAR en un prior de eco, y el modelo de difusion predice el residuo alrededor de ese prior, con ruido direccional modelado por los mismos kernels de respuesta. Cada checkpoint ocupa 167,1 MiB en FP32 y opera sobre rejillas de 128x128 (rango x azimut). La licencia MIT y el formato safetensors facilitan su integracion en pipelines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con prior fisico estructurado (respuesta rango-azimut) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de simulacion, no de lenguaje) |
| Tipos de cuantizacion | FP32 (pesos liberados en FP32; no se documentan otras cuantizaciones) |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, 167,1 MiB por checkpoint) |
| Entrada | tensor `(2, 128, 128)` o `(batch, 2, 128, 128)` en `[0, 1]` |
| Salida | tensor `(batch, 128, 128)` en `[0, 1]` |
| Pasos de difusion | 16 pasos deterministas por defecto (horario coseno de 100 pasos en entrenamiento) |
| Libreria | raforge |

## Arquitectura y entrenamiento

RaForge combina un prior fisico con un modelo de difusion generativo. A partir de dos fotogramas LiDAR de ocupacion, un kernel de respuesta aprendido en las dimensiones de rango y azimut transforma los reflectores dispersos en un prior de eco radar. El modelo de difusion predice entonces un residuo sobre ese prior, y el ruido direccional se conforma con los mismos kernels de respuesta. Esta estructura reduce el espacio de busqueda del modelo generativo al incorporar la fisica de propagacion del radar como sesgo inductivo.

El entrenamiento se realizo por separado para cada sensor radar objetivo: un checkpoint para K-Radar (RETINA-4ST) y otro para RaDelft (Texas Instruments MMWCAS-RF-EVM). No se dispone de informacion sobre el numero de tokens o muestras de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de refinamiento como RLHF o DPO (no aplicables a un modelo de simulacion). El horario de difusion en entrenamiento es coseno de 100 pasos, y la inferencia por defecto usa 16 pasos deterministas con semilla para el ruido inicial direccional.

## Capacidades

- Sintesis de mapas de intensidad radar (rango-azimut) a partir de dos fotogramas LiDAR consecutivos.
- Modelado de la respuesta fisica del radar mediante kernels aprendidos de rango y azimut.
- Generacion determinista con control de semilla para el ruido inicial direccional.
- Soporte de inferencia por lotes (`batch` en la entrada).
- Dos checkpoints especializados por hardware radar: `kradar` (RETINA-4ST) y `radelft` (MMWCAS-RF-EVM).
- Verificacion de integridad de pesos mediante checksums SHA-256.
- API de Python (`RaForgePipeline`) y CLI (`raforge inspect`, `raforge predict`).
- Preprocesado integrado (`raforge.preprocessing.prepare_ra_grid`) con recorte, mascara de rango y normalizacion por fotograma.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni agentes.

## Casos de uso

- Generacion de datos radar sinteticos para entrenamiento: el modelo produce mapas de intensidad radar realistas a partir de LiDAR existente, permitiendo ampliar datasets de conduccion autonoma sin adquirir hardware radar adicional. Es adecuado porque cada checkpoint esta especializado en el hardware radar objetivo.
- Validacion de pipelines de percepcion radar: los equipos pueden generar entradas radar sinteticas con semilla fija y reproducibles para probar modulos de deteccion o segmentacion antes de disponer de datos reales.
- Simulacion de sensores en gemelos digitales: en entornos de simulacion de vehiculos, RaForge permite sustituir el sensor radar fisico por una generacion a partir del LiDAR simulado, manteniendo coherencia fisica gracias al prior de eco.
- Aumento de datos para investigacion en fusion LiDAR-radar: el modelo genera pares LiDAR-radar alineados que pueden usarse para entrenar redes de fusion multimodal con mayor volumen de datos.
- Pruebas de robustez y estres de sensores: con la semilla y los pasos de difusion controlables, se pueden generar variaciones del mapa radar para evaluar la sensibilidad de sistemas de percepcion a cambios en la respuesta del sensor.
- Desarrollo de modelos de difusion para sensores automotrices: la arquitectura de prior fisico modulado sirve como referencia para investigar la sintesis de otras modalidades (camaras, ultrasonidos) con sesgos fisicos similares.
- Docencia e investigacion en conduccion autonoma: el paquete ligero (167,1 MiB por checkpoint, licencia MIT) permite reproducir experimentos de simulacion radar en entornos academicos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos FP32 ocupan 167,1 MiB por checkpoint, por lo que la huella de memoria es reducida y cabe en GPUs consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA para PyTorch; el modelo tambien puede ejecutarse en CPU (`device = "cuda" if torch.cuda.is_available() else "cpu"` en el ejemplo oficial).
- Cabe en GPU consumer: si, dado el tamano reducido de los pesos (167,1 MiB en FP32) y la rejilla de 128x128.
- Opciones de despliegue: paquete Python `raforge` (instalacion via `pip install .` desde el repositorio), CLI `raforge inspect` y `raforge predict`, y carga de pesos locales con `RaForgePipeline.from_pretrained`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. RaForge es una propuesta especifica de simulacion radar a partir de LiDAR con difusion y prior fisico; no se han identificado alternativas directas con datos verificables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RaForge | no disponible (167,1 MiB FP32 por checkpoint) | no aplica | no disponible | MIT | Hugging Face y GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en dos sensores radar concretos (`kradar` y `radelft`); no generaliza a otros hardwares radar sin reentrenamiento.
- La entrada debe ser una rejilla de ocupacion LiDAR de 128x128 en el orden nativo de bins de la adquisicion de entrenamiento; las filas 0 a 5 estan enmascaradas.
- La salida es intensidad radar relativa al fotograma en `[0, 1]`; la normalizacion por fotograma elimina la escala absoluta de potencia, por lo que no sirve para estimar potencia radar absoluta.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo generativo de difusion, la salida es estocastica y depende de la semilla.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datasets de entrenamiento (K-Radar, RaDelft) que podrian afectar a la redistribucion de datos derivados.
- No es un modelo de lenguaje: no soporta tareas de texto, codigo, razonamiento ni agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion externa de la comunidad.
- La libreria `raforge` requiere Python 3.10+ y un build de PyTorch compatible con CUDA para inferencia en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/ShengpengWang/RaForge
- Sitio del proyecto: https://shengpeng.wang/raforge/
- Repositorio GitHub: https://github.com/wsp666/RaForge
- Model files: https://huggingface.co/ShengpengWang/RaForge/blob/main/checkpoints.json
- Checksums SHA-256: https://huggingface.co/ShengpengWang/RaForge/blob/main/SHA256SUMS
