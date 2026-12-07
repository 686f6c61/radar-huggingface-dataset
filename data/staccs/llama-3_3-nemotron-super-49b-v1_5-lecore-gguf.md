# staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino una cuantización GGUF del modelo `nvidia/Llama-3_3-Nemotron-Super-49B-v1_5` de NVIDIA, publicada por el usuario `staccs`. El modelo base es un transformer denso de aproximadamente 49.870 millones de parámetros (49,87 B), derivado a su vez de Llama-3.3-70B-Instruct mediante poda y destilación NAS (Neural Architecture Search) por parte de NVIDIA. La aportación de este repositorio es doble: por un lado, builds GGUF estándar para llama.cpp, Ollama y LM Studio; por otro, una cuantización propietaria denominada `lecore-mix` que asigna a cada tensor un ancho de bits distinto (Q2_K, Q3_K, Q4_K, Q8_0) según una medición de daño KL.

La relevancia práctica reside en que permite ejecutar un modelo de casi 50 B en hardware de consumo: el fichero `lecore-mix` ocupa 19,72 GB y requiere unos 25 GiB de RAM/VRAM, frente a los 30,22 GB y 38 GiB del Q4_K_M convencional. Esto lo hace viable en equipos con 32 GB de memoria unificada (por ejemplo, Mac con Apple Silicon) o en GPUs consumer con 24 GB de VRAM mediante offloading parcial.

