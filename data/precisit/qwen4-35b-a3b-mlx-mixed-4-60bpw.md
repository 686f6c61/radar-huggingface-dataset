# precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw

## Resumen

Qwen4-35B-A3B-MLX-Mixed-4.60bpw es una cuantización mixta en MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario precisit para ejecución en Apple Silicon. El checkpoint incluye la torre de visión en BF16 sin cuantizar, los pesos de la cabeza MTP y una tabla n-gram PLE de 128 shards cuantizada de forma uniforme a 3@32, lo que permite streaming bit-exacto desde SSD NVMe. El modelo base es un MoE multimodal de Qwen con arquitectura Qwen4 (atención lineal DeltaNet, atención dispersa con indexador, bloques de hyper-connection y expertos compartidos).

La relevancia de esta ficha está en su enfoque de asignación de bits guiada por sensibilidad: en lugar de cuantizar de forma uniforme a 4 bits, aplica una asignación mixta (entre 3 y 8 bits según la unidad) derivada de una medición de sensibilidad KL-Fisher en BF16 completo. El resultado es un payload de 30,43 GiB —idéntico en tamaño a una cuantización uniforme de 4 bits— con una divergencia KL 5,17 veces menor respecto a BF16 y mejoras reportadas de +6,5 pp en GPQA-Diamond y +5,8 pp en MATH-500 L4-5. El tamaño efectivo es de 4,600 bits por parámetro sobre 56.823.261.843 parámetros del checkpoint.

El nombre "35B" proviene del modelo original; el checkpoint completo contiene 56,8B parámetros, incluyendo una tabla de embeddings n-gram de 20,5B y una torre de visión de 0,45B. El modelo requiere `mlx-vlm` con soporte para `qwen4_moe` y está pensado para Macs con 48-64 GB o más, con una opción de streaming SSD que reduce el uso de RAM a unos 20,71 GiB de carga para Macs de 32 GB con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal DeltaNet, atención dispersa con indexador, hyper-connection y expertos compartidos; incluye torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (checkpoint completo; el modelo base se denomina "35B") |
| Parametros activos | no disponible en la información proporcionada (el nombre "A3B" sugiere ~3B activos, no confirmado en la ficha) |
| Longitud de contexto | no disponible (la evaluación se realizó con teacher de 32.768 tokens; el autor menciona "long-context Mac workloads") |
| Tipos de cuantizacion | Mixta afín: 3@128 (1), 3@32 (128), 3@64 (1), 4@128 (34), 4@64 (25), 5@64 (34), 6@64 (151), 8@32 (116), 8@64 (134); tabla PLE uniforme 3@32; torre de visión, routers, gates, normas, conv1d e indexador en BF16 |
| Idiomas soportados | no disponible (la evaluación incluye inglés, sueco, código y texto reciente de 2026) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 32.670.658.400 bytes (30,43 GiB) |
| Tamano efectivo | 4,600 bits por parámetro |
| Biblioteca | mlx, mlx-vlm |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B (revisión c06f0c19d9411aba77f8d5948f69ae825c7161cb) |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo base Qwen4-35B-A3B, que emplea una arquitectura MoE multimodal con componentes híbridos: atención lineal DeltaNet, atención dispersa con indexador, bloques de hyper-connection de cuatro flujos y expertos compartidos. El checkpoint conserva en BF16 la torre de visión completa (333 tensores, 446,6M parámetros, según lo publicado por Qwen), los routers MoE y gates de expertos compartidos, los pesos de inyección de bloques hyper-connection, las proyecciones `in_proj_a`/`in_proj_b` de DeltaNet, el indexador de atención dispersa, las normas y conv1d, además de los buffers hash n-gram en I64. La cuantización mixta se aplica a 624 unidades del modelo de lenguaje.

