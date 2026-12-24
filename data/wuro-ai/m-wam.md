# WURO-AI/M-WAM

## Resumen

M-WAM (Motion-Centric World Action Model) es un modelo de accion y prediccion para manipulacion robotica desarrollado por WURO-AI junto con investigadores de la Shanghai Jiao Tong University y la National University of Singapore, presentado en ICLR 2027. En lugar de generar fotogramas futuros en RGB, el modelo predice trayectorias 3D densas alineadas con cada pixel (mapas de movimiento) y aprende las acciones del robot conjuntamente con ese movimiento, lo que le permite generar acciones directamente en despliegue sin necesidad de imaginar el futuro visualmente.

El modelo parte del backbone de generacion de imagenes PixelDiT-1300M-1024px de NVIDIA (unos 1300 millones de parametros) afinado sobre datos de manipulacion simulada (RoboTwin 2.0 y LIBERO). Su relevancia radica en dos ventajas medidas: un aumento de 10,9 puntos de exito sobre modelos que predicen fotogramas en RoboTwin 2.0 (93,1% frente a 82,2%) y un coste de inferencia mucho menor (81 ms por chunk de accion y 3,5 GB de VRAM en una RTX 4090), lo que lo hace adecuado para control roboticos en tiempo real en hardware de consumo.

Los pesos del modelo estan anunciados como "proximos" en el repositorio de Hugging Face; el codigo de inferencia y evaluacion ya esta disponible en GitHub. La licencia heredada de PixelDiT es no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de generacion de imagenes PixelDiT (transformer de difusion por bloques/pixelado) adaptado a prediccion de movimiento 3D y accion; detalles completos no disponibles |
| Parametros totales | ~1300 millones (heredados del backbone PixelDiT-1300M-1024px; no se indica si hay parametros anadidos en la rama de accion) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo orientado a robotica, no a texto) |
| Licencia | NSCLv1 (NVIDIA Source Code License-NC), uso no comercial; codigo bajo Apache 2.0 |
| Formato de pesos | no disponible (pesos aun no publicados; checkpoints "proximos") |

## Arquitectura y entrenamiento

M-WAM se construye sobre PixelDiT-1300M-1024px, un backbone de generacion de imagenes de NVIDIA. En lugar de predecir el siguiente fotograma RGB, el modelo predice mapas de movimiento 3D densos y alineados con los pixeles (trayectorias de todos los puntos de la escena), y aprende de forma conjunta la rama de accion del robot a partir de esa representacion de movimiento. En inferencia, la rama de accion genera acciones directamente sin necesidad de generar el futuro visual, lo que reduce drasticamente el coste computacional.

El entrenamiento utiliza dos conjuntos de datos publicados en el Hub con geometria por fotograma para calcular el movimiento 3D denso: M-WAM-RoboTwin (27.497 demos, ~491 GB) y M-WAM-LIBERO (2.000 demos con 3 renderizados cada uno, ~316 GB). No se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se empleo RLHF o DPO (no aplicable habitualmente en robotica; no disponible). La innovacion principal es cambiar el objetivo de prediccion de pixeles a movimiento 3D, lo que el autor reporta como +10,9 puntos de exito con el mismo modelo y los mismos datos.

## Capacidades

- Prediccion de mapas de movimiento 3D densos y alineados con pixeles (trayectorias de puntos de la escena).
- Generacion de acciones para manipulacion robotica (una accion o chunk de acciones por paso de control) sin generar fotogramas futuros.
- World action model: aprende conjuntamente la dinamica del entorno (en forma de movimiento) y la politica de accion.
- Evaluado en entornos simulatorios RoboTwin 2.0, LIBERO y LIBERO-Plus, y con demostraciones en robot real (empaquetado en bolsa).
- Inferencia rapida: 81 ms por chunk de accion con 3,5 GB de VRAM en RTX 4090.
- Soporte de tool calling / function calling: no disponible (no es un modelo de texto).
- Capacidades multilingues: no disponibles.
- Capacidades especiales: prediccion de movimiento 3D en lugar de RGB; rama de accion desacoplada de la generacion visual.

## Casos de uso

