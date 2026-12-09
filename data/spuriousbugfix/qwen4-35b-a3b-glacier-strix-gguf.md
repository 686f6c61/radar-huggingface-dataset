# spuriousbugfix/Qwen4-35B-A3B-Glacier-Strix-GGUF

## Resumen

Qwen4-35B-A3B-Glacier-Strix-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario spuriousbugfix. Se trata de una compilación de un solo archivo de 19,27 GiB construida directamente desde los pesos BF16 sin cuantizar, empleando una receta de calibración de importancia por experto (256 slices) y una rotación Hadamard de bloques selectiva. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.896.231.808 parámetros totales, aunque el número de parámetros activos por token no está especificado en la información disponible.

La particularidad de esta ficha es su dependencia de un motor de inferencia específico: Glacier.Strix, un runtime orientado a GPUs AMD con soporte Vulkan. La cuantización aplica una rotación Walsh-Hadamard exacta H_2048 a las proyecciones de entrada de atención y Gated DeltaNet, lo que hace que el archivo produzca salida corrupta en llama.cpp estándar u otros runtimes que no realicen la transformada FWHT(2048) correspondiente. Esto limita severamente su portabilidad.

El modelo está pensado para ejecutarse en hardware consumer con memoria unificada, concretamente en el GMKtec NucBox EVO-X1 con Ryzen AI 9 HX 370 y Radeon 890M, y requiere además una tabla de embeddings PLE (Engram) externa de 20,27 GiB. La licencia es Apache 2.0 y los idiomas soportados son inglés y chino. Su relevancia radica en demostrar técnicas de cuantización avanzada (imatrix por experto, rotación Hadamard selectiva) para modelos MoE en hardware AMD integrado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet y QSA (híbrida, según la model card) |
| Parámetros totales | 35.896.231.808 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K, Q5_K, Q6_K, Q8_0, IQ4_NL, F16, F32, BF16 (mezcla por componente) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo único de 19,27 GiB, 911 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35.896 millones de parámetros totales. Según la model card de la cuantización, la arquitectura del trunk consta de 40 capas e incluye capas DeltaNet (interiores blk.4..35 y de borde blk.0..3 y 36..39), 10 capas QSA, 40 capas HC, un experto compartido y una cabeza MTP (Multi-Token Prediction) embebida en blk.40. El modelo emplea 256 expertos enrutados por capa (40L x 256E) con proyecciones gate/up y down. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La innovación técnica principal de esta cuantización es la rotación Hadamard selectiva. Se aplica una rotación Walsh-Hadamard exacta H_2048 a las proyecciones de entrada de atención y Gated DeltaNet (attn_qkv_gate), lo que elevó la SNR ponderada por activación de 22,62 dB (sin imatrix) y 22,91 dB (con imatrix) a 23,66 dB (+1,04 dB). Para los expertos MoE enrutados, en cambio, se optó por no rotar y usar calibración de importancia por experto con 256 slices, que superó a la rotación Hadamard en +0,31 a +0,50 dB y eliminó 80 dispatches FWHT online por token. No se emplean tensores Q3_K en ningún punto del archivo. El proceso de cuantización parte directamente de pesos BF16 sin cuantizar, evitando la pérdida por doble cuantización.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y soporte de agentes (según los tags del modelo base, aunque no se detalla explícitamente en la información disponible).
- Capacidades de codificación multiaarchivo y recall de sintaxis, según se menciona en la model card al justificar la preservación de expertos en Q4_K/Q5_K.
- Decodificación especulativa mediante la cabeza MTP embebida (blk.40) y el sidecar de shortlist de vocabulario de 16K.
- Prompt-lookup híbrido para aceleración de decodificación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en hardware AMD integrado: el modelo está optimizado para ejecutarse en el GMKtec NucBox EVO-X1 con Ryzen AI 9 HX 370 y Radeon 890M (RDNA 3.5, 64 GiB LPDDR5X-7500 UMA) mediante Glacier.Strix con Vulkan 1.4 RADV, lo que permite desplegar un MoE de 35B en un mini-PC consumer.
- Generación de código en entornos con restricciones de memoria: la receta de cuantización preserva los expertos enrutados en Q4_K/Q5_K con calibración imatrix por experto para mantener el recall de sintaxis y la precisión en codificación multiaarchivo sin el coste de memoria de un build UD-Q4_K_XL de 24,7 GB.
- Asistencia conversacional en inglés y chino: el modelo soporta ambos idiomas y puede gestionar diálogos multi-turno, aunque la longitud de contexto no está especificada.
- Aceleración de decodificación con speculative drafting: el sidecar strix_shortlist_16k.bin (18,06 MiB) y la cabeza MTP permiten reducir el peso activo por token de 2,188 GB/tok a 1,800 GB/tok durante el drafting especulativo.
- Investigación en técnicas de cuantización: el repositorio documenta con detalle la receta de rotación Hadamard selectiva y la calibración imatrix por experto, sirviendo como referencia reproducible para estudiar el impacto de la rotación en tensores densos frente a expertos dispersos.
- Despliegue en pipelines de inferencia con Vulkan: al requerir Glacier.Strix y Vulkan 1.4 RADV, encaja en entornos Linux con GPUs AMD donde no se dispone de CUDA, como estaciones de trabajo con gráficos integrados RDNA 3.5.
- Evaluación comparativa de motores de inferencia: el repositorio incluye benchmarks controlados frente a llama.cpp Vulkan, útil para medir el impacto de las optimizaciones (Fused-Q8 MoE, LDS TreeWY, Small-B WMMA, Hybrid O(1) Prompt-Lookup, MTP-Adaptive).

