# vanshnawander/Dream-v0-Base-7B-SliceGPT-40-LoRA

## Resumen

Dream-v0-Base-7B-SliceGPT-40-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre el checkpoint podado `vanshnawander/Dream-v0-Base-7B-SliceGPT-40`, que a su vez deriva de Dream-v0-Base-7B, un modelo de difusión para generación de texto de aproximadamente 7.000 millones de parámetros. El adaptador se ha entrenado sobre splits de entrenamiento en el orden WikiText-2 → C4 y se ha fusionado en la arquitectura SliceGPT guardada.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación experimental que combina poda estructurada (SliceGPT al 40 %), ajuste fino con LoRA y un paradigma de generación por difusión en lugar de la decodificación autorregresiva habitual. El autor publica una evaluación completa de benchmarks del checkpoint podado, lo que permite auditar el impacto real de la poda y del adaptador.

El repositorio ocupa 10,3 GB, incluye código personalizado (`load_checkpoint.py`) y adaptadores intermedios bajo `adapters/`. No se declara licencia ni idiomas soportados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para texto (Dream), podado con SliceGPT al 40 % y ajustado con LoRA |
| Parámetros totales | 7B nominales en el modelo base; número efectivo tras la poda del 40 % no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en BF16 según la configuración de evaluación) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (con `custom_code` y script de carga propio) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Dream, un modelo de difusión para generación de texto que sustituye la decodificación autorregresiva por un proceso de denoising iterativo sobre tokens enmascarados, en la línea de LLaDA (la model card menciona explícitamente a LLaDA como referencia en la configuración de generación). Sobre ese modelo se aplica una poda estructurada SliceGPT del 40 %, que elimina filas y columnas de las matrices de proyección mediante rotaciones ortogonales, reduciendo el coste computacional manteniendo la arquitectura transformer.

El adaptador LoRA se entrenó secuencialmente sobre WikiText-2 y después sobre C4, y el adaptador final se fusionó en el checkpoint podado guardado. Los adaptadores intermedios y finales se conservan en `adapters/` y la configuración y revisiones de origen se documentan en `finetune_manifest.json`. El autor indica que la verificación de recarga y forward pass fue satisfactoria. No se detallan el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto mediante difusión iterativa (denoising) en lugar de decodificación autorregresiva.
- Evaluación de comprensión lectora y sentido común en inglés (ARC, BoolQ, OpenBookQA, PIQA, WinoGrande).
- Razonamiento matemático básico evaluado en tinyGSM8k (5-shot), con resultados muy bajos.
- Generación de código evaluada en HumanEval (512 tokens, 512 pasos de denoising), con pass@1 de 0,0.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los benchmarks publicados son en inglés).
- Capacidades especiales: modo de generación con bloques de tokens y número configurable de pasos de denoising.

## Casos de uso

- Investigación sobre poda estructurada: permite reproducir el impacto de SliceGPT al 40 % sobre un modelo de difusión de texto, comparando perplexity en WikiText-2 (19,71) y C4 (32,82) frente al modelo sin podar.
- Estudio de adaptación LoRA en modelos de difusión: el repositorio incluye adaptadores intermedios y finales, útil para analizar la dinámica de ajuste secuencial WikiText-2 → C4.
- Evaluación de paradigmas de generación no autorregresiva: sirve como referencia para comparar difusión de texto frente a modelos autorregresivos de tamaño similar en tareas de comprensión (ARC, BoolQ, PIQA).
- Reproducción de benchmarks con protocolo fijo: el autor publica los JSON crudos con configuración exacta (BF16, seed 42, MC=128, batch 32), lo que facilita la verificación independiente.
- Desarrollo de runners de evaluación para modelos de difusión: el `structured-diffusion-eval portable runner` y `load_checkpoint.py` pueden reutilizarse como base para integrar otros checkpoints de la misma familia.
- Docencia y experimentación académica: adecuado para ilustrar el compromiso entre compresión (poda del 40 %) y degradación de capacidades en tareas de razonamiento y código, donde los resultados son muy bajos.
- No es adecuado para despliegue en producción de atención al cliente, generación de código o agentes, dado el rendimiento observado (HumanEval pass@1 = 0,0; tinyGSM8k exact-match 2,58 %).

## Benchmarks y rendimiento

