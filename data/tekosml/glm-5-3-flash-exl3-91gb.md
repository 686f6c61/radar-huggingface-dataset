# tekosML/GLM-5.3-Flash-EXL3-91GB

## Resumen

GLM-5.3-Flash-EXL3-91GB es una cuantización nativa en formato EXL3 del modelo zai-org/GLM-5.3-Flash, publicada por el usuario tekosML. Se trata de una compresión de 3,36× que reduce el modelo original de 306 GiB a 91,02 GiB manteniendo la torre de visión en FP16 sin pérdida y el módulo MTP (multi-token prediction) en 3 bits. El objetivo es claro: hacer viable un modelo MoE de gran tamaño con capacidades multimodales en hardware de gama alta para consumidores y estaciones de trabajo, concretamente en una única NVIDIA DGX Spark (GB10, 128 GB de RAM unificada), aunque también funciona en configuraciones multi-GPU de 96-128 GB.

El modelo base es un transformer MoE con 45 capas de decodificador y un total de 48.821.341.790 parámetros según los metadatos del Hub. La cuantización emplea una estrategia mixta por capas (6 bits para capas densas, atención, shared_experts y lm_head; 3 bits para 10 capas MoE críticas y el MTP; 2 bits para las 32 capas MoE restantes; BF16 sin pérdida para embeddings y FP16 sin pérdida para visión), con un promedio de 2,32 bits por peso. Esto lo convierte en una pieza relevante para quien quiera desplegar un modelo multimodal de gran contexto (hasta 384K tokens) en un único nodo sin swap.

La relevancia actual radica en que demuestra que es posible ejecutar un MoE multimodal con contexto de 384K en hardware de 128 GB de memoria unificada, alcanzando velocidades de decodificación de 43-48 tok/s en media y hasta 85 tok/s en edición agéntica, con una eficiencia del 96,6% respecto al roofline físico de ancho de banda DRAM del GB10. Es, por tanto, una ficha orientada a desarrolladores que necesitan evaluar el coste real de desplegar modelos grandes en hardware compacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 45 capas de decodificador, atención, shared_experts, MTP y torre de visión |
| Parametros totales | 48.821.341.790 (modelo base); pesos cuantizados en repo de 97,8 GB |
| Parametros activos | no disponible (el modelo base es MoE, pero la model card no desglosa parámetros activos) |
| Longitud de contexto | Hasta 384K tokens (393.216 con MAX_NUM_TOKENS) |
| Tipos de cuantizacion | EXL3 mixto: 6 bits (capas densas L0-L2, atención, shared_experts, lm_head), 3 bits (10 capas MoE críticas L3-L5, L15, L18, L22, L26, L30, L43, L44 y MTP L45), 2 bits (32 capas MoE restantes), BF16 sin pérdida (embeddings), FP16 sin pérdida (torre de visión, 347 tensores); promedio 2,32 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer MoE con 45 capas de decodificador que combina capas densas (L0-L2), capas de mezcla de expertos (MoE) con shared_experts, un módulo de multi-token prediction (MTP) en la capa L45 y una torre de visión independiente. La cuantización EXL3 preserva esta estructura con precisión mixta: las capas densas, la atención, los shared_experts y el lm_head se mantienen en 6 bits (SQNR de 41,4 dB en lm_head), mientras que las capas MoE se reparten entre 3 bits (40,9 dB de SQNR medio en las 10 capas críticas) y 2 bits (37,1 dB de SQNR medio en las 32 restantes). El conjunto de las 45 capas alcanza un SQNR medio de 38,69 dB y una similitud coseno media del 99,81%, lo que indica una degradación muy contenida.

La innovación técnica más destacable no está en el entrenamiento (la model card no documenta datos de entrenamiento, número de tokens ni proceso de RLHF/DPO del modelo base), sino en el runtime de inferencia. La cuantización incluye decodificación especulativa exacta con MTP de 3 bits (k=3), un SparseHead(2048) residente en L2 de 16,8 MiB que acelera el lm_head 85,8×, drafting dinámico con umbral de confianza 0,40 y drafting adaptativo BC_SAM de hasta 15 tokens. Además, incorpora kernels CUDA específicos para GB10 (scan_body_128, gdn_ba_gemv_3x, hc_apply_partials_mr) y gestión de memoria unificada con EXL3_RECURRENT_DEVICE_POOL=1 para eliminar bloqueos síncronos DtoH durante el prefill. El resultado es una eficiencia del 96,6% respecto al roofline físico de DRAM del GB10 (76,26 ms/step frente a 73,7 ms teóricos).

