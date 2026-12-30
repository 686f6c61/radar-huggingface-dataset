# violetakastreva/nanochat-d26-ds2_ms1

## Resumen

`violetakastreva/nanochat-d26-ds2_ms1` es un archivo público de checkpoints de entrenamiento de un modelo de lenguaje de la familia nanochat, concretamente la ejecución `ds2_ms1` (`data_seed=2`, `model_seed=1`) de la suite `d26` `det2`. El repositorio contiene los 27 checkpoints guardados de esa ejecución (`step-000000` a `step-010510`) en su precisión nativa de entrenamiento: matrices del transformer y `lm_head` en `float32`, y embeddings de tokens en `bfloat16`. El tamaño total del repositorio es de 102,1 GB.

El modelo emplea atención causal completa con una longitud de contexto de 2.048 tokens, sin value embeddings, y se entrenó con el perfil `det2` en BF16 con 1.048.576 tokens por actualización. El paso 10.510 corresponde al modelo final. La métrica de validación registrada para la ejecución `ds0_ms0` en el paso 10.510 es de 0,696687 bits por byte (BPB), y la media final de las nueve ejecuciones de la rejilla 3×3 es de 0,696914 BPB.

Se trata de un artefacto de investigación reproducible más que de un modelo listo para producción: el repositorio está pensado para análisis de semillas, comparación entre checkpoints y verificación de integridad mediante `SHA256SUMS`, no para despliegue directo como asistente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención completa (sin value embeddings) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos en precisión nativa: float32 y bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pt`) y metadatos JSON; tokenizador en `tokenizer.pkl` y `token_bytes.pt` |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia nanochat con atención completa y una ventana de contexto de 2.048 tokens. No utiliza value embeddings. El entrenamiento se realizó con el perfil `det2` en precisión BF16 y 1.048.576 tokens por actualización, con un total de 10.510 pasos (el paso 0 es la inicialización y el 10.510 el modelo final). El decaimiento de la tasa de aprendizaje comienza en el paso 3.679.

La suite `d26` `det2` es una rejilla de 3×3 semillas (243 checkpoints en total): `d` controla el orden de los shards de ClimbMix y `m` controla la inicialización del modelo. Cada ejecución se detiene durante la primera pasada, de modo que las semillas de datos cambian tanto los documentos vistos como su orden. La validación se realizó sobre 41.943.040 tokens. Los checkpoints conservan la precisión nativa de entrenamiento (matrices FP32, embeddings BF16) y son idénticos byte a byte a los listados en `SHA256SUMS`. No se mencionan en la información disponible técnicas como RLHF, DPO o decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva con vocabulario de 32.768 tokens (dimensión de logits verificada en el ejemplo de carga).
- Modelo base de lenguaje: no se documentan capacidades de instrucción, tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución verificable en CPU mediante el cargador local de nanochat (`load_model`), con forward pass de comprobación.

## Casos de uso

- Análisis de varianza entre semillas: comparar los 27 checkpoints de `ds2_ms1` con los de las otras ocho ejecuciones de la rejilla 3×3 para medir el efecto de la semilla de datos y de inicialización sobre la BPB de validación.
- Reproducibilidad de investigación: verificar la integridad de los pesos con `SHA256SUMS` y reproducir la métrica de validación (0,696687 BPB para `ds0_ms0` en el paso 10.510) como control de regresión.
- Estudio de dinámica de entrenamiento: inspeccionar la evolución de la BPB a lo largo de los 27 pasos guardados (0 a 10.510) y localizar el inicio del decaimiento de la tasa de aprendizaje en el paso 3.679.
- Evaluación de precisión mixta: analizar el impacto de mantener matrices en FP32 y embeddings en BF16 comparando el state dict en disco con la promoción a FP32 que hace el cargador en CPU.
- Punto de partida para fine-tuning experimental: usar el checkpoint final (`step-010510`) como base en experimentos de investigación con el código de nanochat, dado que la licencia MIT permite uso comercial.
- Docencia y divulgación: ilustrar el ciclo completo de entrenamiento de un LLM pequeño con checkpoints intermedios accesibles y métricas de validación por paso.

## Benchmarks y rendimiento

| Métrica | Valor | Notas |
|---|---|---|
| Validation BPB (`ds0_ms0`, paso 10.510) | 0,696687 | Validación sobre 41.943.040 tokens |
| Validation BPB (media final, 9 ejecuciones) | 0,696914 | Media de la rejilla 3×3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 102,1 GB y la verificación de todos los checkpoints de la suite lee aproximadamente 919 GB de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el ejemplo de carga documentado se ejecuta en CPU con `CUDA_VISIBLE_DEVICES=""`.
- Opciones de despliegue: cargador local de nanochat (`nanochat.checkpoint_manager.load_model`) y `nanochat-checkpoints pull` para descargar pasos concretos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Es un modelo base de investigación, no ajustado para instrucciones; no debe esperarse comportamiento de asistente.
- Contexto limitado a 2.048 tokens, insuficiente para tareas de contexto largo.
- Idiomas soportados no documentados; no hay garantía de cobertura multilingüe.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- Los checkpoints omiten los shards del optimizador y el estado del data loader, por lo que la reanudación exacta del entrenamiento requiere el archivo original de entrenamiento.
- El repositorio está orientado a análisis y verificación; su tamaño (102,1 GB) y la ausencia de formatos de despliegue estándar (GGUF, safetensors) complican su uso en producción.
- Licencia MIT: permite uso comercial, pero el modelo no incluye garantías ni evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/violetakastreva/nanochat-d26-ds2_ms1
- Repositorio nanochat (checkout del entrenador): https://github.com/violeta-kastreva/nanochat/tree/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e
- Cargador local de checkpoints: https://github.com/violeta-kastreva/nanochat/blob/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e/nanochat/checkpoint_manager.py#L191-L214
