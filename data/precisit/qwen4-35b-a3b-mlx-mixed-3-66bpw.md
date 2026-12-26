# precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw

## Resumen

Qwen4-35B-A3B-MLX-Mixed-3.66bpw es una cuantización mixta de precisión en formato MLX del modelo Qwen/Qwen4-35B-A3B, orientada a Apple Silicon (chips de la serie M) y publicada por el usuario precisit. El checkpoint completo del modelo original ronda los 56,8 mil millones de parámetros, una cifra que incluye una tabla de embeddings n-gram de 20,5B, una torre de visión de 0,45B y la cabeza MTP; el nombre "35B-A3B" corresponde al modelo base y no al número real de parámetros del checkpoint.

El interés de esta versión radica en la asignación de bits guiada por sensibilidad: el autor mide la divergencia KL de segundo orden (KL-Fisher) frente al modelo BF16 original para cada tensor y reparte bits de forma no uniforme. Los tensores de "espina dorsal" siempre activos (hyper-connection, self_attn, shared_expert, lm_head, linear_attn) reciben 5 a 8 bits, mientras que la tabla n-gram, más fría, se cuantiza a 2 bits, reduciendo el tamaño a 24,23 GiB de disco frente a un 4-bit uniforme, con un KLD a 32K de 2,11× menor según el autor.

La ficha corresponde a una cuantización para inferencia local en equipos con 32 GB de memoria unificada, con soporte de visión mediante la torre BF16 sin cuantizar y con capacidad de descargar la tabla n-gram a SSD NVMe para liberar unos 7,2 GiB de RAM durante contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal (DeltaNet), sparse-attention indexer, hyper-connection y tabla n-gram PLE; torre de visión separada (BF16) |
| Parametros totales | 56,8B en el checkpoint (incluye 20,5B de tabla n-gram, 0,45B de torre de visión y MTP); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible en la información proporcionada (el nombre indica A3B, activos aproximados de 3B, sin desglose detallado) |
| Longitud de contexto | no disponible explícitamente; la evaluación reportada se realizó sobre una ventana de 32.768 tokens |
| Tipos de cuantizacion | MLX affine mixed-precision con distintas combinaciones: 2@128, 2@32, 3@128, 3@64, 4@128, 4@64, 5@64, 6@64, 8@32, 8@64; tabla n-gram uniforme a 2@32; torre de visión y routers en BF16 |
| Idiomas soportados | no disponible (la evaluación del autor cubre inglés, sueco y código, pero no se declara una lista oficial de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 26.015.453.016 bytes / 24,23 GiB); biblioteca mlx |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen4-35B-A3B: un transformer Mixture-of-Experts con componentes híbridos, en concreto atención lineal (DeltaNet), un indexador de atención dispersa, bloques hyper-connection de 4 flujos con pesos de inyección y expertos compartidos. El checkpoint incluye además una tabla de embeddings n-gram PLE de 20,5B de parámetros, una torre de visión de 0,45B (333 tensores) y una cabeza MTP con pesos (4@64) que `mlx-vlm` descarta al cargar.

Lo distintivo de esta versión no es el entrenamiento (heredado del modelo base, no detallado en la información proporcionada) sino el proceso de cuantización: el autor calcula la sensibilidad KL-Fisher en BF16 completo sobre los 624 tensores cuantizables del modelo de lenguaje y detecta un rango de sensibilidad de aproximadamente 1.000× por byte. Los tensores siempre activos (el 4,1% de los parámetros) acumulan el 79–85% del error de la cuantización uniforme a 4 bits, mientras que la tabla n-gram (36,9% de los pesos) presenta una sensibilidad unas 1.000× menor por byte. El algoritmo `SegKGB` (minimax RDO multi-eje sobre inglés, código y matemáticas, con ponderación por margen de decisión β = 1,0 y sin mínimos manuales) reasigna bits de acuerdo con esa medición. El resultado: 3,663 bits por parámetro efectivos sobre los 56,82B parámetros del checkpoint, con routers MoE, gates de expertos compartidos, normas, conv1d, `in_proj_a`/`in_proj_b` de DeltaNet, indexador de atención dispersa y tampones hash n-gram I64 mantenidos sin cuantizar.

