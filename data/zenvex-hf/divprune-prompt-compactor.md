# zenvex-hf/divprune-prompt-compactor

## Resumen

divprune-prompt-compactor es un adaptador LoRA (librería `peft`, pesos en `safetensors`) publicado por el usuario `zenvex-hf` cuyo propósito es la compactación de prompts antes del prefill mediante selección de diversidad MaxMin (farthest-point selection) en el espacio de embeddings. El repositorio combina la lógica de selección de tokens con un script de calibración QLoRA pensado para GPUs de 8 GB (por ejemplo, RTX 2060 o RTX 4060), usando cuantización 4-bit NF4, LoRA con rango 8 y gradient checkpointing.

El modelo no es un LM independiente: es un adaptador y un conjunto de scripts que se aplican sobre modelos existentes (el quickstart usa Qwen2.5-1.5B-Instruct como modelo base). La propuesta técnica evita el promediado 2D de parches y, en su lugar, selecciona un subconjunto diverso de tokens intermedios del prompt, protegiendo los tokens iniciales de tipo sink y los tokens finales de consulta. Esto permite reducir el número de tokens de entrada manteniendo la información relevante para tareas de recuperación tipo needle-in-a-haystack.

Su relevancia actual es acotada pero concreta: ofrece una alternativa local-first para reducir coste de prefill y huella de VRAM sin depender de servicios en la nube, e incluye telemetría explícita (`input_tokens -> kept_tokens`, `saved_tokens`, `peak_vram_mb` y needle recall) en lugar de métricas sintéticas de similitud coseno. El repositorio, creado el 30 de diciembre de 2026, tiene 0 descargas y 1 like, y un tamaño de 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar incluidos en la versión publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre LM transformer del modelo base; método de compactación basado en selección MaxMin (farthest-point) en espacio de embeddings |
| Parametros totales | No disponible (depende del modelo base; el quickstart emplea Qwen2.5-1.5B-Instruct) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | 4-bit NF4 (QLoRA) para calibración; no se detallan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, PEFT/LoRA) |

## Arquitectura y entrenamiento

El componente técnico central es un mecanismo de compactación de prompts aplicado antes del prefill. En lugar de reducir el prompt promediando parches bidimensionales, se calcula la diversidad en el espacio de embeddings y se aplica selección farthest-point (MaxMin) para elegir un subconjunto de tokens intermedios. Los tokens iniciales tipo sink y los tokens finales de la consulta quedan protegidos, de modo que la compactación se concentra en la parte central del contexto.

El entrenamiento del adaptador se realiza con QLoRA: cuantización 4-bit NF4 del modelo base, adaptadores LoRA con rango `r=8` y gradient checkpointing, lo que permite calibrar en GPUs de consumo con 8 GB de VRAM. El script `train_qlora_divprune.py` acepta un `--keep-ratio` (por ejemplo, 0.6) para controlar la fracción de tokens retenidos durante la calibración. La evaluación (`eval_compaction.py`) mide tokens de entrada frente a tokens retenidos, tokens ahorrados, pico de VRAM y recall en tareas needle, en lugar de limitarse a similitud coseno. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Compactación de prompts antes del prefill mediante selección de tokens diversos en espacio de embeddings (MaxMin / farthest-point).
- Protección de tokens iniciales tipo sink y de tokens finales de consulta durante la compactación.
- Calibración QLoRA en GPUs de 8 GB con 4-bit NF4, LoRA `r=8` y gradient checkpointing.
- Telemetría explícita de ahorro: `input_tokens -> kept_tokens`, `saved_tokens`, `peak_vram_mb` y needle recall.
- Evaluación configurable por ratios de retención (`--ratios 1.0 0.75 0.5 0.35`).
- Aplicable sobre modelos base existentes (el ejemplo usa Qwen2.5-1.5B-Instruct).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible (dependen del modelo base).
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Reducción de coste de prefill en inferencia local: integrar el compactador en el pipeline de entrada para recortar tokens intermedios del prompt antes de pasarlo al LM, reduciendo el cómputo de prefill en el modelo base.
- Ajuste de adaptadores en hardware de consumo: calibrar el adaptador LoRA con QLoRA (4-bit NF4, `r=8`) en GPUs de 8 GB como RTX 2060 o RTX 4060, sin necesidad de GPU de centro de datos.
- Evaluación cuantitativa de fidelidad tras compactar: usar `eval_compaction.py` para medir needle recall y tokens ahorrados a distintos ratios (`1.0`, `0.75`, `0.5`, `0.35`) antes de fijar un ratio de producción.
- Contextos largos con presupuesto de VRAM limitado: aplicar compactación para ajustar prompts extensos al límite de memoria disponible, manteniendo los tokens de consulta finales protegidos.
- Pipelines de agentes con muchas llamadas: reducir el tamaño del prompt en cada paso de un agente multi-paso para disminuir latencia acumulada de prefill, verificando previamente que el recall de la tarea se mantiene.
- Validación de políticas de compactación en I+D: comparar empíricamente selección MaxMin frente a métodos de promediado 2D usando métricas de recall y telemetría de VRAM, con el código y los scripts del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe la metodología de evaluación (`input_tokens -> kept_tokens`, `saved_tokens`, `peak_vram_mb`, needle recall y ratios `1.0`, `0.75`, `0.5`, `0.35`) sin incluir cifras concretas.

## Requisitos de hardware

- VRAM estimada: 8 GB para el flujo de calibración QLoRA con el modelo base de 1.5B (4-bit NF4 + LoRA `r=8` + gradient checkpointing), según indicaciones del autor.
- GPU recomendadas: RTX 2060 o RTX 4060 (8 GB) para calibración; no se indican requisitos para el modelo base en tamaños mayores.
- Cabe en GPU de consumo: sí, al menos en GPUs de 8 GB con el modelo base Qwen2.5-1.5B-Instruct en configuraciones QLoRA.
- Opciones de despliegue: no se listan servidores de inferencia; el repositorio proporciona scripts Python (`train_qlora_divprune.py`, `eval_compaction.py`) basados en `peft` y safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (compactación de prompts con selección MaxMin en espacio de embeddings + adaptador LoRA).

## Limitaciones y advertencias

- La compactación agresiva (ratio `<= 0.35`) puede eliminar needles exactos o restricciones multi-hop; el autor recomienda verificar el recall de la tarea antes de activar en producción.
- El repositorio tiene un tamaño de 0.0 GB, por lo que los pesos del adaptador (`artifacts/divprune-lora-1.5b/adapter_model.safetensors`) pueden no estar presentes en la versión publicada; el autor indica explícitamente verificar su presencia antes de distribuir pesos junto con el código.
- No es un modelo autónomo: requiere un LM base compatible (el ejemplo usa Qwen2.5-1.5B-Instruct), cuyas limitaciones de contexto, idioma y sesgos se heredan.
- No se han publicado datos de idiomas soportados, sesgos, tasas de alucinación ni mediciones de rendimiento en benchmarks.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso de la licencia; no se indica ninguna restricción adicional en la model card.
- El repositorio tiene muy poca adopción pública (0 descargas, 1 like) y fue creado recientemente (30 de diciembre de 2026), por lo que la ausencia de validación externa es un riesgo relevante para entornos de producción.
- La etiqueta `8gb-vram` aplica al proceso de calibración con el modelo base de 1.5B; modelos base más grandes pueden exceder ampliamente ese presupuesto.

## Enlaces

- Hugging Face: https://huggingface.co/zenvex-hf/divprune-prompt-compactor
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