La asignación de bits no es uniforme: se deriva de una medición de sensibilidad KL-Fisher en BF16 completo sobre los 624 tensores cuantizables, con una dispersión de sensibilidad por byte de aproximadamente 1.000 veces. El autor indica que el 4,1% de la espina de cómputo siempre activa (hyper_connection 0,61%, self_attn 0,49%, shared_expert 0,23%, lm_head 0,92%, linear_attn 1,81%) concentra el 79-85% del error de una cuantización uniforme 4@64, mientras que la tabla n-gram de 20,48B (36,9% de los pesos) es unas 1.000 veces menos sensible por byte. La asignación se realizó mediante SegKGB, un procedimiento RDO minimax multi-eje (inglés, código y matemáticas) con ponderación de margen de decisión β = 1,0 y sin suelos manuales. La tabla PLE n-gram de 128 shards se cuantiza de forma uniforme a 3@32 (9,54 GiB) y verifica streaming bit-exacto desde `ple_storage` en SSD con `max_abs_diff = 0.0`.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): el pipeline declarado procesa imágenes y texto.
- Procesamiento de imagen y vídeo: incluye el tower de visión BF16 y los ficheros de configuración del procesador de imagen/vídeo.
- Razonamiento matemático de nivel alto: los resultados reportados en MATH-500 L4-5 son del 80,0%.
- Razonamiento científico: GPQA-Diamond reportado del 73,2%.
- Generación de código: HumanEval+ forma parte de la suite de evaluación reportada.
- Tool calling / function calling: la suite incluye 12 pruebas de Tool-Call con 12/12 correctas.
- Modo de razonamiento configurable: la plantilla de chat incluye los parámetros `enable_thinking` y `reasoning_effort`.
- Multilingüe: la evaluación oficial incluye inglés y sueco.
- Streaming de embeddings n-gram desde SSD NVMe con soporte bit-exacto.
- Cabeza MTP incluida (4@64), aunque `mlx-vlm` la descarta al cargar.

## Casos de uso

- Asistente multimodal local en Mac: el checkpoint se ejecuta de forma residente en Macs de 48-64 GB y procesa imágenes y texto con la torre de visión intacta en BF16, adecuado para prototipos de visión-por-computadora sin depender de la nube.
- Razonamiento matemático en cuadernos de investigación: los 80,0% en MATH-500 L4-5 permiten usarlo como asistente de resolución de problemas de nivel avanzado en entornos locales con macOS.
- Generación de código asistida: usando `enable_thinking` y `reasoning_effort` como parámetros de la plantilla de chat, se puede ajustar el coste de razonamiento en tareas de código; la evaluación HumanEval+ forma parte de la suite reportada.
- Automatización con tool calling: las 12/12 pruebas de Tool-Call sugieren uso en agentes que invocan funciones y encadenan pasos.
- Experimentación con cuantización mixta: el repo sirve como referencia para estudiar asignación de bits por sensibilidad KL-Fisher sobre modelos MoE en MLX.
- Flujos con contexto largo en 32 GB de RAM: activando el streaming SSD-PLE, el modelo carga en unos 20,71 GiB y llega a ~22,05 GiB con 1,6k de contexto, lo que permite trabajar con contexto extendido en Macs de 32 GB.
- Evaluación funcional de cuantizaciones en Apple Silicon: permite comparar el comportamiento de `mlx-vlm` con `qwen4_moe` frente a la versión uniforme 4-bit y la BF16 de referencia.

## Benchmarks y rendimiento

La información proporcionada incluye una comparativa parcial de la suite `precisit_eval_v3` con decodificación determinista (`temperature=0.0`, `reasoning_effort="low"`, `max_tokens=2048`, `mlx 0.33.0`). La tabla se truncó en la model card; los datos disponibles son:

| Modelo | Disco (GiB) | KLD medio 32K | P99 KLD | P99.9 KLD | Top-1 | GPQA-Diamond (198) | MATH-500 L4-5 (120) | HumanEval+ (164) | Tool-Call (12) | Decode |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 105,84 | 0,00000 | 0,0000 | 0,0000 | 100,0% | 74,2% (147/198) | 79,2% (95/120) | 87,8% (144/164) | 12/12 (100%) | 53,0 tok/s |
| Qwen4-35B-A3B-MLX-4bit (uniforme 4@64) | 30,43 | 0,39077 | 3,7470 | 7,7336 | 77,96% | no disponible (truncado) | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B-MLX-Mixed-4.60bpw (esta ficha) | 30,43 (efectivo 4,600 bpw) | no disponible en la información pública | no disponible | no disponible | no disponible | 73,2% | 80,0% | no disponible | 12/12 | no disponible |

La model card afirma respecto a la cuantización uniforme 4-bit: KL respecto a BF16 5,17 veces menor, +6,5 pp en GPQA-Diamond (73,2% frente a 66,7%) y +5,8 pp en MATH-500 L4-5 (80,0% frente a 74,2%). Los valores absolutos de KLD de esta ficha no están explícitos en el fragmento disponible.

