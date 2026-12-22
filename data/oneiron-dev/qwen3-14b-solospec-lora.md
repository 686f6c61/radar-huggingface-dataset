# oneiron-dev/Qwen3-14B-SoloSpec-LoRA

## Resumen

Qwen3-14B-SoloSpec-LoRA es un adaptador LoRA (PEFT) desarrollado por oneiron-dev que acelera la inferencia de Qwen/Qwen3-14B mediante decodificación especulativa de un solo pase, implementando el método SoloSpec de NVIDIA. El adaptador actúa como "drafter" (borrador) integrado en el propio modelo base: se activa para predecir los siguientes tokens y se desactiva para verificarlos, todo dentro de una misma pasada de 16 filas, sin necesidad de cargar un segundo modelo borrador en la GPU.

El resultado declarado por el autor es una mejora de 1,34x en rendimiento extremo a extremo (145,63 frente a 108,99 tok/s) y de 1,39x en fase de decodificación (166,94 frente a 119,81 tok/s) sobre una RTX 4090 con decodificación greedy y un único usuario. El adaptador pesa 640,0 MiB y el pico de VRAM conjunto (modelo base + adaptador + runner) es de 16.202 MiB en una tarjeta de 24 GiB.

Es relevante porque demuestra una vía práctica de acelerar modelos de 14B en hardware de consumo sin duplicar el coste de memoria de un modelo borrador separado, aunque con restricciones importantes: solo funciona con Qwen3-14B en una revisión concreta, con decodificación greedy, batch 1, contexto corto y sin modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-14B; método de decodificación especulativa SoloSpec de NVIDIA |
| Parametros totales | No disponible para el adaptador (640,0 MiB de pesos LoRA); modelo base Qwen3-14B con 14B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor solo midió respuestas de hasta 64 tokens nuevos; no probó contextos largos) |
| Tipos de cuantizacion | W4A16 en el runner CUDA de referencia (RTX 4090); no se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | Inglés (según la model card; hereda los del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el runner CUDA se distribuye en el mismo repositorio |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo que se acopla a Qwen/Qwen3-14B (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`) y que no debe fusionarse nunca en los pesos base, ya que las filas de verificación deben ejecutarse con el adaptador desactivado. La innovación técnica es la integración del método SoloSpec de NVIDIA: el modelo predice varios tokens con el adaptador activo y verifica las predicciones anteriores con el adaptador desactivado, todo dentro de una única pasada forward de 16 filas. Esto elimina la necesidad de cargar un segundo modelo borrador en memoria.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El adaptador se entrenó específicamente como drafter para Qwen3-14B y solo es válido para esa revisión del modelo base.

## Capacidades

- Generación de texto en inglés con el modelo base Qwen3-14B.
- Aceleración de la decodificación mediante decodificación especulativa de un solo pase (SoloSpec).
- Decodificación greedy con batch 1 (único modo validado por el autor).
- Respuestas de hasta 64 tokens nuevos en las pruebas realizadas.
- No se ha validado el soporte de tool calling, agentes, razonamiento multi-paso, modo thinking, visión ni audio en este adaptador.
- Capacidades multilingües: solo se declara inglés; el resto de idiomas del modelo base no se han validado con el adaptador.

## Casos de uso

- Servicio de generación de texto en tiempo real para un único usuario en una RTX 4090: el adaptador reduce la latencia de decodificación un 39% en fase decode con decodificación greedy, adecuado para asistentes interactivos de respuestas cortas.
- Evaluación comparativa de decodificación especulativa en investigación: sirve como referencia reproducible para medir el impacto de SoloSpec frente a decodificación plana en un modelo de 14B.
- Inferencia local en estaciones de trabajo con 24 GiB de VRAM: al no requerir un segundo modelo borrador, el pico de 16.202 MiB deja margen en tarjetas como la RTX 4090.
- Prototipado de runners CUDA personalizados: el repositorio incluye un runner temporal que puede servir de base para integrar SoloSpec en otros motores.
- Benchmarking de aceptación de tokens: el panel de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K) permite reproducir métricas de aceptación media (1,5336 tokens por ronda).
- Validación de equivalencia de salida: el autor audita 34.770 posiciones y confirma 0 diferencias frente al baseline sin adaptador, útil para pipelines que exigen salidas idénticas a greedy.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), sobre un panel held-out de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K), decodificación greedy, un usuario, RTX 4090, CUDA, hasta 64 tokens nuevos:

| Metrica | Valor | Notas |
|---|---|---|
| Throughput extremo a extremo (tok/s) | 145,63 | Frente a 108,99 del baseline |
| Aceleración extremo a extremo | 1,3362x | vs decodificación plana |
| Throughput en decode (tok/s) | 166,94 | Frente a 119,81 del baseline |
| Aceleración en decode | 1,3935x | vs decodificación plana |
| Tokens aceptados medios por ronda | 1,5336 | accept_len |
| Pico de VRAM | 16.202 MiB | Modelo base + adaptador + runner en 24 GiB |
| Diferencias de salida | 0/581 prompts (34.770 posiciones auditadas) | Comparado con el mismo runner sin adaptador |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K como accuracy) en la información disponible; los datos anteriores son métricas de rendimiento de decodificación, no de calidad de tarea.

## Requisitos de hardware

- VRAM estimada: 16.202 MiB de pico en RTX 4090 con el runner CUDA W4A16, el modelo base Qwen3-14B y el adaptador de 640,0 MiB.
- GPU recomendada: NVIDIA RTX 4090 (24 GiB). No se han probado otras GPU.
- Cabe en GPU de consumo: sí, en RTX 4090; no se documenta comportamiento en tarjetas con menos VRAM.
- Opciones de despliegue: runner CUDA temporal incluido en el repositorio (compilación NVRTC offline, `infer.py`). llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para esta arquitectura de Qwen3 en la fecha de publicación (22 de diciembre de 2026).
- Latencia y throughput: 145,63 tok/s extremo a extremo y 166,94 tok/s en decode, con decodificación greedy, batch 1 y hasta 64 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-SoloSpec-LoRA | LoRA de 640,0 MiB sobre 14B | No disponible | 1,34x E2E / 1,39x decode en RTX 4090 | Apache 2.0 | Hugging Face (oneiron-dev) |
| Qwen3-14B-DFlash2-GGUF (oneiron-dev) | Modelo borrador GGUF separado | No disponible | 1,60x en prueba previa con llama.cpp (no head-to-head) | No disponible en la información | Hugging Face (oneiron-dev) |
| Qwen/Qwen3-14B (base, decodificación plana) | 14B | Según modelo base | 108,99 tok/s E2E / 119,81 tok/s decode en RTX 4090 | Apache 2.0 | Hugging Face (Qwen) |

La comparativa directa con otros adaptadores SoloSpec públicos no está disponible: el autor indica que no encontró otro adaptador SoloSpec público para Qwen/Qwen3-14B en Hugging Face a fecha de 22 de diciembre de 2026.

## Limitaciones y advertencias

- Solo funciona con Qwen/Qwen3-14B en la revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`; no es compatible con otros modelos.
- Nunca debe fusionarse el adaptador en los pesos base: las filas de verificación deben ejecutarse con el adaptador desactivado.
- Solo se ha validado decodificación greedy, batch 1, un único usuario y respuestas de hasta 64 tokens nuevos.
- No se ha probado con sampling, contextos largos, modo thinking ni otras GPU distintas de la RTX 4090.
- Las métricas son declaradas por el autor y no están verificadas (`verified: false` en el model-index).
- La equivalencia de salida (0 diferencias) se midió contra el mismo runner sin adaptador, no frente a otro runtime; no garantiza comportamiento idéntico en prompts no probados.
- El runner CUDA incluido es temporal hasta que llama.cpp, vLLM, SGLang o mlx-lm soporten SoloSpec para esta arquitectura.
- Riesgo de alucinación y sesgos: no documentados específicamente para este adaptador; hereda los del modelo base Qwen3-14B.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones técnicas anteriores limitan su aplicabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-14B-SoloSpec-LoRA
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio SoloSpec de NVIDIA: https://github.com/NVlabs/SoloSpec
- Alternativa GGUF del mismo autor: https://huggingface.co/oneiron-dev/Qwen3-14B-DFlash2-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3-14B-SoloSpec-LoRA/resolve/main/oneiron-release.json
