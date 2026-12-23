# yyrgzn/Swift-Qwen4-35B-A3B-FP8-ninfer-v3

## Resumen

Swift-Qwen4-35B-A3B-FP8-ninfer-v3 es un artefacto de inferencia en formato `.ninfer` v3 para el motor NInfer, generado por el usuario yyrgzn a partir del checkpoint BF16 de `ukisai/Swift-Qwen4-35B-A3B`, un ajuste fino de razonamiento eficiente sobre Qwen4-35B-A3B. No se trata de una conversión de un checkpoint FP8 oficial, sino de una cuantización directa BF16 a FP8 en un solo paso.

El modelo subyacente emplea una arquitectura MoE híbrida de 40 capas que alterna 3 capas de atención lineal Gated DeltaNet con 1 capa de atención dispersa, 256 expertos enrutados de ancho 512 con selección top-8 más un experto compartido, una tabla de embeddings n-gram con hash (PLE), un bloque MTP de 2B y una torre de visión. El contexto nativo alcanza 1.048.576 tokens.

Su relevancia radica en que el ajuste fino reporta mejoras notables de eficiencia: aproximadamente un 54,2% menos de tokens de razonamiento (mediana) en Terminal-Bench 2.1 con +7,0 puntos de precisión, además de +7,1 pp en LiveCodeBench, +1,3 pp en AIME 2026 y +1,2 pp en DeepSWE v1.1. El artefacto está optimizado para tensor cores sm_89 con expertos FP8 nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (3 Gated DeltaNet lineal + 1 atención dispersa), hidden size 2048, 256 expertos enrutados top-8 + 1 compartido, PLE n-gram, bloque MTP 2B, torre de visión |
| Parametros totales | 35B (denominación del modelo) |
| Parametros activos | A3B (aproximadamente 3B activos, según denominación) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP8 E4M3 con escala por fila (A8), BF16 sin cuantizar, FP32, GGUF Q8_0, Q8 con grupo 32 en FP16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (1296 objetos tensoriales, 34,84 GiB) |

## Arquitectura y entrenamiento

El modelo base es `Qwen4ExpForCausalLM` / `qwen4_moe`, con hidden size 2048 y 40 capas que repiten un patrón de 3 capas de atención lineal Gated DeltaNet seguidas de 1 capa de atención dispersa. El bloque MoE contiene 256 expertos enrutados de ancho 512 con selección top-8 más un experto compartido. Incorpora una tabla de embeddings n-gram con hash (PLE), un bloque MTP de 2B y una torre de visión. El contexto nativo es de 1.048.576 tokens.

El ajuste fino Swift de UkisAI es un refinamiento orientado a eficiencia de razonamiento sobre Qwen4-35B-A3B. El artefacto se convirtió desde el checkpoint BF16 en un solo paso (BF16 a FP8) con el conversor del fork ninfer-all, receta `qwen3_8_flash_next_q8` más el override `qw4fp8ovr.py`, en aproximadamente 45 minutos (2691,7 s) sobre CPU con Python 3.11.18 y torch 2.15.0+cpu. Las proyecciones de texto y los expertos enrutados y compartidos se almacenan como FP8 E4M3 con escala por fila y se ejecutan de forma nativa en tensor cores sm_89; el resto permanece en BF16 sin pérdida. El artefacto incluye el bloque MTP propio del ajuste fino, pero no tiene componente drafter DFlash2. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset del ajuste fino.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), con reducción reportada de tokens de razonamiento.
- Generación de código y resolución de problemas de programación (evaluado en LiveCodeBench y DeepSWE).
- Razonamiento matemático (evaluado en AIME 2026 y MATH-500).
- Capacidades de visión mediante torre de visión incluida en el artefacto.
- Soporte multilingüe en inglés y chino.
- Decodificación especulativa mediante bloque MTP incluido.
- Soporte de tool calling y agentes: no disponible como dato explícito en la información proporcionada.

## Casos de uso