## Capacidades

- Generación de texto y razonamiento de propósito general, con modo de decodificación greedy y muestreado (temperatura 1,0, top-p 0,95).
- Generación de código en producción: la model card verifica Python ejecutable (parser SSE con tests) y edición de código agéntica byte-idéntica.
- Razonamiento matemático: verificado con derivaciones exactas (por ejemplo, 17^3 + 29*14 = 5319).
- Capacidades de visión: torre de visión en FP16 sin pérdida con 347 tensores, integrada en flujos de edición de código con imagen adjunta.
- Soporte de tool calling y function calling: no documentado explícitamente en la model card, aunque el flujo agéntico de edición de código sugiere integración con herramientas.
- Razonamiento multi-paso y agentes: edición de código agéntica en dos turnos con caché de prefijo (99,91% de aciertos en el turno 2) y decodificación especulativa adaptativa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial de thinking mode: no documentada explícitamente, aunque el MTP y el drafting adaptativo sugieren un modo de razonamiento extendido.
- Recuperación de información en contexto largo: needle recall de 5/5 en 1K, 4K, 8K, 16K y 32K tokens con caché en frío.

## Casos de uso

- Edición de código agéntica en producción: el modelo alcanza 80,27 tok/s en el primer turno en frío y 85,38 tok/s en el segundo turno con caché de prefijo (768/877 tokens), generando ediciones byte-idénticas verificadas. Es adecuado para pipelines de CI/CD donde se requiere latencia baja y fidelidad exacta en la modificación de archivos.
- Generación de código Python ejecutable: con 33,61 tok/s en modo greedy y verificación de ejecución (code_exec=True), sirve para tareas de generación de parsers, tests y utilidades que deben compilar y ejecutarse sin intervención humana.
- Asistente multimodal sobre documentos técnicos: la torre de visión en FP16 sin pérdida permite adjuntar imágenes (diagramas, capturas) y combinarlas con edición de código a 81,37 tok/s, útil para soporte técnico que requiere interpretar capturas de error y proponer parches.
- Análisis de repositorios con contexto largo: con 384K tokens de contexto y 0 B de swap en un DGX Spark, el modelo puede ingerir múltiples archivos y mantener coherencia en tareas de refactorización o revisión de código a gran escala.
- Razonamiento matemático y derivaciones técnicas: con 38,29 tok/s en modo greedy y verificación exacta de resultados, es adecuado para tutoría técnica, generación de problemas resueltos o validación de cálculos en documentación.
- Atención al cliente técnica multi-turno: la caché de prefijo con 99,91% de aciertos y un TTFT de 669,6 ms en el turno 2 permite conversaciones largas con historial extenso sin penalización de latencia significativa.
- Despliegue en hardware compacto de laboratorio: al caber en una única DGX Spark (128 GB de RAM unificada) o en configuraciones multi-GPU de 96-128 GB, es viable para equipos de investigación que no disponen de clústeres de GPUs de datacenter.

## Benchmarks y rendimiento

Los datos disponibles son benchmarks de inferencia (velocidad y eficiencia), no de calidad en tareas estándar como MMLU o HumanEval. Se presentan a continuación los resultados de decodificación y prefill reportados por el autor.

| Workload (chunk=6144, k=3, adaptive=15) | Greedy (T=0, STRIDE=1) | Sampled (T=1.0, p=0.95, STRIDE=1) | Greedy (STRIDE=0, MTP puro + BC_SAM) | Sampled (STRIDE=0, MTP puro + BC_SAM) |
|---|---:|---:|---:|---:|
| Media de 4 workloads | 48,49 tok/s | 43,11 tok/s | 38,00 tok/s | 34,98 tok/s |
| Secuencia estructurada | 89,67 tok/s | 82,39 tok/s | 48,11 tok/s | 46,44 tok/s |
| Código Python de producción (parser SSE + tests) | 33,61 tok/s | 31,29 tok/s | 34,21 tok/s | 30,23 tok/s |
| Derivación matemática | 38,29 tok/s | 30,91 tok/s | 38,99 tok/s | 34,47 tok/s |
| Prosa técnica | 32,39 tok/s | 27,87 tok/s | 30,71 tok/s | 28,80 tok/s |
| Edición de código agéntica, turno 1 (frío, 408t) | 80,27 tok/s | — | — | — |
| Edición de código agéntica, turno 2 (768/877 en caché) | 85,38 tok/s | — | — | — |
| Visión + edición de código agéntica (408t) | 81,37 tok/s | — | — | — |

