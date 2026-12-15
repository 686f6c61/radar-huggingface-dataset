# wusmai/daoct_retinal_seg_uwco-weights

## Resumen

`daoct_retinal_seg_uwco-weights` es el repositorio de pesos del bundle MONAI `daoct_retinal_seg_uwco`, publicado por el usuario `wusmai` y desarrollado en la Universidad de Washington en San Luis (WUSTL). Contiene un checkpoint de segmentacion de capas retinianas en imagenes de tomografia de coherencia optica (OCT), entrenado en el marco del DA-OCT Challenge, con arquitectura de tipo RETFound (un ViT preentrenado sobre imagenes oftalmologicas y adaptado a segmentacion densa).

El modelo resuelve la segmentacion semantica de 10 clases de capas y estructuras retinianas sobre escaneos OCT. Su relevancia practica es que es un checkpoint verificado por el challenge: obtuvo una puntuacion oficial de 0,80372 en la plataforma oficial y 0,80490 en una reproduccion fiel del pipeline del equipo sobre las 658 imagenes del conjunto de test oculto, con inferencia determinista y mascaras reproducibles byte a byte.

Los pesos se distribuyen como fichero independiente (`model.pt`, 1388 MB) declarado en el `large_files.yml` del bundle MONAI Model Zoo; la documentacion completa, la cadena de procedencia y el mapa de etiquetas de 10 clases residen en el propio bundle. La licencia es BSD 2-Clause y el autor indica explicitamente uso solo para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Segmentacion densa de tipo RETFound (transformer ViT preentrenado en imagenes oftalmologicas, adaptado a segmentacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye un unico checkpoint `model.pt` en precision original |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | BSD 2-Clause, uso solo para investigacion |
| Formato de pesos | PyTorch (`models/model.pt`, 1388 MB), integrado como bundle MONAI |
| Modalidad de entrada | imagenes OCT (tomografia de coherencia optica) |
| Numero de clases de salida | 10 (mapa de etiquetas definido en el bundle) |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El checkpoint es un modelo de segmentacion densa "estilo RETFound": parte de un backbone transformer de tipo ViT preentrenado con imagenes oftalmologicas y se adapta a la tarea de segmentacion de capas retinianas sobre escaneos OCT. El autor lo describe como el checkpoint de segmentacion verificado por el challenge, con un fichero `model.pt` de unos 1,3 GB.

No se dispone de detalles sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni la existencia de fases de ajuste fino supervisado, RLHF o DPO (no aplicables en un modelo de vision). El autor indica que los pesos alojados estan "scrubbed" respecto a la seccion S: los componentes DeviceGAN quedan excluidos por politica y no estan presentes en ningun fichero alojado. La validacion reportada incluye una puntuacion oficial de 0,80372, una reproduccion fiel del pipeline original sobre las 658 imagenes del test oculto con 0,80490, y una rerun por la ruta del bundle cuyas mascaras son identicas byte a byte a las de la ejecucion original (sha256, 658/658), con un Dice medio por clase que coincide dentro de 4e-05.

## Capacidades

- Segmentacion semantica de imagenes OCT en 10 clases de capas y estructuras retinianas.
- Inferencia determinista: la ruta del bundle reproduce las mascaras byte a byte respecto al pipeline original.
- Integracion nativa como bundle MONAI Model Zoo, con ficheros grandes declarados en `large_files.yml`.
- Ejecucion sobre GPU o CPU mediante el runtime de MONAI (PyTorch).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se reportan capacidades de vision general (VQA, deteccion, clasificacion) fuera de la segmentacion OCT.

## Casos de uso

- Segmentacion automatizada de capas retinianas en cohortes de investigacion: el modelo procesa escaneos OCT y devuelve mascaras de 10 clases, adecuado para estudios retrospectivos donde se necesita una segmentacion reproducible y verificada contra un challenge.
- Replicacion de resultados de un challenge: al ser un checkpoint verificado con puntuacion oficial (0,80372) y rerun determinista, sirve para reproducir y auditar los resultados publicados por el equipo en el DA-OCT Challenge.
- Evaluacion comparativa de pipelines de segmentacion: la ruta del bundle MONAI permite comparar de forma controlada frente a otros bundles del zoo sobre el mismo conjunto de 658 imagenes de test oculto.
- Control de calidad en anotacion de datos: las mascaras del modelo pueden usarse como preanotacion para revisores humanos en la construccion de datasets OCT etiquetados.
- Investigacion traslacional en oftalmologia: cuantificacion del grosor de capas retinianas en estudios de enfermedades retinianas, siempre en el marco de uso solo para investigacion.
- Integracion en flujos MONAI de despliegue hospitalario de investigacion: el bundle se carga con el runtime de MONAI y se ejecuta con inferencia determinista, lo que facilita la trazabilidad de resultados.
- Validacion de infraestructura de bundles: sirve como caso de prueba de la mecanica de `large_files.yml` y del consumo de pesos alojados externamente en el MONAI Model Zoo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuacion oficial del challenge | 0,80372 |
| Rerun fiel del pipeline del equipo (658 imagenes de test oculto) | 0,80490 |
| Concordancia bundle-path vs. ejecucion original | Mascaras identicas byte a byte (sha256, 658/658); Dice medio por clase con diferencia <= 4e-05 |
| Determinismo | Inferencia determinista verificada |

No se han publicado en la informacion disponible resultados por clase (Dice por clase), ni comparativas numericas con otros modelos del challenge.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 1388 MB en `model.pt`; en precision FP32 el modelo completo ronda los 1,4 GB de pesos, por lo que la inferencia cabe holgadamente en GPU consumer de 8 GB o mas, asumiendo margen para activaciones de segmentacion.
- GPU recomendadas: cualquier GPU con >= 8 GB de VRAM es suficiente; se recomienda RTX 3060/4060 o superior para lotes grandes. Para procesar cohortes completas, A100 o H100 reducen el tiempo total.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas; tambien es viable en CPU para inferencia puntual, con mayor latencia.
- Opciones de despliegue: runtime de MONAI Model Zoo (PyTorch), con carga del bundle `daoct_retinal_seg_uwco` y descarga de los pesos desde este repositorio. No se documentan exportaciones a ONNX, TensorRT ni otros formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `daoct_retinal_seg_uwco-weights` | Segmentacion OCT (RETFound-style) | no disponible | no aplica | 0,80372 oficial / 0,80490 rerun | BSD 2-Clause (solo investigacion) | Hugging Face + MONAI Model Zoo |
| Otros bundles del MONAI Model Zoo | Segmentacion medica | no disponible | no aplica | no disponible | variable | MONAI Model Zoo |
| RETFound (modelo base) | Backbone ViT oftalmologico | no disponible | no aplica | no disponible | no disponible | Repositorio del autor original |

No se dispone de datos numericos de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia BSD 2-Clause con restriccion explicita de "research use only": no esta autorizado el uso comercial segun la model card.
- El modelo esta entrenado y validado sobre el dataset del DA-OCT Challenge; su generalizacion a otros dominios de OCT (distintos escaneres, poblaciones o protocolos de adquisicion) no esta documentada.
- Los componentes DeviceGAN fueron eliminados de los pesos alojados por politica; cualquier pipeline que dependa de ellos no puede reproducirse con estos ficheros.
- No se publican metricas por clase ni analisis de sesgos por subgrupo (edad, etnia, patologia), por lo que se desconoce el comportamiento en clases raras.
- Riesgo de alucinacion de mascaras: como todo modelo de segmentacion, puede producir segmentaciones plausibles pero incorrectas en imagenes fuera de distribucion; no debe usarse como diagnostico clinico.
- No se especifican requisitos de preprocesado mas alla de los definidos en el bundle; usar los pesos fuera del bundle puede invalidar la reproducibilidad byte a byte reportada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es minimo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wusmai/daoct_retinal_seg_uwco-weights
- Bundle MONAI Model Zoo `daoct_retinal_seg_uwco`: no disponible en la informacion proporcionada (referenciado en la model card como origen de la documentacion completa y del mapa de 10 clases)
- DA-OCT Challenge: no disponible (sin URL en la informacion proporcionada)
- Paper o blog del modelo: no disponible
- Demo: no disponible
