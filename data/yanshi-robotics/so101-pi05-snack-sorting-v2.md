# yanshi-robotics/so101-pi05-snack-sorting-v2

## Resumen

SO-101 π₀.₅ (Full-FT 2.83B) es una política Vision-Language-Action (VLA) obtenida por ajuste fino completo del modelo base `lerobot/pi05_base` sobre el brazo robótico de sobremesa SO-101 de 6 grados de libertad (servos Feetech STS3215, LeRobot 0.6.1). La desarrolla el colectivo yanshi-robotics y resuelve una tarea muy concreta: dada una instrucción en inglés entre tres posibles y dos flujos RGB de 640×480 a 30 Hz (una cámara cenital y otra en la muñeca), el modelo debe coger el snack solicitado de una alfombrilla verde y depositarlo en la caja correcta (izquierda, centro o derecha).

El modelo tiene 2.834 millones de parámetros activos (4.143 millones contados en el safetensors) y se distribuye como pesos de inferencia pura en formato safetensors, sin estado de optimizador ni checkpoints intermedios, con un tamaño de repositorio de 13,9 GB. La licencia es Apache-2.0. Es relevante porque documenta de forma inusualmente rigurosa el contrato de observación, la precisión de inferencia (selective_bf16) y las métricas de validación offline con puertas de aceptación explícitas, incluyendo un fallo declarado en la puerta de contraste de lenguaje.

