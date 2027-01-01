# Xylolabs/Qwen3.5-4B-Base-EXL3-8.0bpw

## Resumen

Qwen3.5-4B-Base-EXL3-8.0bpw es una cuantización EXL3 de 8,0 bits por peso del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs. El checkpoint está pensado para su uso con ExLlamaV3 y TabbyAPI, y ofrece un equilibrio entre tamaño en disco (5,795645 GB en `model.safetensors`) y fidelidad respecto al modelo BF16 de referencia.

La model card reporta métricas de divergencia KL y acuerdo top-1 frente a BF16 medidas en una NVIDIA H200 con ExLlamaV3 1.7.5 sobre ventanas de WikiText-2, conversación y conjuntos held-out. El resultado agregado es una KL media de 0,000393746 y un acuerdo top-1 medio del 98,8110 %, lo que indica una degradación muy baja respecto al original en las ventanas evaluadas.

Es relevante ahora porque permitir ejecutar el modelo base de 4B con pesos de ~5,8 GB en GPUs con 8-12 GB de VRAM con backend ExLlamaV3, manteniendo una fidelidad alta. La model card menciona además que las capas de visión elegibles usan 6 bpw, aunque no se proporcionan detalles adicionales sobre la arquitectura multimodal del base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B-Base; cuantización EXL3) |
| Parametros totales | 2.897.701.888 (metadatos Hub; etiquetado como 4B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 8,0 bpw (capas de visión elegibles a 6 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base Qwen3.5-4B-Base en la documentación proporcionada (tipo de transformer, número de capas, atención lineal, ventana deslizante, etc.). La model card solo indica que es una cuantización EXL3 8,0 bpw de `Qwen/Qwen3.5-4B-Base` (commit `1001bb4d82`) y que las capas de visión elegibles emplean 6 bpw, lo que apunta a un base multimodal aunque no se especifica.

En cuanto al proceso de cuantización, la model card documenta que se evaluó con ExLlamaV3 1.7.5 en NVIDIA H200 sobre 80 ventanas de WikiText-2, 40 de chat y 40 held-out. No se describen datos de entrenamiento (tokens, composición del dataset), técnicas de alineación (RLHF/DPO) ni innovaciones de entrenamiento.

## Capacidades

- Generación de texto condicionada por `pipeline_tag: text-generation` y etiqueta `conversational`.
- Capacidad conversacional heredada del modelo base, según el pipeline declarado.
- Presencia de capas de visión en el base (la model card indica cuantización a 6 bpw en las capas de visión elegibles), aunque no se detallan las capacidades multimodales efectivas.
- No consta soporte explícito de tool calling / function calling en la información disponible.
- No consta soporte explícito de agentes ni de razonamiento multi-paso.
- No consta modo "thinking" ni etiquetas think.
- Idiomas soportados: no disponibles.

## Casos de uso

- Despliegue local en GPU de consumo: cargar el checkpoint en ExLlamaV3 / TabbyAPI sobre GPUs con 8-12 GB de VRAM para servir un modelo de 4B cuantizado a 8,0 bpw, con tamaño de fichero de 5,8 GB.
- Servicio de chat de baja latencia: gracias a la cuantización EXL3 y a la fidelidad medida (98,8110 % de acuerdo top-1 medio con BF16), el modelo es adecuado para endpoints conversacionales en entornos donde no se puede alojar el BF16 completo.
- Inferencia de pruebas y benchmark interno: usar el modelo como aproximación cuantizada de Qwen3.5-4B-Base para validar pipelines de evaluación con bajo coste de memoria antes de pasar a BF16.
- Integración con TabbyAPI: la model card documenta el flujo de despliegue directo con `hf download` y `./start.sh --model-name`, por lo que encaja en despliegues existentes de TabbyAPI con backend ExLlamaV3.
- Experimentación con almacenamiento reducido: al ocupar 5,8 GB en disco, es viable mantener varias variantes cuantizadas del mismo base en una máquina de desarrollo.
- Uso como base para ajuste o comparativa de cuantizaciones: sirve para medir el impacto de EXL3 8,0 bpw frente a otras cuantizaciones del mismo Qwen3.5-4B-Base usando las métricas KL y top-1 reportadas.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad frente a BF16 evaluadas con ExLlamaV3 1.7.5 en NVIDIA H200 sobre 80 ventanas de WikiText-2, 40 de chat y 40 held-out. No se reportan benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Quant | Fichero | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 medio |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 8.0 bpw | `model.safetensors` | 5,795645 GB | 0,000332536 | 0,000431388 | 0,000417313 | 0,000393746 | 98,8110 % |

No se han publicado resultados de benchmarks de tareas (tipo MMLU, HumanEval o GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño en disco del checkpoint: 5,795645 GB (`model.safetensors`).
- VRAM estimada para inferencia: ~6 GB para los pesos más el margen de caché KV y buffers; con contexto largo la VRAM sube según la longitud de secuencia, que no está documentada.
- GPU recomendadas: la model card valida con NVIDIA H200. No se documentan pruebas en otras GPUs.
- Compatibilidad con GPU de consumo: por tamaño (~5,8 GB) el modelo debería caber en GPUs de 8 GB o más (por ejemplo, RTX 3070/4060 Ti 8 GB y superiores, RTX 4080/4090); no obstante, no hay confirmación oficial en la model card.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (documentado). No se mencionan llama.cpp, Ollama ni TGI; la cuantización EXL3 está ligada al formato exllamav3 y no es portable directamente a GGUF.
- Latencia y throughput estimados: no disponibles. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con otros modelos de la misma categoría (por ejemplo, otras cuantizaciones de Qwen3.5-4B-Base o modelos de ~4B con cuantización EXL3/GGUF). La única referencia interna es el propio base BF16 `Qwen/Qwen3.5-4B-Base`, frente al cual se miden las métricas KL y top-1 reportadas.

| Modelo | Parametros | Contexto | Rendimiento (fidelidad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-EXL3-8.0bpw | 2.897.701.888 (metadatos) | no disponible | 98,8110 % top-1, KL 0,000394 (vs. BF16) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base (BF16) | ~4B (etiqueta) | no disponible | referencia BF16 | Apache-2.0 (según modelo base) | Hugging Face |
| Otras cuantizaciones de Qwen3.5-4B-Base | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantización con pérdida; aunque la KL media es muy baja (0,000394), la fidelidad frente a BF16 no es exacta (98,8110 % de top-1 medio) y puede degradar tareas sensibles.
- Solo está validado con ExLlamaV3 1.7.5 y TabbyAPI; requiere software y GPU compatibles con EXL3. No hay soporte documentado para llama.cpp, Ollama o TGI.
- No se documentan datos sobre idiomas soportados; el uso multilingüe debe validarse con el modelo base.
- No se documenta la longitud máxima de contexto del modelo base en esta ficha; puede requerir consultar la model card de `Qwen/Qwen3.5-4B-Base`.
- Las métricas KL y top-1 se midieron en NVIDIA H200 sobre conjuntos específicos (WikiText-2, chat, held-out); no se han publicado resultados de benchmarks de tareas ni sobre otras GPUs.
- La model card declara que las capas de visión elegibles usan 6 bpw, pero no se detalla si el pipeline exllamav3 sirve las capacidades de visión correctamente.
- Licencia Apache-2.0: uso comercial permitido siempre que se cumplan las condiciones de la licencia (aviso de copyright y NOTICE).
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/tree/1001bb4d826a52d1f399e183466143f4da7b741b
- TabbyAPI (backend de despliegue): https://github.com/theroyallab/tabbyAPI
- Fichero de benchmarks: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-EXL3-8.0bpw/blob/main/BENCHMARKS.md
- Fichero CSV de exactitud: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-EXL3-8.0bpw/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-EXL3-8.0bpw/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-EXL3-8.0bpw/blob/main/NOTICE
- Recursos de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
