# SergiioB/Qwen4-35B-A3B-XeBit4

## Resumen

Qwen4-35B-A3B-XeBit4 es una cuantización a 4 bits (formato propio XeBit4, basado en GPTQ con tamaño de grupo 16) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario SergiioB en Hugging Face. Su propósito es ejecutar este modelo MoE de 35B parámetros (con unos 3B activos por token según la nomenclatura A3B) en GPUs Intel Arc de arquitectura Xe2, en concreto la Intel Arc Pro B70 (Battlemage), mediante el servidor de inferencia dedicado xe-serve v0.3.1.

La relevancia de esta ficha radica en que lleva un modelo grande de la familia Qwen4 a hardware de gama alta de consumo (32 GB de VRAM, 230 W) sin necesidad de NVIDIA, con una fidelidad muy cercana al referente BF16: la perplejidad WT2 cuantizada (7,3060) es prácticamente idéntica a la del original (7,3107). El checkpoint incluye además una tabla n-grama PLE residente en host para aceleración por predicción de n-gramas y una cabeza MTP (Multi-Token Prediction) para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas (30 Gated DeltaNet linear-attention + 10 QSA Sparse Attention cada 4 capas), 256 expertos top-8, Hyper-Connections de 4 flujos, cabeza MTP de 1 capa |
| Parametros totales | 35B (checkpoint completo de Qwen/Qwen4-35B-A3B; el contador de HF muestra 6.374.827.171 porque los pesos low-bit van empaquetados en int32) |
| Parametros activos | ~3B (MoE top-8 sobre 256 expertos; deducido de la nomenclatura A3B) |
| Longitud de contexto | No disponible oficialmente; verificación NIAH de 3 agujas superada a 80K tokens |
| Tipos de cuantizacion | XeBit4 4-bit GPTQ-G16 (group_size=16, HadAutoNoPerm), INT8 VNNI en runtime para proyecciones hc y lm_head; variantes hermanas XeBit3.6m y XeBit3 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (6 shards, 20,08 GiB) + tabla n-grama INT8 en host (ngram_int8_row128.bin, 19,37 GiB); versión PLE LM4 opcional de 9,54 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformador híbrido de 40 capas que combina 30 capas de atención lineal Gated DeltaNet con 10 capas de QSA Sparse Attention (atención completa dispersa, colocada cada 4 capas), un bloque MoE con 256 expertos y activación top-8 (moe_intermediate_size=512, más un experto compartido), conexiones Hyper-Connections de 4 flujos con rango bajo 256 y una cabeza nativa de Multi-Token Prediction de 1 capa híbrida. Esta mezcla de atención lineal y atención dispersa reduce el coste de contexto largo manteniendo capacidad de recuperación precisa.

Sobre este modelo base, el autor aplica una cuantización GPTQ-G16 a 4 bits con rotación de Hadamard (HadAutoNoPerm, had_block=128) y verificación criptográfica de signos (hadamard_sign_sha256) sobre dimensiones K de 256 a 8192. Todos los proyectos —Gated DeltaNet, QSA, expertos enrutados y compartidos, y la cabeza MTP— están cuantizados a 4 bits; las proyecciones Hyper-Connection y lm_head se almacenan en BF16 en disco y se cuantizan a INT8 VNNI en tiempo de carga. El checkpoint incluye una cabeza draft de 4 bits (lm_head_draft) para MTP nativo (--mtp-k 1..2) y una tabla PLE n-grama de nivel 1 residente en RAM de host, con streaming automático por NVMe O_DIRECT en máquinas con 8-16 GB de RAM (~4,15 GiB de RSS). No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto general con fidelidad casi BF16 (WT2 top-1 del 88,65 % y PPL 7,3060 frente a 7,3107 del original).
- Generación y comprensión de código, con degradación mínima (Code PPL 2,2096 frente a 2,1167 BF16; top-1 del 91,54 %).
- Decodificación especulativa nativa mediante Multi-Token Prediction (--mtp-k 1 a 2 tokens por paso).
- Aceleración por predicción de n-gramas con la tabla PLE en host (residencia en RAM o streaming NVMe).
- Contexto largo verificado: prueba NIAH de 3 agujas superada a 80K tokens (3/3).
- Muestreo completo de vocabulario top-K y serving concurrente mediante grafos grabados por slot.
- Capacidades de tool calling, agentes o multimodalidad: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU Intel Arc Pro B70 (32 GB): el caso de uso principal; permite servir el modelo completo a 186,1 tok/s en una sola tarjeta de 230 W sin depender de NVIDIA.
- Serving concurrente en estaciones de trabajo con 2× B70: con tensor paralelismo (--tp 2) el consumo baja a ~9,9-10,4 GiB por GPU, dejando margen para contextos mayores o varios slots de usuario.
- Despliegue en hosts con poca RAM: el streaming NVMe O_DIRECT de la tabla PLE permite funcionar en máquinas con solo 8-16 GB de RAM (~4,15 GiB de RSS de host).
- Generación de código asistida: la baja perplejidad en código (2,21) y la cabeza MTP lo hacen adecuado para autocompletado y generación local de código con latencia alta de decodificación.
- Procesamiento de documentos largos: la superación de la prueba NIAH a 80K tokens lo hace apto para búsqueda de información en contextos extensos.
- Experimentación con cuantización low-bit reproducible: el manifiesto SHA-256 de los 1.702 tensores y la verificación de signos de Hadamard garantizan integridad de bytes, útil para auditoría de checkpoints.
- Optimización de coste por token: la combinación MoE (~3B activos), MTP y predicción n-grama maximiza el throughput por vatio en hardware de consumo.