## Capacidades

- Generación de texto y razonamiento en modo pensamiento: la plantilla de chat incluye soporte para `enable_thinking` y `reasoning_effort`.
- Generación de código: evaluado en HumanEval+ con 88,4% (145/164).
- Matemáticas: evaluado en MATH-500 (nivel 4–5) en la batería del autor.
- Razonamiento científico: evaluado en GPQA-Diamond con 73,2% (198 preguntas).
- Tool calling / function calling: evaluado con 12/12 llamadas correctas en la batería del autor.
- Capacidades de visión: tarea image-text-to-text con torre de visión BF16 sin cuantizar, más procesadores de imagen y vídeo incluidos en el repositorio.
- Soporte multilingüe parcial: la evaluación de calibración cubre inglés, sueco y código; no hay declaración oficial de idiomas.
- Streaming de contexto largo: soporte de PLE n-gram desde SSD NVMe con `QuantizedMMapNGramEmbedding` (verificado bit-exacto, `max_abs_diff = 0.0`).
- Configuración por defecto residente en memoria (~23,78 GiB de carga) o modo SSD-PLE (~16,64 GiB).

## Casos de uso

- Asistente multimodal local en Mac: el modelo acepta imagen y texto en una única ventana de 32K tokens, lo que permite analizar capturas, documentos escaneados o vídeo corto junto a una pregunta de seguimiento sin salir del equipo, usando la torre de visión BF16 intacta.
- Generación de código asistida en estación de trabajo Apple Silicon: con 88,4% en HumanEval+ y soporte de tool calling, puede integrarse en un flujo local de autocompletado o revisión de parches sin enviar código a la nube.
- Evaluación de razonamiento científico y matemáticas: GPQA-Diamond al 73,2% y MATH-500 nivel 4–5 lo hacen útil como evaluador local de hipótesis o resolución de problemas con `reasoning_effort` configurable para controlar el coste de tokens.
- Procesamiento de contexto largo con memoria limitada: activando el modo SSD-PLE, la tabla n-gram (7,2 GiB) se descarga a disco y la carga de RAM baja a 16,64 GiB, lo que permite contextos largos en Mac de 32 GB sin penalización verificada en los logits.
- Atención al cliente o asistencia técnica sobre documentación extensa: la ventana de 32K tokens permite incluir manuales o contratos y mantener conversaciones multi-turno con referencias cruzadas.
- Agentes de varios pasos con herramientas: el soporte de function calling verificado (12/12) y el modo pensamiento permiten encadenar búsquedas, ejecución de código o consultas a APIs locales en un flujo agéntico.
- Análisis de imagen y vídeo en entornos privados: el procesador de vídeo incluido en el repositorio permite segmentar fotogramas y describir escenas sin conectividad externa.

## Benchmarks y rendimiento

Los datos proceden de la batería `precisit_eval_v3` del autor, con decodificación codiciosa (`temperature=0.0`, `reasoning_effort="low"`, `max_tokens=2048`), `mlx 0.33.0` y comparación frente al profesor BF16 de 32.768 tokens. La tabla mostrada en la model card solo incluye la referencia BF16 y el encabezado de la siguiente fila, por lo que faltan los valores del modelo 4-bit uniforme y del propio tier mixto; únicamente se citan en el texto los resultados del tier mixto 3,66bpw.

| Modelo | Disco (GiB) | KLD medio 32K | P99 KLD | Top-1 | GPQA-Diamond (198) | MATH-500 L4–5 (120) | HumanEval+ (164) | Tool-Call (12) | Decode |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 105,84 | 0,00000 | 0,0000 | 100,0% | 74,2% (147/198) | 79,2% (95/120) | 87,8% (144/164) | 12/12 (100%) | 53,0 tok/s |
| 4-bit uniforme (precisit/Qwen4-35B-A3B-MLX-4bit) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Mixto 3,66bpw (este modelo) | 24,23 | 2,11× menor que 4-bit uniforme | no disponible | no disponible | 73,2% | no disponible | 88,4% (145/164) | no disponible | 55,6 tok/s |

