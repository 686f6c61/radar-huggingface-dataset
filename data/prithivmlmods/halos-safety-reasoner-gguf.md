# prithivMLmods/Halos-Safety-Reasoner-GGUF

## Resumen

Halos-Safety-Reasoner es un modelo visión-lenguaje multimodal de pesos abiertos desarrollado por NVIDIA, publicado el 7 de diciembre de 2026 y afinado a partir de Qwen/Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`). Su propósito es auditar simulaciones de conducción autónoma en bucle cerrado, detectando colisiones con culpa y salidas de carril mediante un flujo de dos pasadas: primero asigna veredictos `confirmed`, `uncertain` o `not_observed`, y después genera un informe de seguridad en JSON validado contra esquema que cita evidencia visual y de medición.

El modelo procesa pares intercalados de fotogramas de cámara frontal con letterbox a 576×320 y mapas de vista aérea (BEV) de 640×640, junto con telemetría JSON estructurada, identificadores de actores y señales de cribado del simulador. Con 9.197.093.888 parámetros reales (9,4B según la model card), se entrenó sobre más de 3,5 millones de imágenes de simulación y ejemplos reales de dashcam, cubriendo geometría espacial y temporal, predicción causal, cumplimiento de normas de tráfico y triaje de toma de control.

La relevancia de esta versión GGUF, publicada por prithivMLmods, radica en que empaqueta los pesos en formato llama.cpp con soporte de decodificación especulativa mediante Multi-Token Prediction (MTP) integrada en los propios pesos, lo que permite acelerar la inferencia local sin necesidad de un modelo borrador separado. La licencia es OpenMDW-1.1, con scripts de ejemplo bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal visión-lenguaje (Qwen3_5ForConditionalGeneration) con cabezas MTP para decodificación especulativa |
| Parametros totales | 9.197.093.888 (9,4B según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyección multimodal mmproj en BF16 y Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (otros scripts de ejemplo bajo Apache-2.0) |
| Formato de pesos | GGUF (con archivo mmproj separado para visión) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de tipo `Qwen3_5ForConditionalGeneration`, y se afina específicamente para la auditoría de simulaciones de conducción autónoma. La entrada combina tres modalidades: fotogramas de cámara frontal con letterbox a 576×320, mapas BEV de 640×640 y telemetría estructurada en JSON con identificadores de actores y señales de cribado del simulador. La salida es un flujo de dos pasadas que primero clasifica cada evento y después produce un informe JSON validado contra esquema, con citas explícitas a evidencia visual y de medición.

El entrenamiento empleó más de 3,5 millones de imágenes de simulación junto con ejemplos reales de dashcam, abarcando geometría espacial y temporal, predicción causal, cumplimiento de normas de tráfico y triaje de toma de control. La model card no detalla el número exacto de tokens de texto ni la composición completa del dataset, ni si se aplicaron fases de RLHF o DPO. La innovación técnica destacable de esta variante GGUF es la integración de Multi-Token Prediction (MTP): los pesos incluyen cabezas de predicción adicionales que permiten decodificación especulativa en una sola pasada hacia delante, eliminando la necesidad de un modelo borrador externo y acelerando la inferencia local.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes de cámara y mapas BEV.
- Comprensión de imágenes intercaladas con datos estructurados (JSON de telemetría, identificadores de actores).
- Clasificación de eventos de seguridad vial en tres categorías: `confirmed`, `uncertain`, `not_observed`.
- Generación de informes JSON validados contra esquema con citas a evidencia visual y de medición.
- Razonamiento causal y geométrico espacio-temporal sobre secuencias de simulación.
- Evaluación del cumplimiento de normas de tráfico y triaje de toma de control.
- Decodificación especulativa mediante MTP integrada en los pesos (sin modelo borrador).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: limitadas al flujo de dos pasadas descrito; no se documentan otras.
- Capacidades multilingües: únicamente inglés.

## Casos de uso

- Auditoría de simulaciones de conducción autónoma en bucle cerrado: el modelo recibe pares de fotogramas frontales y mapas BEV junto con telemetría y emite veredictos sobre colisiones con culpa y salidas de carril, reduciendo las derivaciones falsas de 92 a 56 frente a las señales del simulador por sí solas.
- Triaje de revisión humana: con un F1 de derivación del 77,3% frente a revisores humanos en 758 rollouts simulados, puede priorizar qué casos requieren inspección manual y descartar los que el simulador marca erróneamente.
- Generación automatizada de informes de seguridad: produce JSON validado contra esquema con evidencia visual y de medición, apto para integrarse en pipelines de registro y trazabilidad de pruebas de validación.
- Evaluación de cumplimiento normativo de tráfico: analiza si el vehículo respeta las normas de circulación en escenarios simulados, útil para certificación interna de comportamientos antes de despliegues.
- Análisis de ejemplos reales de dashcam: al haberse entrenado también con ejemplos reales, puede emplearse para contrastar comportamientos observados en carretera con los esperados en simulación.
- Investigación en seguridad de sistemas autónomos: sirve como componente de evaluación reproducible en estudios académicos sobre predicción causal y geometría espacio-temporal en entornos simulados.
- Despliegue local con llama.cpp: las cuantizaciones Q4_K_M (5,83 GB) y Q5_K_M (6,67 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo para prototipado y pruebas offline.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| F1 de derivación (referral F1) vs. revisores humanos | 77,3% | 758 rollouts simulados; reduce derivaciones falsas de 92 a 56 frente a señales del simulador |
| Macro-F1 medio | 75,43% | 7.381 ejecuciones de validación en bucle cerrado |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M (5,83 GB de pesos), 6-7 GB con Q5_K_M (6,67 GB), 7,5-8 GB con Q6_K (7,56 GB) y 10-11 GB con Q8_0 (9,79 GB), más el archivo mmproj (624 MB en Q8_0 o 922 MB en BF16) y el espacio de contexto.
- BF16 completo: 18,4 GB de pesos, requiere al menos 20-24 GB de VRAM para inferencia cómoda.
- GPU recomendadas según la model card del modelo base: NVIDIA Hopper (H100) y Ampere (RTX A6000) para el flujo completo con Transformers y vLLM.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M o Q5_K_M en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-cpp`), vLLM y Transformers para el modelo base; el formato GGUF es compatible con llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la decodificación especulativa MTP está diseñada para acelerar la inferencia local frente a la decodificación estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Halos-Safety-Reasoner (esta ficha) | 9,4B | no disponible | Auditoría de seguridad en simulación de conducción autónoma | OpenMDW-1.1 | GGUF, safetensors |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | no disponible | Modelo multimodal generalista | no disponible en la información | safetensors |
| nvidia/Halos-Safety-Reasoner (original) | 9,4B | no disponible | Auditoría de seguridad en simulación | OpenMDW-1.1 | safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy concreto (auditoría de simulaciones de conducción autónoma); su rendimiento fuera de ese ámbito no está documentado.
- Solo soporta inglés, lo que limita su uso en entornos hispanohablantes sin adaptación.
- Riesgo de alucinación en la generación de informes JSON: aunque se validan contra esquema, las citas de evidencia visual pueden no corresponder a elementos reales de la imagen.
- La licencia OpenMDW-1.1 es una licencia "other" que debe revisarse antes de uso comercial; los scripts de ejemplo son Apache-2.0, pero los pesos no.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez frente a condiciones de iluminación, clima o sensores adversos.
- El flujo de dos pasadas y la dependencia de telemetría JSON estructurada implican que la calidad de salida depende fuertemente de la calidad de las señales de cribado del simulador.
- No se documentan capacidades de tool calling ni de agente más allá del flujo descrito.
- El repositorio GGUF tiene 100,9 GB y 0 descargas en el momento de la consulta; es una conversión de terceros, no oficial de NVIDIA, por lo que la fidelidad de las cuantizaciones no está garantizada por el autor original.

## Enlaces

- [Hugging Face: prithivMLmods/Halos-Safety-Reasoner-GGUF](https://huggingface.co/prithivMLmods/Halos-Safety-Reasoner-GGUF)
- [Modelo base: nvidia/Halos-Safety-Reasoner](https://huggingface.co/nvidia/Halos-Safety-Reasoner)
- [Licencia OpenMDW-1.1](https://huggingface.co/nvidia/Halos-Safety-Reasoner/blob/main/LICENSE)
- [Modelo base de partida: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
