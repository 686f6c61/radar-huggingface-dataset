# skypro1111/xlmr-large-uk-stressor

## Resumen

XLM-RoBERTa-Large Ukrainian Lexical Stress Teacher (v16) es un modelo de clasificación de tokens basado en `FacebookAI/xlm-roberta-large` (560M de parámetros) afinado para la predicción contextual de la posición del acento léxico en ucraniano. Lo desarrolla el usuario de Hugging Face skypro1111 y resuelve un problema específico del procesamiento del ucraniano: la desambiguación de homógrafos acentuales (palabras con la misma grafía pero distinta sílaba tónica según el contexto) y la acentuación automática de texto para síntesis de voz (TTS) y otras tareas lingüísticas.

El modelo sustituye la cabeza de clasificación estándar de XLM-RoBERTa por una cabeza personalizada denominada `VowelStressHead` (~3.8M de parámetros) que opera a nivel de carácter sobre cada palabra, con enmascaramiento duro de consonantes y doble codificación posicional (desde el inicio y desde el final de la palabra). El modelo está marcado como archivado (legacy v16) y ha sido sustituido por la generación v22 del mismo autor.

Se distribuye bajo licencia MIT, con pesos en formato safetensors y un tamaño de repositorio de 1.1 GB. Su uso principal fue como modelo maestro (teacher) para destilar una versión compacta de 22.6M de parámetros (`lilstressor-uk`) orientada a CPU y WASM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-Large (transformer encoder, 24 capas, hidden_size=1024) con cabeza personalizada `VowelStressHead` (~3.8M parámetros) |
| Parametros totales | 560.608.258 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por la ventana de XLM-RoBERTa-Large; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder `FacebookAI/xlm-roberta-large` (24 capas, hidden_size=1024, 560M de parámetros) y elimina la `lm_head` para usar el `XLMRobertaModel` puro. Sobre el backbone se añade la cabeza `VowelStressHead`, que combina dos ramas: por un lado, un pooling por media de los vectores de subword alineados por offsets de carácter con cada palabra ucraniana (`word_proj: Linear(1024 → 256) → GELU → LayerNorm`); por otro, un encoder local a nivel de carácter con vocabulario de 426 símbolos (alfabeto ucraniano, puntuación, latín y fallback UTF-8 byte), doble embedding posicional (posición desde el inicio y desde el final de la palabra), una convolución residual `Conv1d(256 → 256, k=5)` con GELU y LayerNorm, y una salida lineal con máscara dura sobre vocales (los no vocálicos reciben -1e4). Una salida adicional `no_stress` permite marcar palabras sin acento (clíticos). El resultado son logits de forma `[B, W, C+1]` que garantizan exactamente un acento por palabra (cero multi-stress).

Los 24 capas del backbone se descongelaron y se entrenaron conjuntamente con la nueva cabeza. La model card no detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO; se menciona el dataset `skypro1111/uk-stress-dataset` como fuente de datos. El modelo se entrenó como teacher para destilar la versión compacta `lilstressor-uk` (22.6M), en pareja con un modelo bidireccional de 12B (`lapa-12b-uk-stressor-lora`).

## Capacidades

- Predicción contextual de la sílaba tónica en palabras ucranianas, incluyendo homógrafos acentuales y contexto entre oraciones.
- Desambiguación de homógrafos léxicos y gramaticales (por ejemplo, formas verbales o nominales con acento variable según el contexto).
- Acentuación automática de texto para pipelines de TTS (modo single-stress estricto).
- Manejo de palabras compuestas con guion mediante tokenización determinista.
- Robustez ante ruido en el texto de entrada (evaluada en el benchmark `robustness_noise`).
- Tratamiento de nombres propios fuera de vocabulario y neologismos (evaluado en `oov_names_neologisms`).
- No incluye generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Síntesis de voz en ucraniano (TTS): el modelo marca la sílaba tónica de cada palabra para que el motor de voz pronuncie correctamente, con especial utilidad en homógrafos que cambian de acento según el contexto.
- Desambiguación de homógrafos en pipelines de normalización lingüística: permite distinguir formas como las verbales/nominales con acento variable antes de alimentar un lexicón o un sistema de pronunciación.
- Preprocesado para reconocimiento de voz y alineamiento forzado: la acentuación correcta mejora la correspondencia entre texto y fonemas en sistemas ASR/TTS.
- Generación de material didáctico y diccionarios acentuados: el modelo puede anotar corpus ucranianos con la posición del acento para recursos educativos o lexicográficos.
- Destilación de modelos compactos: su papel como teacher permite generar etiquetas para entrenar estudiantes como `lilstressor-uk` (22.6M) orientados a CPU/WASM.
- Evaluación de sistemas lingüísticos: sirve como referencia (teacher) en benchmarks como UNLP 2025 y UK-StressBench v1 para medir la calidad de otros acentuadores.
- Análisis de discurso entre oraciones: la ventana de contexto del backbone permite resolver casos de anáfora y catáfora acentual en pares de oraciones.

## Benchmarks y rendimiento

