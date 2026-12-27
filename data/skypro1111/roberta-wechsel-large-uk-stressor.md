# skypro1111/roberta-wechsel-large-uk-stressor

## Resumen

`skypro1111/roberta-wechsel-large-uk-stressor` es un modelo de clasificación de tokens (token classification) afinado para la colocación automática de acentos léxicos (tildes) en ucraniano, es decir, la predicción de la sílaba tónica de cada palabra en función de su contexto. Lo desarrolla el usuario `skypro1111` y parte del modelo base `benjamin/roberta-large-wechsel-ukrainian`, una variante de RoBERTa-Large adaptada al ucraniano mediante la técnica WECHSEL (transferencia de pesos entre lenguajes).

Con 356,68 millones de parámetros, el modelo resuelve un problema lingüístico clásico del ucraniano: la ambigüedad de los homógrafos, palabras con la misma grafía pero distinta posición del acento según el significado (por ejemplo, heterónimos). Se emplea como modelo profesor (*teacher*) de segunda opinión (peso 0,35) dentro de un conjunto con `modern-liberta-large-uk-stressor` para destilar modelos más pequeños orientados a CPU, como `lilstressor-uk` y `lilstressor-uk-discdepth`.

Su relevancia actual es doble: por un lado, alimenta pipelines de síntesis de voz (TTS) que necesitan acentuación correcta para pronunciar el ucraniano de forma natural; por otro, declara resultados muy altos en el conjunto propio `UK-StressBench v1.0.2` (98,23% de puntuación compuesta) y en la competición UNLP 2025 (82,67% de Macro-F1 oficial en heterónimos), según datos no verificados que aporta el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa-Large (encoder bidireccional) con cabeza personalizada `VowelStressHead` (head_dim=384) |
| Parametros totales | 356.682.242 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | token-classification (acentuación léxica) |
| Dataset de entrenamiento | skypro1111/uk-stress-dataset |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (*fine-tune*) sobre `benjamin/roberta-large-wechsel-ukrainian`, un RoBERTa-Large adaptado al ucraniano mediante WECHSEL. Sobre la representación del encoder se añade una cabeza específica llamada `VowelStressHead`, con dimensión de cabeza de 384, que formula la tarea como clasificación por token orientada a las vocales de cada palabra, permitiendo determinar la sílaba tónica en función del contexto completo de la frase.

El entrenamiento se realizó sobre el conjunto abierto `skypro1111/uk-stress-dataset`, etiquetado para el objetivo de acentuación y declarado sin filtración (*zero-leakage*) respecto al banco de pruebas `skypro1111/uk-stressbench`. No se dispone de datos detallados sobre número de tokens de entrenamiento, composición del corpus ni el uso de técnicas como RLHF o DPO; en la model card tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. Su función principal en el ecosistema del autor es actuar como profesor en un esquema de destilación hacia modelos compactos.

## Capacidades

- Predicción de la posición del acento en palabras ucranianas mediante clasificación por token.
- Desambiguación de homógrafos y heterónimos en función del contexto oracional.
- Acentuación en frases cortas y en pares de oraciones con dependencia discursiva (*discourse cross-sentence*).
- Manejo de palabras fuera de vocabulario (OOV), nombres propios y neologismos, según las métricas declaradas.
- Robustez frente a ruido y perturbaciones en la entrada.
- Capacidad multilingüe limitada: únicamente ucraniano.
- No se documentan capacidad de generación de texto libre, razonamiento general, código o matemáticas, ni soporte de *tool calling*, agentes o *thinking mode*; el modelo es exclusivamente discriminativo para clasificación de tokens.

## Casos de uso

- Síntesis de voz (TTS): el modelo aporta la posición del acento de cada palabra para que un motor TTS ucraniano pronuncie correctamente, evitando errores típicos en homógrafos y palabras raras.
- Desambiguación de homógrafos en motores de lectura: en aplicaciones de lectura asistida o audiolibros, permite seleccionar la pronunciación adecuada de heterónimos según el contexto.
- Modelo profesor para destilación: tal y como documenta el autor, se usa con peso 0,35 en un conjunto con `modern-liberta-large-uk-stressor` para generar etiquetas suaves con las que entrenar estudiantes de 22-23 millones de parámetros orientados a CPU.
- Normalización de textos acentuados para diccionarios y corpus: permite anotar automáticamente bases léxicas ucranianas con la sílaba tónica, reduciendo el trabajo manual.
- Corrección ortográfica con tildes: integrable en herramientas de edición o educación lingüística que resaltan o sugieren el acento correcto en textos ucranianos.
- Evaluación de calidad de sistemas TTS: sirve como referencia para medir si un pronunciador sintético elige el acento correcto en frases de prueba con heterónimos.
- Procesamiento de discurso con dependencias entre oraciones: las métricas de «Discourse Cross-Sentence» indican que puede emplearse en escenarios donde el acento de una palabra depende de oraciones vecinas (por ejemplo, corrección automática de subtítulos).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados externamente) sobre el conjunto `UK-StressBench v1.0.2` y la competición UNLP 2025:

| Benchmark / Metrica | Valor |
|---|---|
| Composite Score (UK-StressBench v1.0.2) | 98,23% |
| Head Homographs Macro-F1 | 99,82% |
| Longtail Homographs Macro-F1 | 99,06% |
| Short Phrases Accuracy | 99,69% |
| Discourse Cross-Sentence Strict Pair | 91,52% |
| Unambiguous Word Accuracy | 99,90% |
| OOV & Names Accuracy | 99,32% |
| Robustness (Noise) Accuracy | 99,16% |
| UNLP 2025 Official Macro-F1 (Heteronyms) | 82,67% |
| UNLP 2025 Heteronym Accuracy | 93,78% |
| UNLP 2025 Unambiguous Word Accuracy | 99,48% |

En la model card se ofrecen además comparativas internas con otros modelos del mismo autor; los valores relevantes incluyen el conjunto con `modern-liberta-large-uk-stressor` (98,42% compuesto) y los estudiantes `lilstressor-uk` (94,93%) y `lilstressor-uk-discdepth` (95,59%).

## Requisitos de hardware

- VRAM estimada para inferencia: con 356,68 millones de parámetros en precisión float32 se requieren aproximadamente 1,4 GB solo para pesos; en float16/bfloat16 rondaría 0,7 GB, más memoria para activaciones y lote.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM permite inferencia con lotes pequeños; para despliegue de alto rendimiento resultan adecuadas A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: sí, es viable en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, así como en GPUs de portátiles con 6-8 GB de memoria dedicada.
- Opciones de despliegue: al ser un modelo estándar de `transformers` con pesos en safetensors, puede servirse con TGI, vLLM, TorchServe o simplemente con la librería `transformers` en scripts propios; para CPU, la cuantización en ONNX o int8 no está documentada en la información disponible.
- Latencia y throughput estimados: no disponible; no se publican mediciones de latencia ni de rendimiento por segundo en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | UK-StressBench v1.0.2 | UNLP 2025 Macro-F1 | Disponibilidad |
|---|---|---|---|---|---|---|
| `skypro1111/roberta-wechsel-large-uk-stressor` (este) | 356,7M | Acentuación ucraniana | MIT | 98,23% | 82,67% | Repo HF |
| `skypro1111/modern-liberta-large-uk-stressor` | 410,1M | Acentuación ucraniana | no disponible | 98,28% | 81,78% | Repo HF |
| `skypro1111/lilstressor-uk-discdepth` | 23,28M | Acentuación ucraniana | no disponible | 95,59% | 79,58% | Repo HF |
| `skypro1111/lilstressor-uk` | 22,61M | Acentuación ucraniana | no disponible | 94,93% | 78,63% | Repo HF |
| `skypro1111/xlmr-large-uk-stressor` | 560M | Acentuación ucraniana | no disponible | 93,59% (v1.0) | 84,85% | Repo HF |

Las licencias de los modelos comparables no figuran en la información disponible; solo la de este modelo está declarada como MIT.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgos ni de cobertura dialectal; al entrenarse sobre un conjunto propio (`uk-stress-dataset`), puede heredar los desequilibrios de dicha fuente.
- Riesgo de alucinación o error: al ser un modelo de clasificación, no genera texto, pero puede asignar un acento incorrecto en heterónimos poco frecuentes o en construcciones discursivas complejas; la métrica más baja declarada es Discourse Cross-Sentence Strict Pair (91,52%).
- Limitación de idioma: solo ucraniano. No se ha validado en otros alfabetos o variantes lingüísticas.
- Restricciones de licencia: la licencia es MIT, permisiva para uso comercial siempre que se conserve el aviso de copyright y la licencia; aun así, conviene revisar las condiciones de los modelos base (`benjamin/roberta-large-wechsel-ukrainian`) y del dataset de entrenamiento, no detalladas aquí.
- Caveat para producción: los resultados de benchmarks son autodeclarados y no verificados (`verified: false`). El propio autor indica que este modelo es de «maestro» y forma parte de un esquema de destilación; para despliegue en producción se recomienda validar con un conjunto propio, especialmente en nombres propios y palabras fuera de vocabulario.
- No se documentan cuantizaciones oficiales ni medidas de latencia, lo que dificulta estimar el coste en entornos de CPU o GPU de baja capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/roberta-wechsel-large-uk-stressor
- Modelo base: https://huggingface.co/benjamin/roberta-large-wechsel-ukrainian
- Modelo «Teacher 1»: https://huggingface.co/skypro1111/modern-liberta-large-uk-stressor
- Estudiantes para CPU: https://huggingface.co/skypro1111/lilstressor-uk y https://huggingface.co/skypro1111/lilstressor-uk-discdepth
- Modelos anteriores: https://huggingface.co/skypro1111/xlmr-large-uk-stressor y https://huggingface.co/skypro1111/lapa-12b-uk-stressor-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Banco de pruebas: https://huggingface.co/datasets/skypro1111/uk-stressbench
- README en inglés citado en la model card: https://huggingface.co/skypro1111/roberta-wechsel-large-uk-stressor/README.en.md (enlace referenciado por el autor, no verificado)