Conviene subrayar que el autor declara explícitamente que solo se ha realizado cuantización, sin reentrenamiento ni modificación de los pesos base. El modelo conserva el modo de razonamiento de la familia Nemotron y una ventana de contexto nativa de 131.072 tokens (configurable a la baja, como los 65.536 tokens que sugiere la model card en el ejemplo de `llama-server`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.3, poda NAS de NVIDIA), con soporte `nemotron-nas` |
| Parametros totales | 49.867.145.280 (49,87 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens nativos en el modelo base; el ejemplo de la model card arranca con 65.536 (`-c 65536`) |
| Tipos de cuantizacion | `lecore-mix` (mezcla por tensor: Q2_K, Q3_K, Q4_K, Q8_0), `Q4_K_M` estándar |
| Idiomas soportados | Inglés (`en`) según la model card |
| Licencia | `other`: NVIDIA Open Model License + Llama 3.3 Community License Agreement |
| Formato de pesos | GGUF (llama.cpp); existe export MLX en repo hermano |
| Tamano del repo | 53,0 GB |
| Descargas / likes | 398 / 0 |
| Ficheros publicados | `lecore-mix` (19,72 GB, 18,37 GiB) y `Q4_K_M` (30,22 GB, 28,14 GiB) |
| Fecha de creacion / actualizacion | 2026-10-15 / 2026-12-06 |

## Arquitectura y entrenamiento

El modelo base `nvidia/Llama-3_3-Nemotron-Super-49B-v1_5` es un transformer denso decoder-only obtenido por NVIDIA mediante búsqueda de arquitectura neuronal (NAS) sobre Llama-3.3-70B-Instruct: se podan bloques y cabezas para reducir el cómputo manteniendo el rendimiento, lo que explica que un modelo de 49,87 B herede el comportamiento conversacional del 70B original. La familia Nemotron incorpora un modo de razonamiento híbrido (etiquetas think para el razonamiento explícito) y está afinada para instrucciones y diálogo. Los detalles concretos de composición del dataset de entrenamiento, número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada.

Sobre este repositorio, el autor no ha entrenado nada: ha aplicado cuantización GGUF con los K-quants de llama.cpp partiendo de los pesos bf16 originales. La innovación técnica es la asignación `lecore-mix`, que mide el daño KL por tensor y elige el ancho de bits correspondiente (2→Q2_K, 3→Q3_K, 4→Q4_K, 8→Q8_0); embeddings y capa de salida siguen la asignación del export MLX. El autor advierte que algunos tensores no tienen anchos múltiplos de 256, por lo que llama.cpp puede caer a un tipo compatible, y que los números resultantes son cercanos pero no idénticos a los del export MLX. La model card menciona además circuitos "Qwencoin" y "Leanify/1" embebidos en los pesos, un añadido del publicador ajeno al modelo original.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, heredada de Llama-3.3-70B-Instruct.
- Razonamiento explícito mediante etiquetas think (modo de razonamiento de la familia Nemotron).
- Instrucciones y diálogo: el modelo base está afinado para seguir instrucciones.
- Razonamiento matemático y de sentido común (evaluado con MMLU y GSM8K en la model card).
- Ejecución local en CPU/GPU mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints OpenAI `/v1` a través de `llama-server` y del runner `qwencoin`.
- Capacidades de tool calling, function calling, agentes y multilingüismo: no disponibles en la información proporcionada (la model card solo declara inglés y no detalla soporte de herramientas).

## Casos de uso

- Asistente conversacional local en inglés: desplegado con Ollama o LM Studio, el modelo gestiona conversaciones multi-turno en una estación de trabajo con 32 GB de RAM usando el fichero `lecore-mix` (25 GiB mínimos), sin depender de la nube.
- Razonamiento asistido con trazas explícitas: en tareas de análisis o depuración, el modo de razonamiento con etiquetas think permite al modelo exponer pasos intermedios antes de la respuesta final, útil para revisión humana.
- Evaluación de calidad de cuantizaciones: el par `lecore-mix` / `Q4_K_M` sirve como banco de pruebas para comparar el impacto de esquemas de cuantización por tensor frente a K-quants uniformes en un modelo de 49,87 B.
- Prototipado en Mac con Apple Silicon: con 36 GB de memoria unificada, el autor indica que `lecore-mix` es el fichero que encaja; permite probar un modelo de casi 50 B en un portátil sin GPU dedicada.
- Generación de texto por lotes en CPU: mediante `llama-cli` o `llama-server` con offloading parcial, adecuado para tareas de resumen o clasificación donde la latencia no es crítica y se prioriza el coste.
- Servicio interno con API compatible OpenAI: `llama-server` expone `/v1`, de modo que el modelo se puede integrar en aplicaciones existentes que ya consumen la API de OpenAI sin cambiar el código cliente.
- Investigación sobre cuantización adaptativa: la asignación por tensor medida con KL permite estudiar qué capas toleran 2 bits y cuáles requieren 8, un caso de estudio reproducible con los scripts del ecosistema del autor.

## Benchmarks y rendimiento

La model card solo publica un resultado parcial, medido con lm-eval-harness 0.4.9 sobre los pesos enviados dequantizados a bf16 en GPU, con subconjuntos (primeras 10 preguntas de cada una de las 57 materias de MMLU y primeros 100 problemas de GSM8K), por lo que el propio autor advierte de un ruido de muestreo de ±2–4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 72,1 % | – | – |
| Q4_K_M estándar | no disponible | no disponible | no disponible |
| Modelo base bf16 | no disponible | no disponible | no disponible |

No se han publicado resultados de GSM8K ni comparaciones con el modelo base o con otras cuantizaciones en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima según la model card: 25 GiB+ para `lecore-mix` (18,37 GiB de fichero) y 38 GiB+ para `Q4_K_M` (28,14 GiB de fichero).
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, un modelo de 49,87 B en Q4 requiere GPUs de 48 GB o más (A6000, L40S, A100 80 GB) para residir completo en VRAM; en GPUs consumer de 24 GB (RTX 3090/4090) solo cabe con offloading parcial a RAM del sistema.
- Cabe en consumer GPU: no de forma completa en 24 GB; sí en equipos con memoria unificada de 32–36 GB (Mac con Apple Silicon), donde el autor confirma que `lecore-mix` encaja en un Mac de 36 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (con `Modelfile` o `ollama run hf.co/...`), LM Studio, y el runner propietario `qwencoin` (`uvx qwencoin run`). El repo hermano MLX cubre Apple Silicon con mlx-lm.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo (lecore-mix) | 49,87 B | 131.072 nativos; 65.536 en el ejemplo | NVIDIA Open Model + Llama 3.3 Community | GGUF | Cuantización por tensor; 18,37 GiB |
| `nvidia/Llama-3_3-Nemotron-Super-49B-v1_5` (base) | 49,87 B | 131.072 | NVIDIA Open Model + Llama 3.3 Community | safetensors bf16 | Referencia de calidad; requiere ~100 GB |
| `staccs/...-lecore-mlx` (repo hermano) | 49,87 B | 131.072 | idem | MLX | 19,51 GB; contiene las perplejidades medidas |
| Llama-3.3-70B-Instruct (origen) | 70 B | 128.000 | Llama 3.3 Community | safetensors, GGUF | Mayor tamaño y coste; misma familia |

No se dispone de comparaciones de rendimiento con otras cuantizaciones del mismo modelo ni con alternativas de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano no está verificado y probablemente sea inferior.
- La cuantización `lecore-mix` usa anchos de 2 bits en algunos tensores, lo que puede degradar tareas sensibles (matemáticas, código) más que un Q4_K_M uniforme; el autor no publica GSM8K para este fichero.
- El benchmark de MMLU se ejecutó sobre subconjuntos (10 preguntas por materia), con ruido declarado de ±2–4 puntos; no debe tomarse como cifra definitiva.
- Licencia doble: NVIDIA Open Model License más Llama 3.3 Community License Agreement. El uso comercial está sujeto a ambas, incluida la cláusula de "Built with Llama" y los requisitos de la licencia de Meta; conviene revisarlas antes de desplegar en producción.
- El repositorio incluye elementos ajenos al modelo (circuitos Qwencoin, Leanify/1, enlaces a servicios de terceros como aichat.fyi); son añadidos del publicador y no forman parte del modelo de NVIDIA. Tratarlos con cautela.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación específica publicada para esta cuantización.
- El modelo base requiere soporte `nemotron-nas` en mlx-lm para el export MLX; en llama.cpp funciona como un transformer estándar, pero la poda NAS puede afectar al comportamiento en tareas de contexto muy largo.
- El ejemplo de la model card arranca con 65.536 tokens de contexto, la mitad del máximo nativo; usar los 131.072 completos incrementa mucho el consumo de KV cache.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF
- Modelo base: https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5
- Export MLX hermano: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx
- Repo de puertas HRR: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-hrr
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Licencia Llama 3.3: https://www.llama.com/llama3_3/license/
- Chat web del publicador: https://aichat.fyi/?model=staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF
- Colección Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Kernel Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
- Inspector de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Código fuente: https://github.com/staccdotsol/qwencoin