| Benchmark / Metrica | XLM-R Large v16 | Lapa 12B v16 (bidi) | LilStressor v17 (22.6M estudiante) |
|---|---:|---:|---:|
| UNLP 2025 Official Macro-F1 | 84.85% | 82.79% | 80.94% |
| UNLP 2025 Doublet-Aware (PR#3) Macro-F1 | 90.90% | 88.95% | 87.44% |
| UNLP 2025 Unambiguous Acc | 99.24% | 99.25% | 99.46% |
| UK-StressBench v1 Composite | 93.59% | 93.69% | 89.67% |
| `head_homographs` (Macro-F1, 151 formas) | 99.16% | 97.88% | 97.31% |
| `longtail_homographs` (Macro-F1) | 97.40% | 97.08% | 95.57% |
| `short_phrases` (Target Acc) | 99.07% | 99.38% | 98.45% |
| `discourse_cross_sent` (Strict Pair Acc, 165 pares) | 74.55% | 78.79% | 52.73% |
| `unambig_and_morph` (Target Acc) | 99.48% | 99.51% | 99.40% |
| `oov_names_neologisms` (Target Acc) | 92.27% | 90.45% | 92.73% |
| `robustness_noise` (Target Acc) | 96.20% | 98.31% | 98.73% |
| Latencia (RTX 3090 Ti, bf16) | 8.0 ms/item | 31.9 ms/item | 4.49 ms (CPU 4T) |

Desglose de `discourse_cross_sent` (Strict Pair Accuracy): `anaphora_back` 71.05%, `cataphora_lookahead` 75.00%, `dialogue_qa` 72.50%, `topic_pivot` 79.07%.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1.1–1.5 GB para los 560M de parámetros, más overhead de activaciones según la longitud de la secuencia.
- GPU recomendadas: RTX 3090 Ti (latencia medida de 8.0 ms por ítem en bf16), A100, H100 o cualquier GPU con al menos 4 GB de VRAM para bf16/fp16.
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más (RTX 3060, RTX 4060, RTX 4090, etc.). En cuantización de 8 bits o 4 bits podría ejecutarse en GPUs con 2–3 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI no están confirmados en la model card; al ser un modelo de clasificación de tokens, la integración típica es mediante `AutoModel` de transformers. Ollama y llama.cpp no son aplicables directamente al formato safetensors sin conversión.
- Latencia y throughput: 8.0 ms por ítem en RTX 3090 Ti con bf16 (dato de la model card). No se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (UNLP 2025 Macro-F1) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| XLM-R Large v16 (este modelo) | 560M | no disponible | 84.85% | MIT | Hugging Face (archivado) |
| Lapa 12B v16 (bidi) | 12B | no disponible | 82.79% | no disponible | Hugging Face |
| LilStressor v17 (estudiante) | 22.6M | no disponible | 80.94% | no disponible | Hugging Face |
| Modern-LiBERTa-Large v22 (sucesor) | 410.1M | no disponible | 98.88% UKSB | no disponible | Hugging Face |
| RoBERTa-Wechsel-Large v22 (sucesor) | 356.7M | no disponible | 98.44% UKSB | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo archivado (legacy v16): el autor recomienda migrar a la generación v22 (`modern-liberta-large-uk-stressor`, `roberta-wechsel-large-uk-stressor`, `lilstressor-uk`), que mejora en torno a 5 puntos porcentuales en UK-StressBench v1.0.2.
- Solo soporta ucraniano; no está entrenado para otros idiomas.
- El rendimiento en contexto entre oraciones (`discourse_cross_sent`, 74.55%) es notablemente inferior al de la variante bidireccional Lapa 12B (78.79%), lo que limita su uso en tareas de desambiguación que dependan de contexto largo.
- La precisión en nombres propios fuera de vocabulario y neologismos es del 92.27%, inferior a la de palabras conocidas.
- Riesgo de alucinación no aplica en el sentido generativo (es un modelo de clasificación), pero sí puede producir acentos incorrectos en entradas ruidosas o ambiguas.
- La licencia MIT permite uso comercial, pero al estar basado en `FacebookAI/xlm-roberta-large` conviene verificar las condiciones de la licencia del modelo base (MIT según los metadatos del Hub).
- No se especifica la longitud máxima de contexto efectiva para el modelo afinado; se hereda la del backbone XLM-RoBERTa-Large.
- El pipeline declarado en el Hub es "no disponible", por lo que la integración debe hacerse manualmente con `AutoModel` y la cabeza personalizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/xlmr-large-uk-stressor
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Dataset: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Sucesor teacher 1 (v22): https://huggingface.co/skypro1111/modern-liberta-large-uk-stressor
- Sucesor teacher 2 (v22): https://huggingface.co/skypro1111/roberta-wechsel-large-uk-stressor
- Modelo de produccion (v22_pure): https://huggingface.co/skypro1111/lilstressor-uk
- Repositorio GitHub de LilStressor: https://github.com/skypro1111/lilstressor-uk
- Modelo research (v22_pure): https://huggingface.co/skypro1111/lilstressor-uk-discdepth
- Repositorio GitHub de LilStressor DiscDepth: https://github.com/skypro1111/lilstressor-uk-discdepth
- Modelo bidireccional 12B: https://huggingface.co/skypro1111/lapa-12b-uk-stressor-lora
