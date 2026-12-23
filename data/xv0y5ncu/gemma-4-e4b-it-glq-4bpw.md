# xv0y5ncu/Gemma-4-E4B-it-GLQ-4bpw

## Resumen

Gemma-4-E4B-it-GLQ-4bpw es una cuantización de 4 bits por peso (4,0 bpw uniforme) del modelo google/gemma-4-E4B-it, publicada por el usuario xv0y5ncu. Utiliza GLQ (una técnica de cuantización basada en retículos E8 con rotación Hadamard aleatoria y retroalimentación LDLQ), un esquema desarrollado en el repositorio github.com/cnygaard/glq. El checkpoint ocupa 6,14 GB, lo que supone una reducción de 2,43× respecto a los pesos bf16 originales.

El modelo base pertenece a la familia Gemma 4 de Google, en su variante E4B con instrucciones (it). Según los metadatos del Hub, el checkpoint contiene 3.295.349.322 parámetros en pesos. La cuantización está pensada para despliegue en vLLM y en transformers, con soporte experimental de compresión de KV cache mediante el mismo esquema de retículos E8.

Es relevante ahora porque permite ejecutar un modelo de la familia Gemma 4 en GPUs de consumo con una pérdida de calidad mínima en tareas de razonamiento matemático (gsm8k con modo thinking), y porque el autor indica que existe una variante posterior recomendada (trellis/TCQ) con el mismo bit-rate y mejor calidad a bajo bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, variante E4B-it); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 3.295.349.322 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (mencionado en las pruebas NIAH del compresor de KV cache del modelo base) |
| Tipos de cuantizacion | GLQ 4,0 bpw uniforme (retículo E8, 65536 entradas, bloques 8-D; RHT; LDLQ; cuantización residual en N etapas para capas ≥3 bpw; asignación mixta por sensibilidad derivada de la traza del Hessiano cuando aplica) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it, un transformer de la familia Gemma 4 de Google con ajuste por instrucciones. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de este checkpoint es la cuantización GLQ: codificación en retículos E8 con un codebook de 65.536 entradas sobre bloques de 8 dimensiones, rotación mediante Randomized Hadamard Transform (RHT) en entrada y salida, retroalimentación LDLQ (descomposición LDL por bloques) durante la codificación, cuantización residual en N etapas para capas de 3 bpw o más, y asignación de precisión mixta mediante un proxy de sensibilidad derivado de la traza del Hessiano cuando corresponde. El repositorio del autor incluye además un compresor opcional de KV cache basado en retículos E8 para vLLM (v0.3.0+), con recetas `e8_relaxed:1` (4 bpw, 4,02× de compresión) y `e8_relaxed:2` (6 bpw, ~2,67× de compresión).

## Capacidades

