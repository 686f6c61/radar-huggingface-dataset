# yanshi-robotics/so101-smolvla-snack-sorting-v2

## Resumen

SO-101 SmolVLA Snack Sorting v2 es una política de visión-lenguaje-acción (VLA) desarrollada por yanshi-robotics, resultado del ajuste fino de `lerobot/smolvla_base` sobre el brazo robótico de sobremesa SO-101 de 6 grados de libertad. El modelo resuelve una tarea concreta de manipulación: dado un par de flujos RGB duales a 640×480 y 30 Hz (cámara cenital y cámara en la muñeca) más una instrucción en inglés de entre tres posibles, selecciona un sobre de aperitivo y lo deposita en la caja designada (izquierda, centro o derecha).

Técnicamente es un modelo de inferencia pura de aproximadamente 450 millones de parámetros, construido sobre el codificador visual-lenguaje congelado SmolVLM2-500M-Video-Instruct con un experto de acción en fp32. Se entrenó mediante aprendizaje por imitación sobre 96 demostraciones equilibradas (28.434 fotogramas a 30 Hz) y emplea chunking de acciones con `chunk_size = 50`. Su relevancia radica en que demuestra un flujo completo de VLA de código abierto sobre hardware accesible (servos Feetech STS3215) con un contrato de inferencia reproducible y métricas de validación publicadas.

La ficha corresponde a un checkpoint inmutable etiquetado `v2.0.0-best-step-017500`, seleccionado entre 25.000 pasos mediante una curva U sobre validación retenida. El repositorio contiene únicamente pesos de inferencia (1,024 GiB), sin estado de optimizador ni checkpoints intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (SmolVLA): codificador VLM SmolVLM2-500M-Video-Instruct congelado + experto de acción (lm_expert) en fp32 |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control; ventana de observación por chunk de 50 acciones) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, fp32 para el experto y BF16 para el VLM) |
| Idiomas soportados | inglés (tres instrucciones canónicas exactas); resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot 0.6.1) |

## Arquitectura y entrenamiento

El modelo sigue el diseño SmolVLA: un codificador visual-lenguaje SmolVLM2-500M-Video-Instruct congelado en BF16 que procesa dos cámaras RGB (una cenital `top` y otra en la muñeca `wrist`, ambas a 640×480 y 30 Hz) junto con la instrucción en lenguaje natural, y un experto de acción (`lm_expert`) con pesos maestros en FP32 y `use_amp=false`. Esta decisión elimina el problema de actualizaciones BF16 que se anulaban en la versión V1. La política emite chunks de 50 acciones (`chunk_size = 50`, `n_action_steps = 50`, con 30 recomendados para un control en bucle más suave) sobre 6 articulaciones: cinco en grados y el gripper en porcentaje de 0 a 100.

El entrenamiento es de imitación supervisada sobre 96 demostraciones equilibradas (31 izquierda, 33 centro, 32 derecha; 28.434 fotogramas a 30 Hz tras recortar 4.338 fotogramas inactivos). No se menciona RLHF ni DPO. El checkpoint final se seleccionó en el paso 17.500 de 25.000 mediante una curva U sobre el conjunto de validación retenido V2, usando como métrica primaria el MAE del brazo a horizonte de 15 pasos (`h15_arm5_mae_deg`). El pipeline de inferencia incluye un `policy_preprocessor.json` con `rename_map` que gestiona una tercera cámara vacía de relleno.

## Capacidades

- Generación de acciones de manipulación condicionadas por lenguaje para el brazo SO-101 (6 DoF).
- Percepción visual dual: cámara cenital y cámara en la muñeca a 640×480 y 30 Hz.
- Condicionamiento por instrucción en inglés con tres prompts canónicos exactos (macadamia marrón a caja izquierda, semilla de calabaza a caja central, snack amarillo a caja derecha).
- Chunking de acciones con horizonte de 50 pasos para control continuo.
- Ejecución de inferencia pura sin estado de optimizador, apta para despliegue en bucle cerrado.
- Integración con el marco System 2 / System 1 / System 0 del repositorio Lets-Build-Robots-S1-SO101.
- No soporta tool calling, function calling, agentes multi-paso generales ni otras modalidades (audio, vídeo largo).

## Casos de uso

- Clasificación y clasificación de aperitivos en línea de envasado: el modelo recibe la instrucción de destino y coloca el sobre correspondiente en la caja correcta, adecuado por su condicionamiento por lenguaje y su validación sobre tres clases equilibradas.
- Demostración educativa de VLA sobre hardware de bajo coste: con servos Feetech STS3215 y una GPU de consumo, permite reproducir un pipeline completo de imitación a acción sin infraestructura industrial.
- Investigación en condicionamiento por lenguaje para robótica: las tres instrucciones canónicas y el `policy_contract.json` permiten estudiar la sensibilidad al enunciado y la generalización entre sinónimos.
- Prototipado de células de pick-and-place con dos cámaras: la combinación cenital y de muñeca sirve de base para tareas de selección y depósito en entornos de laboratorio.
- Benchmark de políticas VLA en tareas de sorting: las métricas publicadas (MAE de brazo y gripper a horizontes t0, h15 y h40) permiten comparar contra otros modelos sobre el mismo conjunto dev.
- Integración en aplicaciones de escritorio de sorting 3D: el repositorio alice-sorting-factory ofrece un entorno de simulación/visualización para probar la política antes del despliegue físico.

