# onemunanoyo/Inkling-2-Mini-GSQ-RCO-Abliterated-GGUF

## Resumen

Inkling-2-Mini-GSQ-RCO-Abliterated-GGUF es una versión cuantizada en formato GGUF del modelo Inkling-2-Mini de Thinking Machines, un modelo de mezcla de expertos dispersa (MoE) con 26.070.385.152 parámetros totales y capas recurrentes en bucle (inkling2_loop). La ficha corresponde a la variante publicada por el usuario onemunanoyo, que aplica una edición de pesos tipo "abliterated" sobre la cuantización GSQ-RCO de ISTA-DASLab, sin entrenamiento ni ajuste adicional.

El modelo resuelve el despliegue local de un MoE de gran tamaño en hardware con recursos limitados: las dos variantes disponibles (`IQ3_S` de 11,43 GB y `IQ3_XXS` de 10,61 GB) comprimen los pesos a 3,50 y 3,25 bits por peso respectivamente, manteniendo el mismo recuento de bytes y diseño de tensores que el modelo cuantizado original. Su relevancia ahora radica en que combina un MoE sparse de 26B con cuantización de baja precisión, soporte multimodal texto-imagen en origen y compatibilidad con llama.cpp mainline para capas en bucle.

La edición afecta a 55 tensores repartidos entre las capas 6 a 23 y `output.weight`, y deja intactas las escalas de cuantización, las cabeceras GGUF y la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos dispersa (MoE) con capas recurrentes en bucle (inkling2_loop) |
| Parametros totales | 26.070.385.152 (26,4B según el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ3_S` (3,50 bpw) e `IQ3_XXS` (3,25 bpw); tensores ultrabaja precisión `IQ1_S`/`IQ2_*`/`Q2_0`/`IQ3_*` en `ffn_gate_up_exps`; embedding en BF16 |
| Idiomas soportados | en, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un MoE sparse con capas en bucle: la arquitectura `inkling2_loop` requiere llama.cpp mainline `b12611+`, lo que indica que reutiliza bloques de atención y FFN de forma iterativa. Los expertos se organizan en `ffn_gate_up_exps` y `ffn_down_exps`, con routers de atención (`attn_gate.weight`) y proyecciones QKV. La cuantización GSQ-RCO (de ISTA-DASLab) emplea imatrix y deja el embedding en BF16 (unos 0,93 GB en RAM del sistema con llama.cpp).

La edición "abliterated" de onemunanoyo modifica exclusivamente pesos: 55 tensores (`.attn_gate.weight`, `.attn_output.weight`, `.ffn_down_exps.weight` y `output.weight`) en las capas `blk.6..23`, sin entrenamiento, fine-tuning ni destilación. No se tocaron las escalas de cuantización, cabeceras GGUF, tokenizer, plantilla de chat, `token_embd.weight`, las capas `blk.0..5`, ni los tensores QKV/routers de atención ni los expertos ultrabaja precisión. El autor no registra el peso exacto de los tensores editados y verifica 55/55 tensores editados sin bytes modificados fuera de ellos. Que el objetivo del abliteration sea eliminar rechazos de seguridad se deduce del nombre de la técnica, no de documentación explícita en la ficha.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento de varios pasos con un modo de esfuerzo de razonamiento (`reasoning_effort=high`), que en la evaluación del autor produce cadenas de razonamiento mucho más largas (media de 9.977,9 caracteres frente a 1.505,5 del modelo base).
- Procesamiento multimodal imagen-texto: el modelo base incluye una arquitectura compatible con proyector de visión (no incluido en este repositorio, disponible como `mmproj-Inkling-2-Mini-BF16.gguf` en el repositorio upstream).
- Despliegue local con llama.cpp; el autor menciona también modelos draft compatibles con decodificación especulativa disponibles en el repositorio upstream.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue con offload de expertos a RAM (`-ncmoe`, `--cpu-moe`).
- Razonamiento extenso configurable y muestreo recomendado (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`).

## Casos de uso

