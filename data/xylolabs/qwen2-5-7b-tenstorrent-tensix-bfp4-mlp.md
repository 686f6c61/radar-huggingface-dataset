# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP es una versión cuantizada del modelo Qwen2.5-7B de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre NPUs Tensix de Tenstorrent. El modelo conserva la arquitectura y los pesos del transformer denso original, pero sustituye parte de sus matrices por formatos de coma flotante por bloques (block floating point) optimizados para el hardware Tensix: las capas MLP se almacenan en bfloat4_b y las de atención en bfloat8_b, mientras que el resto de parámetros permanece en bf16.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: los pesos se empaquetan como tiles Tensix (TT-NN) y se cargan con la herramienta tensix-runner, no con transformers de forma directa. Esto lo convierte en una pieza específica para quienes despliegan inferencia en aceleradores Tenstorrent Blackhole o Grayskull, un nicho distinto al de la inferencia convencional en GPU.

El repositorio incluye dos variantes (BFP4 y BFP8) con métricas de divergencia KL frente a bf16 y datos de rendimiento medidos en una placa TT-QuietBox 2 con un chip Blackhole. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial dentro de las limitaciones del hardware objetivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), pesos cuantizados en block floating point para Tensix |
| Parámetros totales | 7B (heredados de Qwen2.5-7B; recuento sin verificar en el repo) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-7B, no confirmada en la model card) |
| Tipos de cuantización | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16) y BFP8 (atención y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | en (inglés; la evaluación KL incluye también texto en coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | Tensix tile bytes empaquetados (tensix_pack.json, quant4.json); no safetensors estándar pese al tag del repo; convertible a bf16 con tensix_bfp.packed |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B, un transformer decoder-only denso con atención de múltiples cabezas y las innovaciones habituales de la familia Qwen2 (RoPE, RMSNorm, SwiGLU en el MLP). Sobre esa base, Xylolabs aplica una cuantización post-entrenamiento de tipo block floating point orientada al formato de tiles de las NPUs Tensix: el MLP se comprime a bfloat4_b y la atención a bfloat8_b en la variante BFP4, mientras que la variante BFP8 mantiene atención y MLP en bfloat8_b. El resto de tensores permanece en bf16.

No se documenta en la información disponible un reentrenamiento ni un proceso de RLHF/DPO adicional: es una conversión de pesos del checkpoint original. La innovación técnica principal es el empaquetado en tiles Tensix y la preservación de la fidelidad numérica, medida como divergencia KL frente a bf16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,05152 para BFP4 y 0,00133 para BFP8. Además, en dispositivo se verifica que 32 tokens greedy coinciden con transformers sobre los mismos pesos y que las capas 0, 14 y 27 alcanzan un PCC de al menos 0,99803.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada de Qwen2.5-7B.
- Razonamiento y respuesta a instrucciones del modelo base (no se documenta un ajuste adicional en esta conversión).
- Generación de código y matemáticas según las capacidades del checkpoint Qwen2.5-7B original.
- Inferencia sobre NPUs Tenstorrent Tensix (Blackhole, con soporte vía tensix-runner).
- Decodificación trazada (traced decode) en el runtime, con soporte de decodificación especulativa MTP mencionado como no usado en las mediciones.
- No se documenta soporte de tool calling, agentes, visión ni audio en esta conversión.
- Capacidades multilingües limitadas al tag `en`; la evaluación KL incluye coreano, pero el modelo no se declara oficialmente multilingüe en esta ficha.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar `bfp4-packed/` o `bfp8-packed/` con tensix-runner para servir generación de texto en una NPU Blackhole, aprovechando el bajo consumo medido (59,8 W en decodificación con BFP8).
- Evaluación de hardware Tensix: usar las métricas de prefill (4.959 tok/s en pp512) y decodificación (33,1 tok/s en tg128) como referencia para comparar configuraciones de placa y firmware.
- Prototipado de pipelines de inferencia de bajo consumo: el formato BFP4 reduce el tamaño empaquetado a 6,269 GB frente a 9,121 GB de BFP8, útil cuando el espacio en el dispositivo es limitado.
- Investigación en cuantización: comparar la divergencia KL de BFP4 (0,05152) y BFP8 (0,00133) frente a bf16 para estudiar el impacto del block floating point en la calidad.
- Conversión y reutilización en transformers: desempaquetar a bf16 con `tensix_bfp.packed` para ejecutar el modelo en GPU o CPU con la pila estándar, útil como paso intermedio de validación.
- Servicio de generación de texto en inglés en entornos con restricciones energéticas, donde el consumo por token es un criterio de selección frente a GPU convencionales.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip p300c, batch 1, decodificación simple sin MTP, relojes de fábrica, media de 3 ejecuciones:

| Métrica | BFP8 (`bfp8-packed/`) |
|---|---|
| Prefill pp512 (tok/s) | 4.959 |
| Primer token con prompt de 512 tokens (ms) | 103,2 |
| Decodificación tg128 (tok/s) | 33,1 |
| Decodificación a profundidad 4096 (tok/s) | 31,4 |
| Consumo en decodificación (W) | 59,8 |

Fidelidad frente a bf16 (KL sobre 8.184 posiciones de inglés y coreano):

| Variante | Tamaño empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 | 6,269 | 0,05152 |
| BFP8 | 9,121 | 0,00133 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, validado en un chip Blackhole de una placa p300c (TT-QuietBox 2).
- No se proporcionan estimaciones de VRAM para GPU; el modelo está empaquetado para Tensix y no para inferencia estándar en CUDA.
- Tamaño en disco: 6,269 GB (BFP4) y 9,121 GB (BFP8) empaquetados; el repo completo ocupa 13,2 GB.
- Runtime: tensix-runner e4361257 o posterior, sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0).
- Despliegue alternativo: desempaquetar a bf16 con `tensix_bfp.packed` de tensix-bfp-gptq para usar con transformers en GPU o CPU; en ese caso los requisitos son los de un modelo de 7B en bf16 (aproximadamente 14 GB de pesos, más overhead).
- Latencia y throughput: ver tabla de benchmarks (103,2 ms hasta el primer token con prompt de 512 tokens; 33,1 tok/s en decodificación tg128).
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Tenstorrent-Tensix-BFP4 | 7B | no disponible | Apache 2.0 | Tiles Tensix (BFP4/BFP8), NPU Tenstorrent |
| Qwen/Qwen2.5-7B (base) | 7B | no disponible en esta ficha | Apache 2.0 | safetensors bf16, GPU/CPU |
| Otras cuantizaciones de Qwen2.5-7B (GPTQ, AWQ, GGUF) | 7B | las del modelo base | Apache 2.0 | GPU (CUDA) o CPU |

La comparación de rendimiento con alternativas no está disponible: la model card no incluye métricas frente a otras cuantizaciones, solo la divergencia KL interna y el throughput en Blackhole.

## Limitaciones y advertencias

- Es un artefacto de despliegue específico para Tensix; no se carga directamente con transformers sin desempaquetar a bf16.
- La variante BFP4 presenta una divergencia KL de 0,05152 frente a bf16, notablemente superior a la de BFP8 (0,00133); puede degradar la calidad en tareas sensibles.
- El tag de idioma es solo `en`; no se garantiza un comportamiento multilingüe correcto pese a incluir coreano en la evaluación KL.
- No se documentan evaluaciones de sesgo, alucinación ni seguridad en esta conversión; los riesgos son los del modelo base Qwen2.5-7B.
- El rendimiento medido corresponde a una configuración concreta (un chip Blackhole, batch 1, sin MTP); no es extrapolable a otras placas o configuraciones.
- El recuento de parámetros del repo está sin verificar; no debe usarse para inferir tamaño de pesos ni VRAM.
- La licencia Apache 2.0 se mantiene, pero los cambios se documentan en `NOTICE`; conviene revisarlo antes de un uso comercial.
- El repositorio ha cambiado de estructura varias veces (eliminación de carpetas sin empaquetar en diciembre de 2026); verificar rutas antes de automatizar descargas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
