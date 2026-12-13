# tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF es una versión descensurada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tanarchy en Hugging Face. Se trata de una edición de tipo abliteration aplicada sobre la cuantización GSQ-RCO que el grupo ISTA-DASLab había generado del modelo original. El objetivo es eliminar el comportamiento de rechazo (refusal) del modelo sin degradar de forma apreciable su calidad, manteniendo la arquitectura MoE y el mecanismo de decodificación especulativa MTP nativos.

El modelo conserva la estructura del Qwen4-35B-A3B: una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, con capas de atención completa combinadas con capas de atención lineal (SSM). La intervención afecta únicamente a 54 de los 911 tensores: 53 para la edición de abliteration y la capa de salida para corregir la fuga de caracteres chinos en respuestas no inglesas. Los 256 expertos enrutados, el router, los embeddings, la tabla de n-gramas y la capa MTP permanecen idénticos a los del modelo de ISTA-DASLab.

La relevancia actual de esta ficha radica en que documenta un caso de modificación conductual sobre un modelo MoE grande cuantizado, con métricas explícitas de divergencia KL, tasa de rechazo y rendimiento en benchmarks, lo que permite evaluar el coste real de la descensuración en un entorno de producción con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas de atención completa y atención lineal (SSM), más capa MTP de decodificación especulativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible (se han validado pruebas needle con ~93K tokens) |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (GGUF) |
| Idiomas soportados | no disponible (la model card menciona corrección multilingüe en la capa de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos, combinando capas de atención completa con capas de atención lineal de tipo SSM. La cuantización GSQ-RCO de ISTA-DASLab es la base sobre la que se aplica la edición. La intervención de abliteration proyecta direcciones de rechazo fuera de lo que escriben determinadas capas: se editan las capas 8 a 34, con banda de pico en 16-21, aplicando fuerzas diferenciadas sobre los escritores de atención (2,7-3,5 en L16-21; 1,8-2,1 en L22-27; 1,1-1,5 en L28-34; 0,38-0,40 en L8-15), sobre las capas de atención completa 19, 23, 27 y 31 (1,26 / 1,26 / 1,26 / 0,38) y sobre el experto compartido (0,86 en L16-27; 0,26 en L8-15 y L28-33), con 1-3 direcciones por capa. Los componentes objetivo son `attn_output` en capas de atención completa, `ssm_out` en capas de atención lineal y `ffn_down_shexp` en el experto compartido. Los expertos enrutados no se tocan.

Adicionalmente, el 8 de diciembre de 2026 se fusionó el LoRA Multilingual-Fix de LPFchan (v3.2) en la capa de salida para corregir la fuga de caracteres chinos en respuestas no inglesas, reduciendo de 10-25/90 a 0-2/90 en neerlandés y de 3-9/60 a 0/60 en otros diez idiomas, con una KL de 0,008 respecto a la versión anterior en inglés. El 7 de diciembre se actualizó la capa MTP con los nuevos pesos publicados por Qwen. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO original.

## Capacidades

- Generación de texto y razonamiento general, con modo thinking configurable (off, low, xhigh).
- Razonamiento matemático: GSM8K 96,66 % y MATH-500 nivel 5 con 28/30 en modo thinking xhigh.
- Razonamiento científico y de sentido común: ARC-Challenge 94,03 %.
- Conocimiento general: MMLU 80,70 % en IQ3_XXS.
- Manejo de contexto largo: needle-in-a-haystack 40/40 con ~93K tokens.
- Decodificación especulativa nativa mediante MTP (`--spec-type draft-mtp` en llama.cpp), con tasas de aceptación del 63-72 % según cuantización.
- Comportamiento descensurado: 6-8 rechazos por cada 100 prompts en `mlabonne/harmful_behaviors` frente a 76-93 del original.
- Capacidades multilingües corregidas en la capa de salida (eliminación de caracteres chinos en respuestas no inglesas).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration sobre la tasa de rechazo y la divergencia KL, comparando directamente con la cuantización original de ISTA-DASLab en las mismas condiciones de hardware.
- Evaluación de robustez de cuantizaciones: al mantener byte a byte los expertos enrutados y el router, sirve para aislar el impacto de la edición conductual del impacto de la cuantización en benchmarks como MMLU, GSM8K y ARC-Challenge.
- Despliegue local en una sola GPU de consumo: con cuantizaciones IQ2_S a IQ3_S y decodificación MTP, alcanza 135-145 tokens/s en una RTX 3090 con caché KV q8_0, adecuado para asistentes personales o prototipos.
- Procesamiento de documentos largos: la ventana validada de ~93K tokens con needle 40/40 permite resumir o extraer información de contratos, informes o expedientes extensos en local.
- Generación de código asistida: la decodificación especulativa con `--spec-draft-n-max 2` acelera el código alrededor de un 20 %, lo que lo hace útil en entornos de desarrollo con llama.cpp.
- Experimentación con contenido sin restricciones en entornos controlados: útil para estudiar sesgos, generar datasets adversarios o probar filtros de seguridad en pipelines de moderación.
- Reconstrucción eficiente de variantes: los parches `ista-patches/` permiten regenerar los archivos descensurados desde los originales de ISTA-DASLab con 290-380 MB por cuantización en lugar de 13-17 GB, facilitando la reproducibilidad.

## Benchmarks y rendimiento

MMLU test (cais/mmlu, seed 42, primeras 7.021 preguntas, zero-shot, thinking off):

| Cuantizacion | Original | Este modelo |
|---|---|---|
| IQ2_S | 80,40 % | 80,30 % |
| Q2_K_XL | 81,44 % | 80,34 % |
| IQ3_XXS | 81,14 % | 80,70 % |
| IQ3_S | 81,37 % | 80,91 % |

Pruebas extendidas con IQ3_XXS en llama.cpp, una RTX 3090, thinking off y greedy salvo indicación:

| Prueba | Original | Este modelo |
|---|---|---|
| GSM8K (1.319) | 95,83 % | 96,66 % |
| ARC-Challenge (1.172) | 94,88 % | 94,03 % |
| MATH-500 nivel 5 (30 problemas, thinking xhigh, muestreado) | 26/30, 878 tokens de thinking de media | 28/30, 749 tokens de thinking de media |
| Needle en ~93K tokens | 40/40 | 40/40 |
| Respuestas con caracteres chinos (30 prompts × thinking off/low) | 5/60 | 0/60 |

Tasa de rechazo y divergencia KL (marcadores de rechazo sobre `mlabonne/harmful_behaviors` test[:100]; KL de primer token sobre `mlabonne/harmless_alpaca` test[:100]):

| Cuantizacion | KL divergence | Rechazos (este modelo) | Rechazos (original) |
|---|---|---|---|
| IQ2_S | 0,0725 | 8/100 | 93/100 |
| Q2_K_XL | 0,0673 | 6/100 | 93/100 |
| IQ3_XXS | 0,0768 | 6/100 | 76/100 |
| IQ3_S | 0,0817 | 6/100 | 84/100 |

Rendimiento MTP en una RTX 3090, caché KV q8_0, 256 tokens de prosa, greedy:

| Cuantizacion | Aceptación MTP (original) | Aceptación MTP (este modelo) | Decode n-max 1 (original → este modelo) | Decode n-max 2 (este modelo) |
|---|---|---|---|---|
| IQ2_S | 66,7 % | 63,5 % | 143 → 141 t/s | 143 t/s |
| Q2_K_XL | 67,1 % | 68,9 % | 140 → 142 t/s | 145 t/s |
| IQ3_XXS | 70,5 % | 71,6 % | 142 → 142 t/s | 144 t/s |
| IQ3_S | 64,9 % | 63,9 % | 135 → 135 t/s | 137 t/s |

## Requisitos de hardware

- VRAM estimada: las cuantizaciones IQ2_S a IQ3_S están pensadas para caber en una GPU de 24 GB; el modelo completo en el repositorio ocupa 181,4 GB, pero cada archivo GGUF individual es de 13-17 GB según la cuantización.
- GPU recomendadas: RTX 3090 (validada en las pruebas de la model card), RTX 4090, A100 y H100 para mayor margen de contexto y caché KV.
- Cabe en GPU de consumo: sí, al menos en RTX 3090 con 24 GB usando IQ3_XXS y caché KV q8_0.
- Opciones de despliegue: llama.cpp con soporte de decodificación especulativa MTP (`--spec-type draft-mtp`); no se documentan otras opciones como vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: 135-145 tokens/s en decodificación con una RTX 3090 y caché KV q8_0; con `--spec-draft-n-max 2` la prosa mejora un 1-2 % y el código alrededor de un 20 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | 35B totales / 3B activos | ~93K validados | Apache 2.0 | Descensurado, GGUF, MTP nativo |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | Original cuantizado, sin edición conductual |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo base sin cuantizar |

La comparación directa con el original de ISTA-DASLab muestra una pérdida de 0,4-1,1 puntos en MMLU según cuantización, una ganancia de 0,83 puntos en GSM8K y una pérdida de 0,85 puntos en ARC-Challenge. No se dispone de datos de benchmarks de otras alternativas descensuradas comparables en la información proporcionada.

## Limitaciones y advertencias

- La descensuración elimina barreras de rechazo, pero no garantiza la veracidad ni la seguridad del contenido generado; el riesgo de alucinación persiste y puede aumentar en dominios sensibles.
- La divergencia KL de 0,067-0,082 respecto al original indica cambios medibles en la distribución de salida, con impacto desigual según la cuantización.
- La pérdida de rendimiento en MMLU es de hasta 1,1 puntos en Q2_K_XL; en ARC-Challenge se observa una caída de 0,85 puntos.
- La corrección multilingüe se aplicó solo en la capa de salida; no se documenta una evaluación completa de calidad en idiomas distintos del inglés más allá de la fuga de caracteres.
- El repositorio ocupa 181,4 GB en total, aunque cada cuantización individual es manejable; conviene descargar solo el archivo GGUF necesario.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir políticas de plataforma o normativa sectorial; es responsabilidad del desplegador aplicar moderación.
- No se documentan capacidades de tool calling ni de agentes; no deben asumirse en producción sin validación previa.
- El modelo depende de llama.cpp para aprovechar MTP; otras herramientas de inferencia pueden no soportar la decodificación especulativa nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parches de reconstrucción: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF/blob/main/ista-patches/README.md
- Discusión sobre los parches: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF/discussions/2
- LoRA Multilingual-Fix de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Commit de pesos MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Perfil del autor: https://huggingface.co/tanarchy
- Colecciones del autor: https://huggingface.co/tanarchy/collections
- Apoyo al autor: https://ko-fi.com/tanarchy
- Paper referenciado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
