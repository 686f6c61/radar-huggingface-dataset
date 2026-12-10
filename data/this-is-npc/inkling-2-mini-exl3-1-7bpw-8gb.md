# This-Is-NPC/Inkling-2-Mini-EXL3-1.7bpw-8GB

## Resumen

Inkling-2-Mini-EXL3-1.7bpw-8GB es una cuantización de precisión mixta en formato ExLlamaV3 (EXL3) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario This-Is-NPC. El objetivo declarado es ejecutar el modelo completo, incluido el cabezal de decodificación especulativa MTP (multi-token prediction) y la torre de visión, en GPUs con solo 8 GB de VRAM, como la AMD Radeon RX 7600, la RX 9060 XT o las NVIDIA RTX 4060, 3060 Ti y 3070. El artefacto ocupa 5,9 GiB en disco y pesa 3.114.661.200 parámetros totales según los safetensors del repositorio.

La cuantización emplea una asignación de bits consciente de la estructura de bucles del modelo base: las proyecciones de atención de las capas que se ejecutan varias veces reciben 6 bpw, mientras que los expertos MoE se comprimen a 1,5-2,0 bpw, el cabezal de salida y los embeddings a 4 bpw, el drafter MTP a 3 bpw y la torre de visión a 2 bpw. El resultado es una tasa media de 1,70 bpw (excluyendo lm_head) que, según el autor, mantiene una paridad greedy exacta con el modelo sin cuantizar en modo denso.

El interés práctico del artefacto no está solo en la compresión, sino en las modificaciones de inferencia incluidas en `extras/`: parches de kernels para ROCm en RDNA3 (gfx1102) y RDNA4 (gfx1200), y un módulo de offload de KV cache disperso estilo Quest que permite alcanzar 1.048.576 tokens de contexto manteniendo el uso de VRAM por debajo de 6,67 GiB, con el resto de bloques en RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención de ventana deslizante y capas de contexto completo; incluye drafter MTP y torre de visión |
| Parametros totales | 3.114.661.200 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens con el módulo de KV disperso; 24.576 tokens en modo denso Q6 |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), media de 1,70 bpw; asignación mixta: 6 bpw atención en capas con bucle, 5 bpw capas externas, 2,0/1,5 bpw expertos MoE, 4 bpw lm_head y embeddings, 3 bpw drafter MTP, 2 bpw torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, codebook mul1) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con un esquema híbrido de atención: 40 de sus 48 capas efectivas usan Sliding Window Attention fija de 1024 tokens, mientras que solo 8 capas mantienen contexto completo y sin RoPE en el modelo objetivo (más una en el drafter MTP). Esta estructura es la que permite que el contexto largo sea viable con poca VRAM: las capas con ventana deslizante consumen aproximadamente 60 MiB en total. El modelo incorpora además un cabezal de predicción multi-token (MTP) con un drafter DFlash de 3 bits y block_size nativo de 8, pensado para decodificación especulativa.

La cuantización se calibró con una traza propia de 250 muestras de 2048 tokens (`cal_trace`) y una receta de asignación de bits documentada en `extras/recipe_8gb.yaml`. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO. Las innovaciones técnicas destacables del artefacto son los parches de kernels ROCm (swiglu_softcap en el decode MoE, MoE multi-fila con M<=4, soporte gfx1102 en wmma_gemm) y el módulo de KV cache disperso Quest v4.1, que combina atención paginada Q4 nativa con rotación de Hadamard, zero FP16 staging, 2048 tokens recientes, 4 bloques sink y los 32 bloques principales seleccionados por Quest en una LRU de 128 bloques en GPU.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado image-text-to-text.
- Procesamiento de imágenes mediante torre de visión cuantizada a 2 bpw.
- Razonamiento y decodificación especulativa con drafter MTP de 3 bits (num_draft_tokens=7, sparse_draft_head=4096).
- Contexto largo: hasta 1.048.576 tokens en modo KV disperso, verificado con prueba NIAH PASS según el autor.
- Soporte de servidor compatible con la API de OpenAI incluido en `extras/serve_inkling2_8gb.py`.
- Ejecución en GPUs AMD con ROCm (RDNA3 y RDNA4) y en GPUs NVIDIA de 8 GB.
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistencia conversacional local en equipos de gama media: el modelo cabe en 5,9 GiB de disco y menos de 7 GiB de VRAM, por lo que puede desplegarse en un PC con RTX 4060 para chatbots privados sin depender de la nube.
- Análisis de documentos extensos: con el modo KV disperso se pueden procesar conversaciones o expedientes de hasta 1M tokens manteniendo el estado en RAM (13,4-13,8 GiB para la asignación completa), útil para resúmenes de contratos o corpus técnicos.
- Procesamiento de imágenes con texto asociado: la torre de visión permite tareas de descripción, extracción de información de capturas o clasificación visual en local.
- Prototipado de agentes con contexto largo: el servidor FastAPI compatible con OpenAI permite integrar el modelo en frameworks de agentes que envían historiales extensos, aprovechando el prefill de 566-620 tok/s medido.
- Inferencia en hardware AMD económico: los parches RDNA3/RDNA4 habilitan GPUs como la RX 7600 para servir el modelo, una opción poco cubierta por otros stacks.
- Evaluación de cuantizaciones extremas: sirve como banco de pruebas para estudiar la degradación de un MoE multimodal a 1,70 bpw frente al modelo original, con paridad greedy declarada en modo denso.
- Despliegue de bajo consumo en entornos edge: el modo denso de 24K tokens con 82-132 tok/s permite servir un asistente con latencia interactiva en una sola GPU de 8 GB.