- Manipulacion robotica en simulacion (benchmark RoboTwin 2.0): el modelo puede servir como politica para tareas bimanuales como levantar una olla; alcanza 93,1% de exito en el benchmark, lo que lo hace adecuado como baseline o componente en pipelines de investigacion.
- Evaluacion en suites estandar de robotica (LIBERO, LIBERO-Plus): permite comparar directamente con otras politicas de manipulacion usando el codigo de evaluacion publicado.
- Control en tiempo real en robot real: con 81 ms por chunk de accion y solo 3,5 GB de VRAM, puede ejecutarse en una GPU de consumo (RTX 4090) junto al resto del stack de control, facilitando despliegues de bajo coste.
- Investigacion en world models eficientes: al predecir movimiento 3D en lugar de pixeles, sirve como base para estudiar representaciones de dinamica sin el coste de generar fotogramas.
- Prototipado de politicas de manipulacion en laboratorio: la combinacion de bajo consumo de memoria y latencia reducida permite iterar rapido en experimentos con hardware limitado.
- Generacion de datos sinteticos de movimiento: los mapas de movimiento 3D predichos pueden usarse para analizar o aumentar datasets de robotica con geometria coherente.
- Tareas de empaquetado y pick-and-place en entornos controlados: la demostracion en robot real de empaquetado en bolsa indica viabilidad en tareas de manipulacion cotidianas (uso no comercial por licencia).

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Prediccion (RoboTwin 2.0) | Exito (%) |
|---|---:|
| Fotograma futuro (RGB) | 82,2 |
| Movimiento 2D | 86,2 |
| Movimiento 3D (M-WAM) | 93,1 |

| Coste de inferencia (RTX 4090) | Latencia (ms) | Memoria (GB) |
|---|---:|---:|
| Fast-WAM | 238 | 13,7 |
| ImageWAM | 134 | 10,1 |
| M-WAM | 81 | 3,5 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto (no aplicables a este modelo). Los resultados completos estan en el paper arXiv:2611.37674 y en la pagina del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,5 GB segun la model card (medido en RTX 4090, por chunk de accion).
- GPU recomendadas: RTX 4090 como referencia de los numeros publicados; cualquier GPU con al menos ~4 GB de VRAM libre deberia ser suficiente en teoria, aunque no se han publicado pruebas en otras GPUs.
- Cabe en GPU de consumo: si, segun los datos de la model card (3,5 GB en RTX 4090).
- Opciones de despliegue: codigo de inferencia y evaluacion en GitHub (https://github.com/WURO-AI/M-WAM); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no disponibles para este tipo de modelo).
- Latencia y throughput: 81 ms por chunk de accion en RTX 4090; throughput exacto no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Exito RoboTwin 2.0 (%) | Latencia (ms) | Memoria (GB) | Licencia |
|---|---|---:|---:|---:|---|
| M-WAM | Movimiento 3D + accion | 93,1 | 81 | 3,5 | NSCLv1 (no comercial) |
| ImageWAM | Prediccion de imagen + accion | no disponible | 134 | 10,1 | no disponible |
| Fast-WAM | Variante rapida de WAM | no disponible | 238 | 13,7 | no disponible |
| Baseline RGB | Prediccion de fotograma | 82,2 | no disponible | no disponible | no disponible |

Solo se dispone de datos comparativos parciales de los propios modelos WAM de la model card. No hay informacion suficiente para comparar con otras familias de politicas de manipulacion como Diffusion Policy, OpenVLA o pi0 en esta ficha.

## Limitaciones y advertencias

- Licencia no comercial: los pesos derivan de PixelDiT (NSCLv1) y quedan restringidos a uso no comercial; el codigo si es Apache 2.0.
- Pesos no publicados todavia: el repositorio anuncia "checkpoints proximos"; actualmente solo hay codigo de inferencia y evaluacion.
- Evaluacion limitada a simulacion y una demostracion en robot real; generalizacion a escenas no vistas no esta cuantificada en la informacion disponible.
- No hay datos sobre sesgos, alucinacion (no es un modelo de lenguaje), idiomas ni cuantizaciones.
- El modelo asume disponibilidad de geometria/movimiento 3D coherente; el rendimiento en escenarios con oclusiones severas o sensores distintos a los de entrenamiento no esta documentado.
- El rendimiento de 81 ms/3,5 GB esta medido en RTX 4090; otras GPUs pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/WURO-AI/M-WAM
- Paper (Hugging Face): https://huggingface.co/papers/2611.37674
- arXiv: https://arxiv.org/abs/2611.37674
- Codigo: https://github.com/WURO-AI/M-WAM
- Pagina del proyecto: https://wuro-ai.github.io/M-WAM/
- Dataset RoboTwin: https://huggingface.co/datasets/WURO-AI/M-WAM-RoboTwin
- Dataset LIBERO: https://huggingface.co/datasets/WURO-AI/M-WAM-LIBERO
- Modelo base PixelDiT: https://huggingface.co/nvidia/PixelDiT-1300M-1024px
- Licencia NSCLv1: https://huggingface.co/nvidia/PixelDiT-1300M-1024px/blob/main/LICENSE
