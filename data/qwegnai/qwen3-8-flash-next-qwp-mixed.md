# qwegnai/Qwen3.8-Flash-Next-QWP-Mixed

## Resumen

Qwen3.8-Flash-Next-QWP-Mixed es un paquete de pesos cuantizados de forma nativa para el motor de inferencia Qwegn, un runtime escrito en Swift + Metal 4 orientado a Apple Silicon. Lo publica el usuario qwegnai sobre el modelo base Qwen/Qwen3.8-Flash-Next (commit `7ecef55a`) y no es un checkpoint estándar en safetensors, GGUF ni MLX: usa los contenedores propietarios QWP1 y QNGRAM v3, por lo que requiere Qwegn v0.57.0 o superior.

El paquete combina una cuantización mixta Tile16 con rotación Hadamard de 32 puntos (HQ4A8_G64 para las pilas MoE y HQ8A8_G64 para capas sensibles seleccionadas por análisis de sensibilidad Hessian/KL) y una tabla externa de Per-Layer Embeddings de 4-gramos cuantizada a 2 bits con codebook esférico e-means (VQ2_G32). El resultado ocupa 97,05 GiB en disco (69,92 GiB de backbone `model.qwp` más 27,13 GiB de `ngram.bin`) y cabe de forma residente en la RAM unificada de un Mac de 128 GB, algo que no ocurre con el modelo base en precisión completa.

Su relevancia práctica es la eficiencia en hardware de consumo de Apple: mantiene el 95,81 % de acuerdo top-1 con el modelo BF16 de 48 capas, reduce el KL forward un 2,80× respecto a la cuantización QAT heredada (0,01539 frente a 0,04309) y alcanza 114,2 tok/s de decodificación sostenida con 193,7 tok/s en modo predictivo DFlash 2 en un M5 Max. Es un caso de estudio sobre cuantización extrema de un MoE híbrido de 128,80 B de parámetros con contexto declarado de hasta 1M de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE de 48 capas: 12 QSA (Query-Aware Sparse Attention) + 36 GDN (Gated-DeltaNet), 512 expertos (10 enrutados + 1 compartido activos), Hyper-Connections de 4 ramas, PLE de 4-gramos, cabeza MTP-3, torre de visión |
| Parametros totales | 128,80 B (`model.qwp`, 1.527 tensores) + 320.001.536 × 160 filas N-gram PLE |
| Parametros activos | no disponible (model card indica 10 expertos enrutados + 1 compartido activos, sin porcentaje ni recuento total) |
| Longitud de contexto | Nativa 262.144 tokens; verificada hasta 1.048.576 tokens con QSA / LSA (incluye `model.qlsa`) |
| Tipos de cuantizacion | Tile16 mixta: HQ4A8_G64 (95,66 %, 4,50 bpw), HQ8A8_G64 (1,42 %, 8,50 bpw), HQ_G64/HQ_G32 (2,02 %), BF16 (0,90 %); PLE en QNGRAM v3 VQ2_G32 a 2 bits (90 B/fila) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | Contenedores nativos Qwegn: `model.qwp` (QWP1) y `ngram.bin` (QNGRAM v3); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE híbrido de 48 capas que alterna 12 capas de atención dispersa QSA con 36 capas Gated-DeltaNet (un SSM lineal con puerta). Cada capa MoE dispone de 512 expertos, de los que 10 enrutados más 1 compartido están activos por token, y el trunk usa Hyper-Connections con 4 ramas. El modelo incorpora una tabla externa de Per-Layer Embeddings de 4-gramos, una cabeza MTP (Multi-Token Prediction) de 3 pasos y una torre de visión, lo que le permite procesar imágenes además de texto.

El paquete QWP-Mixed no modifica los pesos por entrenamiento: aplica una cuantización mixta post-hoc. Todas las capas lineales de trunk y MoE usan `Tile16_IntNAX` con layout `16 × G64` y rotación Walsh-Hadamard de 32 puntos en activaciones, eliminando los tensores heredados `q4g`. Las capas críticas (las 20 capas GDN de mayor sensibilidad con `in_proj_qkvz` y `out_proj`, toda la Hyper-Connection, proyecciones del experto compartido y planos sensibles de atención) se elevan a HQ8A8_G64; embeddings, torre de visión, normalizaciones y routers quedan en BF16. La tabla PLE de 320 millones de filas se comprime con un codebook esférico de 2 bits (`e-means`, 90 B por fila). No se documenta en la información disponible ningún reentrenamiento, RLHF ni DPO adicional por parte del autor del paquete.