La ficha se basa únicamente en la información disponible del repositorio y la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π₀.₅ (PaliGemma 18L + Gemma Expert 18L + torre SigLIP + proyector + cabezas de acción y tiempo) |
| Parametros totales | 4.143.404.816 (safetensors); 2.83B activos según model card |
| Parametros activos | no disponible (no es MoE; la card indica 2.83B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 selectivo (selective_bf16: bloques transformer en BF16, torre visual, layernorms y proyecciones de acción/tiempo en FP32); pesos maestros FP32; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | inglés únicamente (tres instrucciones canónicas en inglés; se degrada con chino o sinónimos no vistos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (12.983 GiB / 13.940.522.912 bytes) |

## Arquitectura y entrenamiento

La arquitectura es la de π₀.₅: un modelo visión-lenguaje-acción que combina una torre visual SigLIP con un backbone PaliGemma de 18 capas y un "Gemma Expert" de 18 capas que genera acciones mediante difusión, más cabezas de acción y de tiempo. El ajuste fino es de parámetros completos (full-FT) sobre `lerobot/pi05_base`, con tres tablas muertas/de vocabulario congeladas. Las dos cámaras se redimensionan internamente a 224×224. El chunking de acciones es de 50 pasos, entrenado con `n_action_steps = 50` y recomendación de 30 para una respuesta en lazo cerrado más suave. La pose de reposo medida es `[0.9, -103.5, 93.9, 74.1, 14.3, 1.0]` (grados y porcentaje de pinza).

El entrenamiento usa 96 demostraciones balanceadas (28.434 fotogramas a 30 Hz: 31 izquierda, 33 centro, 32 derecha; 4.338 fotogramas de reposo eliminados) mediante aprendizaje por imitación. Se aplica una discretización de estado por cuantiles globales q01/q99 con expansión de margen P5 (0 de 35.898 fotogramas de entrenamiento y validación generan el token OOD "-1"). No se documenta RLHF ni DPO. El checkpoint seleccionado es `v2.0.0-best-step-027000`, elegido en el paso 27.000 de 30.000 mediante una curva U sobre `h15_arm5_mae_deg` con 10 checkpoints en el conjunto de validación V2.

## Capacidades

- Generación de acciones robóticas de 6 DoF condicionadas por lenguaje e imágenes (política VLA, no generación de texto libre).
- Seguimiento de instrucciones en inglés con coincidencia exacta de tres prompts canónicos.
- Percepción visual dual: cámara cenital y cámara en muñeca a 640×480 y 30 Hz.
- Chunking de acciones de 50 pasos con control en lazo cerrado.
- Discriminación de tres clases de snack y tres cajas de destino.
- Robustez ante estado fuera de distribución mediante cuantiles q01/q99 y margen P5.
- Inferencia en BF16 selectivo para GPUs de consumo de 16 GB.
- No se documentan tool calling, function calling, razonamiento multi-paso genérico, capacidades multilingües ni modalidades de audio.

## Casos de uso

- Clasificación y sorting de snacks en línea de montaje: el modelo recoge el producto solicitado y lo coloca en la caja indicada, adecuado por su entrenamiento específico en 96 demostraciones balanceadas y su chunking de 50 acciones.
- Demostración educativa de VLA en robótica de sobremesa: sirve para enseñar el pipeline completo LeRobot 0.6.1 con el brazo SO-101 y dos cámaras, gracias a su contrato de observación documentado.
- Validación de marcos de despliegue seguro: el repositorio incluye un marco de rollout en tres capas (System 2 / System 1 / System 0) que permite probar políticas VLA con puertas de seguridad explícitas.
- Investigación en aprendizaje por imitación: útil como punto de partida para estudiar el efecto de la discretización de estado por cuantiles y del ajuste fino completo frente a adaptadores.
- Pruebas de contraste de lenguaje en robótica: permite medir si variaciones mínimas del prompt alteran la trayectoria, aunque la propia card reporta que esta puerta falla.
- Prototipado de aplicaciones 3D de sorting: el repositorio `alice-sorting-factory` ofrece una aplicación de escritorio para integrar la política en un entorno simulado o físico.
- Evaluación comparativa de checkpoints: el archivo de 10 checkpoints permite reproducir la curva U de selección y comparar métricas offline.

## Benchmarks y rendimiento

Validación offline V2 con 24 episodios no vistos y 192 fotogramas (no constituye prueba física). Checkpoint en el paso 27.000:

| Metrica | Valor |
|---|---|
| h15 Arm5 MAE / P90 | 3.705° / 9.008° (baseline Do-Nothing 7.884°) |
| h15 Gripper MAE / P90 | 6.115% / 18.109% (baseline 12.874%) |
| t0 Overall / Arm5 / Gripper MAE | 2.309° / 2.114° / 3.284% |
| t0 Overall P90 | 5.656° |
| h40 Arm5 MAE / Gripper MAE | 5.160° / 7.789% |
| Rest-Departure h15 Arm5 / Gripper | 4.564° / 0.474° |
| Puerta Do-Nothing (t=0:15, todos < 1.0×) | PASS (ratios [0.74, 0.277, 0.413, 0.697, 0.797, 0.475]) |
| Fotogramas OOD "-1" | 0 / 192 (PASS) |
| Contraste de paneo en fase de transporte | L -6.376° / M -7.126° / R -8.532°; dispersión 2.156° |
| Puerta de contraste de lenguaje (>= 3.0° todos los pares) | FAIL (LM 0.750° / MR 1.406° / LR 2.156°) |
| Varianza de difusión con 3 semillas (Arm5 / Gripper) | 0.2526° / 0.2738% |
| Puerta compuesta offline (all_gates) | FAIL |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de una política robótica y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada con BF16 selectivo: aproximadamente 7,7 GB según la model card.
- Pesos en FP32 completos: 12,983 GiB, por lo que requieren más de 13 GB solo para los pesos.
- GPU recomendadas: cualquier GPU de consumo de 16 GB o más (por ejemplo, RTX 4080/4090) para el modo BF16 selectivo; A100 o H100 para FP32 completo.
- Cabe en GPU de consumo de 16 GB aplicando `to_bfloat16_for_selected_params("bfloat16")` tras `from_pretrained`.
- Despliegue: librería LeRobot 0.6.1; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-pi05-snack-sorting-v2 | 2.83B activos | no disponible | Sorting de snacks con SO-101 | Apache-2.0 | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA base π₀.₅ | no disponible | Hugging Face |
| Políticas ACT de LeRobot | no disponible | no disponible | Imitación robótica | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo acepta las tres instrucciones canónicas exactas en inglés; sinónimos, reformulaciones o prompts en chino degradan el anclaje lingüístico.
- La puerta de contraste de lenguaje falla: la separación de paneo entre pares es inferior a 3,0° (LM 0,750°, MR 1,406°, LR 2,156°), lo que indica que el modelo puede no discriminar suficientemente la instrucción frente al estado visual.
- La puerta compuesta offline falla (`all_gates = FAIL`); las métricas offline no constituyen prueba física de éxito.
- Entrenado para un robot y una configuración de cámaras concretos (SO-101, dos flujos RGB, pose de reposo medida); no es transferible sin reentrenamiento.
- Riesgo de alucinación de acciones y de deriva en la fase de transporte, con MAE de 5,16° en h40.
- Sesgos conocidos: no documentados; el conjunto de 96 demostraciones puede no cubrir variaciones de iluminación, disposición de objetos o posiciones iniciales.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad de seguridad en el despliegue físico recae en el integrador.
- Requiere LeRobot 0.6.1 y el marco de rollout en tres capas para operación segura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanshi-robotics/so101-pi05-snack-sorting-v2
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-v2-train-pi05
- Dataset de validación: https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-v2-dev
- Archivo de 10 checkpoints: https://huggingface.co/yanshi-robotics/so101-pi05-sort-en3-v2-96ep-20261130
- Código y marco de rollout seguro: https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101
- Aplicación 3D de sorting: https://github.com/Yanshi-Robotics/alice-sorting-factory
