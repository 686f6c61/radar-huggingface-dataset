# WarlaxZ/Ternary-Bonsai-2-27B-NInfer-3090

## Resumen

Ternary Bonsai 2.5 27B (NInfer, RTX 3090) es una conversión del modelo ternario Ternary Bonsai 2.5 27B de Prism ML, a su vez una cuantización ternaria del Qwen3.8-27B, empaquetada en el formato nativo `.ninfer` para el motor de inferencia NInfer (fork `ashalliants/ninfer-3090`). El modelo aplica una representación ternaria (-1, 0, +1 con una escala FP16 por cada 128 pesos, 2,125 bits por peso) sobre las proyecciones del text tower, manteniendo el vision tower completo de Qwen3.8-27B, lo que da lugar a un modelo multimodal image-text-to-text de 27.000 millones de parámetros nominales.

El artefacto ocupa 8,87 GiB en disco (9.520.051.456 bytes), lo que permite ejecutar un modelo de 27B en una única GPU de consumo como la RTX 3090 o en una Tesla V100-PCIE-32GB, algo inviable con pesos FP16 o BF16. Es relevante ahora porque demuestra que la cuantización ternaria extrema, combinada con decodificación especulativa (MTP) y kernels nativos `dp4a`, alcanza velocidades de decodificación de decenas de tokens por segundo en hardware Volta y Ampere, con soporte de contexto largo (hasta 262.144 tokens en modo servido) y capacidad multimodal.