## Benchmarks y rendimiento

Los datos publicados son mediciones de inferencia del autor en una AMD RX 9060 XT con ROCm 7.2.4, no benchmarks académicos de calidad (MMLU, HumanEval, GSM8K no están disponibles).

| Modo | Contexto | Prefill | Decode | VRAM pico (alloc/res) | RAM / nota |
|---|---|---|---|---|---|
| Denso 24K Q6 + MTP | 24.576 | no disponible | 82-132 tok/s | 6,57 / 6,92 GiB | Paridad greedy exacta |
| Disperso 1M v4.1 nativo Q4 + MTP | 32.768 | 566 tok/s | 106,00 tok/s (5,57 tok/step) | 6,50 / 6,67 GiB | NIAH PASS |
| Disperso 1M v4.1 + MTP | 70.000 | 613 tok/s | 80,71 tok/s | <= 6,55 GiB | NIAH PASS (si=4) |
| Disperso 1M v4.1 + MTP | 131.072 | 620 tok/s | 82-93 tok/s (52,8 ms/step) | 6,52 / 6,67 GiB | RAM 5,01 GiB (LRU 99,1%) |
| Disperso 1M, asignación completa | 1.048.576 | no disponible | 5,72-6,06 ms/step en sparse_attend | 6,60 / 6,67 GiB | RAM 13,4-13,8 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 7 GiB en todos los modos medidos (6,67 GiB pico en modo disperso, 6,92 GiB en denso 24K).
- GPU recomendadas por el autor: AMD Radeon RX 7600 8 GB (gfx1102), RX 9060 XT (gfx1200), NVIDIA RTX 4060, 3060 Ti y 3070.
- Cabe en GPUs de consumo de 8 GB; no se documenta funcionamiento en GPUs con menos VRAM.
- RAM del sistema: al menos 16 GB para la asignación completa de 1M tokens; 5 GiB adicionales para 131K tokens.
- Despliegue: ExLlamaV3 con los parches incluidos; servidor FastAPI compatible con OpenAI en `extras/serve_inkling2_8gb.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 82-132 tok/s en decode denso y 80-106 tok/s en modo disperso; prefill de 566-620 tok/s a 32K-131K tokens.
- Para ROCm es necesario recompilar la extensión C++/HIP con amdclang y PYTORCH_ROCM_ARCH adecuado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-EXL3-1.7bpw-8GB | 3.114.661.200 | Hasta 1M (disperso) / 24K (denso) | EXL3 1,70 bpw | Apache-2.0 | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | BF16/FP16 (presumible) | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Inkling-2-Mini | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- Cuantización extrema: 1,70 bpw medio con expertos a 1,5 bpw puede degradar la calidad frente al modelo base; la paridad greedy solo se declara en modo denso 24K Q6, no en el modo disperso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria independiente.
- Los parches de ROCm y del KV disperso son modificaciones no oficiales de ExLlamaV3; requieren recompilar la extensión y pueden romper con actualizaciones del motor.
- El contexto de 1M tokens depende de RAM del sistema (13,4-13,8 GiB) y de la LRU de bloques; la precisión de recuperación a esa longitud solo está respaldada por una prueba NIAH del autor.
- Sesgos conocidos y riesgos de alucinación del modelo base: no disponible en la información proporcionada.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe más allá del inglés.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El modo MTP requiere parámetros concretos (num_draft_tokens=7, sparse_draft_head=4096) y no admite hybrid_draft_tokens; una configuración incorrecta degrada la decodificación especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/This-Is-NPC/Inkling-2-Mini-EXL3-1.7bpw-8GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- ExLlamaV3 (motor de inferencia): https://github.com/turboderp-org/exllamav3
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Receta de cuantización: extras/recipe_8gb.yaml (dentro del repositorio)
- Servidor compatible OpenAI: extras/serve_inkling2_8gb.py (dentro del repositorio)
- Parche ROCm RDNA: extras/exllamav3_inkling2_rdna.patch (dentro del repositorio)
- Parche KV disperso 1M: extras/exllamav3_inkling2_1m_sparse_kv.patch y extras/sparse_cpu.py (dentro del repositorio)
