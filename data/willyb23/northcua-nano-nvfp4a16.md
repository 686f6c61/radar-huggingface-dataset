# willyb23/NorthCUA-Nano-NVFP4A16

## Resumen
NorthCUA-Nano-NVFP4A16 es una cuantización no oficial de NorthCUA-Nano, un modelo dense de 9B parametros para computer-use y agentes construido sobre Qwen3.5, desarrollado originalmente por el equipo NorthCUA (beipo-ai). La cuantización ha sido creada por willyb23 aplicando el esquema NVFP4A16 de compressed-tensors: las proyecciones MLP y de atención completa del language model se almacenan en FP4 (E2M1), mientras que el resto de componentes permanecen en BF16.

La motivación principal es reducir el peso del checkpoint de 18,8 GB a 11,2 GB, permitiendo que los pesos ocupen 10,5 GiB de VRAM en vLLM y que, sobre una RTX 5090, la decodificación de un stream sea aproximadamente 1,7 veces más rápida que con el original en BF16. El precio es una caída notable en precisión de grounding: en ScreenSpot-Pro baja del 18,28 % al 13,73 %, mientras que matemáticas y seguimiento de instrucciones se mantienen cercanos al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hybrid: 32 capas Qwen3.5 con 24 capas de linear attention (Gated DeltaNet) y 8 capas de full attention; encoder de visión y merger BF16 |
| Parametros totales | 9B (modelo base dense; el conteo de parámetros de esta cuantización no está verificado) |
| Parametros activos | No aplica (modelo dense) |
| Longitud de contexto | Hasta 65536 tokens en la configuración de vLLM indicada por el autor |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) para MLP y proyecciones de atención completa; BF16 para el resto. Weight-only (activaciones BF16). Escalas FP8 E4M3 por cada 16 pesos y escala global FP32 por matriz |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato compressed-tensors `nvfp4-pack-quantized` (compatible con vLLM) |

## Arquitectura y entrenamiento
El modelo base NorthCUA-Nano es un transformer híbrido de 9B parámetros parametrizado como Qwen3.5, con 32 capas de las cuales 24 usan linear attention (Gated DeltaNet) y 8 usan full attention. La cuantización NVFP4A16 aplica FP4 E2M1 a las proyecciones MLP (gate, up, down) y a las proyecciones q, k, v y o de las 8 capas de full attention. El resto —capas de linear attention, norms, embeddings, LM head, encoder de visión y merger— se conserva en BF16.

El método de cuantización es round-to-nearest sin datos de calibración, usando las funciones NVFP4 de compressed-tensors a partir de los pesos BF16 publicados en la revisión `317dd35`. Matrices que vLLM fusiona comparten una única escala global (q, k, v por capa y gate, up por capa). El error relativo de pesos medido (norma de Frobenius) es 9,49 % de media y 9,55 % máximo sobre las 128 matrices cuantizadas. No se ha entrenado ni hecho fine-tuning adicional en esta versión; es únicamente una cuantización post-entrenamiento. La información disponible no detalla datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento con modo thinking activable o desactivable (etiquetas think devueltas por vLLM en el campo `reasoning`).
- Comprensión de imágenes: pipeline image-text-to-text con encoder de visión en BF16.
- Computer use y control de GUI: salida de coordenadas en espacio normalizado 0–1000 consumibles por el NorthCUA Harness.
- Tool calling / function calling con parser `qwen3_coder` en vLLM y modo `--enable-auto-tool-choice`.
- Soporte de agentes multi-paso (pensado explícitamente para tareas de computer-use y razonamiento multi-step).
- Decodificación especulativa compatible con DFlash (`z-lab/Qwen3.5-9B-DFlash`).
- Capacidades multilingües: no disponibles (sin datos publicados).

## Casos de uso
- Automatización de escritorio controlada por agente: el modelo emite coordenadas normalizadas 0–1000 que el NorthCUA Harness convierte a píxeles, permitiendo clics, escritura y navegación de GUI en entornos de pruebas automatizadas.
- Agentes RPA para back-offices con pantallas legacy: la combinación de visión BF16 + cuantización FP4 permite servir el modelo en GPUs Blackwell de una sola tarjeta, reduciendo el coste de despliegue frente al BF16 original.
- Asistentes conversacionales con tool calling: la integración con `qwen3_coder` y el modo `--enable-auto-tool-choice` de vLLM permite exponer funciones (por ejemplo consultas de clima, calendario o APIs internas) desde el propio servidor OpenAI-compatible.
- Análisis de capturas y QA de interfaces: respuestas cortas con thinking desactivado para preguntar sobre diálogos, botones o estados visibles en una captura, útil en pipelines de validación de UI.
- Razonamiento matemático y problemas de texto con ventana de 65536 tokens: casos como cálculos multi-paso (por ejemplo problemas de cinemática) se resuelven con thinking activado y respuesta final en el campo `content`.
- Servicio local en estación de trabajo con RTX 5090: perfil de despliegue orientado a desarrolladores que necesitan un agente de computer-use con inferencia un 1,7× más rápida que el BF16 original sobre la misma tarjeta.