- Asistentes conversacionales locales en inglés y japonés: el modelo puede mantener conversaciones multi-turno con la plantilla de chat del tokenizer, que se conserva intacta en la edición; su tamaño de fichero de ~11 GB permite ejecutarlo en estaciones de trabajo con una GPU de 12-16 GB o en RAM del sistema con offload de expertos.
- Pipelines de razonamiento de varios pasos con presupuesto controlado: el modo `reasoning_effort` permite ajustar entre cadenas cortas y cadenas largas (hasta ~10.000 caracteres de media en modo alto según el autor), útil en tareas que requieren explorar alternativas antes de responder.
- Documentación y resúmenes en japonés técnico: el par en/ja es el más relevante para equipos con documentación mixta; el modelo puede generar y traducir contenido manteniendo los tokens del chat template.
- Investigación sobre modificaciones de pesos y seguridad en LLM: como el repositorio publica manifiesto, checksums y qué tensores se editaron, sirve como referencia reproducible para estudiar el efecto del abliteration en la distribución de pesos de un MoE cuantizado.
- Experimentación con cuantización de baja precisión: los dos niveles (`IQ3_S` y `IQ3_XXS`) permiten comparar el impacto de 3,50 frente a 3,25 bpw en el mismo entorno llama.cpp.
- Prototipado multimodal con proyector externo: combinando el GGUF con `mmproj-Inkling-2-Mini-BF16.gguf` del upstream se puede probar entrada de imagen-texto localmente, sin depender de servicios externos.
- Despliegue en servidores con GPU limitada: `--cpu-moe` y `-ncmoe` reparten expertos entre VRAM y RAM del sistema, manteniendo la atención y el router en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La ficha del autor incluye un enlace a `EVALUATION.md` con tablas de evaluación, pero no se han trasladado los valores numéricos de MMLU, HumanEval, GSM8K ni otros benchmarks a la información proporcionada. Como único dato cuantitativo de comportamiento se recoge la longitud media de razonamiento en el conjunto de evaluación (9.977,9 caracteres en modo alto frente a 1.505,5 del modelo base).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; los ficheros pesan 11,43 GB (`IQ3_S`) y 10,61 GB (`IQ3_XXS`), cantidades que el autor advierte explícitamente que no equivalen a requisitos de RAM o VRAM.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo es ejecutable en llama.cpp con offload de expertos.
- Cabe en GPU de consumo: probablemente en GPUs de 12-16 GB con offload parcial de expertos a RAM (`-ncmoe`) y en GPU de 16-24 GB con todas las capas cargadas; el embedding BF16 añade ~0,93 GB en RAM del sistema.
- Opciones de despliegue: llama.cpp mainline `b12611+` (evaluado en `b12811`), con descomposición de expertos en CPU vía `--cpu-moe` o `-ncmoe <N>`. No se documentan otras opciones (Ollama, vLLM, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (thinkingmachines) | 26,4B MoE | no disponible | Apache-2.0 | safetensors | Modelo base original, sin cuantizar |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26,4B MoE | no disponible | Apache-2.0 | GGUF | Cuantización GSQ-RCO sin edición de pesos |
| onemunanoyo/Inkling-2-Mini-Abliterated-Aggressive-GGUF | 26,4B MoE | no disponible | Apache-2.0 | GGUF | Variante abliterated sobre la que se basa esta ficha |
| Esta ficha (Inkling-2-Mini-GSQ-RCO-Abliterated) | 26,4B MoE | no disponible | Apache-2.0 | GGUF `IQ3_S`/`IQ3_XXS` | Abliteration sobre la cuantización GSQ-RCO |

No se dispone de modelos comparables de otros autores en la información proporcionada; la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- La edición "abliterated" modifica pesos para reducir rechazos (según la técnica aplicada), lo que puede aumentar la producción de contenido no deseado y degradar la alineación de seguridad; no hay evaluación de seguridad en la información disponible.
- No se han publicado benchmarks numéricos en esta ficha, por lo que no se puede verificar el impacto de la edición en calidad frente al base.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas: solo inglés y japonés; el rendimiento en castellano u otros idiomas no está respaldado.
- Longitud de contexto: no disponible; no se debe asumir el contexto del modelo original sin verificarlo.
- La longitud de razonamiento en modo alto es elevada (media de 9.977,9 caracteres en la evaluación del autor), por lo que hay que reservear `max_tokens` en producción bajo riesgo de cortes.
- Licencia Apache-2.0: permite uso comercial, pero debe revisarse por separado la procedencia de la edición y del modelo base.
- El proyector multimodal y los modelos draft no se incluyen en este repositorio; hay que tomarlos del upstream ISTA-DASLab para usar visión o decodificación especulativa.
- Compatibilidad de runtime: solo llama.cpp mainline `b12611+` soporta las capas en bucle; versiones anteriores pueden fallar.

## Enlaces

- Ficha de Hugging Face: https://huggingface.co/onemunanoyo/Inkling-2-Mini-GSQ-RCO-Abliterated-GGUF
- Variante IQ3_S: https://huggingface.co/onemunanoyo/Inkling-2-Mini-GSQ-RCO-Abliterated-GGUF/blob/main/Inkling-2-Mini-GSQ-RCO-Abliterated-IQ3_S.gguf
- Variante IQ3_XXS: https://huggingface.co/onemunanoyo/Inkling-2-Mini-GSQ-RCO-Abliterated-GGUF/blob/main/Inkling-2-Mini-GSQ-RCO-Abliterated-IQ3_XXS.gguf
- Checksums SHA-256: https://huggingface.co/onemunanoyo/Inkling-2-Mini-GSQ-RCO-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifiesto: https://huggingface.co/onemunanoyo/Inkling-2-Mini-GSQ-RCO-Abliterated-GGUF/blob/main/MANIFEST.json
- Guía de uso: https://huggingface.co/onemunanoyo/Inkling-2-Mini-GSQ-RCO-Abliterated-GGUF/blob/main/USAGE.md
- Evaluación: https://huggingface.co/onemunanoyo/Inkling-2-Mini-GSQ-RCO-Abliterated-GGUF/blob/main/EVALUATION.md
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización GSQ-RCO upstream: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Variante abliterated de referencia: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Aggressive-GGUF
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor: https://ko-fi.com/onemunanoyo
