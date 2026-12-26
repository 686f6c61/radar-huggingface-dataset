# XavierJiezou/arch2dc-models

## Resumen

Arch2DC es un modelo de reconstruccion de mallas 3D para odontologia, desarrollado por XavierJiezou, que aborda la reconstruccion del incisivo central maxilar (diente 11) a partir de un escaneo intraoral defectuoso al que se le ha eliminado digitalmente la corona. El sistema emplea un enfoque de dos etapas: una primera etapa basada en AdaPoinTr que reconstruye la nube de puntos de la corona (con supervision local de la corona y de color RGB, con α = 1,0 y γ = 0,2), seguida de una segunda etapa basada en Shape As Points que genera la malla final, con supervision tanto local como del segmento anterior (β = 0,9 y δ = 0,05).

El modelo se distribuye como checkpoints de PyTorch (formato .pth para la etapa I y .pt para la etapa II) en un repositorio de 1,1 GB en Hugging Face, con tres pares de semillas (42, 43 y 44) entrenados sobre un conjunto de 329 escaneos (230 de entrenamiento, 66 de validacion y 33 de prueba emparejados). Los resultados publicados muestran un error medio de la corona visible de 0,431 ± 0,126 mm y una consistencia de normales de 0,833 ± 0,018.

Su relevancia actual radica en que la reconstruccion automatica de coronas en diseno protésico digital puede reducir el tiempo de modelado manual, aunque el autor advierte explicitamente que se trata de un punto de partida de investigacion y no de una herramienta clinica lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos etapas: AdaPoinTr (etapa I, reconstruccion de nube de puntos) + Shape As Points (etapa II, refinado de malla) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | en (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pth para etapa I, .pt para etapa II) |

## Arquitectura y entrenamiento

El pipeline consta de dos redes independientes que deben emparejarse por semilla. La etapa I, basada en AdaPoinTr (un transformer de completado de nubes de puntos), reconstruye la nube de puntos de la corona a partir de la malla defectuosa de entrada (X1), con supervision local de la corona y de informacion RGB (α = 1,0, γ = 0,2). La etapa II, basada en Shape As Points, refina la nube de puntos para producir una malla cerrada, con supervision local y del segmento anterior (β = 0,9, δ = 0,05).

El conjunto de datos comprende 329 escaneos: 230 de entrenamiento, 66 de validacion y 33 de prueba emparejados. Los defectos fueron simulados digitalmente sobre el diente 11 de un unico centro. Se publican tres pares de checkpoints correspondientes a las semillas 42, 43 y 44, con epocas seleccionadas de 133/35, 196/70 y 163/85 respectivamente. La etapa I guarda el diccionario de estado directamente; la etapa II lo almacena bajo la clave `state_dict` e incluye en `run_identity.stage1_checkpoint_sha256` el identificador de su pareja de etapa I.

## Capacidades

- Reconstruccion de nube de puntos de la corona del incisivo central maxilar a partir de una malla defectuosa.
- Generacion de malla cerrada, de componente unico y sin auto-intersecciones (99/99 mallas en la evaluacion).
- Refinado de malla con supervisacion del segmento anterior de la arcada.
- Procesamiento de mallas 3D en formato .ply como entrada y salida.
- Inferencia sobre un unico escaneo de entrada (la malla defectuosa X1).
- No incluye capacidades de texto, vision 2D, audio ni tool calling; es un modelo especializado de vision 3D.

## Casos de uso

- Diseno asistido de coronas en laboratorios digitales: el modelo reconstruye una propuesta de corona completa en dos pasos (nube de puntos y malla) que el protésico puede revisar y refinar manualmente en el CAD dental.
- Investigacion en reconstruccion de superficies dentales: el pipeline y los checkpoints permiten reproducir los resultados del estudio y comparar variantes de supervision (local frente a segmento anterior).
- Generacion de datos sinteticos para entrenar otros modelos: las coronas reconstruidas pueden servir como materiales de partida para aumentacion de datos en entornos controlados.
- Evaluacion academica de metodos de completado de formas 3D: la combinacion AdaPoinTr + Shape As Points es una referencia reproducible con metricas publicadas (error de corona visible, F-score, consistencia de normales).
- Prototipado en entornos de investigacion clinica: con un error medio de corona visible de 0,431 mm, el modelo puede emplearse para estudiar la viabilidad de propuestas automaticas antes de la validacion clinica completa.
- Integracion en pipelines de investigacion de imagen dental: la etapa I produce archivos .ply y la etapa II los refina, lo que permite insertar pasos de validacion intermedios (comprobacion de cerramiento, manifolds) antes de continuar.