| max_chunk_size | Prefill frío 8K | Prefill frío 32K | Scratch sobre base (92,30 GiB) | Uso recomendado |
|---:|---:|---:|---|---|
| 4096 | 787,7 tok/s | 851,8 tok/s | 1,87 GiB | Máximo margen de memoria |
| 6144 (por defecto 384K) | 800,2 tok/s | 870,8 tok/s | 2,53 GiB | Producción 384K (97% de la velocidad de 8192) |
| 8192 | 833,4 tok/s | 898,3 tok/s | 3,17 GiB | Prefill máximo (≤256K de contexto) |

Otros datos medidos: needle recall 5/5 (1K, 4K, 8K, 16K, 32K con caché en frío), TTFT de 669,6 ms en turno 2 con caché de 16K (99,91% de aciertos de prefijo), tiempo de carga de 36,5 s, huella de memoria a 384K de 98,73 GiB de asignación CUDA estable sin swap, y throughput agregado multi-agente de 40,18 tok/s (bsz=2) y 54,17 tok/s (bsz=4) con draft_max_rows=16.

## Requisitos de hardware

- VRAM estimada para inferencia: 91,02 GiB de pesos más overhead de contexto. A 384K de contexto, la huella estable es de 98,73 GiB de asignación CUDA, con límites de memoria de 108 GB (MemoryHigh) y 112 GB (MemoryMax) y 0 B de swap.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 128 GB de RAM unificada) verificada como plataforma principal; cualquier configuración multi-GPU de 96-128 GB es compatible según la model card.
- Cabe en GPU de consumo: no en GPUs de consumo convencionales (RTX 4090 con 24 GB, RTX 5090 con 32 GB), ya que requiere al menos 96 GB de memoria agregada. Es viable en estaciones de trabajo con memoria unificada grande o multi-GPU.
- Opciones de despliegue: ExLlamaV3 1.7.0 con parches de kernel para GB10; vllm-exl3 >= 0.3.2 mediante su adaptador de stream sin edición de pesos. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput estimados: decodificación media de 43,11-48,49 tok/s (STRIDE=1) y 34,98-38,00 tok/s (STRIDE=0); prefill frío de 870,8-898,3 tok/s a 32K; TTFT de 669,6 ms en turno 2 con caché; eficiencia del 96,6% del roofline de DRAM del GB10.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) ni de comparativas directas con otros modelos en la información proporcionada. La model card únicamente compara el rendimiento de esta cuantización con la versión stock de ExLlamaV3, indicando una mejora del 52,4% (STRIDE=1) y del 19,5% (STRIDE=0) en la media de decodificación de 4 workloads.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-EXL3-91GB | 48.821.341.790 (total) | 384K | MIT | Hugging Face (tekosML) | Cuantización EXL3 mixta 2/3/6 bits, visión FP16 sin pérdida |
| zai-org/GLM-5.3-Flash (base) | 48.821.341.790 (total) | no disponible | no disponible | Hugging Face (zai-org) | Modelo original sin cuantizar, 306 GiB |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización; se desconoce el impacto de la cuantización mixta en sesgos de género, etnia o idioma.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible; la cuantización a 2 bits en 32 capas MoE puede incrementar la degradación en tareas de razonamiento profundo, aunque el SQNR medio de 37,1 dB sugiere una pérdida contenida.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe sin evaluación previa.
- Restricciones de licencia: licencia MIT, lo que permite uso comercial, modificación y redistribución con atribución; sin embargo, la licencia del modelo base zai-org/GLM-5.3-Flash no se detalla en la información proporcionada y podría imponer condiciones adicionales.
- La cuantización está optimizada para ExLlamaV3 1.7.0 con parches específicos para GB10; el rendimiento en otras GPUs o con versiones anteriores de ExLlamaV3 puede degradarse significativamente.
- El soporte de tool calling y function calling no está documentado explícitamente; los flujos agénticos verificados se limitan a edición de código con caché de prefijo.
- La ventana de 384K requiere configuración cuidadosa de max_chunk_size (6144 recomendado) y límites de memoria del sistema (MemoryHigh=108G, MemoryMax=112G); una configuración incorrecta puede provocar OOM o swap.
- El modelo base tiene 48.821.341.790 parámetros totales, pero no se especifican parámetros activos ni el número de expertos, lo que limita la comparación con otros MoE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tekosML/GLM-5.3-Flash-EXL3-91GB
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Librería ExLlamaV3: no disponible en la información proporcionada
- Adaptador vllm-exl3: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
