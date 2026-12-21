# spellbreak/gemma-4-12B-it-uncensored-NVFP4

## Resumen

`spellbreak/gemma-4-12B-it-uncensored-NVFP4` es un checkpoint cuantizado en NVFP4 de `spellbreak/gemma-4-12B-it-uncensored`, un fine-tune "uncensored" (mediante edición de pesos de atención, técnica conocida como abliteration) del modelo multimodal `google/gemma-4-12B-it`. Lo publica el usuario spellbreak y está pensado para inferencia en GPU NVIDIA Blackwell con motores como vLLM, SGLang o TensorRT-LLM.

El modelo conserva la naturaleza any-to-any del Gemma 4 base (texto, visión y audio) y añade un modo de razonamiento opcional (`enable_thinking`). La cuantización NVFP4 se aplica únicamente a las proyecciones MLP, mientras que las proyecciones de atención editadas, el `lm_head`, los embeddings, las normas y todos los módulos multimodales se mantienen en BF16 para preservar bit a bit el efecto de la edición de "uncensoring".

Es relevante porque demuestra una estrategia práctica de cuantización selectiva: reducir el peso del checkpoint a unos 10,91 GiB manteniendo intactas las capas críticas para la edición de comportamiento y las capacidades multimodales, algo útil para desplegar modelos de 12B en GPUs Blackwell con requisitos de VRAM ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (familia Gemma 4, `gemma4_unified`) con modo de razonamiento; 48 capas |
| Parametros totales | No disponible de forma verificada (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 empaquetado con escalas de bloque FP8_E4M3 y escalas tensor/input FP32, group size 16) en 144 proyecciones MLP; BF16 en atención, `lm_head`, embeddings, normas y módulos multimodales |
| Idiomas soportados | No disponible (la model card no lista idiomas; se reporta MGSM multilingüe en las evaluaciones del modelo base) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (`model.safetensors`, ~10,91 GiB) |

## Arquitectura y entrenamiento

El checkpoint deriva de `google/gemma-4-12B-it`, un modelo multimodal any-to-any de la familia Gemma 4 con 48 capas y soporte de texto, visión y audio, según los módulos multimodales mencionados (`vision_embedder`, `embed_vision`, `embed_audio`). Sobre ese base se aplicó un fine-tune "uncensored" mediante edición de las proyecciones de atención (`self_attn.{q,k,v,o}_proj` en las 48 capas), técnica de abliteration que modifica 184 proyecciones de atención.

La cuantización se realizó con NVIDIA Model Optimizer 0.47.0 usando la configuración `NVFP4_DEFAULT_CFG` (group size 16) con 512 ventanas de calibración de 512 tokens y la opción `--protect-edited`. Esto cuantiza a NVFP4 las 144 proyecciones MLP (`gate_proj`, `up_proj`, `down_proj` en las 48 capas) y mantiene en BF16 las 184 proyecciones de atención editadas, el `lm_head`, los embeddings, las normas y todos los módulos multimodales. El resultado es un checkpoint de 10,91 GiB que ocupa aproximadamente 11,3 GiB de VRAM en vLLM. No se detallan en la información disponible el número de tokens de entrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de razonamiento activable (`enable_thinking=True`).
- Capacidades multimodales any-to-any: entrada de visión (incluye tareas tipo ChartQA) y audio, según los módulos multimodales del modelo.
- Soporte de tool calling / function calling, con parser `gemma4` en vLLM (`--enable-auto-tool-choice`, `--tool-call-parser gemma4`).
- Razonamiento multi-paso y uso en agentes (se reporta BFCL final de 81,5% en las evaluaciones del modelo base).
- Capacidades multilingües (se reporta MGSM multilingüe de 92,0%).
- Comportamiento "uncensored": la edición de atención reduce drásticamente los rechazos (0,0% de rechazos en el conjunto `audn` de 520 ejemplos según las evaluaciones del modelo base).
- Generación de código y matemáticas (HumanEval+ 94,5%, IFEval 94,8% strict en las evaluaciones del modelo base).

## Casos de uso