## Benchmarks y rendimiento

| Benchmark | NorthCUA-Nano BF16 | NorthCUA-Nano-NVFP4A16 | Variación |
|---|---|---|---|
| ScreenSpot-Pro (grounding) | 18,28 % | 13,73 % | -4,55 puntos |
| Matemáticas | referencia | cercano al original | sin dato numérico |
| Seguimiento de instrucciones | referencia | cercano al original | sin dato numérico |

No se han publicado más resultados de benchmarks en la información disponible. El autor indica que el grounding pierde precisión de forma significativa y que la cuantización del modelo Mini NVFP4A16 (mayor que este) no muestra pérdida medible.

## Requisitos de hardware
- VRAM en inferencia: los pesos ocupan 10,5 GiB en vLLM; el checkpoint en disco es de 11,2 GB. Con `--max-model-len 65536` y caché KV adicional, el autor reporta funcionalidad correcta sobre una RTX 5090 de 32 GB.
- GPUs recomendadas: RTX 5090 (32 GB, probada por el autor) y RTX PRO 6000 Blackwell (usada en la medición de decodificación especulativa con DFlash). El kernel NVFP4 de vLLM selecciona Marlin FP4 automáticamente; no requiere flags extra.
- Cabe en GPU de consumo: sí, en GPUs Blackwell con 32 GB o más de VRAM (RTX 5090). En AMD o NVIDIA no-Blackwell no se garantiza el soporte del formato NVFP4.
- Opciones de despliegue: vLLM 0.32.0 (probado por el autor) con `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`. Otras opciones (llama.cpp, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput: el autor reporta una velocidad de decodificación 1,7× superior al BF16 original sobre una RTX 5090 con un solo stream, y aproximadamente el doble de velocidad con la decodificación especulativa DFlash (drafter `z-lab/Qwen3.5-9B-DFlash` de 2,6 GB) sobre RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Promotor | Tamaño | Formato / cuantización | Licencia | Grounding (ScreenSpot-Pro) | Notas |
|---|---|---|---|---|---|---|
| NorthCUA-Nano (BF16) | beipo-ai | 9B dense | BF16, 18,8 GB | Apache 2.0 | 18,28 % | Referencia de calidad; consume casi el doble de memoria |
| NorthCUA-Nano-NVFP4A16 | willyb23 | 9B dense (cuantizado) | NVFP4A16, 11,2 GB | Apache 2.0 | 13,73 % | 1,7× más rápido en RTX 5090; pierde grounding |
| NorthCUA-Mini NVFP4A16 | willyb23 | mayor que Nano (sin dato de parámetros en la información disponible) | NVFP4A16 | Apache 2.0 (según el perfil del repo) | sin dato | El autor indica que no muestra pérdida medible |

No se dispone en la información proporcionada de comparativas numéricas con modelos de computer-use de terceros (por ejemplo, otros modelos basados en Qwen-VL). Se recomienda contrastar con el modelo base en el repositorio oficial si el grounding es crítico.

## Limitaciones y advertencias
- Pérdida de accuracy de grounding: ScreenSpot-Pro cae del 18,28 % al 13,73 %, lo que puede traducirse en clics erróneos en tareas de computer use; si la precisión de clic es prioritaria, usar el modelo BF16 original o el Mini NVFP4A16.
- Cuantización no oficial: no está afiliada ni respaldada por el equipo NorthCUA ni por Qwen; los usuarios deben validar el comportamiento frente al modelo original.
- Error de pesos del 9,49 % (Frobenius) típico de NVFP4 round-to-nearest sin calibración; sin datos empíricos de comportamiento en idiomas distintos del inglés.
- Requiere GPU con soporte NVFP4 (Blackwell) y vLLM ≥0.32.0; no se documenta compatibilidad con otros motores de inferencia.
- Licencia Apache 2.0 del modelo base, pero al no haber sido publicada por el equipo NorthCUA conviene revisar el modelo base `beipo-ai/NorthCUA-Nano` para condiciones de uso comercial y atribuciones.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo puede emitir coordenadas fuera de rango si no se mantiene el espacio normalizado 0–1000.
- Idiomas soportados no documentados; no se recomienda asumir cobertura multilingüe más allá del inglés.
- Configuración de thinking: si no se pasa `enable_thinking: False`, la latencia por respuesta aumenta al devolverse el razonamiento en el campo `reasoning`.

## Enlaces
- Repositorio del modelo cuantizado: https://huggingface.co/willyb23/NorthCUA-Nano-NVFP4A16
- Modelo base: https://huggingface.co/beipo-ai/NorthCUA-Nano
- Modelo Mini NVFP4A16 equivalente: https://huggingface.co/willyb23/NorthCUA-Mini-NVFP4A16
- Drafters para decodificación especulativa DFlash: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- NorthCUA Harness (orquestación de computer use): https://github.com/china-qijizhifeng/NorthCUA-Harness
- Librería compressed-tensors (esquema de cuantización): https://github.com/vllm-project/compressed-tensors