- Asistentes de programación en producción: el modelo puede integrarse en pipelines de CI/CD para revisión de código y generación de parches, aprovechando su rendimiento en LiveCodeBench y la reducción de tokens de razonamiento, que abarata el coste por consulta.
- Razonamiento matemático y analítico: adecuado para resolver problemas de competición y cálculo simbólico con modo de pensamiento, gracias a las mejoras reportadas en AIME 2026 y MATH-500.
- Agentes autónomos de terminal: su mejora en Terminal-Bench 2.1 (70,11% a ~77,12% con ~54,2% menos tokens de pensamiento) lo hace apto para tareas de automatización de shell y depuración multi-paso.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto puede analizar repositorios completos, contratos extensos o bases de conocimiento en una sola pasada.
- Atención al cliente multilingüe (inglés y chino): conversaciones multi-turno con contexto largo y modo de razonamiento controlado para respuestas consistentes.
- Análisis de imágenes con texto asociado: la torre de visión permite tareas de descripción, extracción de información y respuesta a preguntas sobre imágenes.
- Despliegue en GPUs de consumo con sm_89: los expertos FP8 nativos permiten ejecutar el modelo en tarjetas como la RTX 4090 aprovechando tensor cores FP8.

## Benchmarks y rendimiento

Datos reportados por el ajuste fino (evaluaciones del autor, logs en el repositorio de evals):

| Benchmark | Base | Swift | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1 (precisión) | 70,11% | ~77,12% | +7,0 pp |
| Terminal-Bench 2.1 (tokens de pensamiento, mediana) | — | — | ~54,2% menos |
| LiveCodeBench | — | — | +7,1 pp |
| AIME 2026 | — | — | +1,3 pp |
| DeepSWE v1.1 | — | — | +1,2 pp |
| MATH-500 (100 problemas difíciles) | 87% | 87% | 0 |
| C-Eval (60 problemas) | 93,3% | 93,3% | 0 |

La comparación MATH-500 y C-Eval corresponde al A/B entre la ruta de conversión en un paso y la ruta en dos pasos del artefacto oficial, sin diferencias de calidad.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 34,84 GiB en disco; la inferencia completa requiere al menos esa cantidad de memoria, aunque el motor soporta residencia de expertos en host/disco (PR #830).
- GPU recomendadas: tensor cores sm_89 (RTX 4090, L40S) para ejecución nativa FP8; también compatible con A100 y H100 mediante las rutas de respaldo a16/int8 (PR #827).
- GPU de consumo: cabe en RTX 4090 solo con residencia parcial de expertos en host o disco; no cabe completa en VRAM de 24 GB.
- Despliegue: motor NInfer (formato `.ninfer` v3); no disponible para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-FP8-ninfer-v3 | 35B (A3B) | 1.048.576 | Apache-2.0 | `.ninfer` v3 | Ajuste fino con razonamiento eficiente, FP8 nativo sm_89 |
| Qwen4-35B-A3B | 35B (A3B) | 1.048.576 | Apache-2.0 | BF16 / FP8 oficial | Modelo base sin ajuste de eficiencia |
| ukisai/Swift-Qwen4-35B-A3B | 35B (A3B) | 1.048.576 | Apache-2.0 (gated) | BF16 | Checkpoint fuente del ajuste fino |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está atado al motor NInfer (`.ninfer` v3); no es directamente utilizable en otros runtimes sin conversión.
- La tabla PLE n-gram no forma parte del artefacto y debe aportarse en tiempo de ejecución.
- El artefacto no incluye componente drafter DFlash2; la decodificación especulativa depende solo del bloque MTP.
- Idiomas limitados a inglés y chino; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a modelos de razonamiento; no se han publicado evaluaciones de seguridad o sesgos.
- El modelo base es gated en Hugging Face, lo que puede condicionar la redistribución y el acceso.
- Los benchmarks reportados provienen de evaluaciones del autor del ajuste fino, no de terceros independientes.
- La licencia Apache-2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base gated.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/yyrgzn/Swift-Qwen4-35B-A3B-FP8-ninfer-v3
- Modelo base del ajuste fino: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de evaluaciones: https://github.com/UkisAI/Swift-Qwen4-35B-A3B-evals
- Motor NInfer: https://github.com/iamwavecut/ninfer-all
- PR #827 (expertos FP8 nativos): https://github.com/iamwavecut/ninfer-all/pull/827
- PR #830 (residencia host/disco de expertos): https://github.com/iamwavecut/ninfer-all/pull/830
- Releases de NInfer: https://github.com/iamwavecut/ninfer-all/releases
