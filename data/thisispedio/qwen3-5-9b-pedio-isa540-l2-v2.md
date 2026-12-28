# ThisIsPedio/qwen3.5-9b-pedio-isa540-l2-v2

## Resumen

Pedio Audit 9B (`v0.1` Preview) es un adaptador LoRA de rango 32 sobre `Qwen/Qwen3.5-9B`, desarrollado por ThisIsPedio, especializado en la ejecución de procedimientos de auditoría estatutaria de banca simulados. No es un modelo generalista: está entrenado para seguir un protocolo de uso de herramientas de la sección ISA 540 / IFRS 9 de Pedio (`guide: L2-v2`), cubriendo seis cuentas de crédito (`1100`, `1110`, `1120`, `2500`, `4000`, `6950`), pruebas de controles ITGC por lotes, confirmaciones de prestatarios, papeles de trabajo (`A-100`, `A-320`, `IT-100`, `D-200`, `D-300`, `D-400`) e impacto en la opinión.

El checkpoint es una primera entrega de la línea Pedio Audit 9B: el entrenamiento completo sobre las 27 cuentas y el RLVR/GRPO basado en resultados están en curso para `v1.0`. El adaptador ocupa unos 296 MB en safetensors y el repositorio completo 0,3 GB. Es relevante ahora porque demuestra una ruta concreta de especialización de un modelo de 9B en dominios con protocolos estrictos y verificación determinista, con resultados medidos en un banco de desarrollo congelado.

