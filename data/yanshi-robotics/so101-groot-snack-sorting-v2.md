# yanshi-robotics/so101-groot-snack-sorting-v2

## Resumen

SO-101 GR00T N1.7 (3B) — 3-SKU Language-Conditioned Snack Sorting (`v2`) es una política Vision-Language-Action (VLA) de inferencia pura desarrollada por yanshi-robotics, obtenida mediante fine-tuning del modelo base nvidia/GR00T-N1.7-3B (3.144.016.000 parámetros). Está especializada en el brazo robótico de sobremesa SO-101 de 6 grados de libertad (servos Feetech STS3215, LeRobot 0.6.1) y resuelve una tarea concreta de clasificación de snacks: recoger un sobre solicitado de una alfombrilla verde y depositarlo en el contenedor designado (izquierdo, central o derecho) a partir de una instrucción en inglés.

El modelo consume dos flujos RGB de 640×480 a 30 Hz (cámara cenital `top` y cámara en muñeca `wrist`) junto con una de tres instrucciones canónicas en inglés, y produce chunks de acción de 40 pasos. Es relevante porque demuestra el flujo completo de adaptación de un VLA fundacional de NVIDIA a un robot de bajo coste con solo 96 demostraciones equilibradas, publicando además el contrato de inferencia, las curvas de validación y el marco de despliegue seguro.