Resumen de las cifras reportadas para este tier mixto en el texto de la model card: 73,2% en GPQA-Diamond (+6,5 pp frente al 4-bit uniforme, igualando al flagship de 30,43 GiB del autor), 88,4% en HumanEval+ (145/164), KLD a 32K 2,11× menor que el 4-bit uniforme y 55,6 tokens por segundo en decodificación.

## Requisitos de hardware

- RAM: 23,78 GiB en modo residente (por defecto) y 16,64 GiB en modo SSD-PLE; el autor indica que cabe en Macs de 32 GB con unos 8 GiB de margen.
- VRAM estimada: no disponible; el modelo está pensado para memoria unificada de Apple Silicon, no para GPU discretas.
- GPU recomendadas: Apple Silicon (serie M) con 32 GB o más de memoria unificada. No hay indicación de soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: sí en equipos Apple Silicon de 32 GB con `mlx-vlm` con soporte `qwen4_moe` (probado en el commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` con `mlx 0.32.5`). En GPU NVIDIA no aplica por el formato MLX.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate --model ... --image photo.jpg --prompt ... --max-tokens 512`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 55,6 tokens por segundo en decodificación según la medición del autor.
- Requisito adicional en macOS para el modo SSD-PLE: incrementar `ulimit -n` a 4096, porque 128 shards abren 384 descriptores mmap frente al valor por defecto de 256.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B en el checkpoint | 32K verificado en evaluación | GPQA 74,2%, MATH-500 79,2%, HumanEval+ 87,8%; 53,0 tok/s | apache-2.0 (la del base) | Hugging Face |
| precisit/Qwen4-35B-A3B-MLX-4bit | 56,8B (4-bit uniforme) | 32K verificado en evaluación | no disponible en la información proporcionada | apache-2.0 | Hugging Face |
| Este modelo (mixto 3,66bpw) | 56,8B (3,663 bits/parámetro) | 32K verificado en evaluación | GPQA 73,2%, HumanEval+ 88,4%; 55,6 tok/s | apache-2.0 | Hugging Face |
| Alternativas de la misma categoría fuera de la familia | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Esta cuantización está diseñada exclusivamente para MLX y Apple Silicon; no se indica compatibilidad con GPU NVIDIA ni con backends estándar como vLLM, TGI o llama.cpp.
- El checkpoint contiene los pesos MTP, pero `mlx-vlm` los descarta al cargar según la propia model card, por lo que la decodificación especulativa basada en MTP no está disponible en esta ruta.
- Requiere `mlx-vlm` en un commit concreto con soporte `qwen4_moe`; una versión sin ese soporte fallará al cargar.
- Los benchmarks provienen de la evaluación del propio autor (`precisit_eval_v3`) con decodificación codiciosa y `reasoning_effort="low"`; no hay resultados independientes ni comparativa pública con modelos similares.
- La cuantización a 2@32 de la tabla n-gram puede degradar la calidad en dominios de vocabulario raro o multilingüe no cubiertos por la evaluación (inglés, sueco y código).
- No hay lista oficial de idiomas soportados ni datos sobre sesgos; al tratarse de una cuantización del modelo base, hereda los sesgos del mismo.
- Riesgo de alucinación no cuantificado en la información proporcionada.
- El modo SSD-PLE requiere un SSD NVMe y macOS con `ulimit -n 4096`; en macOS se han abierto 384 descriptores mmap y sin ese ajuste la carga falla.
- La licencia apache-2.0 permite uso comercial y modificación, pero no se adjuntan avisos legales más allá del archivo LICENSE referenciado.
- Algunas métricas del tier mixto (MATH-500, Tool-Call, P99 KL, Top-1) no aparecen en la información disponible, aunque la tabla las incluye para el BF16 de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión 4-bit del mismo autor: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-4bit
- wiki