## Benchmarks y rendimiento

Validación offline retenida V2 (24 episodios no vistos, 192 fotogramas; no constituye prueba física):

| Metrica | Valor en paso 17.500 | Notas |
|---|---|---|
| h15 Arm5 MAE / P90 | 4,067° / 10,142° | Métrica de selección; baseline Do-Nothing 7,884° |
| h15 Gripper MAE / P90 | 6,765 % / 20,433 % | Baseline Do-Nothing 12,874 % |
| t0 Overall / Arm5 / Gripper MAE | 2,592° / 2,201° / 4,545 % | P90 t0 Overall 6,213° |
| h40 Arm5 MAE / Gripper MAE | 5,841° / 8,446 % | Seguimiento de chunk a largo horizonte |
| Do-Nothing Gate (t=0:15) | PASS | Ratios por articulación [0,761; 0,302; 0,44; 0,741; 0,98; 0,525] |
| Contrafactual de pan en fase de acarreo [16:40] | L +3,350° / M -7,064° / R -13,652° | Dispersión 17,002°; orden físico L > M > R: True |
| Puerta de lenguaje contrafactual (>= 3,0° todos los pares) | PASS | Pan por pares LM 10,414° / MR 6,588° / LR 17,002° |
| Varianza de difusión a 3 semillas (Arm5 / Gripper) | 0,2110° / 0,2074 % | Semillas 42, 43, 44 sobre 18 fotogramas de acarreo |
| Puerta offline compuesta (all_gates) | PASS | Ver análisis de puertas en la model card |

Regresión cruzada sobre dev retenido V1 (18 episodios):

| Metrica | Valor en paso 17.500 | Notas |
|---|---|---|
| Overall t0 MAE / P90 | 1,048° / 2,142° | Mejora sobre SmolVLA V1 (2,413° / 5,427°) |
| h15 Arm5 MAE / Gripper MAE | 1,429° / 1,484 % | Las 6 articulaciones superan Do-Nothing (PASS) |
| Dispersión de pan contrafactual [16:40] | 13,4° (dato truncado en la información disponible) | — |

## Requisitos de hardware

- VRAM en inferencia: aproximadamente 2,4 GB en total en tiempo de ejecución (0,86 GiB de carga en caliente en CUDA más el resto del pipeline).
- Pesos: 1,024 GiB (1.099.927.592 bytes) en safetensors.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 3-4 GB de VRAM; cabe en tarjetas de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Despliegue: librería LeRobot 0.6.1 (formato nativo); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requiere dos cámaras RGB a 640×480 y 30 Hz y un brazo SO-101 con servos Feetech STS3215.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-101 SmolVLA Snack Sorting v2 (este) | 450 M | chunk de 50 acciones | h15 Arm5 MAE 4,067° en dev V2 | Apache-2.0 | Hugging Face |
| SmolVLA base (`lerobot/smolvla_base`) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| SmolVLA V1 (so101-dual-sort-en3-18ep) | no disponible | no disponible | t0 MAE 2,413° en dev V1 | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros autores (por ejemplo, π₀.₅) más allá de la mención de la model card a los tokens de estado discretizados de π₀.₅, sin cifras comparativas.

## Limitaciones y advertencias

- El condicionamiento por lenguaje es frágil: cambiar el enunciado de forma arbitraria o pasar sinónimos no vistos (incluido chino) sin un compilador de prompts System 2 degrada el anclaje lingüístico.
- Solo cubre tres instrucciones canónicas exactas y tres clases de aperitivo; no generaliza a otras tareas ni objetos.
- Las métricas publicadas son validación offline sobre conjuntos retenidos, no prueba física en el robot; la model card lo advierte explícitamente.
- Riesgo de alucinación de acciones fuera de distribución ante cambios de iluminación, posiciones de cámara o fondo no representados en las 96 demostraciones.
- Un dato de la regresión cruzada V1 (dispersión de pan contrafactual) aparece truncado en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de validación física y el alcance estrecho limitan su uso en producción sin evaluación adicional.
- No se documentan sesgos demográficos ni lingüísticos más allá de la restricción al inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanshi-robotics/so101-smolvla-snack-sorting-v2
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-v2-train
- Dataset de validación: https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-v2-dev
- Archivo de entrenamiento de 10 checkpoints: https://huggingface.co/yanshi-robotics/so101-smolvla-sort-en3-v2-96ep-20261130
- Código y marco de despliegue seguro: https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101
- Aplicación de escritorio de sorting 3D: https://github.com/Yanshi-Robotics/alice-sorting-factory
