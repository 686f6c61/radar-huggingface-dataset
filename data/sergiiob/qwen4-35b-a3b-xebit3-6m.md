# SergiioB/Qwen4-35B-A3B-XeBit3.6m

## Resumen

Qwen4-35B-A3B-XeBit3.6m es una cuantización mixta de precisión del modelo Qwen4-35B-A3B, publicada por el usuario SergiioB (no por el equipo oficial de Qwen). El objetivo no es otro que hacer viable la inferencia del modelo base en GPUs Intel Arc Xe2 (arquitectura Battlemage, tarjetas B580, B60, B65 y B70), empleando un formato propietario de cuantización denominado XeBit, junto con el runtime xe-serve desarrollado por el mismo autor. El checkpoint reduce el peso en VRAM a 17,49 GiB en safetensors, frente a los 20,08 GiB de la variante XeBit4, manteniendo el modelo completo.

El modelo base es un MoE híbrido de 40 capas que combina 30 capas de atención lineal Gated DeltaNet con 10 capas de QSA Sparse Attention, más una mezcla de 256 expertos con top-8 de activación y un cabezal MTP (Multi-Token Prediction) nativo de una capa. Aunque la etiqueta de Hugging Face muestra 5.678.572.707 parámetros, se trata de un artefacto del empaquetado de pesos de bajo bit en int32; el modelo lógico completo corresponde a la nomenclatura 35B-A3B del modelo base.

La relevancia de esta ficha es doble: por un lado documenta una ruta de despliegue concreta para hardware Intel Arc, históricamente mal atendido por el ecosistema de inferencia; por otro, ilustra las técnicas de cuantización mixta (4 bits en capas densas y down_proj, 3 bits en gate_up_proj) que permiten ajustar el modelo a presupuestos de VRAM de 24 GB. El autor ha marcado este checkpoint como sustituido por XeBit4.3 para xe-serve v0.5.0 en adelante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 Gated DeltaNet de atención lineal + 10 QSA Sparse Attention), 256 expertos top-8, Hyper-Connections de 4 flujos, cabezal MTP de 1 capa |
| Parametros totales | 35B lógicos (etiqueta HF: 5.678.572.707 por empaquetado int32 de pesos de bajo bit) |
| Parametros activos | A3B (aproximadamente 3B activos por token, top-8 de 256 expertos) |
| Longitud de contexto | No disponible en la información proporcionada (el autor reporta NIAH verificado a 80K en xe-serve v0.3.1) |
| Tipos de cuantizacion | XeBit mixto: XeBit4 (4 bits) en Gated DeltaNet, QSA, shared expert y MoE down_proj; XeBit3 (3 bits) en MoE gate_up_proj y MTP MoE; GPTQ-G16 con group_size=16; HC en 16 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards) + tabla PLE n-gram en INT8 (ngram_int8_row128.bin) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas: 30 capas de Gated DeltaNet con atención lineal y 10 capas de QSA Sparse Attention (una de cada cuatro capas es de atención completa). La capa MoE contiene 256 expertos con activación top-8, con moe_intermediate_size=512 y shared_expert_intermediate_size=512. Incorpora además Hyper-Connections de 4 flujos (hc_count=4, hc_lowrank=256), una tabla PLE (n-gram) en la capa 1 y un cabezal MTP nativo de una capa con convención grouped_2048 y pos_shift=1.

La cuantización aplicada por SergiioB usa GPTQ-G16 (quant_method hf_int4_g16, group_size=16) con rotación HadAutoNoPerm (had_block=128, had_seed=101) y verificación fail-closed de hadamard_sign_sha256 para K en {256, 512, 2048, 4096, 8192}. La asignación de bits es mixta: dense_bits con gdn=4, qsa=4, shared=4 y hc=16; moe_bits con gate_up=3 y down=4; mtp_moe_bits=3. Se incluye un cabezal lm_head_draft en 4 bits para decodificación especulativa MTP (--mtp-k 1..2). En tiempo de carga, xe-serve cuantiza a INT8 VNNI las proyecciones Hyper-Connection y lm_head, con posibilidad de forzar BF16 mediante variables de entorno. El manifiesto tensor_sha256_manifest.json cubre los 1.702 tensores del checkpoint.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generación de código, con evaluación específica reportada por el autor (Code PPL = 2,1167 frente a la referencia BF16).
- Decodificación especulativa nativa mediante el cabezal MTP de una capa, con --mtp-k configurable entre 1 y 2.
- Soporte de contexto largo: el autor verifica NIAH de 3 códigos a 80K con xe-serve v0.3.1 (3/3).
- Muestreo top-K sobre vocabulario completo en el runtime xe-serve.
- Servicio concurrente mediante grafos grabados por slot.
- Capacidad de visión: no incluida en este checkpoint; el autor la incorpora en la variante XeBit4.3.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPUs Intel Arc de 24 GB: el checkpoint ocupa 17,49 GiB en VRAM, lo que deja margen para caché KV en tarjetas B580 o B60. Es el escenario principal para el que se publicó esta cuantización.
- Servicio de inferencia concurrente en una sola tarjeta: xe-serve v0.3.1 permite grafos grabados por slot, de modo que varios usuarios pueden compartir el modelo con contextos independientes sin recargar pesos.
- Procesamiento de documentos largos: la ventana verificada de 80K tokens en NIAH permite resumir contratos, informes o expedientes extensos en una sola pasada, siempre que la VRAM restante admita la caché KV correspondiente.
- Estaciones de trabajo con poca RAM de sistema: la tabla PLE de 19,37 GiB se puede transmitir por NVMe con O_DIRECT y una caché de filas acotada, manteniendo un RSS de host de aproximadamente 4,15 GiB en equipos de 8 a 16 GB de RAM.
- Generación de código asistida en entornos con hardware Intel: el modelo base rinde bien en perplejidad de código y el runtime soporta muestreo top-K completo, lo que resulta adecuado para autocompletado y revisión de parches en pipelines internos.
- Evaluación comparativa de cuantizaciones: al existir tres niveles XeBit (XeBit4, XeBit3.6m y XeBit3) con la misma tabla PLE compartida, sirve para medir el impacto de la precisión mixta en tareas de razonamiento antes de fijar una configuración de producción.
- Investigación sobre decodificación especulativa: el cabezal MTP de sombra en 4 bits permite experimentar con aceptación de draft tokens en hardware Intel sin depender de un modelo draft separado.

