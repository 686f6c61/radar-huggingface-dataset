# skypro1111/xlmr-large-uk-stressor

## Resumen
`xlmr-large-uk-stressor` (v16) es un modelo de predicción de acento léxico en ucraniano desarrollado por skypro1111. Se trata de un fine-tuning de `FacebookAI/xlm-roberta-large` (560M parámetros, 24 capas, hidden_size=1024) sobre el que se ha sustituido la cabeza de clasificación estándar por una cabeza personalizada denominada `VowelStressHead` de unos 3,8M de parámetros. El modelo resuelve la colocación contextual de acentos en ucraniano, incluyendo homógrafos léxicos y gramaticales, y contexto entre oraciones.

El modelo se entrenó específicamente como modelo profesor (teacher) para destilar un modelo compacto orientado a CPU/WASM (`skypro1111/lilstressor-uk`, 22,6M), en pareja con un modelo bidireccional de 12B (`skypro1111/lapa-12b-uk-stressor-lora`). Su utilidad inmediata se centra en TTS, desambiguación de homógrafos y síntesis de voz en ucraniano. La licencia es MIT, el repositorio ocupa 1,1 GB y el modelo se publicó el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-Large (transformer encoder, 24 capas, hidden_size=1024) con cabeza personalizada VowelStressHead (~3,8M parámetros) |
| Parametros totales | 560.608.258 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos del encoder en bfloat16, cabeza en float32) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 1,1 GB) |

## Arquitectura y entrenamiento
El modelo se construye sobre el encoder `XLMRobertaModel` (sin `lm_head`), con los 24 capas del backbone descongeladas y adiestradas junto con la nueva cabeza. La entrada sigue un flujo dual: una rama con XLM-RoBERTa en bfloat16 seguida de un *mean pooling* alineado por offsets de subword a palabra mediante los spans de caracteres, proyectada con `Linear(1024 → 256) → GELU → LayerNorm`; y una rama local a nivel de carácter con tokenizador determinista (C ≤ 32, guion como token separado), embeddings de carácter (vocabulario de 426, con fallback byte UTF-8 y sin `<unk>`), doble codificación posicional (desde el inicio y desde el final de la palabra, clave para flexiones y sufijos ucranianos), y una convolución residual `Conv1d(k=5)`. La salida aplica una máscara estricta que penaliza (`-1e4`) las posiciones consonánticas, de modo que el modelo solo puede acentuar vocales, y una salida adicional `no_stress` para palabras sin acento. El resultado garantiza exactamente un acento por palabra en el modo TTS (cero multi-stress).

El entrenamiento se realizó de forma iterativa sobre el corpus `skypro1111/uk-stress-dataset` (~954k oraciones únicas, combinando UberText 2.0 y 166k oleadas contrastivas de homógrafos W1–W14B validadas con revisión ciega). La función de pérdida es `Marginal NLL` (doublet-aware), que optimiza la probabilidad sumada de todas las vocales admisibles vía `logsumexp` en lugar de un único objetivo. Se aplicaron pesos por tipo de palabra: `lex_homograph=8.0`, `gram_homograph=5.0`, `oov=2.0`, `unambig=1.0`, `mono=0.25`, `no_vowel=0.1`, con enmascarado (`weight=0`) de palabras ambiguas sin etiquetar.

## Capacidades
- Predicción de acento léxico en ucraniano a nivel de palabra, con una única posición de acento garantizada por palabra.
- Desambiguación de homógrafos léxicos y gramaticales (comparativos, flexivos, etc.).
- Resolución de acentos que dependen de contexto entre oraciones (anáfora, catáfora, diálogo, cambio de tema).
- Tratamiento de palabras compuestas con guion como cadenas de tokens independientes (`бізнес-план` → `бізнес`, `-`, `план`).
- Manejo de nombres propios, neologismos y palabras fuera de vocabulario con precisión razonable (92,27% en el conjunto `oov_names_neologisms`).
- Detección de palabras sin acento (clíticos, tokens vacíos de vocal) mediante la salida `no_stress`.
- Robustez ante ruido textual (96,20% de acierto en `robustness_noise`).
- Modelo enriquecido como profesor para destilación en modelos más pequeños.

## Casos de uso
- Síntesis de voz (TTS) en ucraniano: integrar el modelo en un pipeline TTS para obtener acentos correctos por palabra antes del motor de habla; su modo single-stress garantiza una única posición por palabra.
- Desambiguación de homógrafos en texto editorial: aplicar el modelo a nivel de frase para distinguir homógrafos léxicos y gramaticales en contenido periodístico o literario, donde el modelo alcanza 99,16% Macro-F1 en la categoría `head_homographs`.
- Normalización de pronunciación en diccionarios y lexicones: usar las predicciones como paso previo para marcar acentos en bases de datos léxicas y glosarios, reduciendo trabajo manual.
- Aprendizaje de idiomas: generar transcripciones acentuadas de textos ucranianos para estudiantes, con manejo específico de flexiones mediante la codificación posicional reversa.
- Destilación de modelos: usar el modelo como teacher para entrenar un modelo pequeño de producción (por ejemplo, `lilstressor-uk`), como ya se ha hecho en el repositorio.
- Análisis de discurso y diálogo: aprovechar la capacidad de resolución cross-sentence (74,55% en `discourse_cross_sent`) para tareas de comprensión lectora o recuperación de referentes con anotación de acentos.
- Evaluación de motores de voz en ucraniano: comparar la precisión de acento de un sistema TTS frente a las predicciones del modelo sobre un corpus de referencia.

