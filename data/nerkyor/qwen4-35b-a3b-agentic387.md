# nerkyor/Qwen4-35B-A3B-Agentic387

## Resumen

`Qwen4-35B-A3B-Agentic387` es un ajuste posterior (post-training) del modelo multimodal `Qwen/Qwen4-35B-A3B` publicado por el usuario `nerkyor` en Hugging Face. Se trata de un modelo MoE disperso de 56.376.690.560 parámetros almacenados en el Hub, con un tronco de 40 capas, 256 expertos enrutados con top-8 y aproximadamente 3B de parámetros activos por token, más una torre de visión de 0,45B y una tabla estática PLE de 20,48B. El autor lo orienta a razonamiento científico, orquestación de herramientas y síntesis de documentos.

El modelo se distribuye en un único repositorio de 499,0 GB con seis subdirectorios de cuantización (BF16, FP8, INT8 con W8A8/W8A16, NVFP4-NInfer, GGUF con cabezal MTP especulativo integrado e imatrix, y MLX para Apple Silicon). La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

Su relevancia actual radica en el equilibrio que propone: el autor reporta 503,7 tok/s en decodificación de un solo flujo y 4.719,8 tok/s en modo batched sobre una GPU Blackwell, con 241-246 tok/s en GPU de consumo de 16-24 GB mediante llama.cpp. No obstante, el propio autor advierte de que no recomienda este MoE como modelo principal de programación intensiva, sino para razonamiento científico, RAG y agentes multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso híbrido: 40 capas con 10 bloques de (3 GDN + 1 QSA), 256 expertos enrutados top-8, tabla estática PLE en capa 2, cabezal MTP y torre de visión |
| Parametros totales | 56.376.690.560 (56,85B según la model card; 35,04B en el tronco MoE, 20,48B en la tabla PLE, 0,88B en el cabezal MTP, 0,45B en visión) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible de forma explícita en la información proporcionada; la evaluación usa 102.400 tokens de ventana |
| Tipos de cuantizacion | BF16, FP8 (dinámico y Block128), INT8 (W8A8, W8A16), NVFP4, GGUF con imatrix, MLX; formatos compressed-tensors, marlin, ninfer |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX; también NVFP4 y FP8/INT8 empaquetados |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` y aplica un post-entrenamiento en dos fases: SFT (el hito intermedio `SFT v2` con 350 muestras y 44 pasos) seguido de RLOO (reinforcement learning con leave-one-out) para obtener el checkpoint final `STEP9`. El tronco combina atención QSA (atención lineal) con recurrencia GDN (gated delta network) en 30 de las 40 capas, sin capas de atención completa, lo que reduce el coste de memoria KV y habilita decodificación de alta velocidad. La tabla PLE de capa 2 actúa como memoria estática de n-gramas con 20,48B de parámetros que no se activan por token, de ahí la brecha entre parámetros totales y activos.

Como innovaciones destacables, el repositorio integra un cabezal MTP (multi-token prediction) de 0,88B dentro de cada archivo GGUF, activable con `--spec-type draft-mtp` sin archivo borrador externo, y soporta decodificación especulativa. También incluye una torre de visión de 0,45B para entrada image-text-to-text y proyecciones mmproj en F16/BF16 para llama.cpp. La evaluación se realizó con `reasoning_effort=xhigh`, temperatura 1,0, top_p 0,95, top_k 20 y semilla 20260519.

## Capacidades

- Generación de texto, razonamiento científico y matemático (GPQA Diamond, MMLU, AIME en la evaluación).
- Generación de código y resolución de problemas de programación (LiveCodeBench), aunque el autor no lo recomienda como modelo principal de programación intensiva.
- Capacidad multimodal de entrada: pipeline image-text-to-text con torre de visión y proyectores mmproj.
- Soporte de tool calling y orquestación de agentes multi-turno, con modo de razonamiento configurable (`reasoning_effort`).
- Razonamiento multi-paso con ventana de contexto de hasta 102.400 tokens en las evaluaciones.
- Decodificación especulativa nativa mediante cabezal MTP integrado en los GGUF.
- Capacidades multilingües limitadas a inglés y chino.
- Compatible con endpoints conversacionales (`endpoints_compatible`, `conversational`).

## Casos de uso

- Orquestación de agentes multi-turno: el modelo mantiene conversaciones largas con hasta 102.400 tokens de contexto y soporta tool calling, lo que permite encadenar llamadas a herramientas en flujos agénticos sin perder el hilo.
- RAG y síntesis documental profunda: la tabla PLE de 20,48B y el tronco MoE favorecen el recuerdo enciclopédico y científico, adecuado para responder sobre corpus extensos con citas y contexto largo.
- Razonamiento científico y matemático: los resultados reportados en GPQA Diamond (88,89%) y AIME (28/30) lo sitúan como candidato para asistencia en investigación y resolución de problemas técnicos.
- Atención al cliente automatizada: la ventana de contexto amplia y el modo conversacional permiten gestionar diálogos multi-turno con historial extenso y consultas a sistemas internos vía function calling.
- Despliegue en GPU de consumo: con cuantizaciones GGUF e imatrix, el autor reporta 241-246 tok/s en GPU de 16-24 GB, lo que lo hace viable para prototipos locales y estaciones de trabajo con llama.cpp u Ollama.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer información de capturas, gráficos o páginas escaneadas combinadas con texto.
- Servicio de alto rendimiento en servidor: con 503,7 tok/s en un flujo y 4.719,8 tok/s en batched sobre Blackwell, es adecuado para APIs con muchas peticiones concurrentes usando vLLM o SGLang.

## Benchmarks y rendimiento

Los datos provienen de la evaluación de paridad del autor (798 ítems: GPQA Diamond 198, MMLU 500, LiveCodeBench 100; protocolo `grade_v2`, contexto 102.400, generación máxima 94.208, semilla 20260519).

| Modelo / cuantización | GPQA (198) | MMLU (500) | LCB (100) | Total 798 (media macro) |
|---|---|---|---|---|
| Qwen4-35B-A3B oficial (juez legacy) | 170 (85,86%) | 425 (85,00%) | 77 (77,00%) | 672/798 (84,21%) |
| Qwen4-35B-A3B oficial (grade_v2 base) | 170 (85,86%) | 444 (88,80%) | 79 (79,00%) | 693/798 (86,84%, media 84,55%) |
| SFT v2 (hito intermedio) | 173 (87,37%) | 452 (90,40%) | 77 (77,00%) | 702/798 (87,97%) |
| Agentic387 Dynamic FP8 | 176 (88,89%) | 453 (90,60%) | 82 (82,00%) | 711/798 (89,10%, media 87,16%) |

El autor reporta además AIME 28/30 (739/828 = 89,25%) y una reducción de truncamientos por límite de generación de 94K de 11 a 6 sobre 823 ítems emparejados. La ganancia de media macro sobre la base oficial es de +2,61 puntos porcentuales. No se han publicado resultados de benchmarks adicionales fuera de los citados.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 499,0 GB; en BF16 los pesos rondan los 113 GB (56,38B parámetros), en FP8 unos 56 GB y en INT8 similar; las cuantizaciones GGUF reducen el peso según el BPW elegido, aunque el dato exacto por tier no está detallado en la información proporcionada.
- GPU recomendadas: el autor reporta 503,7 tok/s en un solo flujo y 4.719,8 tok/s en batched sobre una GPU Blackwell (SM120); para GPU de 16-24 GB reporta 241-246 tok/s con llama.cpp.
- Cabe en GPU de consumo: sí, en el rango de 16-24 GB con cuantizaciones GGUF (el autor lo valida explícitamente en esa franja).
- Opciones de despliegue: SGLang (con `--quantization fp8` y MTP1), vLLM, llama.cpp (con `--spec-type draft-mtp` y mmproj para visión), Ollama, MLX en Apple Silicon, motor NInfer para NVFP4.
- Latencia y throughput: 503,7 tok/s en un flujo y 4.719,8 tok/s en batched sobre Blackwell; 241-246 tok/s en GPU de 16-24 GB con llama.cpp. No se detalla la latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Agentic387 | 56,38B totales, ~3B activos | 102.400 en evaluación | GPQA 88,89%, MMLU 90,60%, LCB 82,00% | Apache 2.0 | Hugging Face, ModelScope |
| Qwen4-35B-A3B (base oficial) | 56,85B totales, ~3B activos | no disponible | GPQA 85,86%, MMLU 88,80%, LCB 79,00% | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Coder390 (denso, del mismo autor) | ~27B densos | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |

La comparación directa con el modelo base muestra una mejora de +3,03 pp en GPQA, +1,80 pp en MMLU y +3,00 pp en LiveCodeBench bajo el mismo protocolo. Frente a un modelo denso de 27B como Coder390, el autor indica que el MoE activa ~1/9 de los parámetros por token, por lo que recomienda el denso para programación competitiva y el MoE para razonamiento y agentes.

## Limitaciones y advertencias

- El autor advierte explícitamente de que no recomienda este MoE como modelo principal de programación intensiva o competitiva; sugiere un denso de atención completa para esa tarea.
- 30 de las 40 capas usan recurrencia GDN de estado fijo y no hay capas de atención completa, lo que puede limitar tareas que requieran recuperación exacta de información dentro del contexto.
- 20,48B de parámetros están en la tabla PLE estática y no se activan por token, por lo que la capacidad efectiva de cómputo por token es de ~3B.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- Riesgo de alucinación no cuantificado en la información proporcionada; como en todo modelo generativo, conviene validar salidas en producción.
- Sesgos conocidos no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio de 499,0 GB requiere planificación de almacenamiento y ancho de banda; las cuantizaciones específicas por tier no están detalladas.
- El modelo está marcado como `base_model:quantized`, lo que implica que algunas cuantizaciones pueden no haber sido evaluadas de forma independiente (la propia model card indica que BF16 puro no se probó por separado).

## Enlaces

- Hugging Face: https://huggingface.co/nerkyor/Qwen4-35B-A3B-Agentic387
- ModelScope: https://modelscope.cn/models/Merkyor/Qwen4-35B-A3B-Agentic387
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo denso comparado por el autor: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