## Benchmarks y rendimiento

| Metrica | Grupo C |
|---|---:|
| Error medio de corona visible (mm) | 0,431 ± 0,126 |
| P95 de corona visible (mm) | 0,994 ± 0,215 |
| F-score de corona | 0,278 ± 0,087 |
| Consistencia de normales de corona | 0,833 ± 0,018 |
| F-score de segmento anterior | 0,882 ± 0,014 |
| Consistencia de normales de segmento anterior | 0,958 ± 0,004 |
| Error de vecindad dentro de 1,0 mm (mm) | 0,432 ± 0,077 |

Los valores corresponden a la media de las semillas 42, 43 y 44 calculada por escaneo y luego promediada con desviacion estandar muestral. El F-score usa un umbral normalizado de 0,01. La distancia de corona visible se mide de la referencia a la prediccion. No se publican comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 1,1 GB en checkpoints, lo que da una cota inferior orientativa de memoria en funcion de la precision de los pesos.
- GPUs recomendadas: no disponible; los modelos AdaPoinTr y Shape As Points se han ejecutado historicamente en GPUs NVIDIA de gama alta, pero no se especifica hardware en la model card.
- Encaje en GPU de consumo: no confirmado; el tamaño de los checkpoints (1,1 GB en total para tres pares) sugiere que podria caber en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: inferencia mediante los scripts `inference_stage1.py` e `inference_stage2.py` del repositorio GitHub del proyecto; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a modelos 3D de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arch2DC (este modelo) | Reconstruccion 3D de corona, dos etapas | no disponible | no aplica | no disponible | Hugging Face, 1,1 GB |
| AdaPoinTr | Completado de nubes de puntos | no disponible | no aplica | no disponible | Libreria de referencia del componente etapa I |
| Shape As Points | Refinado de nubes a mallas | no disponible | no aplica | no disponible | Libreria de referencia del componente etapa II |
| Modelos genericos de reconstruccion dental | no disponible | no disponible | no aplica | no disponible | no disponible |

No se han encontrado comparativas directas con modelos equivalentes de reconstruccion de coronas dentales en la informacion disponible.

## Limitaciones y advertencias

- Los modelos se evaluaron sobre defectos simulados digitalmente del diente 11 (incisivo central maxilar) de un unico centro; la generalizacion a otros dientes, centros o escaneos clinicos reales no esta validada.
- El autor indica explicitamente que el modelo es un punto de partida de investigacion y que el uso clinico requeriria evaluar contactos proximales, oclusion, ajuste marginal y color.
- No se distribuyen escaneos clinicos junto con los pesos; la reproducion se limita a datos sinteticos.
- No se publica informacion sobre licencia, por lo que no se puede confirmar el uso comercial permitido.
- El F-score de corona es bajo (0,278 ± 0,087), aunque la consistencia de normales y las metricas del segmento anterior son mejores; conviene interpretar el resultado con cautela.
- El efecto de la supervision de arcada en la etapa II sobre el error de vecindad vario segun la semilla, lo que senala cierta inestabilidad entre semillas.
- Los archivos deben emparejarse por semilla y verificarse contra `arch2dc/SHA256SUMS`; usar checkpoints de semillas distintas puede degradar la calidad.
- No hay datos de sesgos ni de comportamiento en poblaciones diversas mas alla del unico centro del estudio.

## Enlaces

- Hugging Face: https://huggingface.co/XavierJiezou/arch2dc-models
- Archivos del modelo: https://huggingface.co/XavierJiezou/arch2dc-models/tree/main/arch2dc
- Codigo, instalacion y resultados: https://github.com/XavierJiezou/Arch2DC