## Benchmarks y rendimiento

El autor publica una evaluación de retención de calidad a 40 capas frente a la referencia BF16 de Qwen/Qwen4-35B-A3B, con WT2 PPL = 7,3107 y Code PPL = 2,1167 para el modelo sin cuantizar. La tabla de la model card incluye métricas de divergencia KL, perplejidad WT2 y top-1 para cada nivel, medidas con el runtime por defecto de xe-serve (INT8 HC e INT8 lm_head). Los valores numéricos completos de esta tabla no están disponibles en la información proporcionada, por lo que no se reproducen aquí.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para pesos: 17,49 GiB (18,78 GB) en safetensors, más la caché KV y buffers del runtime. La variante XeBit4 requiere 20,08 GiB y la XeBit3, 16,24 GiB.
- Almacenamiento: 36,87 GiB totales en disco (39,59 GB), incluyendo la tabla PLE INT8 de 19,37 GiB. La tabla LM4 opcional de 9,54 GiB reduce el espacio en 9,83 GiB.
- GPUs objetivo: Intel Arc Xe2 Battlemage, en concreto B580, B60, B65 y B70. El autor indica configuraciones de 1× B60 con 224K de contexto, 2× B580 con 128K y --no-mtp, y 1× B65/B70 con 448K.
- Cabe en GPU de consumo: sí, en tarjetas Intel Arc de 24 GB o más. No hay soporte documentado para GPUs NVIDIA o AMD en esta ficha.
- RAM de sistema: la tabla PLE se mantiene en RAM de host cuando hay espacio libre (--ngram-residency auto); en equipos de 8 a 16 GB se transmite por NVMe con un RSS de aproximadamente 4,15 GiB.
- Despliegue: exclusivamente mediante xe-serve (v0.3.1, commit c39b59e). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor remite a los repositorios xe-serve e intel-arc-pro-b70-inference-cookbook para recetas y mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XeBit3.6m | 35B (3B activos) | 80K verificado en NIAH | XeBit mixto 3/4 bits | Apache 2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B-XeBit4 | 35B (3B activos) | No disponible | XeBit4 (4 bits) | Apache 2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B-XeBit3 | 35B (3B activos) | No disponible | XeBit3 (3 bits) | Apache 2.0 | Intel Arc Xe2 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (3B activos) | No disponible | BF16 | Apache 2.0 | GPU con VRAM suficiente |

Las tres variantes XeBit comparten la misma tabla PLE y el mismo runtime, por lo que la elección entre ellas depende del presupuesto de VRAM y del contexto deseado. La comparación con cuantizaciones estándar (GGUF, AWQ, GPTQ para CUDA) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint sustituido: el autor recomienda XeBit4.3 para xe-serve v0.5.0 en adelante. Este repositorio se mantiene intacto pero no recibe actualizaciones.
- Dependencia de runtime propietario: solo funciona con xe-serve, lo que limita la portabilidad frente a formatos como GGUF o safetensors estándar.
- Hardware restringido: los kernels Xe2 Wave 4 y la compatibilidad con ocloc 26.05 y 26.44+ implican que no se ejecuta en GPUs NVIDIA, AMD ni en Arc de generaciones anteriores sin verificación adicional.
- La etiqueta de parámetros de Hugging Face (5.678.572.707) no refleja el tamaño lógico del modelo; conviene no usarla para estimar requisitos de cómputo.
- La cuantización a 3 bits en gate_up_proj puede degradar tareas sensibles a la precisión numérica; el autor publica métricas de retención, pero no se dispone de evaluaciones en benchmarks estándar.
- Sin visión en este checkpoint: la capacidad de imagen solo está disponible en XeBit4.3.
- Sin datos sobre sesgos, tasas de alucinación ni comportamiento multilingüe en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar por su cuenta el cumplimiento de la licencia del modelo base y de las dependencias del runtime.
- La gestión de la tabla PLE añade complejidad operativa: requiere decidir entre residencia en RAM, streaming por NVMe o la variante LM4 de menor precisión (SNR de 20,09 dB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3.6m
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante recomendada XeBit4.3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.3
- Variante XeBit4.9: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.9
- Variante XeBit4: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4
- Variante XeBit3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
- Tabla PLE compartida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Tabla PLE LM4 de media precision: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Coleccion xe-serve para Qwen4-35B-A3B: https://huggingface.co/collections/SergiioB/xe-serve-qwen4-35b-a3b-intel-arc-battlemage-6b13db5dbb20ee56eb44363f
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
- Cookbook de inferencia en Intel Arc Pro B70: https://github.com/SergiioB/intel-arc-pro-b70-inference-cookbook
