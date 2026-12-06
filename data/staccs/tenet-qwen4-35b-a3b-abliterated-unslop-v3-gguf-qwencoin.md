# staccs/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin es una cuantización GGUF en formato llama.cpp de un ajuste fino quirúrgico del modelo base Qwen/Qwen4-35B-A3B. Lo publica el autor independiente staccs (con cuantización atribuida a mr-andrey-isachenko) y aplica lo que denomina "abliteración" (eliminación de mecanismos de rechazo) junto con un proceso de "unslop" (reducción de respuestas vacías o formulaicas) sobre el modelo original. El resultado es un modelo conversacional orientado a código, uso de herramientas y flujos agénticos, con capacidades de visión (pipeline image-text-to-text).

El modelo conserva la arquitectura del Qwen4-35B-A3B: un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite inferencia relativamente económica pese al tamaño total. La ficha declara 139.264 millones de parámetros en el campo de safetensors del repositorio, un dato que no concuerda con el nombre del modelo y que debe tratarse con cautela. El repositorio ocupa 257,6 GB, coherente con una escalera completa de cuantizaciones GGUF de un modelo de este tamaño.

La relevancia de esta versión radica en su enfoque poco habitual: incorpora elementos criptográficos y de verificación formal (SHA-256, consenso QWork/1, un shard Lean 4 denominado Leanify/1) que el autor presenta como circuitos de consenso y warrants verificables dentro del flujo de inferencia. Se distribuye bajo licencia Apache 2.0, soporta inglés, chino y ruso, y está pensado para ejecutarse en Ollama, LM Studio, Jan y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 35.000 millones (nombre del modelo); el campo safetensors del repo declara 139.264 millones, dato no concordante |
| Parametros activos | 3.000 millones (MoE, segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (escalera de cuantizaciones, receta mixta CKA-protected; Q4_K_M mencionado explicitamente) |
| Idiomas soportados | Ingles, chino, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. Sobre esa base, el autor aplica un ajuste fino denominado Lancet, descrito como una intervención quirúrgica de de-rechazo (abliteración) y de-slop, es decir, eliminación de mecanismos de negativa y de respuestas formulaicas. El proceso se apoya en tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este último orientado a razonamiento SQL con refuerzo.

La cuantización no usa un pase uniforme de llama-quantize, sino una receta de precisión mixta protegida por CKA (análisis de kernel centrado), que preserva las capas más sensibles al razonamiento y al formato JSON. El autor declara que los bits base no se modifican (0 bits base modificados) y que el cargador es seguro para vLLM, SGLang y Transformers estándar. Adicionalmente, el modelo incorpora circuitos de consenso (SHA-256 y QWork/1) y un shard Lean 4 (Leanify/1) que se distribuyen como shards laterales enteros, sin pesos de verificador entrenados ni fine-tuning adicional. La model card menciona soporte de decodificación especulativa (MTP) y capacidades de visión.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático y resolución de problemas (declara resultados en MATH-500 y GSM8K).
- Generación y razonamiento sobre código, incluido SQL (dataset de RLVR específico de incidentes SQL).
- Visión e imagen-a-texto (pipeline image-text-to-text, tag vision).
- Uso de herramientas y function calling (tags tool-use, agentic).
- Flujos agénticos multi-paso (tag agentic).
- Decodificación especulativa mediante MTP para acelerar la inferencia.
- Modo de razonamiento abreviado ("terse-think") según los presets del autor.
- Comportamiento de de-rechazo (abliterated): menor tendencia a negarse a peticiones.
- Verificación formal opcional mediante shard Lean 4 y warrants derivados (Leanify/1, QWork/1).

## Casos de uso

- Asistencia conversacional multi-turno: el modelo mantiene diálogos con contexto amplio y está optimizado para respuestas directas tras el proceso de unslop, adecuado para atención al cliente o asistentes internos donde se penalizan las respuestas evasivas.
- Generación de código en producción: con soporte de tool calling y salidas JSON preservadas por la cuantización CKA, puede integrarse en pipelines de CI/CD para autocompletado, revisión y generación de parches.
- Análisis y generación de SQL: el ajuste con Tenet-Incident-SQL-RLVR lo orienta a consultas y diagnóstico de incidentes en bases de datos, útil en herramientas de observabilidad y soporte de datos.
- Agentes autónomos multi-paso: los tags agentic y tool-use permiten encadenar llamadas a herramientas y razonamiento secuencial en orquestadores de agentes.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, formularios o diagramas en flujos de digitalización.
- Razonamiento matemático asistido: con resultados declarados del 86,8 % en MATH-500, sirve para tutoría, verificación de cálculos y generación de explicaciones paso a paso.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF y ejecutarse en Ollama o LM Studio, permite prototipado sin infraestructura de GPU dedicada de gran escala.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,7856 |
| IFEval | Instruction-level Strict Accuracy | 0,8501 |
| MATH-500 | Accuracy | 0,868 |
| GSM8K | Strict Match | 0,8544 |
| GSM8K | Accuracy | 0,9492 |
| GSM8K | Flexible Extract | 0,9492 |
| GPQA Diamond | Accuracy (zero-shot) | 0,6970 |
| MMLU-Pro | Accuracy | 0,7649 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un MoE de 35.000 millones totales y 3.000 millones activos, una cuantización Q4_K_M requiere aproximadamente 20-22 GB de VRAM, aunque este cálculo no lo confirma el autor.
- GPU recomendadas: no disponibles en la información; por tamaño, una RTX 4090 (24 GB) podría alojar cuantizaciones Q4, y para cuantizaciones mayores se requerirían A100 o H100.
- Compatibilidad con GPU de consumo: probable en RTX 4090 y GPUs de 24 GB o más con cuantizaciones bajas; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF:Q4_K_M`), LM Studio, Jan, vLLM y SGLang (el autor indica compatibilidad de cargador estricto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF | 35B (MoE) | 3B | no disponible | Apache 2.0 | Ajuste de-rechazo y unslop, GGUF, vision |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | 3B | no disponible | Apache 2.0 | Modelo original sin ajuste |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteración elimina mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado sin las salvaguardas del modelo base.
- El ajuste fino y la cuantización pueden degradar el razonamiento y la coherencia respecto al modelo original; los benchmarks son declarados por el autor y no están verificados de forma independiente.
- El campo de parámetros totales del repositorio (139.264 millones) no concuerda con el nombre del modelo (35B), lo que introduce incertidumbre sobre las especificaciones reales.
- Los idiomas soportados se limitan a inglés, chino y ruso; el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada, lo que impide planificar cargas con ventanas largas.
- El repositorio ocupa 257,6 GB, por lo que la descarga completa de la escalera de cuantizaciones requiere almacenamiento considerable.
- Los componentes criptográficos y de verificación formal (QWork/1, Leanify/1) son propuestas del autor sin validación externa; no deben tratarse como garantías de corrección.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ajustado.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin
- Repositorio GGUF referenciado: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo ajustado sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Dataset: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24705758
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