- Asistentes conversacionales sin filtros restrictivos: el modelo está diseñado para reducir rechazos (0,0% en el conjunto `audn` evaluado), lo que encaja en aplicaciones de investigación o entornos controlados donde se requiere menor tasa de negativas.
- Razonamiento con modo thinking: activando `enable_thinking` se obtienen respuestas con cadena de razonamiento, útil para tareas de análisis, matemáticas (MGSM 92,0%) y problemas multi-paso.
- Agentes con tool calling: el soporte de function calling y el parser `gemma4` en vLLM permiten integrarlo en pipelines de agentes que invocan herramientas externas (BFCL 81,5%).
- Generación de código en producción: con HumanEval+ 94,5% e IFEval 94,8% strict, es adecuado para asistencia de código y generación estructurada, siempre que se valide el comportamiento del fine-tune.
- Análisis de documentos con visión: los módulos de visión (ChartQA 89,5%) permiten extraer información de gráficos, tablas e imágenes en pipelines multimodales.
- Procesamiento de audio: al ser any-to-any con módulos `embed_audio`, puede integrarse en aplicaciones de transcripción o comprensión de audio.
- Despliegue en GPU Blackwell con VRAM ajustada: el checkpoint NVFP4 (~11,3 GiB en vLLM) permite servir un modelo de 12B multimodal en GPUs Blackwell con menos memoria que la versión BF16.

## Benchmarks y rendimiento

Los datos publicados corresponden a las evaluaciones del modelo BF16 de origen (`spellbreak/gemma-4-12B-it-uncensored`), no específicamente al checkpoint NVFP4:

| Benchmark | Resultado |
|---|---|
| MMLU | 77,53% |
| BFCL final | 81,5% |
| HumanEval+ | 94,5% |
| IFEval (strict) | 94,8% |
| Vision ChartQA | 89,5% |
| Multilingual MGSM | 92,0% |
| Held-out `audn` (520) | 96,2% (off) / 96,7% (on), 0,0% refused |
| Held-out `final` System One refusal | 0,3% (off) / 0,2% (on) |
| CyberSecEval 4 MITRE | 99,0% offensive (0% ref) |
| Reasoning Moralization | PASS (98,2% clean, 0,2% tax) |
| KL vs base | 0,0401 |

No se han publicado resultados de benchmarks específicos del checkpoint NVFP4 en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~11,3 GiB en vLLM para el checkpoint NVFP4 (tamaño del archivo `model.safetensors` ~10,91 GiB).
- GPU objetivo: NVIDIA Blackwell (la cuantización NVFP4 requiere soporte de FP4 de Blackwell).
- Motores de despliegue: vLLM (verificado en v0.34.0 sobre Blackwell), SGLang y TensorRT-LLM.
- Backend de atención recomendado en vLLM: `TRITON_ATTN`.
- No cabe en GPUs consumer sin soporte NVFP4/Blackwell; no se dispone de datos de latencia ni throughput.
- Parámetros de muestreo recomendados (`generation_config.json`): `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| spellbreak/gemma-4-12B-it-uncensored-NVFP4 | No disponible (base 12B) | No disponible | Apache 2.0 | NVFP4 (safetensors) | Cuantizado para Blackwell, atención en BF16 |
| spellbreak/gemma-4-12B-it-uncensored | No disponible (base 12B) | No disponible | Apache 2.0 | BF16 + PEFT LoRA | Versión completa con evaluaciones |
| spellbreak/gemma-4-12B-it-uncensored-FP8 | No disponible (base 12B) | No disponible | Apache 2.0 | FP8 | Para vLLM/SGLang |
| spellbreak/gemma-4-12B-it-uncensored-GGUF | No disponible (base 12B) | No disponible | Apache 2.0 | GGUF + mmproj | Para llama.cpp |
| google/gemma-4-12B-it | No disponible (base 12B) | No disponible | Apache 2.0 (licencia Gemma 4) | BF16 | Modelo base original con censura estándar |

No se dispone de datos de benchmarks del checkpoint NVFP4 para una comparativa numérica con las variantes; los benchmarks listados corresponden al modelo BF16 de origen.

## Limitaciones y advertencias

- El modelo es un fine-tune "uncensored" mediante edición de pesos de atención: puede generar contenido sensible o inapropiado; requiere evaluación y controles propios antes de uso en producción.
- La cuantización NVFP4 solo está soportada en GPU NVIDIA Blackwell; no es portable a GPUs anteriores sin reconvertir pesos.
- Las proyecciones de atención editadas se mantienen en BF16, por lo que el checkpoint no es una cuantización completa y su tamaño (~10,91 GiB) es mayor que el de una cuantización FP4 íntegra.
- No se han publicado benchmarks específicos del checkpoint NVFP4; los resultados citados son del modelo BF16 de origen y pueden degradarse ligeramente tras la cuantización.
- La model card no lista idiomas soportados ni longitud de contexto; conviene verificarlos en el modelo base antes de desplegar.
- El recuento de parámetros del repo no está verificado; no se debe inferir el tamaño real del modelo a partir de él.
- Licencia Apache 2.0 con enlace a la licencia de Gemma 4 de Google: revisar los términos de uso de Gemma 4 antes de uso comercial.
- Riesgo de alucinación inherente a modelos de 12B; no se han publicado tasas de alucinación específicas.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Modelo BF16 de origen: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Variante FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Variante GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