No es un checkpoint de Transformers, ni un GGUF, ni una distribución de safetensors: requiere los ejecutables de este fork concreto de NInfer, ya que versiones anteriores rechazan el formato de pesos `t2_g128_fp16` al arrancar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (transformer con GDN, vision tower y cabezas MTP/DFlash2) |
| Parametros totales | 27B (nominal, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en modo servido (segun mediciones del autor) |
| Tipos de cuantizacion | Ternaria `t2_g128_fp16` (2,125 bits por peso, escala FP16 por 128 pesos) en proyecciones de texto; adaptador DFlash2 en Q4; KV cache en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor version 3; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una conversión del GGUF ternario PQ2_0 de Prism ML (`prism-ml/Ternary-Bonsai-2.5-27B-GGUF`), importado sin redondeo al formato `.ninfer`. Todas las proyecciones del text tower, excepto los controles GDN A/B, la cabeza de salida y la tabla de tokens, se almacenan como `t2_g128_fp16`: códigos ternarios con escalas por cada 128 pesos. Los pesos están rotados con Hadamard en el checkpoint, de modo que el runtime rota las activaciones correspondientes, fusionado en las operaciones que las producen. La receta deshace las convenciones del exportador de llama.cpp (orden de value-head en GDN, normas `1 + w`, `ssm_a`). Se incluye además el vision tower de Qwen3.8-27B con sus recursos de frontend, una cabeza MTP, un adaptador DFlash2 y una cabeza de propuesta con las filas de los 131.072 tokens más frecuentes de la cabeza de salida ternaria.

La innovación técnica principal es la combinación de cuantización ternaria con decodificación especulativa. En la Tesla V100, el prefill descomprime cada matriz ternaria a FP16 de forma exacta y ejecuta cuBLAS, mientras que el decode usa un kernel nativo `dp4a` (Volta carece de instrucciones int8 de tensor core, que antes se emulaban). La cabeza MTP de ProCreations, entrenada contra Bonsai 2, supera a la cabeza MTP propia de Prism ML en la V100: 75% de aceptación y 3,24 tokens por ronda frente a 48% y 2,44, lo que se traduce en 85,1 frente a 64,0 tok/s con 3 borradores. Bonsai 2.5 se ajustó a partir de Bonsai 2 y no existe un adaptador DFlash2 entrenado específicamente contra 2.5. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y otros idiomas (idiomas exactos no disponibles).
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante el vision tower de Qwen3.8-27B.
- Razonamiento y matemáticas heredados de Qwen3.8-27B (capacidades no verificadas en la información disponible).
- Generación de código y soporte de tool calling: no disponible en la información proporcionada.
- Decodificación especulativa mediante cabeza MTP y adaptador DFlash2, con aceptación medida del 75-78% en V100.
- Contexto largo: hasta 262.144 tokens en modo servido con KV cache INT8.
- Cabeza de propuesta opcional (`--lm-head-draft`) para los 131.072 tokens más frecuentes, sin mejora medible de velocidad en la tarjeta probada.

## Casos de uso

- Asistente multimodal en una sola GPU de consumo: el artefacto de 8,87 GiB cabe en una RTX 3090 o en una Tesla V100-32GB, permitiendo desplegar un modelo de 27B con visión en hardware de gama alta pero no de datacenter, con decodificación de 67,6 tok/s en modo plano y 112,8 tok/s con MTP en V100.
- Procesamiento de documentos largos: el contexto de 262.144 tokens con KV cache INT8 permite analizar libros, contratos o bases de código completas en una única pasada, con prefill de 899-907 tok/s a 30K tokens y 746-748 tok/s a 72,8K en V100.
- Atención al cliente automatizada: conversaciones multi-turno con historial extenso gracias al contexto largo y al pipeline conversacional, con throughput de decodificación suficiente para respuestas interactivas.
- Análisis de imágenes con preguntas en lenguaje natural: el vision tower de Qwen3.8-27B permite tareas de image-text-to-text como descripción, extracción de información o VQA.
- Investigación en cuantización extrema: el repositorio incluye `bonsai2_5_27b.ninfer.conversion.json` con el informe del conversor (cada objeto, su origen, formato y método), útil para estudiar la conversión de pesos ternarios y las convenciones de exportación.
- Evaluación de decodificación especulativa: las mediciones comparativas entre cabezas MTP, DFlash2 y modo plano en V100 sirven como referencia para investigar técnicas de drafting en hardware sin tensor cores int8.
- Despliegue en servidores con GPU Volta heredadas: el fork `ninfer-3090` con kernels `dp4a` y prefill en cuBLAS FP16 revierte la caída de rendimiento en V100, haciendo viable reutilizar hardware antiguo para inferencia de modelos 27B.

## Benchmarks y rendimiento

Mediciones del autor en una Tesla V100-PCIE-32GB (sm_70, límite 200 W), Linux, CUDA 12.9, 2026-11-30, `ninfer_bench --kv-dtype int8 -r 2 --warmup 1`, corpus de bench, greedy. "Ahora" incluye prefill ternario sm_70 sobre FP16 cuBLAS (#659) y decode nativo `dp4a` (#683); "antes" es el master `ff334f836`.

| Metrica | Ahora | Antes |
|---|---:|---:|
| Prefill, 1.024 tokens (tok/s) | 1.095 | 325 |
| Prefill, 4.096 tokens (tok/s) | 1.068 | 321 |
| Prefill, 16.384 tokens (tok/s) | 979 | 311 |
| Decode, MTP 3 borradores (tok/s) | 112,8 (78% aceptación, 3,32 por ronda) | 85,1 (75%, 3,24) |
| Decode, plano (tok/s) | 67,6 | 34,0 |
| Decode, DFlash2 7 borradores (tok/s) | no ejecutado | 56,0 (22%, 2,50) |

Servido en la misma tarjeta (2026-12-16, `ninfer-serve`, MTP3, `--prefill-chunk 2048`, KV INT8, contexto 262.144, una petición, prosa con needle-recall, 200 W, sin throttling térmico): prefill de 1.080-1.094 tok/s a 8K tokens, 899-907 a 30K y 746-748 a 72,8K, frente a 1.017-1.033 / 856-863 / 717-718 antes (diseño A B B A).

Comparativa de cabezas MTP en V100 para 2.5: la cabeza de ProCreations logra 75% de aceptación y 3,24 tokens por ronda (85,1 tok/s con 3 borradores) frente a la cabeza MTP propia de Prism ML con 48% y 2,44 (64,0 tok/s), ambas medidas antes del cambio de decode `dp4a`. El adaptador DFlash2 en Q4 decodificó un 4,5% más rápido que en Q8 en cuatro prompts, con longitud de aceptación 3,97 frente a 4,00. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 8,87 GiB; con KV cache INT8 y contexto largo (262.144 tokens) el consumo total depende de la longitud de secuencia, pero el modelo cabe holgadamente en 24 GB.
- GPU recomendadas: RTX 3090 (24 GB) y Tesla V100-PCIE-32GB (sm_70) son las tarjetas objetivo del fork; no hay mediciones publicadas para A100, H100 ni otras RTX.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB); el autor indica que la RTX 3090 es objetivo de soporte, aunque las mediciones publicadas son de V100.
- Opciones de despliegue: exclusivamente el motor NInfer del fork `ashalliants/ninfer-3090` (`ninfer_bench`, `ninfer-serve`); no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` y el tipo de pesos `t2_g128_fp16` son específicos de este runtime.
- Latencia y throughput: en V100, prefill de 1.095 tok/s a 1.024 tokens y decode de 112,8 tok/s con MTP3 (67,6 tok/s plano); en servido, 1.080-1.094 tok/s de prefill a 8K tokens y 746-748 tok/s a 72,8K. La tarjeta alcanzó su límite de potencia durante el prefill, sin throttling térmico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B NInfer (este) | 27B nominales, 2,125 bits/peso | 262.144 (servido) | `.ninfer` / NInfer fork | Apache 2.0 | Hugging Face, 641 descargas |
| Ternary Bonsai 2.5 27B GGUF (Prism ML) | 27B nominales, ternario PQ2_0 | no disponible | GGUF / llama.cpp | Apache 2.0 (segun repo base) | Hugging Face |
| Qwen3.8-27B (original) | 27B | no disponible | Transformers / safetensors | no disponible | Hugging Face |
| Ternary Bonsai 2 27B NInfer (revision `983a9be2`) | 27B nominales, ternario | no disponible | `.ninfer` / NInfer fork | Apache 2.0 | Hugging Face (revision fijada) |

El modelo se distingue de la versión GGUF de Prism ML en que incluye el vision tower, las cabezas MTP/DFlash2 y el formato nativo `.ninfer` optimizado para V100 y RTX 3090; frente al Qwen3.8-27B original, reduce el tamaño de pesos de decenas de GB a 8,87 GiB a costa de una cuantización ternaria agresiva y de requerir un runtime específico.

## Limitaciones y advertencias

- Requiere los ejecutables del fork `ashalliants/ninfer-3090`; versiones anteriores de NInfer rechazan el artefacto al arrancar por no conocer el formato `t2_g128_fp16`.
- No es un checkpoint de Transformers, ni safetensors, ni GGUF: no puede cargarse con las herramientas estándar del ecosistema.
- La cuantización ternaria de 2,125 bits por peso implica una pérdida de precisión significativa frente al Qwen3.8-27B original; no hay benchmarks estándar publicados que cuantifiquen esa degradación.
- El adaptador DFlash2 incluido se entrenó contra Bonsai 2, no contra 2.5; en V100 rinde peor que MTP (56,0 tok/s con 22% de aceptación frente a 112,8 tok/s con MTP3).
- La cabeza MTP propia de Prism ML incluida en el GGUF de 2.5 draftea peor en V100 que la de ProCreations (48% frente a 75% de aceptación).
- La cabeza de propuesta (`--lm-head-draft`) no mostró mejora de velocidad en la tarjeta probada y es opcional.
- No hay mediciones publicadas en RTX 3090 para la versión 2.5; el gráfico de velocidad del repositorio corresponde al artefacto anterior (Bonsai 2).
- Los idiomas soportados no están documentados en la información disponible.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las cabezas MTP/DFlash2 de terceros (ProCreations) pueden tener condiciones propias no detalladas aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WarlaxZ/Ternary-Bonsai-2-27B-NInfer-3090
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor y conversor NInfer (fork RTX 3090): https://github.com/ashalliants/ninfer-3090
- Cabeza MTP de ProCreations: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Adaptador DFlash2 de ProCreations: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2
- Revision del artefacto Bonsai 2: https://huggingface.co/WarlaxZ/Ternary-Bonsai-2-27B-NInfer-3090/tree/983a9be22f3623f3a2799655741d2a92db86d37d
- Kernels de prompt para V100: https://github.com/ddominet/volta-revival-35B
