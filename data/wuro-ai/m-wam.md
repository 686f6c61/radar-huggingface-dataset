# WURO-AI/M-WAM

## Resumen

M-WAM (Motion-Centric World Action Model) es un modelo "world action model" para manipulacion robotica desarrollado por WURO-AI, presentado en ICLR 2027. A diferencia de los enfoques habituales que generan fotogramas futuros en RGB, M-WAM predice trayectorias 3D densas de puntos alineadas con pixeles (mapas de movimiento) y aprende las acciones de forma conjunta con ese movimiento. Esta construido sobre el backbone de generacion de imagenes PixelDiT-1300M-1024px de NVIDIA, con unos 1300 millones de parametros.

La propuesta central es que el modelo del mundo no necesita imaginar pixeles, solo movimiento 3D. Segun el autor, este cambio de objetivo aporta +10.9 puntos de exito en RoboTwin 2.0 respecto a predecir fotogramas, y reduce el coste de inferencia a 81 ms por chunk de accion con 3.5 GB de VRAM en una RTX 4090. En despliegue, la rama de accion genera acciones directamente sin generar el futuro.

Es relevante porque plantea una alternativa mas eficiente y precisa a los world models basados en difusion de video para robotica, con evaluacion en LIBERO, LIBERO-Plus y RoboTwin 2.0. Los pesos estan anunciados como "proximos", aunque el codigo de inferencia y evaluacion ya esta disponible en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de generacion de imagenes PixelDiT (DiT) con rama de accion y prediccion de trayectorias 3D |
| Parametros totales | 1300M (heredados de PixelDiT-1300M-1024px) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de texto) |
| Licencia | NSCLv1 (NVIDIA Source Code License-NC), solo uso no comercial |
| Formato de pesos | no disponible (pesos anunciados como "proximos") |

## Arquitectura y entrenamiento

M-WAM parte de los pesos de PixelDiT-1300M-1024px de NVIDIA y los ajusta (fine-tuning) para manipulacion robotica. En lugar de predecir fotogramas futuros en RGB, el modelo predice mapas de movimiento: trayectorias 3D densas de puntos alineadas con los pixeles de la imagen. Las acciones se aprenden de forma conjunta con esta representacion de movimiento. En inferencia, la rama de accion produce acciones directamente, sin pasar por la generacion del futuro.

El autor reporta que el cambio de objetivo (de fotograma RGB a movimiento 3D) mejora el exito en RoboTwin 2.0 de 82.2% a 93.1%, con el mismo modelo y los mismos datos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF/DPO. La evaluacion se realiza sobre LIBERO, LIBERO-Plus y RoboTwin 2.0.

## Capacidades

- Prediccion de trayectorias 3D densas de puntos (mapas de movimiento) alineadas con pixeles.
- Generacion de acciones robotizadas directamente en despliegue, sin generar fotogramas futuros.
- Modelo del mundo para manipulacion: predice donde ira cada punto, no como se vera la imagen.
- Aprendizaje conjunto de accion y movimiento.
- Evaluacion en entornos simulados de manipulacion (LIBERO, LIBERO-Plus, RoboTwin 2.0).
- No es un modelo de lenguaje: no hay generacion de texto, codigo, matematicas ni tool calling.
- No se reportan capacidades multilingues ni de vision general fuera del dominio de robotica.

## Casos de uso

- Planificacion de manipulacion en simulacion: M-WAM predice trayectorias 3D de puntos y acciones en RoboTwin 2.0, adecuado para entrenar y evaluar politicas antes de pasar a hardware real.
- Control de robot real en tareas de pick-and-place: la rama de accion genera acciones directamente con 81 ms por chunk, lo que permite bucles de control de alta frecuencia en una RTX 4090.
- Benchmarking de world models: sirve como referencia para comparar objetivos de prediccion (RGB frente a movimiento 2D frente a movimiento 3D) en tareas de manipulacion.
- Investigacion en representaciones de movimiento: util para estudiar si predecir movimiento 3D en lugar de pixeles mejora la generalizacion en robotica.
- Evaluacion en LIBERO y LIBERO-Plus: escenarios de manipulacion de objetos con distintos niveles de dificultad para medir transferencia.
- Prototipado academico de world action models: el codigo de inferencia y evaluacion ya esta disponible en GitHub, aunque los pesos aun no.

## Benchmarks y rendimiento

| Predicts (RoboTwin 2.0) | Success (%) |
|---|---|
| Future frame (RGB) | 82.2 |
| 2D motion | 86.2 |
| 3D motion (M-WAM) | 93.1 |

| Inference cost (RTX 4090) | Latency (ms) | Memory (GB) |
|---|---|---|
| Fast-WAM | 238 | 13.7 |
| ImageWAM | 134 | 10.1 |
| M-WAM | 81 | 3.5 |

No se han publicado en la informacion disponible resultados detallados de LIBERO ni LIBERO-Plus; el autor remite al paper y a la pagina del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: 3.5 GB en RTX 4090 segun el autor.
- GPU recomendadas: RTX 4090 (medicion reportada); no se especifican otras.
- Cabe en GPU de consumo: si, con 3.5 GB de VRAM en una RTX 4090.
- Opciones de despliegue: no disponible; el autor remite al repositorio de GitHub para instalacion y evaluacion.
- Latencia y throughput: 81 ms por chunk de accion en RTX 4090, frente a 134 ms de ImageWAM y 238 ms de Fast-WAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RoboTwin 2.0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M-WAM | 1300M | no disponible | 93.1% exito; 81 ms; 3.5 GB | NSCLv1 (no comercial) | Pesos "proximos"; codigo en GitHub |
| ImageWAM | no disponible | no disponible | 134 ms; 10.1 GB | no disponible | no disponible |
| Fast-WAM | no disponible | no disponible | 238 ms; 13.7 GB | no disponible | no disponible |

No se dispone de datos de parametros, contexto ni licencia de ImageWAM y Fast-WAM en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia NSCLv1 (NVIDIA Source Code License-NC): uso exclusivamente no comercial, al derivar de PixelDiT de NVIDIA. El codigo si es Apache 2.0.
- Los pesos del modelo estan anunciados como "proximos"; a fecha de la informacion disponible no se pueden descargar.
- Modelo especifico de robotica: no es un LLM ni un modelo multimodal general; no soporta texto, codigo ni tool calling.
- No se detallan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- El rendimiento reportado se limita a simulacion (RoboTwin 2.0, LIBERO, LIBERO-Plus); no hay evidencia publicada de generalizacion a robots reales en la informacion disponible.
- No se especifican requisitos de licencia adicionales para uso comercial; la restriccion NSCLv1 es vinculante.

## Enlaces

- Hugging Face: https://huggingface.co/WURO-AI/M-WAM
- Paper (Hugging Face): https://huggingface.co/papers/2611.37674
- arXiv: https://arxiv.org/abs/2611.37674
- Codigo: https://github.com/WURO-AI/M-WAM
- Pagina del proyecto: https://wuro-ai.github.io/M-WAM/
- Modelo base: https://huggingface.co/nvidia/PixelDiT-1300M-1024px
- Licencia: https://huggingface.co/nvidia/PixelDiT-1300M-1024px/blob/main/LICENSE
