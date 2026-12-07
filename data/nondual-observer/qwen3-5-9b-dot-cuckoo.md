# Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo

## Resumen

Cuckoo v1 es una compilación cuantizada a 4 bits del modelo Qwen3.5-9B, desarrollada por Igor M. Zhuk bajo el seudónimo Nondual-Observer. Se trata de una cuantización sin datos de calibración (data-free) que reduce el peso del modelo a 4,45 GB, aproximadamente el 27 % del tamaño original en 16 bits, manteniendo las capas de normalización y las puertas de memoria recurrente en FP32. El modelo base es un transformer de 8,95B parámetros con una ventana de contexto nativa de 262K tokens.

La propuesta diferencial de Cuckoo v1 no es solo la compresión, sino la denominada "edición esférica de pesos" (spherical weight editing) aplicada mediante 114 rotaciones que preservan la norma en las capas 28 a 31. Según el autor, estas rotaciones reparan el cierre de razonamiento sin reentrenamiento, lo que permite un único perfil de decodificación (temperatura 0,6, presence penalty 0,75, top-p 0,95, top-k 20) válido tanto para código como para matemáticas e instrucciones. Esto contrasta con el modelo base, que requiere perfiles contradictorios según la tarea.

El modelo se distribuye con la librería propietaria `cuckoo-sph` y una licencia de investigación no comercial. Incluye un acelerador opcional de predicción multi-token (MTP) de 123 MB y declara velocidades de 46 tok/s en Apple M1 Max, que suben a 59 tok/s con MTP. Su relevancia actual radica en explorar técnicas de cuantización extrema sin calibración y en la preservación de contexto largo en entornos con recursos limitados, aunque su ecosistema y licencia limitan su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B) con Gated DeltaNet y MTP opcional; cuantización 4-bit con rotaciones esféricas en capas 28-31 |
| Parametros totales | 8,95B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262K tokens nativos (256K declarados en tags) |
| Tipos de cuantizacion | 4-bit (data-free); capas de normalización y puertas recurrentes en FP32; MTP en 123 MB adicionales |
| Idiomas soportados | Inglés, ruso, chino (según model card); árabe aparece en tags pero no en la lista de idiomas |
| Licencia | cuckoo-non-commercial-research-1.0 (uso no comercial, solo investigación) |
| Formato de pesos | No disponible (librería propietaria `cuckoo-sph`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de 8,95B parámetros con atención estándar y una ventana de contexto de 262K tokens. La innovación de Cuckoo v1 reside en la cuantización data-free a 4 bits, que no requiere textos de calibración, y en la edición de pesos mediante 114 rotaciones que preservan la norma en las capas 28 a 31. Según el autor, estas rotaciones estabilizan el "cierre de razonamiento" (evitan que el modelo entre en bucles o no cierre las etiquetas think) sin reentrenamiento ni listas de palabras prohibidas. Las capas 0 a 27 permanecen intactas.

No se detalla el volumen de tokens de entrenamiento ni la composición del dataset, ya que no hubo entrenamiento adicional: se trata de una transformación post-entrenamiento sobre los pesos del modelo base. Se menciona un acelerador MTP (Multi-Token Prediction) opcional de 123 MB que acelera la decodificación. La arquitectura subyacente incluye Gated DeltaNet (según tags), lo que sugiere un componente de atención lineal o híbrido, aunque no se especifica en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte para cadenas de pensamiento (etiquetas think) y cierre controlado de las mismas.
- Generación de código en múltiples lenguajes (evaluado con MultiPL-E en 48 tareas).
- Resolución de problemas matemáticos (GSM8K, AIME 2026).
- Razonamiento científico y de sentido común (ARC-Challenge).
- Seguimiento de instrucciones complejas (AllenAI IFBench).
- Procesamiento de contexto largo (LongBench v2 con documentos de 24K a 194K tokens).
- Capacidades multilingües limitadas a inglés, ruso y chino según la model card.
- Modo de decodificación unificado que elimina la necesidad de perfiles separados para código y matemáticas.
- No se menciona soporte explícito de tool calling, function calling ni capacidades de agente en la información proporcionada.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Investigación en cuantización extrema: el modelo sirve como banco de pruebas para estudiar el impacto de la cuantización 4-bit data-free en tareas de razonamiento, comparando los resultados con el modelo base en 16 bits.
- Evaluación de técnicas de edición de pesos: las rotaciones esféricas en capas específicas pueden replicarse o analizarse en entornos académicos para entender su efecto en el cierre de razonamiento.
- Despliegue en hardware con recursos limitados: con 4,45 GB, cabe en GPUs de consumo como RTX 3060 (12 GB) o Apple Silicon, permitiendo inferencia local de un modelo de 9B con contexto largo.
- Procesamiento de documentos extensos en investigación: su contexto de 262K tokens permite analizar artículos científicos o informes largos en inglés, ruso o chino sin fragmentación.
- Generación de código en entornos de investigación: el perfil unificado y la reducción de bucles lo hacen adecuado para experimentos de generación de código en notebooks o pipelines de investigación, aunque no para producción comercial.
- Análisis de textos legales o técnicos en ruso y chino: el soporte multilingüe limitado permite tareas de resumen o extracción en esos idiomas dentro de proyectos académicos.
- Prototipado de asistentes conversacionales con contexto largo: útil para validar ideas antes de migrar a modelos con licencia permisiva.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Las baselines se ejecutaron con perfiles oficiales de Qwen3.5-9B y herramientas externas desactivadas; Cuckoo v1 usó su perfil fijo.

| Benchmark | 16-bit (17 GB) | 4-bit | Cuckoo v1 (4,45 GB) |
|---|---|---|---|
| MultiPL-E Code (48 tareas, 8K) | 77% | 60% | 79% |
| GSM8K-200 (8K) | 89% | 89% | 94% |
| ARC-Challenge-200 (8K) | 98% | 94% | 97% |
| All 8K combined (448 tareas) | 92% | 88% | 93% |
| AIME 2026 (30 tareas, 32K) | 66% | n/a | 67% |
| AllenAI IFBench (100 paired, 32K) | 64% | n/a | 67% |

En la suite completa de 300 prompts de AllenAI IFBench, Cuckoo v1 obtiene 63% estricto y 65% laxo (frente al 65% de la tarjeta oficial en 16-bit). En LongBench v2 (100 documentos reales, 24K a 194K), 69 de 100 documentos auditados alcanzan 64% con 0 bucles y 0 cortes.

Además, se reportan tasas de corte (cutoffs) que miden trazas de razonamiento no cerradas. Para MultiPL-E Code, Cuckoo v1 logra 0% de cortes totales frente a 6,3% en 16-bit y 29% en 4-bit estándar. En GSM8K-200, la tasa es 5,0% (2,0% sano, 0% estancamiento sin respuesta, 3,0% estancamiento con respuesta). En el combinado de 8K, 2,5% total.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB para los pesos en 4-bit, más overhead de contexto. Con contexto de 262K tokens, la memoria KV puede crecer significativamente; se recomienda al menos 8-12 GB para contextos moderados.
- GPU recomendadas: Apple M1 Max (46 tok/s sin MTP, 59 tok/s con MTP según el autor), NVIDIA T4 (soportado vía Colab), RTX 3060/4090 por capacidad de VRAM.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB y Apple Silicon con 16 GB o más.
- Opciones de despliegue: la librería propietaria `cuckoo-sph` (no compatible con vLLM, llama.cpp, Ollama o TGI según la información disponible). Se ofrece un notebook de Colab para T4.
- Latencia y throughput: 46 tok/s en Apple M1 Max en single-stream, 59 tok/s con MTP. No se proporcionan datos para GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento destacado |
|---|---|---|---|---|---|
| Cuckoo v1 (Qwen3.5-9B-DOT-Cuckoo) | 8,95B | 262K | No comercial (investigación) | Propietario `cuckoo-sph` | 79% MultiPL-E, 94% GSM8K-200, 93% combinado 8K |
| Qwen3.5-9B (16-bit) | 8,95B | 262K | Apache-2.0 | Safetensors | 77% MultiPL-E, 89% GSM8K-200, 92% combinado 8K |
| Cuantización 4-bit estándar de Qwen3.5-9B | 8,95B | 262K | Apache-2.0 (hereda) | GGUF/AWQ (típico) | 60% MultiPL-E, 89% GSM8K-200, 88% combinado 8K |

No se dispone de datos de otros modelos comparables de la misma categoría (9B con contexto >200K) en la información proporcionada. La comparativa se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: `cuckoo-non-commercial-research-1.0` impide uso comercial sin permiso explícito; el modelo base Qwen3.5-9B es Apache-2.0, pero la transformación y distribución de Cuckoo v1 cambia la licencia.
- Ecosistema cerrado: requiere la librería `cuckoo-sph`, no compatible con herramientas estándar como llama.cpp, vLLM u Ollama, lo que dificulta su integración en producción.
- Idiomas limitados: solo inglés, ruso y chino según la model card; el tag de árabe no se refleja en la lista de idiomas.
- Riesgo de alucinación: no se reportan evaluaciones de veracidad factual; como todo modelo generativo, puede inventar información, especialmente en contextos largos.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de equidad; el modelo base Qwen puede heredar sesgos de sus datos de entrenamiento.
- Contexto largo: aunque soporta 262K tokens, el rendimiento en LongBench v2 se reporta solo para 69 de 100 documentos (64% de acierto), y la actualización completa se pospone a v1.1.
- Cortes en razonamiento: aunque reducidos, persisten tasas de corte del 2,5% en el combinado de 8K y 33% en AIME 2026 (mayormente "sanos" por límite de tokens).
- Sin soporte documentado de tool calling, agentes o visión, lo que limita casos de uso avanzados.
- Verificación independiente: los benchmarks son reportados por el autor; no se han publicado evaluaciones de terceros en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- GitHub: https://github.com/Nondual-Observer/cuckoo-v1
- Colab T4: https://colab.research.google.com/github/Nondual-Observer/cuckoo-v1/blob/main/notebooks/Cuckoo_v1_Colab_T4.ipynb
- Paper 1 (EN): https://github.com/Nondual-Observer/cuckoo-v1/blob/main/article/ARTICLE_EN.md
- Paper 1 (RU): https://github.com/Nondual-Observer/cuckoo-v1/blob/main/article/ARTICLE_RU.md
- Teoría DOT Parte I: https://hexagonmath.org/abs/2612.00140v1
- Teoría DOT Parte II: https://hexagonmath.org/abs/2612.00141v1
- Repositorio DOTheory: https://github.com/Nondual-Observer/DOTheory
- DOI Zenodo Cuckoo v1: https://doi.org/10.5281/zenodo.24706353
- DOI Zenodo DOTheory: https://doi.org/10.5281/zenodo.23481643
- DOI SGNE-CC v1: https://doi.org/10.5281/zenodo.24235218
- DOI SGNE-CC v2: https://doi.org/10.5281/zenodo.24398165
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