## Benchmarks y rendimiento

Evaluación held-out de 40 capas contra la referencia BF16 (medida con INT8 hc + INT8 lm_head por defecto de xe-serve):

| Tier | Tamaño safetensors | WT2 Mean KL ↓ | WT2 PPL ↓ | WT2 Top-1 ↑ | Code Mean KL ↓ | Code PPL ↓ | Code Top-1 ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | — | — | 7,3107 | 100 % | — | 2,1167 | 100 % |
| XeBit4 (este repo) | 20,08 GiB | 0,0708 | 7,3060 | 88,65 % | 0,1375 | 2,2096 | 91,54 % |
| XeBit3.6m | 17,49 GiB | 0,1225 | 7,3968 | 86,74 % | 0,2036 | 2,3081 | 89,92 % |
| XeBit3 | 16,24 GiB | 0,1525 | 7,4219 | 84,69 % | 0,2573 | 2,4182 | 89,53 % |

Rendimiento en vivo (Intel Arc Pro B70, 32 GB, 230 W, muestreo normal oficial T=1,0, top_p=0,95, top_k=20, --prefill-chunk 2048): 186,1 tok/s en 1× B70 (el texto fuente se corta aquí; no hay más cifras de throughput disponibles). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM en GPU: ~18,1 GiB de pesos en runtime con 1× Intel Arc Pro B70; ~9,9-10,4 GiB por GPU con 2× B70 (--tp 2).
- RAM de host: 19,37 GiB para la tabla n-grama INT8 si se mantiene residente; en hosts de 8-16 GB de RAM, streaming automático por NVMe con ~4,15 GiB de RSS total. Alternativa: tabla PLE LM4 de 9,54 GiB que ahorra 9,83 GiB de disco y RAM.
- Disco: 39,47 GiB totales (21,56 GB de safetensors + 20,80 GB de tabla n-grama).
- GPU recomendadas: Intel Arc Pro B70 (Battlemage, Xe2, bmg_g31); el formato XeBit está orientado específicamente a Intel Xe2 (kernels nativos Wave 4, compilación vía ocloc/IGC). No disponible información sobre compatibilidad con NVIDIA o AMD.
- Despliegue: xe-serve v0.3.1 (commit c39b59e), con soporte de serving concurrente por grafos grabados; no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 186,1 tok/s de decodificación medidos en 1× B70 con muestreo normal oficial; latencia de prefill no disponible.

## Comparativa con modelos similares

Comparativa dentro de la familia XeBit del mismo autor (mismo modelo base, distinto compromiso VRAM/fidelidad):

| Modelo | Cuantización | Safetensors | WT2 PPL | WT2 Top-1 |
|---|---|---:|---:|---:|
| Qwen4-35B-A3B-XeBit4 (este) | 4-bit GPTQ-G16 | 20,08 GiB | 7,3060 | 88,65 % |
| Qwen4-35B-A3B-XeBit3.6m | ~3,6-bit | 17,49 GiB | 7,3968 | 86,74 % |
| Qwen4-35B-A3B-XeBit3 | 3-bit | 16,24 GiB | 7,4219 | 84,69 % |

Alternativas externas (por ejemplo, cuantizaciones GGUF o AWQ del mismo modelo base para otras plataformas): no disponible en la información proporcionada.

## Limitaciones y advertencias

- El formato XeBit4 solo funciona de forma nativa con xe-serve en GPUs Intel Xe2; no es compatible de serie con stacks estándar (vLLM, llama.cpp, Transformers).
- La fidelidad, aunque muy alta, no es exacta: top-1 del 88,65 % en WT2 y 91,54 % en código frente a BF16, con KL medio de 0,0708; puede haber desviaciones en tareas sensibles.
- Las proyecciones hc y lm_head se cuantizan a INT8 en runtime por defecto; forzar BF16 (XE_BF16_HC=1, XE_BF16_LMH=1) cambia el perfil de memoria y posiblemente el rendimiento.
- El contador de parámetros de Hugging Face muestra un valor fraccional del real por el empaquetado int32 de pesos low-bit; no confundir con un modelo de 6B.
- La tabla PLE consume 19,37 GiB de RAM de host por defecto; en máquinas con poca RAM hay que confiar en el streaming NVMe o usar la tabla LM4 reducida.
- Sesgos, riesgo de alucinación y cobertura de idiomas: heredados del modelo base Qwen/Qwen4-35B-A3B; no disponible información específica en la model card.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales del cuantizador; la licencia del modelo base debe verificarse en su repositorio.
- Proyecto de un autor individual con métricas propias (WT2, Code PPL) y no benchmarks estandarizados públicos; la reproducibilidad depende de las versiones indicadas (xe-serve v0.3.1, ocloc 26.05/26.44+).

## Enlaces

- Ficha del modelo: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Servidor de inferencia xe-serve: https://github.com/SergiioB/xe-serve
- Cookbook de inferencia en Intel Arc Pro B70: https://github.com/SergiioB/intel-arc-pro-b70-inference-cookbook
- Variante equilibrada XeBit3.6m: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3.6m
- Variante compacta XeBit3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
- Tabla PLE LM4 compartida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