Evaluación del checkpoint podado (revisión `0c49803fe45f`), BF16, seed 42, MC=128, batch 32, zero-shot salvo tinyGSM8k (5-shot). HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising.

| Benchmark | Métrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 32,818864 |
| ppl:wikitext2 | perplexity | 19,709907 |
| arc_challenge | acc | 0,292662 |
| arc_challenge | acc_norm | 0,319113 |
| arc_easy | acc | 0,510101 |
| arc_easy | acc_norm | 0,492003 |
| boolq | acc | 0,721101 |
| humaneval | pass@1 (create_test) | 0,000000 |
| openbookqa | acc | 0,222000 |
| openbookqa | acc_norm | 0,312000 |
| piqa | acc | 0,616975 |
| piqa | acc_norm | 0,621328 |
| tinyGSM8k | exact_match, strict-match | 0,025804 |
| tinyGSM8k | exact_match, flexible-extract | 0,042611 |
| winogrande | acc | 0,557222 |

No se han publicado resultados comparativos con el modelo sin podar ni con modelos de referencia en la información disponible. Los benchmarks ausentes están pendientes, no son cero.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10,3 GB en safetensors, lo que sugiere pesos en BF16 de aproximadamente 7B parámetros efectivos tras poda; se estima un mínimo de 14-16 GB de VRAM en BF16 para cargar pesos y overhead, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar GPUs de 24 GB o superiores (RTX 4090, A6000, A100 40/80 GB, H100).
- Cabe en consumer GPU: previsiblemente en RTX 4090 (24 GB) en BF16; en GPUs de 12-16 GB requeriría cuantización, no documentada.
- Opciones de despliegue: el autor indica usar `snapshot_download` junto con `load_checkpoint.py` o el `structured-diffusion-eval portable runner`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación con 512 pasos de denoising para 512 tokens implica un coste computacional elevado en comparación con decodificación autorregresiva.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparativa cuantitativa con alternativas como Dream-v0-Base-7B sin podar, LLaDA u otros modelos de difusión de texto de tamaño similar. A continuación se resume lo conocido de este modelo frente a referencias cualitativas:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dream-v0-Base-7B-SliceGPT-40-LoRA | 7B nominales (podado 40 %) | No disponible | No disponible | Hugging Face (19 descargas) |
| Dream-v0-Base-7B (sin podar) | 7B | No disponible | No disponible | No verificada en esta búsqueda |
| LLaDA | No disponible | No disponible | No disponible | Referenciado en la model card |

## Limitaciones y advertencias

- Rendimiento muy bajo en código (HumanEval pass@1 = 0,0) y matemáticas (tinyGSM8k exact-match 2,58 %), lo que desaconseja su uso en tareas de programación o razonamiento numérico.
- La poda SliceGPT del 40 % degrada previsiblemente la calidad; no se publican métricas del modelo sin podar para cuantificar la pérdida.
- Riesgo elevado de alucinación y de generaciones incoherentes, coherente con los resultados en ARC, OpenBookQA y WinoGrande.
- Licencia no declarada: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas soportados no declarados; la evaluación es exclusivamente en inglés.
- Requiere código personalizado (`custom_code`, `load_checkpoint.py`), lo que añade fricción de integración y riesgo de incompatibilidad con frameworks estándar.
- Longitud de contexto no documentada; la generación con 512 pasos de denoising para 512 tokens implica latencia alta.
- Repositorio con muy baja adopción (19 descargas, 0 likes) y sin pipeline declarado; no es un artefacto validado para producción.
- El adaptador está fusionado en el checkpoint guardado, por lo que no es trivial separar el efecto del LoRA del de la poda sin consultar `adapters/` y `finetune_manifest.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-SliceGPT-40-LoRA
- Modelo base (checkpoint podado): https://huggingface.co/vanshnawander/Dream-v0-Base-7B-SliceGPT-40
- Archivos de evaluación crudos: rutas relativas `eval/0c49803fe45f3994940ecd2f344ed5117ca920d0/fcd7a3a2c0cc/` dentro del repositorio (por ejemplo `ppl_c4.json`, `ppl_wikitext2.json`, `task_arc_challenge.json`, `task_humaneval.json`, `task_tinyGSM8k.json`)
- Script de carga: `load_checkpoint.py` en el repositorio
- Manifiesto de ajuste fino: `finetune_manifest.json` en el repositorio
- Adaptadores intermedios y finales: directorio `adapters/` en el repositorio