## Benchmarks y rendimiento

| Benchmark / Metrica | XLM-R Large v16 | Lapa 12B v16 (bidi) | LilStressor v17 (22.6M) |
|---|---:|---:|---:|
| UNLP 2025 Official Macro-F1 | 84,85% | 82,79% | 80,94% |
| UNLP 2025 Doublet-Aware (PR#3) Macro-F1 | 90,90% | 88,95% | 87,44% |
| UNLP 2025 Unambiguous Acc | 99,24% | 99,25% | 99,46% |
| UK-StressBench v1 Composite | 93,59% | 93,69% | 89,67% |
| head_homographs (Macro-F1, 151 formas) | 99,16% (149/151) | 97,88% | 97,31% |
| longtail_homographs (Macro-F1) | 97,40% | 97,08% | 95,57% |
| short_phrases (Target Acc) | 99,07% | 99,38% | 98,45% |
| discourse_cross_sent (Strict Pair Acc, 165 pares) | 74,55% | 78,79% | 52,73% |
| unambig_and_morph (Target Acc) | 99,48% | 99,51% | 99,40% |
| oov_names_neologisms (Target Acc) | 92,27% | 90,45% | 92,73% |
| robustness_noise (Target Acc) | 96,20% | 98,31% | 98,73% |
| Latencia (RTX 3090 Ti, bf16) | 8,0 ms/item | 31,9 ms/item | 4,49 ms (CPU 4T) |

Desglose de `discourse_cross_sent` (Strict Pair Accuracy) en XLM-R Large v16: `anaphora_back` 71,05%; `cataphora_lookahead` 75,00%; `dialogue_qa` 72,50%; `topic_pivot` 79,07%.

## Requisitos de hardware
- VRAM estimada: el repositorio pesa 1,1 GB, lo que corresponde principalmente a los pesos bfloat16 del encoder más la cabeza en float32. Cabe con holgura en GPUs de 8 GB en bfloat16/float16.
- GPUs recomendadas: RTX 3090 Ti (latencia reportada de 8,0 ms por ítem en bf16), A100/H100 para servidores de producción; RTX 4090 o similares para desarrollo.
- GPU de consumo: sí, cabe en GPUs de gama media (RTX 3060 8 GB o superior) en bfloat16.
- Opciones de despliegue: `transformers` (librería declarada); no hay soporte explícito de GGUF en la información disponible, por lo que llama.cpp/Ollama no están garantizados sin conversión manual. vLLM, TGI u otras plataformas de inferencia no constan.
- Latencia y throughput: 8,0 ms por ítem en RTX 3090 Ti con bfloat16. El modelo es un encoder sin decoding autoregresivo, por lo que el throughput se escala con el tamaño del batch; no se han publicado cifras exactas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| `skypro1111/xlmr-large-uk-stressor` | 560M | no disponible | UNLP 2025 Macro-F1 84,85% | MIT | Hugging Face |
| `skypro1111/lapa-12b-uk-stressor-lora` | 12B | no disponible | UNLP 2025 Macro-F1 82,79% | no disponible | Hugging Face |
| `skypro1111/lilstressor-uk` | 22,6M | no disponible | UNLP 2025 Macro-F1 80,94% | no disponible | Hugging Face |
| `FacebookAI/xlm-roberta-large` | 560M | 512 tokens (según ficha original) | no apto para acento ucraniano sin fine-tuning | MIT (ficha original) | Hugging Face |

## Limitaciones y advertencias
- Limitado al ucraniano; no está diseñado para otros idiomas.
- El rendimiento en contexto entre oraciones (74,55% en `discourse_cross_sent`) es notablemente inferior al de las categorías de palabra aislada, especialmente en anáfora inversa (71,05%), por lo que no conviene usarlo como único mecanismo en tareas de resolución discursiva.
- El modelo está entrenado para devolver exactamente un acento por palabra; no representa explícitamente acentos secundarios ni variantes regionales.
- Es susceptible de heredar sesgos del corpus UberText 2.0 y de las oleadas de homógrafos; los neologismos y nombres propios pueden fallar (92,27% en esa categoría).
- Riesgo de sobreajuste a los patrones de las oleadas W1–W14B de homógrafos; cabe esperar degradación en distribuciones distintas a la del corpus de entrenamiento.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia y los términos de atribución de los datos fuente (UberText 2.0) al integrarlo en producción.
- La información sobre longitud de contexto y formatos de cuantización no está disponible en la ficha del modelo; si el despliegue requiere cuantización, será necesario convertir y validar externamente.

## Enlaces
- Hugging Face: https://huggingface.co/skypro1111/xlmr-large-uk-stressor
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Dataset de entrenamiento: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Modelo estudiante: https://huggingface.co/skypro1111/lilstressor-uk
- Modelo bidireccional asociado: https://huggingface.co/skypro1111/lapa-12b-uk-stressor-lora
- README en inglés: https://huggingface.co/skypro1111/xlmr-large-uk-stressor/blob/main/README.en.md
