# xolang/xo-atlas-95b-a3b-mxfp4

## Resumen

Xo-Atlas-95B-A3B-MXFP4 es una edición cuantizada a 4 bits OCP MXFP4 de Xo-Atlas, un modelo de mezcla de expertos (MoE) derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y publicado por el proyecto xolang. El artefacto ocupa unos 53,6 GB en el repositorio y está pensado para ejecutarse en Apple Silicon de 64-96 GB de memoria unificada (M3/M4/M5 Max y Ultra) y en estaciones de trabajo Vulkan con mucha RAM o múltiples GPU.

Su rasgo diferencial es el enrutado dinámico `DTop-p` (`top_k=6`, `min_k=2`, `top_p=0.55`), que reduce los parámetros activos de aproximadamente 6,7B a unos 3,3B, junto con 312 LoRA "spine" pre-pliegues que corrigen los bucles de razonamiento de la versión base y un `mtp.safetensors` nativo de MLX para decodificación especulativa. No obstante, estas modificaciones implican una dependencia fuerte de un runtime propio: el autor indica explícitamente que `mlx-lm`, `llama.cpp`, `Ollama`, `LM Studio` y `vLLM` estándar no pueden cargar el checkpoint, que requiere `xollm`.

La relevancia de la ficha es acotada: el repositorio se publicó el 30 de diciembre de 2026 con 0 descargas y 0 likes, y los resultados de rendimiento que cita proceden de un benchmark propio del mismo autor (`atlus-h2h`), no de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre `mistral_large5`, enrutado dinámico DTop-p (`top_k=6`, `min_k=2`, `top_p=0.55`) |
| Parametros totales | 95B (según el identificador y el nombre del modelo; recuento no verificado en la model card) |
| Parametros activos | ~3,3B con DTop-p, frente a ~6,7B (`A7B`) con enrutado estándar |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit OCP MXFP4 (`gs=32`, escalas E8M0), 512/512 expertos; tensores spine calibrados a 4 bits; `lm_head` a precisión completa |
| Idiomas soportados | no disponibles |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`); archivo `LICENSE.md` no incluido en la información disponible |
| Formato de pesos | safetensors (librería indicada: `mlx`), más `mtp.safetensors` (1 capa, `K=2`) y `engram_adapter.safetensors` (24 MiB) en `engram-fp8/` |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE de la familia Mistral Large 5. Sobre esa base, Xo-Atlas introduce tres cambios de empaquetado e inferencia: (1) cuantización MXFP4 de 4 bits con bloques de 32 elementos y escalas E8M0, sin compresión a 2 bits de los expertos; (2) enrutado dinámico DTop-p que ajusta el número real de expertos activos por token mediante compactación indirecta de workgroups, reduciendo a la mitad los parámetros activos; y (3) 312 LoRA "spine" pre-plegadas y tensores spine calibrados a 4 bits que, según el autor, estabilizan el final de las etiquetas think y eliminan los bucles de auto-duda observados en la versión base.

La model card no detalla el volumen de tokens de entrenamiento original, la composición del dataset ni si hubo RLHF o DPO en la base. Sí indica una innovación de decodificación: un `mtp.safetensors` de una capa nativo de MLX con `K=2` y adaptador entrenado, citado por el autor con entre 149 y 154 tokens por segundo (172,4 de pico) en un Apple M5 Ultra de 96 GB. Se mencionan además dos requisitos de runtime: el formato de enrutado y el `mtp` exigen `xollm`, y el sistema puede ampliarse con una memoria factual condicional "Engram" servida desde NVMe (opción MX2 de 51,5 GiB o FP8 de 189 GiB) con menos de 100 MB de sobrecarga de RAM.

## Capacidades

- Generación de texto y razonamiento en el modo de razonamiento del modelo, actualmente con la terminación estabilizada mediante las LoRA spine.
- Generación de código en Python y Go, evaluada por el autor con tareas compiladas y probadas con tests unitarios, incluida concurrencia verificada con `go test -race`.
- Matemáticas y combinatoria de nivel competitivo: aritmética modular, autovalores de matrices, probabilidad condicional, teoría de la información y combinatoria.
- Recuerdo factual de "cola larga": especificaciones IETF RFC, internals del kernel de Linux (`io_uring`), astrofísica (límite Tolman-Oppenheimer-Volkoff) y tratados históricos (Paz de Westfalia).
- Razonamiento multi-paso con presupuesto de tokens limitado y guardas de repetición por parte del runtime.
- Decodificación especulativa mediante la cabeza MTP incluida (`K=2`).
- Memoria factual externa opcional (Engram) servida desde NVMe.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.
- Visión: la model card indica que la torre de visión de la versión base ha sido eliminada ("unused vision tower stripped").

## Casos de uso

- Inferencia local en Apple Silicon de alto nivel: el checkpoint está empaquetado para Macs con 64-96 GB de memoria unificada (M3/M4/M5 Max y Ultra) mediante `xollm`, con binarios `arm64` Metal incluidos y sin Python ni CUDA.
- Estaciones de trabajo Vulkan: el autor distribuye también un binario `xollm.exe` para Windows x86_64 Vulkan y documenta el despliegue en workstations de mucha RAM o múltiples GPU, útil para laboratorios que no pueden depender de NVIDIA.
- Asistente de programación con modo de razonamiento acotado: las LoRA spine reducen el tiempo de generación de 57,8 s a 22,5-23,3 s en el benchmark del autor, lo que hace viable la ejecución interactiva con presupuesto de tokens en tareas de generación de código y revisión asistida.
- Razonamiento matemático y verificación exacta: la combinación de respuesta numérica exacta y razonamiento multi-paso sirve para pipelines de problemas de combinatoria, probabilidad y álgebra lineal donde se exige verificación programática de la salida.
- Consulta de conocimiento técnico especializado: la memoria Engram opcional (descarga directa desde NVMe con menos de 100 MB de RAM) permite recuperar datos factuales de cola larga (RFC, internals del kernel, tratados históricos) sin cargar un índice completo en memoria.
- Evaluación de infraestructura de inferencia: por su dependencia de un runtime propio (`xollm`), es un caso de estudio para medir el impacto del enrutado dinámico y de la decodificación especulativa en throughput y wall-clock frente a la versión base con top-10.
- Despliegue en entornos aislados y sin dependencias: los binarios precompilados permiten ejecutar el modelo en máquinas offline sin cadena de herramientas Python ni CUDA.

## Benchmarks y rendimiento

| Configuracion | Puntuacion | Codigo | Matematicas | Datos | Tiempo | Throughput |
|---|---|---|---|---|---|---|
| Xo-Atlas-95B-A3B-MXFP4 + Engram FP8 en SSD | 15/15 | 6/6 | 5/5 | 4/4 | 22,5-23,3 s | 149,4-154,1 tok/s (172 pico) |
| Xo-Atlas-95B-A3B-MXFP4 + `xo-atlas-engram-mx2` | 14/15 | 6/6 | 4/5 | 4/4 | 23,55 s | 146,7 tok/s (163 pico) |
| NemoChonk-95B de stock (top-10, sin Engram) | 13/15 | 4/6 | 5/5 | 4/4 | 57,79 s | 143,2 tok/s |

Estos resultados proceden del benchmark `atlus-h2h` del propio autor, ejecutado en un Apple M5 Ultra de 96 GB, de forma greedy (`temperature=0.0`, `max_tokens=4096`) y con corrección programática sin LLM-as-judge: 6 tareas de código compiladas y probadas, 5 tareas de matemáticas competitivas y 4 tareas de recuerdo factual. No son comparables con MMLU, HumanEval o GSM8K; no se han publicado resultados en esos benchmarks en la información disponible.

El autor cita además, para la configuración de stock, 8.277 tokens generados y 57,8 s en total, frente a 3.476 tokens (una reducción del 58 %) y 22,5-23,3 s con Xo-Atlas; la velocidad de prefill se reporta en 1.145 tok/s para 2K en frío y 1.061 tok/s para 8K con DSA disperso.

## Requisitos de hardware

- VRAM: el repositorio ocupa 53,6 GB en disco; el autor describe el modelo como una edición de "~50 GiB" para Macs de 64-96 GB de memoria unificada. No se han publicado cifras de VRAM verificadas para GPU discretas y el recuento de parámetros está marcado como no verificado en la información disponible.
- GPU recomendadas: Apple M5 Ultra de 96 GB es el entorno de referencia del autor (y se mencionan M3/M4/M5 Max y Ultra en el rango de 64-96 GB); estaciones de trabajo Windows x86_64 con Vulkan y "high-RAM / multi-GPU".
- ¿Cabe en GPU de consumo? Para Macs de gama alta las cifras del autor indican que sí; en GPU discretas de consumo no hay datos publicados en la información disponible.
- Opciones de despliegue: únicamente `xollm` (binarios incluidos para macOS arm64 Metal y Windows x86_64 Vulkan; compilación para Linux/macOS/Windows desde el repositorio `xo-lang/llm`). El autor indica que `mlx-lm`, `llama.cpp`, `Ollama`, `LM Studio` y `vLLM` no pueden cargar el checkpoint.
- Latencia y throughput: 149,4-154,1 tok/s (172 pico) y 22,5-23,3 s de tiempo total en `atlus-h2h` sobre M5 Ultra; prefill de 1.145 tok/s (2K) y 1.061 tok/s (8K).
- Almacenamiento: se recomienda NVMe para el Engram opcional (51,5 GiB en MX2 o 189 GiB en FP8), con menos de 100 MB de RAM adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad de formato |
|---|---|---|---|---|---|
| `xolang/xo-atlas-95b-a3b-mxfp4` | 95B totales, ~3,3B activos (DTop-p) | no disponible | 15/15 en `atlus-h2h` (benchmark propio) | mistral-5-ecosystem-open-weight-license | safetensors MLX + `xollm` obligatorio |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B totales, ~7B activos (A7B) | no disponible | 13/15 en `atlus-h2h` (top-10, sin Engram) | no disponible en la información proporcionada | no disponible |
| `xolang/xo-atlas-engram-mx2` (módulo Engram) | componente auxiliar de 51,5 GiB | no disponible | 14/15 en `atlus-h2h` | no disponible en la información proporcionada | safetensors |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | no disponible | no disponible | no disponible | no disponible en la información proporcionada | safetensors (usado como fuente de shards Engram) |

No hay alternativas de la misma categoría con datos independientes disponibles para comparar; la única comparación en la información es frente a la versión base de NemoChonk.

## Limitaciones y advertencias

- Compatibilidad muy restringida: el propio autor advierte de que `mlx-lm`, `llama.cpp`, `Ollama`, `LM Studio` y `vLLM` no lo cargan. Desplegarlo obliga a adoptar `xollm`, un runtime joven y de un único proyecto.
- Recuento de parámetros no verificado: la información indica explícitamente que no se debe inferir el tamaño a partir del recuento de parámetros.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible como medición. Las tareas de "datos" del benchmark propio son de recuerdo exacto y no sustituyen a una evaluación de factualidad general.
- Idioma y contexto: los idiomas soportados y la longitud de contexto no están especificados.
- Licencia: `mistral-5-ecosystem-open-weight-license`, etiquetada como `other`. Las restricciones de uso comercial no se detallan en la información disponible; hay que revisar el `LICENSE.md` antes de un uso en producción.
- Ausencia de validación externa: 0 descargas, 0 likes, creación y última actualización el 30 de diciembre de 2026, y todos los benchmarks son del autor con un conjunto de 15 tareas. Los 15/15 no son comparables con MMLU, HumanEval ni GSM8K.
- La configuración de máxima puntuación (15/15) exige descargar dos shards de `deepseek-ai/DeepSeek-V4.1-Flash-1214` y descomprimirlos localmente en tablas `DSV1EN41` (189 GiB), lo que plantea dudas sobre condiciones de licencia y requisitos de almacenamiento muy altos.
- Eliminación de la torre de visión: no sirve para tareas multimodales con imágenes, pese a derivar de un modelo que la incorporaba.
- Dependencia de guardas del runtime: parte de la mejora reportada (finalización del razonamiento, límite de presupuesto y repeticiones) la aplica el propio `xollm` en tiempo de ejecución, no solo los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xolang/xo-atlas-95b-a3b-mxfp4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Módulo Engram MX2: https://huggingface.co/xolang/xo-atlas-engram-mx2
- Runtime y código fuente (`xollm`): https://github.com/xo-lang/llm
- Benchmark `atlus-h2h`: https://github.com/xo-lang/llm/blob/main/bench/atlus-h2h/main.xo
- Shards Engram origen: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
