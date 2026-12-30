# ZelligeAI/SubQuad-Inkling-2-Mini-4M

## Resumen

SubQuad-Inkling-2-Mini-4M es un ajuste fino de Inkling-2-Mini (Thinking Machines) desarrollado por ZelligeAI que amplía la ventana de contexto del modelo base de 1 millón a 4 millones de tokens. El modelo mantiene la arquitectura de 24 capas del original, de las cuales 20 usan atención de ventana deslizante fija de 1.024 tokens y solo 4 capas son de atención global; el ajuste de pesos a 4M se aplica únicamente sobre esas 4 capas globales mediante 10 proyecciones LoRA (794.624 parámetros, rango 16) fusionadas en BF16.

La innovación principal es un plugin de atención dispersa para vLLM (`subq_s2_plugin`, Python puro, compatible con CUDA y ROCm sin fork de vLLM) que incorpora un indexador destilado de 2,13 millones de parámetros y un árbol semántico causal de dos niveles. Este mecanismo sustituye las lecturas densas de largo alcance en las capas globales, manteniendo el prefill casi plano en torno a 3.880 tokens/s hasta 3,93M tokens en una AMD MI325X. El modelo está pensado para agentes de código y recuperación multi-salto sobre contextos extremadamente largos, y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 24 capas: 20 de atención de ventana deslizante (1.024 tokens) y 4 de atención global; plugin de atención dispersa con indexador destilado y árbol semántico causal de dos niveles |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.000.000 tokens (4x respecto al base de 1M) |
| Tipos de cuantizacion | 8-bit (modelopt); GGUFs disponibles en repositorio separado; cuantización KV opcional int8 o wht_int4 con BasinKV |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado); GGUF en ZelligeAI/SubQuad-Inkling-2-Mini-4M-GGUF |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini (commit `5703cc20`) y conserva su disposición de capas: 20 capas con ventana deslizante fija de 1.024 tokens y 4 capas de atención global. La actualización de pesos para 4M consiste en 10 proyecciones globales en BF16 entrenadas con LoRA de rango 16 (794.624 parámetros) y fusionadas en FP32 a BF16. Las capas de ventana deslizante, los expertos cuantizados, los pesos de visión y la cabeza draft DSpark no se modifican.

La atención dispersa se implementa mediante un indexador destilado de 2,13 millones de parámetros (`distilled_indexer_s2_v2.pt`) junto con un árbol semántico causal de dos niveles que reemplaza las lecturas densas de largo alcance en las cuatro capas globales. El plugin `subq_s2_plugin` se instala como paquete estándar de `vllm.general_plugins` sin necesidad de fork ni compilación C++. Se ofrece además un modo de offload de KV a RAM del host con BasinKV v0.2.1, con cuantización opcional int8 o `wht_int4`, y una alternativa de atención global densa sin plugin. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de hasta 4 millones de tokens.
- Recuperación multi-salto sobre contextos largos: 6/7 tareas de formato libre superadas a 3,93M tokens con atención dispersa, incluida una cadena de 3 saltos a 3,65M tokens.
- Uso de herramientas nativo (tool calling) en dos turnos dentro de contextos cercanos a 4M.
- Agentes de código: reducción del 48% en turnos de corrección de dialectos SQLGlot (182 frente a 352) sin compactaciones en tres ejecuciones multi-repositorio.
- Modo de razonamiento con parser específico (`--reasoning-parser inkling`) y parser de tool calls (`--tool-call-parser inkling`) en vLLM.
- Capacidades de visión heredadas del modelo base (los pesos de visión no se modifican), aunque la model card no detalla su funcionamiento.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Agentes de código sobre repositorios extensos: el modelo puede mantener en contexto varios repositorios completos (millones de tokens de Python) y resolver tareas de edición multi-archivo con menos turnos de corrección, gracias a la ventana de 4M y al soporte de tool calling.
- Recuperación documental multi-salto: con el indexador disperso y el árbol semántico, se pueden encadenar consultas sobre corpus de varios millones de tokens (por ejemplo, auditoría legal o análisis de logs) sin compactar el contexto.
- Atención al cliente con historial extenso: la ventana de 4M permite conservar conversaciones e historiales de tickets completos, reduciendo la pérdida de información en diálogos de larga duración.
- Análisis de código en pipelines de CI/CD: integrado vía vLLM con tool calling, puede revisar diffs y ejecutar comprobaciones sobre el contexto acumulado de un proyecto.
- Auditoría y verificación de archivos estructurados: en modo denso, el modelo igualó 26/26 campos JSON exactos a través de 3,71M tokens, útil para validación de archivos de configuración o registros.
- Asistentes de investigación sobre literatura técnica: permite cargar varios papers o documentación completa (millones de tokens) y responder preguntas con referencias cruzadas.
- Despliegue en infraestructura mixta NVIDIA/AMD: el plugin funciona en CUDA y ROCm, lo que facilita servir el modelo en clústeres con H200 o MI325X sin reescribir el stack.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| Prefill a 3,93M tokens | 3.880 tokens/s | Una MI325X, atención dispersa |
| Prefill con routing adaptativo | 2.913 tokens/s | Una MI325X, 3,93M tokens |
| Tareas de formato libre a 3,93M | 6/7 superadas | Atención dispersa |
| Recuperación exacta JSON | 26/26 campos | Modo denso, 3,71M tokens de Python |
| Turnos de corrección SQLGlot | 182 (frente a 352 del base con compactación) | Tres ejecuciones multi-repositorio, 0 compactaciones |
| Tests superados en coding | 38/66 (frente a 49/66 con compactación) | Tres ejecuciones multi-repositorio |
| Needle a 1,06M tokens | 3.439 tokens/s, 40,8 GiB VRAM pico | H100 80 GB con BasinKV, 22,1 GiB RAM host |
| Smoke test vLLM | Hasta 167,9K tokens (H200) y 115,7K (MI325X) | Modo eager, GPU-resident |

