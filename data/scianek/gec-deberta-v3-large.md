# scianek/gec-deberta-v3-large

## Resumen

gec-deberta-v3-large es un modelo de corrección gramatical de errores (Grammatical Error Correction, GEC) desarrollado por scianek como parte de una tesis de ingeniería en la Universidad AGH de Cracovia (Facultad de Informática), centrada en el diagnóstico automático de transferencia L1. Se trata de un etiquetador de secuencias (sequence tagger) de tipo encoder-only construido sobre microsoft/deberta-v3-large, afinado en una sola etapa sobre el corpus destilado cLANG-8 mediante la herramienta gec-tagger.

A diferencia de los enfoques generativos de GEC, el modelo no produce texto libre, sino que predice una secuencia de transformaciones de edición (un vocabulario de 5.000 operaciones: `$KEEP`, `$DELETE`, `$APPEND_*`, `$REPLACE_*` y `$TRANSFORM_*`) que se aplican sobre la frase original. Este diseño de etiquetado estilo GECToR permite una inferencia rápida y determinista, con un throughput declarado de 2.767 tokens por segundo.

El modelo cuenta con 439.040.908 parámetros, está publicado bajo licencia MIT y solo soporta inglés. Es relevante para pipelines de corrección gramatical de bajo coste computacional y para investigación en diagnóstico de errores de aprendices de inglés, donde la trazabilidad de la edición (saber qué se cambió y por qué) resulta más útil que una reescritura generativa opaca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DeBERTa-v3) con cabeza de etiquetado de secuencias para GEC |
| Parametros totales | 439.040.908 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con max_length=80) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16/fp32) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone encoder-only microsoft/deberta-v3-large, que emplea atención desenredada (disentangled attention) y un mecanismo de atención relativa, y le añade una cabeza de clasificación por token sobre un vocabulario de 5.000 transformaciones de edición. El enfoque sigue la estirpe de GECToR: en lugar de generar la frase corregida, el modelo etiqueta cada token con una operación de edición que después se aplica de forma determinista. El entrenamiento se realizó en una única etapa sobre el corpus destilado cLANG-8 (aproximadamente 2,4 millones de pares con `keep_ratio=0.1`), con un esquema de dos fases: una época en frío con `lr=1e-3` y el encoder congelado, seguida de un ajuste fino cálido con `lr=1.0e-5`, batch efectivo de 256, precisión `bf16` y `max_length=80`.

Se aplicó early stopping con paciencia 4 sobre la métrica F0.5 del split de desarrollo de BEA-2019. La innovación principal es la formulación como etiquetado de secuencias con un vocabulario de ediciones acotado, lo que evita la decodificación autoregresiva y reduce drásticamente el coste de inferencia frente a modelos generativos de GEC.

## Capacidades

- Corrección gramatical de errores en inglés mediante transformaciones de edición explícitas.
- Detección y corrección de errores de ortografía, morfología, preposiciones, artículos, tiempos verbales y orden de palabras.
- Etiquetado de secuencias con salida trazable: cada corrección corresponde a una operación identificable (`$APPEND_*`, `$REPLACE_*`, `$TRANSFORM_*`, etc.).
- Inferencia determinista y de alta velocidad (2.767 tok/s declarados), adecuada para procesamiento por lotes.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking mode).
- No dispone de capacidades de visión, audio ni generación de texto libre.
- Capacidad multilingüe limitada al inglés; no cubre otros idiomas.
- Aplicable a diagnóstico de transferencia L1 en aprendices de inglés, según el objetivo de la tesis.

## Casos de uso