## Benchmarks y rendimiento

La model card incluye mediciones de throughput en un GMKtec NucBox EVO-X1 (Ryzen AI 9 HX 370, Radeon 890M RDNA 3.5, 64 GiB LPDDR5X-7500 UMA, Fedora 45, Vulkan 1.4 RADV STRIX1) con Glacier.Strix. La tabla proporcionada está incompleta (el último valor de la fila de Glacier.Strix aparece truncado), por lo que solo se reproducen los datos completos disponibles:

| Motor y modelo | Tamaño | tg128 plano (@715 / @2608) | MTP-Adaptive tg128 (@715 / @2608) | Prefill (pp715 / pp2608) |
|---|---|---|---|---|
| llama.cpp Vulkan (UD-Q4_K_XL + MTP-2) | 24,7 GB | 18,63 / 18,45 | — / 25,94 | 363 / 429 |
| Glacier.Strix (UD-Q4_K_XL Tier 1) | 24,7 GB | 25,76 / (truncado) | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 19,27 GiB, pero requiere además la tabla PLE Engram Q8_0 de 20,27 GiB (mapeada en memoria sobre CPU). El peso activo por token es de 2,188 GB/tok en el trunk de 40 capas, reduciéndose a 1,800 GB/tok durante el speculative drafting.
- GPU recomendadas: el entorno de referencia es un Radeon 890M (RDNA 3.5) con memoria unificada LPDDR5X-7500 de 64 GiB. No hay datos de rendimiento en GPUs discretas como A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, en configuraciones con memoria unificada de al menos 64 GiB como el GMKtec NucBox EVO-X1. No se dispone de datos para GPUs consumer discretas.
- Opciones de despliegue: requiere Glacier.Strix (runtime específico con soporte Vulkan). No es compatible con llama.cpp estándar ni con runtimes que no realicen la transformada FWHT(2048) tras hc_attn_mix. No se mencionan vLLM, Ollama o TGI.
- Latencia y throughput: en el hardware de referencia, el motor Glacier.Strix alcanza 25,76 tg128 en modo plano frente a 18,63 de llama.cpp Vulkan con el build UD-Q4_K_XL, y 25,94 tg128 con MTP-Adaptive a @2608 frente a 18,45 en plano. El prefill es de 363 pp715 y 429 pp2608 en llama.cpp Vulkan.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Glacier-Strix-GGUF | 35,9B totales | no disponible | Q4_K/Q5_K/Q6_K mixta con Hadamard | apache-2.0 | GGUF, requiere Glacier.Strix |
| Qwen4-35B-A3B (base) | 35,9B totales | no disponible | BF16 | apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL) | 35,9B totales | no disponible | UD-Q4_K_XL (24,7 GB) | apache-2.0 | GGUF, compatible con llama.cpp |
| Qwen4-35B-A3B-engram-Q8_0 (unsloth) | no disponible | no disponible | Q8_0 (20,27 GiB) | apache-2.0 | GGUF, tabla PLE auxiliar |

## Limitaciones y advertencias

- Dependencia crítica de Glacier.Strix: el archivo aplica una rotación H_2048 que produce salida corrupta en llama.cpp estándar o cualquier runtime que no ejecute la transformada FWHT(2048) tras hc_attn_mix. Esto invalida su uso en la mayoría de herramientas de inferencia convencionales.
- Requiere una tabla PLE Engram externa de 20,27 GiB descargada de otro repositorio (unsloth/Qwen4-35B-A3B-GGUF), lo que añade complejidad y dependencia de terceros.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto no especificada en la información disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni benchmarks de fidelidad en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime Glacier.Strix y de la tabla Engram externa debe verificarse en cuanto a sus propias licencias.
- El repositorio tiene solo 1 like y 872 descargas, lo que sugiere una validación comunitaria muy limitada.
- La tabla de benchmarks de la model card está truncada, lo que impide verificar el rendimiento completo del motor Glacier.Strix.
- No se dispone de información sobre tool calling, visión, audio ni modo thinking, lo que limita la evaluación de capacidades avanzadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spuriousbugfix/Qwen4-35B-A3B-Glacier-Strix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la tabla PLE Engram: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Glacier.Strix: https://github.com/ian-cowley/Glacier.Strix
- Hardware de referencia GMKtec: https://www.gmktec.com
