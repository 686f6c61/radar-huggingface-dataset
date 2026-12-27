# skypro1111/modern-liberta-large-uk-stressor

## Resumen

`skypro1111/modern-liberta-large-uk-stressor` es un modelo de clasificación de tokens especializado en la predicción del acento léxico en ucraniano, desarrollado por el usuario `skypro1111`. Se obtiene mediante fine-tuning de `Goader/modern-liberta-large`, un encoder de arquitectura ModernBERT con 410,1 millones de parámetros, al que se añade una cabeza personalizada denominada `VowelStressHead` (con `head_dim=384`) para determinar la sílaba tónica de cada palabra en contexto.

El modelo resuelve un problema clásico del procesamiento del ucraniano: la desambiguación de homógrafos y la asignación correcta del acento en texto real, incluyendo discurso de varios niveles, nombres propios, neologismos y texto ruidoso. Es relevante porque actúa como modelo maestro en una familia de destilados compactos orientados a síntesis de voz (TTS) y herramientas de acentuación en CPU, y porque publica un benchmark propio y abierto (UK-StressBench v1.0.2) junto con el dataset de entrenamiento.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, ocupa 0,8 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza personalizada `VowelStressHead` (`head_dim=384`) |
| Parametros totales | 410.063.362 (410,1 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Goader/modern-liberta-large`, un encoder basado en ModernBERT de 410,1 millones de parámetros, y le incorpora una cabeza de clasificación a nivel de vocal (`VowelStressHead`, con `head_dim=384`) que decide la posición del acento entre las vocales de cada palabra. La tarea formulada es de `token-classification` sobre texto ucraniano.

El ajuste se realizó sobre el dataset abierto `skypro1111/uk-stress-dataset`, que el autor declara libre de fugas ("zero-leakage"). No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del corpus, ni si se emplearon técnicas de RLHF o DPO (poco habituales en este tipo de tarea de etiquetado). El autor lo describe como un modelo maestro ("teacher-model") dentro de un esquema de destilación hacia modelos más pequeños.

## Capacidades

- Predicción del acento léxico en ucraniano palabra a palabra, en modo de acento único estricto orientado a TTS.
- Desambiguación de homógrafos frecuentes y de cola larga, incluyendo pares que dependen del contexto.
- Resolución de casos entre frases (discurso de varias oraciones) para pares estrictos.
- Manejo de palabras fuera de vocabulario (OOV), nombres propios, topónimos y neologismos.
- Robustez frente a texto ruidoso, según los resultados declarados en el benchmark de ruido.
- Tarea formulada como `token-classification`; no se documentan capacidades de generación de texto, tool calling, agentes ni vision.

## Casos de uso

- Acentuación previa a TTS: el modelo marca la sílaba tónica de cada palabra para que un sintetizador ucraniano pronuncie correctamente, aprovechando su resultado de 99,96 % en palabras no ambiguas y 100 % en OOV y nombres.
- Desambiguación de homógrafos en locución: evita errores de pronunciación en pares como formas verbales o nominales con distinto acento, con un Macro-F1 declarado de 99,82 en homógrafos frecuentes.
- Acentuación de texto de varias oraciones: utilizable en subtitulado o guiones donde el acento de una palabra depende del contexto de la frase anterior, con 92,12 % en pares estrictos entre frases.
- Generación de datos sintéticos para destilación: sirve como maestro para etiquetar corpus y entrenar modelos compactos, tal como declara el autor con sus modelos `lilstressor-uk`.
- Normalización de léxico y diccionarios: procesar nombres propios, topónimos y neologismos para construir o completar recursos léxicos con marca de acento.
- Procesamiento de texto real ruidoso: transcripciones, redes sociales o entradas con erratas, dado el 99,58 % declarado en el conjunto de robustez frente a ruido.
- Evaluación y control de calidad: uso como referencia para comparar modelos de acentuación en ucraniano frente a UK-StressBench v1.0.2.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`).