- Corrección de textos de aprendices de inglés: el modelo aplica ediciones gramaticales sobre redacciones de estudiantes y permite registrar qué transformación se aplicó en cada token, lo que facilita el análisis pedagógico y el diagnóstico de errores sistemáticos por lengua materna.
- Preprocesado de corpus para entrenamiento: limpieza gramatical de grandes volúmenes de texto en inglés antes de usarlos en pipelines de datos, aprovechando el throughput de 2.767 tok/s y la naturaleza determinista del etiquetado.
- Herramientas de escritura asistida: integración en editores o correctores que necesiten sugerencias de corrección con justificación explícita de la edición, en lugar de reescrituras generativas.
- Sistemas de evaluación automática de exámenes de inglés: normalización gramatical de respuestas abiertas antes de aplicar métricas automáticas, con bajo coste de inferencia.
- Investigación en GEC: modelo de referencia reproducible (licencia MIT, pesos safetensors) para comparar enfoques de etiquetado frente a enfoques generativos en CoNLL-2014 y BEA-2019.
- Moderación y calidad de contenido generado: detección de errores gramaticales en texto producido por otros sistemas, aplicando las transformaciones de edición como señal de calidad.
- Procesamiento por lotes en CPU/GPU de gama media: al ser un encoder de 439 M de parámetros, puede desplegarse en entornos con recursos limitados para tareas de corrección a gran escala.

## Benchmarks y rendimiento

| Benchmark | Precision | Recall | F0.5 | Throughput |
|---|---|---|---|---|
| CoNLL-2014 (test) (M2) | 73,67 | 47,36 | 66,30 | 2.767 tok/s |
| BEA-2019 (dev) (ERRANT) | 63,61 | 41,17 | 57,36 | 2.767 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en bf16/fp16 (tamaño del repo), y alrededor de 0,9 GB en cuantización de 8 bits si se convierte a GGUF u otro formato, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más de VRAM; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: el paquete oficial `gec-tagger` (`pip install git+https://github.com/scianek/gec-tagger.git`) es la vía documentada; al ser un modelo de transformers con safetensors, puede cargarse con la librería `transformers` y servirse con TGI o con un wrapper propio. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 2.767 tokens por segundo según la model card; la latencia por frase depende del hardware y del tamaño del lote, sin datos adicionales publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scianek/gec-deberta-v3-large | 439 M | max_length=80 en entrenamiento | Etiquetado de secuencias (GECToR) | MIT | Hugging Face |
| GECToR (modelos originales) | ~440 M (RoBERTa/DeBERTa base) | ~128 tokens | Etiquetado de secuencias | MIT (repo) | GitHub / Hugging Face |
| T5-base fine-tuned para GEC | ~220 M | 512 tokens | Generativo seq2seq | Apache 2.0 (base) | Hugging Face |
| Grammarly / modelos comerciales | no disponible | no disponible | no disponible | propietaria | API comercial |

No se dispone de datos de rendimiento comparables publicados en la informacion proporcionada para el resto de alternativas; la comparación se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre cLANG-8, el modelo hereda los sesgos y la distribución de errores de ese corpus, dominado por aprendices de inglés; puede corregir en exceso o infra-corregir según el perfil del texto.
- Riesgo de alucinación: bajo en el sentido generativo, ya que no produce texto libre, pero puede aplicar ediciones incorrectas o innecesarias sobre texto ya correcto.
- Limitaciones de contexto: el entrenamiento usó `max_length=80`, por lo que frases más largas pueden degradar la calidad o requerir segmentación previa.
- Limitaciones de idioma: solo inglés; no debe usarse con otros idiomas.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; conviene revisar las condiciones del corpus cLANG-8 y del backbone DeBERTa-v3-large para usos derivados.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria; la fecha de creación indicada (2026-12-07) es futura respecto a la redacción habitual, lo que conviene verificar. No se documentan cuantizaciones oficiales ni soporte en frameworks de serving estándar, por lo que la integración requiere el paquete `gec-tagger` o un wrapper propio.

## Enlaces

- Hugging Face: https://huggingface.co/scianek/gec-deberta-v3-large
- Repositorio gec-tagger: https://github.com/scianek/gec-tagger
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