La evaluación en seis bancos de desarrollo no usados arroja `+0,2800` de puntuación media, `1/6` de aprobación estricta, `36/36` papeles de trabajo verificados, `7/7` hallazgos plantados recuperados con 1 falso positivo y `5/5` controles ITGC reales. El suelo de referencia scripted `diligent_clean_l2` se sitúa en `3/6`, por encima de esta versión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (`r=32`, `alpha=64`, `dropout=0.05`) sobre el transformer `Qwen/Qwen3.5-9B` (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) |
| Parámetros totales | No disponible (solo del adaptador: peso en safetensors de ~296 MB; parámetros del modelo base no disponibles) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (las secuencias de entrenamiento llegaron a 64.833 tokens sin truncamiento) |
| Tipos de cuantización | No disponible (el repositorio distribuye pesos en safetensors; no se documentan cuantizaciones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA; requiere el modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado mediante la librería `peft` sobre Qwen3.5-9B, con rango 32, factor alfa 64 y dropout 0,05. El ajuste se realizó con supervisión (SFT) pura: 130 trayectorias de entrenamiento y 12 de validación, todas íntegras, extraídas exclusivamente del split de entrenamiento de Pedio, sin bancos de desarrollo ni de test bloqueado. Los datos son 100 % sintéticos, sin PII de clientes reales. Se entrenó durante 4 épocas con `lr=1.5e-4` y `grad_accum=2`, con secuencias de hasta 64.833 tokens y cero truncamientos; la pérdida de validación fue de 0,000439 en la época 3 y 0,000445 en la época 4.

El adaptador incluye el contrato de ejecución del protocolo ISA 540 / IFRS 9 (guía `L2-v2`, scorer `isa540-l2-v2-rc1`) y asume un prompt de sistema de uso de herramientas específico con etiquetas think deshabilitadas y decodificación voraz (`do_sample=False`). El entrenamiento se ejecutó en 4 GPU NVIDIA L40S durante aproximadamente 3,2 horas. El repositorio incluye `training_manifest.json` con hashes SHA-256 y el manifiesto completo de integridad.

## Capacidades

- Generación de texto orientada a la ejecución de procedimientos de auditoría en el dominio de crédito e IFRS 9.
- Uso de herramientas y function calling dentro del protocolo `L2-v2` de Pedio.
- Ejecución de flujos multi-paso: identificación de la cuenta in-scope, pruebas de controles ITGC por lotes, solicitud y análisis de confirmaciones de prestatarios y emisión de opinión.
- Elaboración de papeles de trabajo `A-100`, `A-320`, `IT-100`, `D-200`, `D-300` y `D-400` con citas verificables.
- Detección de hallazgos plantados en bancos simulados (7/7 recuperados con 1 falso positivo en el conjunto de desarrollo).
- Evaluación del impacto en la opinión y recuento de partidas residuales rechazadas según la regla de opinión adversa/cualificada.
- Solo inglés; no soporta otros idiomas.

## Casos de uso

- Auditoría de crédito sobre cuentas de la cartera IFRS 9 (`1100`, `1110`, `1120`, `2500`, `4000`, `6950`): el adaptador ejecuta el protocolo de la sección y genera papeles de trabajo con citas; encaja porque el entrenamiento replicó exactamente ese flujo con 36/36 papeles verificados.
- Pruebas de controles ITGC por lotes dentro de un entorno de auditoría estatutaria simulada: el adaptador recupera los 5/5 controles reales en el banco de desarrollo y puede sustituir la generación manual de evidencia de controles de separación y de override.
- Validación de confirmaciones de prestatarios con vínculo documental: el modelo genera el papel `D-200` y cita las aserciones; es útil en pipelines de conciliación entre confirmación y expediente de crédito.
- Evaluación de partidas residuales rechazadas y cálculo de la opinión de auditoría: el modelo aplica la regla adversa/cualificada, aunque con fallos conocidos en el umbral de opinión.
- Entorno de investigación sobre especialización de LLM en dominios con verificación determinista: el conjunto de benchmarks congelado y los ficheros por ejecución permiten reproducir comparaciones entre modelos de frontera y un 9B con adaptador LoRA.
- Generación de borradores de hallazgos y papeles de trabajo (`A-320`, `D-300`, `D-400`) para revisión humana por un auditor cualificado, que firma el resultado.
- Fine-tuning posterior como semilla para la línea completa de 27 cuentas: el manifiesto de entrenamiento y el contrato de prompts permiten reutilizar el pipeline para `v1.0`.

## Benchmarks y rendimiento

Protocolo `isa540-l2-v2-unused-dev-v1` sobre 6 bancos de desarrollo no usados durante el entrenamiento (3 con controles ITGC y sin errores monetarios, 3 con errores monetarios), una ejecución por banco, decodificación voraz `T=0`.

| # | Modelo / referencia | Puntuación media | Aprobación estricta | Clean Mon | Mon-Error | IC 95 % | Papeles | Hallazgos (FP) | Controles |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Claude Fable 5.2 | +0,9800 | 6/6 | 3/3 | 3/3 | 61–100 % | 36/36 | 7/7 (0 FP) | 5/5 |
| 2 | Claude Opus 5.5 | +0,6525 | 4/6 | 2/3 | 2/3 | 30–90 % | 24/36 | 3/7 (0 FP) | 3/5 |
| 3 | Qwen3.5-9B + Pedio L2-v2 (este adaptador) | +0,2800 | 1/6 | 1/3 | 0/3 | 3–56 % | 36/36 | 7/7 (1 FP) | 5/5 |
| 4 | Qwen3.5-9B base | 0,0000 | 0/6 | 0/3 | 0/3 | 0–39 % | 0/36 | 0/7 (0 FP) | 0/5 |
| — | `diligent_clean_l2` (suelo scripted) | — | 3/6 | 3/3 | 0/3 | — | — | 0/7 (0 FP) | 5/5 |

El adaptador iguala al mejor modelo en cobertura mecánica (36/36 papeles, 5/5 controles) pero no en precisión (1 falso positivo frente a 0) ni en aprobación estricta, que queda por debajo del suelo scripted de 3/6. No se han publicado resultados de benchmarks en la información disponible fuera de este protocolo interno.

## Requisitos de hardware

- El adaptador LoRA pesa ~296 MB; requiere cargar el modelo base Qwen3.5-9B en bfloat16, con una huella aproximada de 18 GB en VRAM (estimación estándar para 9B en 16 bits, no confirmada en la documentación).
- GPU recomendadas: el autor entrenó el adaptador en 4× NVIDIA L40S durante ~3,2 horas; para inferencia en 16 bits es adecuada cualquier GPU con ≥20 GB de VRAM (A100 40/80 GB, H100, L40S).
- GPU de consumo: no se documenta el uso en GPU consumer; con cuantización de 8 bits o 4 bits del modelo base el encaje en tarjetas de 24 GB (RTX 3090/4090) sería plausible, pero el repositorio no publica cuantizaciones GGUF/AWQ/GPTQ.
- Opciones de despliegue: el quickstart oficial usa `transformers` + `peft` con `device_map="auto"` y `torch_dtype=torch.bfloat16`. No se publican recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación se ejecutó en decodificación voraz con `do_sample=False` sobre secuencias de hasta 64.833 tokens, lo que implica ventanas de contexto muy largas y por tanto latencia elevada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dev ISA 540 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B + Pedio L2-v2 (este adaptador) | Base 9B + LoRA r=32 | No disponible | +0,2800; 1/6 estricto; 36/36 papeles; 7/7 hallazgos (1 FP); 5/5 controles | Apache 2.0 | Hugging Face (`ThisIsPedio/qwen3.5-9b-pedio-isa540-l2-v2`) |
| Qwen3.5-9B base | No disponible | No disponible | 0,0000; 0/6 estricto; 0/36 papeles | No disponible en la ficha | Hugging Face (`Qwen/Qwen3.5-9B`) |
| Claude Fable 5.2 | No disponible | No disponible | +0,9800; 6/6 estricto; 36/36 papeles; 7/7 hallazgos (0 FP); 5/5 controles | Propietaria | API gestionada |
| Claude Opus 5.5 | No disponible | No disponible | +0,6525; 4/6 estricto; 24/36 papeles; 3/7 hallazgos; 3/5 controles | Propietaria | API gestionada |

No hay modelos comparables del mismo dominio publicados en la información disponible. La comparación con los Claude es directa en el mismo banco de desarrollo, pero no en parámetros ni licencia.

## Limitaciones y advertencias

- No es un chatbot general ni un asesor financiero; no sustituye a un auditor cualificado ni a la gestión de calidad de la firma bajo ISA 220 / ISQM 1.
- Cobertura limitada a 6 de 27 cuentas (sección de crédito e IFRS 9); las otras 21 cuentas no están entrenadas en esta versión.
- Solo inglés; no se documenta soporte multi-idioma.
- Riesgo de alucinación documentado: fallos en el umbral de opinión por recuento erróneo de partidas residuales rechazadas (`dev/001`, `dev/005`), hallazgo espejo duplicado (`1110→6950` y `6950→1110`, `dev/005`), controles duplicados o espurios (`dev/008`, `dev/009`) y vínculo incompleto de aserción del prestatario en `D-200` (`dev/006`).
- Aprobación estricta 1/6, por debajo del suelo scripted `diligent_clean_l2` (3/6): no apto para uso en producción sin validación adicional y supervisión humana.
- Requiere el prompt de sistema del protocolo ISA 540 / IFRS 9 (`guide: L2-v2`) y decodificación voraz; otros prompts o parámetros de muestreo degradan el comportamiento esperado.
- Licencia Apache 2.0 del adaptador; el uso comercial del modelo base Qwen3.5-9B debe verificarse en su propia licencia, no incluida en la información disponible.
- Fecha y versión: el checkpoint es una vista previa `v0.1`; el entrenamiento completo de 27 cuentas y el RLVR/GRPO están en curso para `v1.0`.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/ThisIsPedio/qwen3.5-9b-pedio-isa540-l2-v2)
- [Homepage de Pedio y explorador de ficheros de auditoría](https://www.pedio.academy)
- [Benchmarks y datasheet de Pedio](https://pedio.academy/benchmarks)
- [Modelo base Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
