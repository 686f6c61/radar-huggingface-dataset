# openrobobench/so101-block4cm-into-bin-act

## Resumen

so101-block4cm-into-bin-act (denominado so101_m01_act en la model card) es una política de robótica basada en la arquitectura ACT (Action Chunking with Transformers) desarrollada por OpenRoboBench como línea base oficial de su misión M01 dentro del benchmark SO-ARM101. El modelo controla un brazo robótico SO-101 en una tarea concreta de manipulación simulada: coger un cubo de 4 cm y depositarlo dentro de un contenedor (bin).

La política consume las imágenes de dos cámaras (frontal y de muñeca) junto con las 6 posiciones articulares actuales y produce como salida 6 objetivos articulares, generando predicciones en bloques de 100 acciones (action chunking). Se ha entrenado con 50 demostraciones grabadas en simulación (11.329 fotogramas a 30 fps) mediante entrenamiento supervisado comportamiento-clonado estándar, sin refuerzo.

Su relevancia radica en que actúa como referencia reproducible y verificable del leaderboard OpenRoboBench: cualquier investigador puede ejecutarla sin robot físico en su propio ordenador mediante el kit de simulación y comparar directamente su propia política LeRobot contra un score oficial medible (68 % de éxito en 136/200 episodios). Es un modelo pequeño (51,7 M parámetros) diseñado para validar pipelines de inferencia y evaluación, no para competir por rendimiento máximo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), backbone visual ResNet-18 |
| Parámetros totales | 51.668.614 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de acción de 100 pasos) |
| Tipos de cuantización | No disponible (los pesos se cargan en `model.safetensors`; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (política de robótica; no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (LeRobot v0.7.0) |

## Arquitectura y entrenamiento

La arquitectura es ACT (Action Chunking with Transformers): un transformer que consume las observaciones multimodales (dos cámaras RGB codificadas con un backbone ResNet-18 preentrenado en ImageNet) y el estado articular de 6 grados de libertad, y predice de golpe una secuencia ("chunk") de 100 acciones articulares. Por defecto se ejecuta el chunk completo sin temporal ensembling, tal como en el leaderboard; la model card indica que activando `temporal_ensemble_coeff` = 0,05 y `n_action_steps` = 1 el movimiento resulta más suave, a costa de requerir GPU y arriesgar el éxito en misiones precisas como apilado (M03).

Los datos de entrenamiento son 50 demostraciones de la tarea registradas en simulación (11.329 fotogramas a 30 fps). El entrenamiento se realizó durante 20.000 pasos con batch de 16, optimizador AdamW y learning rate de 1e-05. No se documenta RLHF ni DPO; es entrenamiento por clonación de comportamiento (imitation learning supervisado) estándar de LeRobot. El backbone visual parte de los pesos ResNet-18 de torchvision (BSD-3-Clause) pero el backbone afinado está embebido en `model.safetensors` (el campo `pretrained_backbone_weights` está vacío).

## Capacidades

- Control de manipulación robótica del brazo SO-ARM101 en la tarea "block 4 cm into bin" (coger un cubo de 4 cm y soltarlo en un contenedor).
- Fusión de observaciones multimodales: cámara frontal + cámara de muñeca + estado propioceptivo (6 posiciones articulares).
- Generación de comandos articulares (6 objetivos de junta) en bloques de 100 pasos para control en bucle abierto.
- Soporte de temporal ensembling opcional (configurable en `config.json`).
- Compatibilidad con LeRobot v0.7.0 y con el servidor `lerobot-policy-server` de OpenRoboBench.
- Ejecución en simulación sin robot físico mediante los kits de práctica de OpenRoboBench (Linux y macOS Apple Silicon).
- No soporta texto, código, visión general ni razonamiento; está especializado exclusivamente en esta tarea de robótica.

## Casos de uso

- Validación de infraestructura de inferencia: comprobar que un servidor de políticas (`lerobot-policy-server`), la conexión con el cliente y el pipeline de evaluación del benchmark OpenRoboBench funcionan correctamente antes de invertir en entrenar la política propia.
- Línea base de referencia para nuevas políticas: entrenar un modelo propio de LeRobot y comparar su score en los mismos 200 episodios ocultos de evaluación frente al 68 % del baseline, verificando si la nueva política lo supera.
- Prototipado rápido de control robótico en simulación: probar la tarea pick-and-place con un cubo de 4 cm y un bin sin necesidad de robot físico, usando los kits de práctica en Linux o Apple Silicon.
- Enseñanza e investigación en imitation learning: usar la política y sus 50 demostraciones como ejemplo reproducible de entrenamiento ACT y flujo de evaluación con métricas objetivas del leaderboard.
- Benchmarking de hardware de inferencia: medir latencia y throughput de la inferencia de una política ACT de 51,7 M parámetros (backbone ResNet-18, chunks de 100 acciones) en CPU, GPU NVIDIA o Apple Silicon.
- Prueba de técnicas de suavizado de trayectorias: comparar el comportamiento con ejecucción cruda de chunks (modo leaderboard) frente a temporal ensembling activado, midiendo trade-off entre suavidad y éxito de la tarea.
- Ejercicio didáctico de clonación de comportamiento: reproducir el pipeline de 20.000 pasos, batch 16 y lr 1e-5 sobre las demostraciones para entender el efecto de hiperparámetros en el éxito en simulación.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Score oficial OpenRoboBench (M01, seeds ocultos) | 68 % (136/200 episodios) |
| Rango del 95 % | 61–74 % |
| Modo de ejecucción | Chunks completos de 100 acciones, sin temporal ensembling |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a una política de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no formalmente documentada; con 51,7 M parámetros (≈ 0,2 GB en fp32, tamaño de repo 0.2 GB), el modelo es muy ligero y cabe sobradamente en cualquier GPU consumer o, incluso, en CPU.
- GPUs recomendadas: no se especifica una GPU concreta; la model card indica que el temporal ensembling (predicción paso a paso) "recomienda GPU" pero el modo por defecto (100 acciones por predicción) funciona con el build de CPU de PyTorch.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU de gama consumidor con unos pocos GB de VRAM (RTX 4090, RTX 3060, etc.), así como en CPU; también en macOS Apple Silicon mediante `UV_TORCH_BACKEND=auto`.
- Opciones de despliegue: LeRobot (v0.7.0) vía `lerobot-policy-server --model.repo_or_path=<ruta>`; kit de práctica OpenRoboBench (`run_public_seeds.py`) para evaluación local en simulación. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas LeRobot).
- Latencia y throughput estimados: no disponibles. Para ejecución del temporal ensembling se recomienda GPU pero no se da cifra.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Licencia | Evaluación | Disponibilidad |
|---|---|---|---|---|---|
| so101-block4cm-into-bin-act (este) | ACT + ResNet-18 | 51,67 M | CC BY 4.0 | 68 % (136/200) en M01 | Hugging Face (127 descargas) |
| Políticas LeRobot ACT genéricas | ACT | Variable | Apache-2.0 (LeRobot) | No disponible para M01 | Repositorio LeRobot |
| Políticas de otros participantes del leaderboard M01 | LeRobot (diversas) | No disponible | Según autor | Varía, comparables frente al 68 % del baseline | Leaderboard OpenRoboBench |

No se dispone de datos públicos comparables de otros modelos concretos en la información proporcionada; la comparación práctica natural es contra las políticas de otros participantes del mismo leaderboard M01.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (block 4cm into bin) en simulación; no generaliza a otras tareas ni a entorno físico real sin validación.
- No es un modelo de lenguaje ni multimodal general: no procesa texto, código ni visión fuera de las cámaras de la misión.
- El score del 68 % tiene un intervalo del 95 % de 61–74 %, por lo que las diferencias pequeñas frente a otras políticas pueden no ser estadísticamente significativas.
- El temporal ensembling, aunque mejora la suavidad, puede reducir el éxito en misiones precisas (la propia card menciona el caso M03 de apilado) y requiere GPU.
- Entrenado con solo 50 demostraciones (11.329 fotogramas); el rendimiento está acotado por esa cantidad de datos y por el sesgo de las demostraciones registradas.
- Sesgos conocidos: no disponibles formalmente; por su naturaleza puede heredar sesgos del simulador y de las demostraciones de OpenRoboBench.
- Riesgo de alucinación: no aplica en el sentido de texto; sí puede producir trayectorias erróneas o inestables fuera de la distribución de los datos de entrenamiento.
- Licencia CC BY 4.0 permite uso comercial con atribución obligatoria ("OpenRoboBench baseline (so101_m01_act)").
- LeRobot (Apache-2.0) no se incluye en el repo; el backbone entrenado está embebido en `model.safetensors`, por lo que no se descargan pesos externos al cargar.
- Requiere LeRobot v0.7.0; versiones anteriores pueden no ser compatibles con el formato de la política.
- No se documentan pruebas en robot físico real ni datos de transferencia sim-to-real.

## Enlaces

- Hugging Face: https://huggingface.co/openrobobench/so101-block4cm-into-bin-act
- Dataset de entrenamiento: https://huggingface.co/datasets/openrobobench/so101-block4cm-into-bin
- Leaderboard / misión M01 en OpenRoboBench: https://openrobobench.org/board/7
- Kit de práctica (descarga): https://openrobobench.org/kits/so101_back_sim.block4cm_into_bin_v2.tar.gz
- Página de datos y ejecución de un episodio M01: https://openrobobench.org/data?practice=m01
- Guía paso a paso: https://openrobobench.org/guide
- Página de envío (submit): https://openrobobench.org/submit
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- LeRobot (Apache-2.0): https://github.com/huggingface/lerobot