## Capacidades

- Generación de texto conversacional y de uso general (el modelo base está marcado con `pipeline_tag: text-generation` y la tarea conversational en los tags).
- Razonamiento de múltiples pasos y ejecución de tareas agénticas: la model card reporta 77/88 (87,5 %) en la suite agentic de `llmprobe --full`.
- Decodificación especulativa mediante la cabeza MTP-3 nativa y el paquete auxiliar DFlash 2, con hasta 7 borradores (`--mtp-drafts 7`).
- Contexto largo: recuperación de 3/3 needle-in-a-haystack en pasarela de 12K tokens y contextos verificados hasta 1M con LSA.
- Capacidad multimodal de entrada gracias a la torre de visión heredada del modelo base (puede desactivarse con `--no-load-vision` para ahorrar memoria).
- Soporte de tool calling y function calling: no disponible como dato explícito en la información proporcionada; la cifra agentic de 87,5 % sugiere comportamiento agéntico, pero no se detalla el protocolo.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de código y refactorización en local sobre Mac de 128 GB: el modelo se sirve íntegramente en GPU Metal y la decodificación especulativa DFlash 2 eleva la tasa a 178–184 tok/s en tareas de código, viable para bucles interactivos de edición sin salida a red.
- Atención al cliente con contexto largo: la ventana verificada de 1M tokens permite mantener hilos extensos de conversación y documentación de producto sin truncar, con prefill de 2.304 tok/s que amortiza la carga del historial.
- Análisis de documentos y búsqueda agéntica: los 87,5 % en la suite agentic y la recuperación perfecta en pasarela de 12K son adecuados para pipelines de lectura de expedientes o informes donde el modelo decide qué fragmento consultar.
- Prototipado de investigación sobre cuantización: al exponer una cuantización mixta con selección por sensibilidad Hessian/KL y una tabla PLE a 2 bits, sirve como referencia reproducible para estudiar el compromiso entre bpw y fidelidad frente a BF16 (KL 0,01539 frente a 0,04309).
- Despliegue privado sin conexión en estaciones Apple Silicon: el paquete se ejecuta con `qwg serve` y, en modo de bajo consumo (`--stream-ngrams`), reduce la huella en unos 28,5 GiB de RAM a costa de leer la tabla PLE desde NVMe.
- Evaluación de inferencia híbrida QSA/GDN: los modos `--kv-mode q4` y `--lsa-mode auto` permiten medir el comportamiento de atención dispersa a 65,5K tokens, donde la model card reporta 148,2 tok/s.
- Generación de código en pipelines de CI: aunque no se documenta tool calling, el modelo puede invocarse vía API local de Qwegn para tareas de resumen y generación de parches, con la cautela de validar el formato de salida.

## Benchmarks y rendimiento

Mediciones de la model card sobre Apple M5 Max (Mac17,6, 128 GB de memoria unificada, GPU de 40 núcleos, macOS 26.2+) con `--kv-mode q4 --no-stream-ngrams --mtp-backend dflash2 --mtp-drafts 7` y el paquete DFlash2-QWP_8:

| Metrica | QWP-Mixed (Tile16) | QAT-QWP_4 heredado |
|---|---|---|
| KL forward BF16 de 48 capas (13.743 tokens) | 0,01539 (2,80× menor) | 0,04309 |
| Top-1 / Top-5 frente a BF16 | 95,81 % / 99,97 % | 92,37 % / 99,90 % |
| `llmprobe --full` conformidad | 291/291 (100 %) | 291/291 (100 %) |
| `llmprobe --full` capacidad y fidelidad | 100 % strong, 36/36 | 100 % strong, 36/36 |
| `llmprobe --full` agentic | 77/88 (87,5 %) | 75/88 (85,2 %) |
| Decodificación sostenida | 114,2 tok/s (114,2 a 117,0) | 105,3 tok/s |
| Prefill (10,4K / tokens no vistos) | 2.219,7 / 2.304,0 tok/s | 2.045,2 / 2.154,2 tok/s |
| Escalado de contexto (8,2K / 16,3K / 32,9K / 65,5K) | 136,7 / 138,2 / 132,2 / 148,2 tok/s | 113,3 / 106,4 / 107,3 / 132,1 tok/s |
| DFlash 2 predictivo / novedoso | 193,7 / 89,8 tok/s (2,16×) | 161,2 / 87,1 tok/s (1,85×) |
| Servidor emparejado DFlash 2 (code / math / pred) | 178,2–184,4 / 177,1 / 239,4 tok/s | 146,3 / 154,6 / 201,9 tok/s |
| Pasarela de 3 agujas a 12K | 3/3 literal (100 %) | 3/3 literal (100 %) |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- Huella en disco: 97,05 GiB (69,92 GiB `model.qwp` + 27,13 GiB `ngram.bin`); el paquete de decodificación especulativa DFlash2-QWP_8 suma un tamaño no especificado en la información disponible.
- Memoria unificada: requiere un Mac de 128 GB para mantener residentes el backbone y la tabla PLE en la RAM de GPU Metal (100 % residente). El modo `--stream-ngrams` ahorra unos 28,5 GiB de RAM a cambio de leer la tabla PLE desde NVMe.
- GPU recomendadas: Apple M5 Max con GPU de 40 núcleos (Mac17,6) es la única configuración con mediciones publicadas. No se documentan resultados en A100, H100 ni RTX 4090: el motor Qwegn es Swift + Metal 4, exclusivo de Apple Silicon.
- Cabe en GPU de consumo: sí, en configuraciones Apple Silicon de 128 GB de memoria unificada; no hay datos de configuraciones de 64 GB ni inferiores.
- Opciones de despliegue: motor Qwegn v0.57.0+ mediante `qwg pull` y `qwg serve`; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque los formatos QWP1 y QNGRAM v3 son propietarios.
- Latencia y throughput: 114,2 tok/s de decodificación sostenida, 2.304 tok/s de prefill en tokens no vistos, 89,8 tok/s en modo novedoso y 193,7 tok/s en modo predictivo con DFlash 2 (7 borradores), todo sobre M5 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Motor | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-QWP-Mixed | 128,80 B + PLE de 320M filas | 262.144 nativo, 1.048.576 verificado | QWP1 + QNGRAM v3 | Qwegn v0.57.0+ (Apple Silicon) | Apache-2.0 |
| QAT-QWP_4 (variante heredada, HQ4_G64) | 128,80 B | Igual que el modelo base | QWP | Qwegn | Apache-2.0 |
| Qwen/Qwen3.8-Flash-Next (base) | 128,80 B | 262.144 nativo según el paquete cuantizado | safetensors (no verificado en la información disponible) | Multi-motor | Apache-2.0 |

No se dispone de datos publicados sobre alternativas de otros proveedores con el mismo tamaño o tarea en la información proporcionada; la única comparación cuantitativa disponible es frente a la variante heredada QAT-QWP_4, donde QWP-Mixed reduce el KL 2,80× y mejora el throughput en torno a un 8,5 % en decodificación sostenida.

## Limitaciones y advertencias

- El paquete solo funciona con Qwegn v0.57.0 o superior en Apple Silicon (Swift + Metal 4); no es portátil a CUDA ni a otros runtimes y no sigue los formatos estándar de la comunidad.
- La cuantización del 95,66 % de los parámetros a 4,50 bpw introduce una divergencia medible frente a BF16: 95,81 % de acuerdo top-1 implica que un 4,19 % de tokens difiere de la referencia, relevante en tareas deterministas.
- La tabla PLE en modo `--stream-ngrams` introduce dependencia de I/O de NVMe y puede degradar la latencia respecto al modo residente.
- El modo `--kv-mode q4` cuantiza la caché de clave-valor; no se detallan sus efectos sobre tareas de recuperación más allá de la pasarela de 12K.
- Riesgo de alucinación: no existe una medición explícita de tasa de alucinación en la información disponible; en un modelo cuantizado a 4 bits debe asumirse un riesgo no cuantificado en producción.
- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgo ni toxicidad.
- Idiomas soportados: no disponibles; no se especifican los idiomas del modelo base ni el impacto de la cuantización sobre contenidos no ingleses.
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial, pero sujeta a las condiciones de atribución del proyecto Qwen y a la de los pesos originales.
- Los paquetes de modelo y de decodificación especulativa son artefactos separados; usar uno sin el otro cambia el régimen de rendimiento medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-QWP-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paquete de decodificación especulativa: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-DFlash2-QWP_8
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