## Requisitos de hardware

- Payload en disco: 30,43 GiB, 7 shards, 32.670.658.400 bytes.
- RAM residente en carga: ~29,98 GiB, lo que recomienda Macs con 48-64 GB o más.
- Modo streaming SSD-PLE: reduce la RAM de carga a ~20,71 GiB y a ~22,05 GiB con 1,6k de contexto, apto para Macs de 32 GB en contextos largos.
- Plataforma: Apple Silicon con MLX (`mlx 0.32.5` probado; la evaluación usó `mlx 0.33.0`) y `mlx-vlm` con soporte `qwen4_moe` (probado en el commit bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1).
- Streaming SSD: requiere `ulimit -n 4096` en macOS porque 128 shards abren 384 handles mmap.
- Despliegue: `python -m mlx_vlm.generate` sobre `mlx-vlm`; el repo no declara soporte para vLLM, llama.cpp, Ollama o TGI.
- Rendimiento de decodificación de referencia en BF16: 53,0 tok/s (esta cifra puede variar según la máquina); el rendimiento de la versión cuantizada no está disponible en el fragmento proporcionado.
- No hay datos sobre GPU NVIDIA o AMD; el formato MLX está orientado a Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Mixed-4.60bpw (esta ficha) | 56,8B (checkpoint); el nombre comercial "35B" | no disponible (teacher de 32.768 tokens) | GPQA-Diamond 73,2%, MATH-500 L4-5 80,0%, Tool-Call 12/12 | Apache 2.0 | HF, MLX |
| precisit/Qwen4-35B-A3B-MLX-4bit (uniforme 4@64) | 56,8B (checkpoint) | no disponible | KLD medio 0,39077; Top-1 77,96% | Apache 2.0 | HF, MLX |
| Qwen4-35B-A3B (BF16 referencia) | 56,8B (checkpoint) | no disponible (teacher 32.768) | GPQA-Diamond 74,2%, MATH-500 L4-5 79,2%, HumanEval+ 87,8%, Tool-Call 12/12 | Apache 2.0 | HF |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo base es un MoE con 20,5B parámetros en la tabla n-gram; la cuantización uniforme de esa tabla a 3@32 asume que su sensibilidad por byte es baja, pero no se han publicado evaluaciones independientes que confirmen el impacto en contextos diferentes a los de la suite del autor.
- Los resultados de evaluación provienen del autor de la cuantización y se han realizado con un subconjunto reducido de benchmarks (GPQA-Diamond, MATH-500 L4-5, HumanEval+, Tool-Call); no hay comparación con el modelo base en más tareas.
- El bloque de benchmarks disponible está truncado: faltan los datos de esta cuantización para KLD, Top-1 y HumanEval+.
- El nombre "35B" puede inducir a error respecto al tamaño real del checkpoint (56,8B parámetros); al planificar memoria, hay que contar con el checkpoint completo.
- El modelo se distribuye para MLX/Apple Silicon; no se ofrece conversión GGUF ni soporte oficial para CUDA.
- La licencia Apache 2.0 permite uso comercial, pero la atribución y la inclusión de la nota de licencia son obligatorias.
- No se han publicado idiomas soportados ni límite de contexto oficial en la información disponible; el autor menciona un teacher de 32.768 tokens, pero no confirma la longitud de contexto máxima del modelo.
- El streaming SSD-PLE requiere copiar dos ficheros de configuración sobre `config.json` e `index.json`; un error en este paso puede romper la carga o forzar el modo residente.
- El `ulimit -n` por defecto en macOS (256) es insuficiente para abrir los 384 handles mmap de los 128 shards, lo que puede provocar errores en producción si no se ajusta a 4096.
- Riesgo de alucinación no cuantificado específicamente para esta cuantización; los LLM de razonamiento tienen errores en dominios fuera de la evaluación (ciencias, código y matemáticas).
- La cabeza MTP incluida se descarta al cargar en `mlx-vlm`, por lo que no se aprovecha en inferencia estándar.
- No hay información sobre sesgos, filtrado de contenido ni seguridad en la model card; en despliegue hay que asumir los del modelo base de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante uniforme 4-bit: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-4bit
- Visualización de asignación de bits (TensorLens): https://tensorlens.dev/precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw
- `mlx-vlm` (commit de soporte `qwen4_moe`): https://github.com/Blaizzy/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Paper o blog del autor: no disponible
- Demo: no disponible