## Requisitos de hardware

- VRAM para ventana completa de 4M sin offload: al menos 122 GiB de caché KV, lo que exige GPU de clase 256 GB.
- Con BasinKV (offload de KV a RAM del host): un servidor configurado a 4M arranca en 25,6 GiB de VRAM en una H100 de 80 GB (con `GPU_MEMORY_UTILIZATION=0.33`, `MAX_NUM_SEQS=1`, `MAX_NUM_BATCHED_TOKENS=2048`).
- GPU recomendadas: H200 (141 GB) con `--max-model-len 2000000` para contexto de 2M sin offload; MI325X para pruebas con ROCm; H100 de 80 GB con BasinKV para contextos de ~1M.
- No cabe en GPU de consumo (RTX 4090, etc.) para contextos de millones de tokens; el repositorio pesa 20,2 GB, por lo que la carga de pesos sí es viable en GPUs de 24 GB en cuantización, pero la ventana completa no.
- Opciones de despliegue: vLLM con el plugin `subq_s2_plugin` (CUDA y ROCm), vLLM en modo denso sin plugin, llama.cpp mediante los GGUFs del repositorio separado, y BasinKV para offload de KV.
- Throughput y latencia: prefill de 3.880 tokens/s a 3,93M en MI325X; 3.439 tokens/s en needle de 1,06M en H100 con BasinKV. No se publican cifras de decodificación.

## Comparativa con modelos similares

| Modelo | Contexto | Licencia | Notas |
|---|---|---|---|
| SubQuad-Inkling-2-Mini-4M | 4M | Apache-2.0 | Finetune de Inkling-2-Mini con plugin de atención dispersa |
| thinkingmachines/Inkling-2-Mini | 1M | Apache-2.0 (según base) | Modelo base; sin extensión a 4M ni plugin disperso |
| Modelos de contexto largo de la competencia | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se han publicado en la información disponible comparativas directas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Idioma: solo inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- La ventana cubre tanto el prompt como la finalización; hay que reservar margen en `max_tokens` para las trazas de razonamiento.
- En modo denso sin plugin, la ventana completa de 4M requiere al menos 122 GiB de KV cache, lo que limita el despliegue a GPUs de 256 GB.
- En las pruebas de coding, la compactación del modelo base superó más tests (49/66 frente a 38/66), aunque con más turnos y resets; el ajuste no es superior en todas las métricas.
- Los benchmarks de atención dispersa se midieron en configuraciones concretas (MI325X, H200, H100 con BasinKV); el rendimiento puede variar en otro hardware.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de lenguaje, puede generar contenido incorrecto en contextos muy largos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los componentes derivados deben cumplir las condiciones de atribución correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/ZelligeAI/SubQuad-Inkling-2-Mini-4M
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUFs para llama.cpp: https://huggingface.co/ZelligeAI/SubQuad-Inkling-2-Mini-4M-GGUF
- Paper: https://zellige.ai/research/subquad-4m
- BasinKV v0.2.1: https://github.com/zellige-ai/basinkv/releases/tag/v0.2.1
- Merge receipt: https://huggingface.co/ZelligeAI/SubQuad-Inkling-2-Mini-4M/blob/main/merge_receipt.json