| Benchmark | Metrica | Valor |
|---|---|---|
| UK-StressBench v1.0.2 | Composite Score | 98,28 |
| UK-StressBench v1.0.2 | Head Homographs Macro-F1 | 99,82 |
| UK-StressBench v1.0.2 | Longtail Homographs Macro-F1 | 98,72 |
| UK-StressBench v1.0.2 | Short Phrases Accuracy | 99,07 |
| UK-StressBench v1.0.2 | Discourse Cross-Sentence Strict Pair | 92,12 |
| UK-StressBench v1.0.2 | Unambiguous Word Accuracy | 99,96 |
| UK-StressBench v1.0.2 | OOV & Names Accuracy | 100,00 |
| UK-StressBench v1.0.2 | Robustness (Noise) Accuracy | 99,58 |
| UNLP 2025 Ukrainian Word Stress | Official Macro-F1 (Heteronyms) | 81,78 |
| UNLP 2025 Ukrainian Word Stress | Heteronym Accuracy | 93,68 |
| UNLP 2025 Ukrainian Word Stress | Unambiguous Word Accuracy | 99,50 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 410,1 millones de parámetros, en fp16 se situaría en torno a 1 GB de pesos, y en cuantización de 8 bits alrededor de 0,5 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible; el autor no indica GPUs concretas. Un encoder de este tamaño es ejecutable en GPU de consumo e incluso en CPU.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se detallan modelos concretos.
- Opciones de despliegue: librería `transformers` (el repositorio se etiqueta como `endpoints_compatible`); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | UK-StressBench v1.0.2 | UNLP Off | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `skypro1111/modern-liberta-large-uk-stressor` (este) | 410,1 M | 98,28 % | 81,78 % | MIT | Hugging Face |
| `skypro1111/roberta-wechsel-large-uk-stressor` | 356,7 M | 98,23 % | 82,67 % | MIT (según familia del autor) | Hugging Face |
| `skypro1111/xlmr-large-uk-stressor` | 560 M | 93,59 % (v1.0) | 84,85 % | no disponible | Hugging Face |
| `skypro1111/lilstressor-uk-discdepth` | 23,28 M | 95,59 % | 79,58 % (85,62 %) | MIT (según familia del autor) | Hugging Face |

## Limitaciones y advertencias

- Todos los resultados de benchmarks están declarados por el autor con `verified: false`; conviene validarlos de forma independiente antes de uso en producción.
- El modelo está especializado exclusivamente en ucraniano; no cubre otros idiomas.
- La longitud máxima de contexto no está documentada, lo que limita el dimensionamiento de entradas largas.
- La formulación en modo de acento único puede no reflejar variantes aceptadas o acentos secundarios.
- Los resultados en el conjunto UNLP 2025 (81,78 % de Macro-F1 en heterónimos) son considerablemente inferiores a los del benchmark propio, lo que indica menor rendimiento en escenarios no vistos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí el de asignación incorrecta de acento en entradas ambiguas o fuera de distribución.
- La licencia MIT permite uso comercial, pero no se documentan restricciones adicionales del dataset ni de los modelos base.
- No se han publicado sesgos ni análisis de equidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/modern-liberta-large-uk-stressor
- Modelo base: https://huggingface.co/Goader/modern-liberta-large
- Dataset de entrenamiento: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Benchmark UK-StressBench: https://huggingface.co/datasets/skypro1111/uk-stressbench
- Modelo maestro comparativo: https://huggingface.co/skypro1111/roberta-wechsel-large-uk-stressor
- Destilado dense: https://huggingface.co/skypro1111/lilstressor-uk
- Destilado discourse-depth: https://huggingface.co/skypro1111/lilstressor-uk-discdepth
- Modelo previo XLM-R: https://huggingface.co/skypro1111/xlmr-large-uk-stressor
- Modelo previo Lapa-12B LoRA: https://huggingface.co/skypro1111/lapa-12b-uk-stressor-lora
- README en inglés: README.en.md (referenciado en la model card, ruta relativa al repositorio)