La ficha corresponde a la versión `v2.0.0-best-step-012500`, checkpoint seleccionado en el paso 12.500 de 25.000 mediante una curva U sobre el conjunto de validación retenido. La licencia es Apache-2.0 y los pesos se distribuyen como safetensors de inferencia pura (11,713 GiB, sin estado de optimizador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en GR00T N1.7 (System 2 VLM + System 1 diffusion policy) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se documenta BF16 y FP32; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (tres instrucciones canonicas exactas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11,713 GiB / 12.576.215.296 bytes, solo inferencia) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de NVIDIA, un VLA que combina un componente de razonamiento visual-lenguaje (System 2, apoyado en Cosmos-Reason2-2B para el preprocesador y tokenizador) con una política de acción de tipo diffusion (System 1) que genera chunks de acción. El fine-tuning congela el LLM y el codificador visual (`tune_llm=false`, `tune_visual=false`) y entrena únicamente el proyector VLLN, el proyector y el cabezal de difusión, con `embodiment_tag="new_embodiment"` y atención SDPA (`use_flash_attention=false`). Los pesos maestros se mantienen en FP32.

El entrenamiento se realizó sobre 96 demostraciones equilibradas (28.434 fotogramas a 30 Hz: 31 para el contenedor izquierdo, 33 para el central y 32 para el derecho, con 4.338 fotogramas inactivos recortados) mediante aprendizaje por imitación. Cada demostración se etiqueta con una de tres instrucciones canónicas en inglés. Se seleccionó el checkpoint 12.500 de 25.000 mediante una curva U de 10 checkpoints sobre el conjunto de validación V2 retenido, usando como métrica primaria el MAE de Arm5 en el horizonte `h15`. No se documenta RLHF ni DPO.

## Capacidades

- Percepción visual dual: procesa dos cámaras RGB de 640×480 a 30 Hz (cenital y en muñeca), con recorte de 230×230 y redimensionado a 256×256.
- Condicionamiento por lenguaje: distingue tres instrucciones canónicas en inglés para seleccionar el objeto y el contenedor destino.
- Generación de acciones: produce chunks de 40 pasos (`chunk_size=40`, `n_action_steps=40`; se recomienda `n_action_steps=30` para mayor capacidad de respuesta en bucle cerrado).
- Control de brazo de 6 grados de libertad: cinco articulaciones en grados (`shoulder_pan`, `shoulder_lift`, `elbow_flex`, `wrist_flex`, `wrist_roll`) y pinza en porcentaje 0–100.
- Clasificación de tres SKU distintos de snack (macadamia marrón, crisp de semillas de calabaza, twist amarillo) en tres destinos.
- Inferencia en GPUs de consumo de 16 GB mediante BF16 + SDPA (`model_params_fp32=False`).
- No se documentan tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación automatizada de snacks en línea de envasado: el modelo recoge el sobre solicitado de la alfombrilla y lo deposita en el contenedor correcto según la instrucción, adecuado para demostraciones de manipulación pick-and-place con condicionamiento por lenguaje.
- Prototipado de políticas VLA en robots de bajo coste: sirve como referencia para adaptar GR00T N1.7 a un SO-101 con solo 96 demostraciones, útil en laboratorios con presupuesto limitado.
- Investigación en aprendizaje por imitación: el repositorio incluye curvas de validación de 10 checkpoints y métricas por horizonte (`t0`, `h15`, `h40`), lo que facilita reproducir experimentos de fine-tuning.
- Evaluación de contratos de inferencia robótica: el `policy_contract.json` y las puertas de validación (Do-Nothing Gate, Counterfactual Language Gate) permiten integrar el modelo en pipelines de CI para políticas robóticas.
- Despliegue en GPUs de consumo: con aproximadamente 6,5 GB de VRAM en BF16, puede ejecutarse en una RTX 5070 Ti de 16 GB para pruebas de laboratorio.
- Docencia y demostraciones de VLA: la tarea acotada de tres instrucciones y tres destinos hace del modelo un ejemplo didáctico de condicionamiento por lenguaje en robótica.
- Integración en el marco Safe Rollout (System 2 / System 1 / System 0) del autor: el modelo se acopla al framework Lets-Build-Robots-S1-SO101 para ejecución supervisada con paradas de seguridad.

## Benchmarks y rendimiento

Evaluación offline sobre validación V2 retenida (24 episodios no vistos, 192 fotogramas; no constituye prueba física) en el paso 12.500:

| Metrica | Valor |
|---|---|
| `h15` Arm5 MAE / P90 | 5,561° / 13,432° (baseline Do-Nothing 7,884°) |
| `h15` Gripper MAE / P90 | 7,438% / 20,778% (baseline 12,874%) |
| `t0` Overall / Arm5 / Gripper MAE | 4,379° / 4,242° / 5,065% |
| `t0` Overall P90 | 10,659° |
| `h40` Arm5 MAE / Gripper MAE | 6,856° / 8,513% |
| Rest-Departure `h15` Arm5 / Gripper | 3,988° / 0,796% |
| Do-Nothing Gate (`t=0:15`, todos < 1,0×) | FAIL (ratios por articulación: 0,941; 0,429; 0,571; 0,937; 1,53; 0,578) |
| Counterfactual Language Gate (≥ 3,0° en todos los pares) | PASS (pan por pares: LM 6,669°; MR 5,257°; LR 11,926°) |
| Counterfactual Pan `[16:40]` | L -0,174° / M -6,843° / R -12,100° (spread 11,926°) |
| Varianza de difusión a 3 semillas (Arm5 / Gripper) | 0,8029° / 0,5643% |
| Composite Offline Gate (`all_gates`) | FAIL |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,5 GB en BF16 + SDPA con `model_params_fp32=False`; los pesos maestros FP32 ocupan 11,713 GiB y requieren `model_params_fp32=True`.
- GPU recomendadas: RTX 5070 Ti de 16 GB para BF16; GPUs de 24 GB o más (RTX 4090, A100, H100) para reproducir la evaluación FP32 offline exacta.
- Cabe en GPU de consumo: sí, en modelos de 16 GB o superiores con BF16 y SDPA.
- Opciones de despliegue: librería LeRobot 0.6.1; no se documentan vLLM, llama.cpp, Ollama ni TGI (el modelo es una política robótica, no un LLM de texto).
- Latencia y throughput: no disponibles.
- Dependencias con acceso restringido en Hugging Face Hub: nvidia/GR00T-N1.7-3B y nvidia/Cosmos-Reason2-2B deben aceptarse previamente para cargar el preprocesador y el tokenizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-groot-snack-sorting-v2 | 3.144.016.000 | no disponible | Clasificacion de snacks con SO-101 | Apache-2.0 | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B (base) | 3B | no disponible | VLA generalista | no disponible en la informacion | Hugging Face (acceso restringido) |
| Alternativas VLA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras políticas en la información proporcionada.

## Limitaciones y advertencias

- La validación es exclusivamente offline sobre 24 episodios; no hay prueba física publicada, y la puerta compuesta `all_gates` resulta FAIL.
- El Do-Nothing Gate falla: la articulación 5 (wrist_roll) muestra un ratio de 1,53×, lo que indica que el modelo puede no superar al baseline inactivo en esa articulación.
- El condicionamiento por lenguaje es frágil: requiere coincidencia exacta con las tres instrucciones canónicas; cambiar la redacción o usar sinónimos en chino degrada el anclaje lingüístico salvo que se use un compilador de prompts de System 2.
- Solo admite inglés y tres objetos y destinos concretos; no es un modelo generalista.
- Riesgo de alucinación de acciones no verificado más allá del conjunto de validación retenido.
- La paridad entre acciones FP32 y BF16 tiene estado `not_run_no_local_gpu`; no se ha comprobado en hardware local.
- Requiere aceptar el acceso a los modelos base restringidos de NVIDIA, lo que condiciona la reproducibilidad del despliegue.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser una política robótica de dominio acotado, su generalización fuera de la tarea es nula.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias del modelo base pueden imponer condiciones adicionales no detalladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanshi-robotics/so101-groot-snack-sorting-v2
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dependencia Cosmos-Reason2-2B: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-v2-train
- Dataset de validación: https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-v2-dev
- Archivo completo de 10 checkpoints: https://huggingface.co/yanshi-robotics/so101-groot-sort-en3-v2-96ep-20261130
- Repositorio de código y marco de despliegue seguro: https://github.com/Yanshi-Robotics/Lets-Build-Robots-S1-SO101
- Aplicación de clasificación 3D: https://github.com/Yanshi-Robotics/alice-sorting-factory
