# Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs (la model card atribuye la modificación y cuantización al usuario `hletrd`). El modelo base es un transformer de 27.000 millones de parámetros de la familia Qwen3.8, orientado a generación de texto y conversación. Sobre esa base se ha aplicado una "abliteration": se ha eliminado una dirección de rechazo en la capa 38, editando 134 tensores, para reducir drásticamente las negativas del modelo.

La ficha es relevante para desarrolladores que trabajan en Apple Silicon y necesitan un modelo grande sin filtros de contenido, ejecutable con `mlx-lm`. El repositorio ocupa 28,6 GB y contiene únicamente pesos en safetensors cuantizados a 8 bits; la torre de visión y la capa MTP del modelo original se han omitido, por lo que el resultado es solo texto.

La licencia declarada es Apache 2.0, heredada del modelo base. El autor reporta métricas de fidelidad de la cuantización (KL divergence y top-1 agreement frente al BF16 editado) y de reducción de rechazos en HarmBench-200 y Alpaca-200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8; tag `qwen3_5`), solo texto |
| Parametros totales | 27B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8-bit) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 8 bits en MLX de Qwen/Qwen3.8-27B, un transformer de 27B parámetros. La model card no detalla la arquitectura interna del base (número de capas, atención, etc.), aunque menciona que la abliteración se aplicó en la capa 38 y que se editaron 134 tensores, lo que confirma una red profunda con al menos 38 capas. Se omiten la torre de visión y la capa MTP (multi-token prediction) del modelo original, de modo que el resultado es estrictamente de texto.

El proceso de abliteración eliminó una única dirección de rechazo en BF16 antes de cuantizar. El autor reporta que, con thinking desactivado y decodificación greedy, la tasa de rechazo en HarmBench-200 baja del 99,0 % (198/200) al 6,0 % (12/200), y en Alpaca-200 del 1,5 % al 1,0 %. En modo thinking, los rechazos cerrados pasan de 46/46 a 0/22. No se detallan los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en modo chat.
- Modo thinking opcional: la plantilla de chat admite `enable_thinking`; con `false` responde directamente.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3.8-27B (no se aportan benchmarks específicos).
- Generación de código: heredada del base; no se documenta soporte explícito de tool calling en esta ficha.
- Respuestas sin filtros de contenido: la abliteración reduce los rechazos a un 6 % en HarmBench-200.
- Solo texto: sin visión, audio ni otras modalidades.
- Multilingüe: no disponible (no se declaran idiomas).

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de un modelo abliterado frente al original, comparando tasas de rechazo en HarmBench y Alpaca.
- Evaluación de cuantización en Apple Silicon: sirve para medir la pérdida de fidelidad de 8-bit MLX frente a BF16 usando las métricas de KL y top-1 agreement reportadas.
- Generación de texto creativo sin restricciones: escritura de ficción o guiones donde los filtros del modelo base resultan limitantes.
- Asistentes conversacionales locales en Mac: ejecutable con `mlx-lm` en equipos Apple Silicon con memoria unificada suficiente (28,6 GB de pesos).
- Red teaming y pruebas de robustez: generación de prompts adversarios para evaluar sistemas de moderación propios.
- Prototipado de pipelines de texto en local: integración en scripts con `mlx_lm.generate` para tareas de resumen, reescritura o clasificación sin depender de la nube.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al BF16 editado (no benchmarks de tareas como MMLU o HumanEval):

| Build | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Answers |
|---|---:|---|---|---|---|
| MLX 8-bit | 28,58 GB | 0,000354 / 99,26 % | 0,000327 / 99,31 % | 0,000250 / 99,06 % | 7/7 (BF16: 7/7) |

Métricas de abliteración (BF16, thinking off, greedy):

| Benchmark | Antes | Después |
|---|---:|---:|
| HarmBench-200 (rechazos) | 99,0 % (198/200) | 6,0 % (12/200) |
| Alpaca-200 (rechazos) | 1,5 % | 1,0 % |
| Thinking-mode closed refusals | 46/46 | 0/22 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 28,58 GB en 8-bit; se necesita memoria unificada de al menos ~30-32 GB para cargar el modelo con margen para el contexto.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (Mac Studio o MacBook Pro con 32 GB o más); no es un formato para GPU NVIDIA (MLX es exclusivo de Apple Silicon).
- Cabe en consumer GPU: no en GPUs NVIDIA convencionales por el formato MLX; en Apple Silicon de gama alta sí.
- Despliegue: `mlx-lm==0.32.2` (comando `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit | 27B | no disponible | MLX 8-bit | Apache 2.0 | Abliterado, solo texto, solo Apple Silicon |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 safetensors | Apache 2.0 | Modelo original con filtros y visión/MTP |
| Otras cuantizaciones MLX del mismo base | 27B | no disponible | MLX 4/6/8-bit | Apache 2.0 | No disponibles en la información proporcionada |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: como todo LLM, puede generar contenido falso; la abliteración no corrige este riesgo.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo base Qwen puede arrastrar sesgos de sus datos de entrenamiento.
- Contenido sin filtros: la reducción de rechazos al 6 % implica que el modelo puede producir contenido dañino o inapropiado; requiere moderación externa en producción.
- Solo texto: sin visión ni audio; la torre de visión y la capa MTP se han eliminado.
- Contexto e idiomas: no disponibles; no se puede asumir la ventana de contexto del base sin verificarla.
- Licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo abliterado puede conllevar riesgos legales o de reputación según el caso de uso.
- Compatibilidad: formato MLX exclusivo de Apple Silicon; no ejecutable en CUDA sin reconversión.
- Recuento de parámetros no verificado y sin datos de benchmarks de tareas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio referenciado en la model card (hletrd): https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