- Generación de texto conversacional con plantilla de chat propia del modelo base.
- Modo thinking (etiquetas think) para razonamiento matemático y problemas multi-paso; el autor recomienda `max_new_tokens` de 8192 a 16384 para variantes de 4 bpw.
- Razonamiento matemático: gsm8k con modo thinking y strict-match alcanza el 94 % (limit=50) frente al 86 % del baseline bf16 según el autor.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en` del Hub.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modo thinking cubre razonamiento multi-paso, pero no se documenta integración con frameworks de agentes.
- Compresión de KV cache opcional en vLLM mediante el módulo glq (independiente de la cuantización de pesos de este repo).

## Casos de uso

- Razonamiento matemático en local: ejecutar problemas de aritmética y álgebra con modo thinking activado y un presupuesto de 8192-16384 tokens nuevos; el checkpoint mantiene calidad cercana a bf16 en gsm8k según el autor.
- Despliegue en GPU de consumo: servir el modelo con vLLM en una RTX 4090 o similar gracias a los 6,14 GB de pesos cuantizados, con `--quantization glq`.
- Evaluación comparativa de técnicas de cuantización: usar este checkpoint como referencia de GLQ 4 bpw frente a bf16 y frente a la variante trellis/TCQ recomendada por el autor.
- Servicio conversacional en inglés: atención al cliente o asistentes de texto en inglés con contexto largo (hasta 128K tokens) combinando la cuantización de pesos con la compresión de KV cache de glq.
- Investigación sobre compresión de KV cache: probar las recetas `e8_relaxed:1` y `e8_relaxed:2` en vLLM sobre el modelo base no cuantizado para medir impacto en calidad (el autor reporta 40/40 en NIAH passkey hasta 130K de contexto con `e8_relaxed:2`).
- Integración en pipelines de transformers: cargar el modelo con `glq.hf_integration` registrado y ejecutar generación determinista (`do_sample=False`) para tareas de razonamiento reproducibles.
- Benchmarking de harness: usar el monkey-patch de `enable_thinking=True` documentado por el autor para evaluar el modelo en lm-evaluation-harness.

## Benchmarks y rendimiento

| Benchmark | Gemma-4-E4B-it-GLQ-4bpw | Baseline bf16 (Gemma-4-E4B-it) |
|---|---|---|
| gsm8k limit=50, chat+thinking, strict-match | 94 % | 86 % |
| mmlu_pro (con KV cache `e8_relaxed:1`, n=40) | 60 % (IC 95 % Wilson [45 %, 73 %], no validado) | no disponible |
| mmlu_pro (con KV cache `e8_relaxed:2`, n=240) | 71,25 % (idéntico bit a bit al baseline fp16) | 71,25 % (171/240) |
| NIAH passkey ctx=16k (`e8_relaxed:1`) | 9/10 | no disponible |
| NIAH passkey ctx=16k/32k/64k/130k (`e8_relaxed:2`) | 40/40 | no disponible |

Nota: los resultados de mmlu_pro y NIAH corresponden al compresor de KV cache de glq medido sobre el modelo base **sin cuantizar** en una RTX PRO 6000 Blackwell con vLLM 0.20.x y `--enforce-eager`; el autor indica que la combinación de compresión de KV cache con este checkpoint de pesos cuantizados no está probada end-to-end.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 6,14 GB en 4,0 bpw; con overhead de activaciones y KV cache, el modelo cabe en GPUs de 12-16 GB para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB) o superior para contextos largos; RTX PRO 6000 Blackwell usada por el autor para las mediciones de KV cache; A100/H100 no documentadas pero compatibles por VRAM.
- Cabe en GPU de consumo: sí, en GPUs con al menos ~10-12 GB de VRAM efectiva para contextos cortos.
- Opciones de despliegue: vLLM (`vllm serve ... --quantization glq`), transformers con `glq.hf_integration` registrado (requiere `transformers>=5.13.1,<5.15`, pin obligatorio por un cambio de config en 5.15.0 que rompe gemma-4 en vLLM). Requiere `torch>=2.0`, CUDA 12.x; el kernel CUDA se compila JIT en el primer uso (~30 s).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-GLQ-4bpw (este) | 3.295.349.322 | 128K | apache-2.0 | safetensors | 4,0 bpw uniforme, 6,14 GB |
| Gemma-4-E4B-it-GLQ-trellis-3inst-4bpw | no disponible | no disponible | apache-2.0 | safetensors | Variante recomendada por el autor desde v0.7; mismo bit-rate, decodificación single-stream más rápida y mejor calidad a bajo bpw |
| google/gemma-4-E4B-it (bf16) | no disponible | 128K | apache-2.0 (según enlaces del autor) | safetensors | Baseline sin cuantizar; ~2,43× mayor tamaño en disco |

## Limitaciones y advertencias

- Checkpoint superado: el autor recomienda la variante `xv0y5ncu/gemma-4-E4B-it-GLQ-trellis-3inst-4bpw` desde glq v0.7; este repo se mantiene solo por compatibilidad de referencias existentes.
- Solo inglés: la etiqueta de idioma del Hub es `en`; no se documenta soporte multilingüe.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el autor reporta un fallo de un dígito en NIAH passkey con `e8_relaxed:1` a 16K de contexto.
- Presupuesto de generación: en variantes de 4 bpw el modo thinking requiere `max_new_tokens` de 8192-16384; con presupuesto insuficiente el modelo trunca a mitad de razonamiento y puede omitir la respuesta final.
- Compatibilidad: `transformers` debe fijarse en `>=5.13.1,<5.15`; la versión 5.15.0 rompe gemma-4 en vLLM por el cambio a config por capa.
- La combinación de este checkpoint de pesos cuantizados con la compresión de KV cache de glq no está probada end-to-end por el autor.
- Los resultados de mmlu_pro con `e8_relaxed:1` (n=40) no están validados a tamaños de muestra utilizables.
- Licencia: Apache 2.0 según el autor; el modelo base Gemma 4 y las herramientas GLQ también son Apache 2.0 según la model card. Verificar los términos en https://ai.google.dev/gemma/docs/gemma_4_license antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/Gemma-4-E4B-it-GLQ-4bpw
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante recomendada (trellis/TCQ): https://huggingface.co/xv0y5ncu/gemma-4-E4B-it-GLQ-trellis-3inst-4bpw
- Repositorio GLQ: https://github.com/cnygaard/glq
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
