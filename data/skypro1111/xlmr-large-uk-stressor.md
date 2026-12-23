# skypro1111/xlmr-large-uk-stressor

## Resumen

XLM-RoBERTa-Large Ukrainian Lexical Stress Teacher (v16) es un modelo de clasificación de acentos léxicos en ucraniano, desarrollado por el usuario skypro1111 y basado en el encoder multilingüe FacebookAI/xlm-roberta-large (560 millones de parámetros). Su propósito es predecir la posición del acento tónico en palabras ucranianas dentro de un contexto oracional, incluyendo homógrafos léxicos y gramaticales que solo se desambiguan con contexto interoracional.

La innovación principal es la sustitución de la cabeza de clasificación estándar por una cabeza personalizada denominada VowelStressHead (unos 3,8 millones de parámetros), que opera a nivel de carácter con alineamiento exacto subword-palabra, doble codificación posicional (desde el inicio y desde el final de la palabra) y una máscara estricta que impide asignar acento a consonantes. El modelo fue entrenado sobre el corpus skypro1111/uk-stress-dataset (aproximadamente 954 000 oraciones únicas) y se utiliza como modelo profesor para destilar una versión compacta (lilstressor-uk, 22,6 millones de parámetros) junto con un modelo de 12B basado en LoRA.

Es relevante para pipelines de síntesis de voz (TTS) en ucraniano, sistemas de lectura aumentada y desambiguación de homógrafos, donde la predicción correcta del acento es crítica y los métodos basados en diccionario fallan ante formas flexivas y nombres propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-Large) con cabeza personalizada VowelStressHead |
| Parametros totales | 560.608.258 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el backbone XLM-RoBERTa-Large soporta hasta 512 tokens, pero la model card no lo especifica) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 para el encoder y float32 para la cabeza) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 1,1 GB) |

## Arquitectura y entrenamiento

El modelo parte del encoder FacebookAI/xlm-roberta-large (24 capas, hidden_size 1024) sin lm_head, con todos los parámetros del backbone descongelados y entrenados junto con la nueva cabeza. La VowelStressHead (head_dim 256) recibe, por un lado, la representación de cada palabra obtenida mediante mean pooling de los subwords SentencePiece que intersectan con el span de caracteres de la palabra, y por otro, una secuencia de caracteres tokenizada de forma determinista (vocabulario de 426 símbolos, con guion como token separado). Sobre esa secuencia de caracteres se aplican embeddings de carácter, posición desde el inicio y posición desde el final de la palabra (rpos_emb), seguidos de una convolución residual Conv1d con kernel 5, GELU y LayerNorm. La salida es un logit por posición de carácter con máscara estricta sobre las consonantes (-1e4), más un logit adicional para palabras sin acento (clíticos). El resultado garantiza exactamente un acento por palabra en modo TTS estricto.

El entrenamiento se realizó de forma iterativa sobre el corpus skypro1111/uk-stress-dataset (aproximadamente 954 000 oraciones únicas, compuesto por UberText 2.0 y 166 000 pares contrastivos de homógrafos W1-W14B). Se empleó una función de pérdida Marginal NLL doublet-aware, que optimiza la probabilidad conjunta de todas las vocales válidas en palabras con doble acento normativo, y ponderación por tipo de palabra (homógrafo léxico 8.0, homógrafo gramatical 5.0, OOV 2.0, no ambiguo 1.0, monosílabo 0.25, sin vocal 0.1). El encoder se almacena en bfloat16 y la cabeza en float32.

## Capacidades

- Predicción de la posición del acento léxico en palabras ucranianas individuales dentro de una oración.
- Desambiguación de homógrafos léxicos y gramaticales (por ejemplo, palabras con la misma grafía y distinto acento según el contexto).
- Resolución de casos que requieren contexto interoracional: anáfora inversa, catáfora, diálogos pregunta-respuesta y cambios de tema.
- Manejo de palabras compuestas con guion mediante tokenización determinista que separa cada componente y le asigna su propio acento.
- Cobertura de palabras fuera de vocabulario, nombres propios y neologismos (precisión reportada del 92,27 % en el conjunto oov_names_neologisms).
- Modo estricto de un solo acento por palabra, adecuado para TTS (0 casos de multi-acento).
- Robustez frente a ruido en la entrada (96,20 % de precisión en el conjunto robustness_noise).
- No dispone de generación de texto libre, tool calling, capacidades de agente ni visión; es un modelo discriminativo de acentuación.

## Casos de uso

- Síntesis de voz (TTS) en ucraniano: el modelo proporciona la posición del acento por palabra que el front-end de TTS necesita para generar una prosodia correcta, con una latencia de 8,0 ms por ítem en RTX 3090 Ti en bfloat16, lo que permite procesar textos completos en tiempo real.
- Desambiguación de homógrafos en lectores de pantalla y sistemas de accesibilidad: palabras como las formas flexivas con acento variable se resuelven usando el contexto de la oración y de las oraciones vecinas, con una Macro-F1 del 99,16 % en el conjunto head_homographs (151 formas).
- Normalización de texto para corpus y diccionarios: el modelo puede anotar acentos en grandes volúmenes de texto ucraniano (UberText y similares) para construir diccionarios de pronunciación o bases de datos léxicas, aprovechando su precisión del 99,24 % en palabras no ambiguas.
- Modelo profesor para destilación: la model card indica explícitamente que se usó como encoder profesor para destilar lilstressor-uk (22,6 millones de parámetros), una versión CPU/WASM orientada a despliegue en navegador; cualquier equipo que quiera entrenar un acentuador compacto puede reutilizar este modelo como referencia.
- Procesamiento de nombres propios y neologismos en textos de noticias o redes sociales: con un 92,27 % de precisión en oov_names_neologisms, es adecuado para anotar acentos en entidades nombradas que no aparecen en diccionarios.
- Análisis lingüístico y evaluación de modelos: el conjunto de benchmarks UK-StressBench v1 y UNLP 2025 permite usar el modelo como línea base para comparar sistemas de acentuación en ucraniano, incluyendo la evaluación de fenómenos discursivos (anáfora, catáfora, diálogo).
- Integración en pipelines de corrección ortográfica o de aprendizaje de idiomas: el modelo puede señalar la sílaba tónica de cada palabra de una frase para generar ejercicios o corregir transcripciones.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo estricto de un solo acento para TTS):

| Benchmark / Metrica | XLM-R Large v16 | Lapa 12B v16 (bidi) | LilStressor v17 (22,6M estudiante) |
|---|---:|---:|---:|
| UNLP 2025 Official Macro-F1 | 84,85 % | 82,79 % | 80,94 % |
| UNLP 2025 Doublet-Aware (PR#3) Macro-F1 | 90,90 % | 88,95 % | 87,44 % |
| UNLP 2025 Unambiguous Acc | 99,24 % | 99,25 % | 99,46 % |
| UK-StressBench v1 Composite | 93,59 % | 93,69 % | 89,67 % |
| head_homographs (Macro-F1, 151 formas) | 99,16 % | 97,88 % | 97,31 % |
| longtail_homographs (Macro-F1) | 97,40 % | 97,08 % | 95,57 % |
| short_phrases (Target Acc) | 99,07 % | 99,38 % | 98,45 % |
| discourse_cross_sent (Strict Pair Acc, 165 pares) | 74,55 % | 78,79 % | 52,73 % |
| unambig_and_morph (Target Acc) | 99,48 % | 99,51 % | 99,40 % |
| oov_names_neologisms (Target Acc) | 92,27 % | 90,45 % | 92,73 % |
| robustness_noise (Target Acc) | 96,20 % | 98,31 % | 98,73 % |
| Latencia (RTX 3090 Ti, bf16) | 8,0 ms/item | 31,9 ms/item | 4,49 ms (CPU 4T) |

Desglose de discourse_cross_sent (Strict Pair Accuracy): anaphora_back 71,05 %; cataphora_lookahead 75,00 %; dialogue_qa 72,50 %; topic_pivot 79,07 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,1 GB en disco (encoder en bfloat16 y cabeza en float32); en memoria, con activaciones y overhead de PyTorch, se estima un consumo de 2 a 3 GB en bfloat16, y de 4 a 6 GB en float32 (estimación orientativa, no publicada en la model card).
- GPU recomendadas: la model card reporta latencia de 8,0 ms por ítem en una RTX 3090 Ti con bfloat16; GPUs con soporte bfloat16 como A100, H100, RTX 4090 o RTX 3090 son adecuadas.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM (RTX 3060, RTX 4060 y superiores) usando bfloat16 o float16; en float32 se recomienda al menos 6 GB.
- Opciones de despliegue: la librería declarada es transformers, por lo que se puede servir con vLLM (aunque es un modelo encoder, no generativo), TorchServe o un servidor FastAPI propio; también es posible exportarlo a ONNX. No se mencionan integraciones con llama.cpp ni Ollama.
- Latencia y throughput: 8,0 ms por ítem en RTX 3090 Ti (bf16) según la model card; el throughput no se especifica, pero a esa latencia se pueden procesar más de 100 ítems por segundo en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (UNLP 2025 Macro-F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skypro1111/xlmr-large-uk-stressor (v16) | 560,6 M | No disponible | 84,85 % | MIT | Hugging Face |
| skypro1111/lapa-12b-uk-stressor-lora (v16) | 12B (LoRA) | No disponible | 82,79 % | No disponible en la informacion | Hugging Face |
| skypro1111/lilstressor-uk (v17) | 22,6 M | No disponible | 80,94 % | No disponible en la informacion | Hugging Face |

Los tres modelos forman parte del mismo ecosistema y comparten los benchmarks UNLP 2025 y UK-StressBench v1; el modelo de 12B es mejor en contexto interoracional (78,79 % frente a 74,55 % en discourse_cross_sent), mientras que el modelo de 560 M es el mejor en homógrafos (99,16 % en head_homographs) y el estudiante de 22,6 M es el más rápido en CPU.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado sobre UberText 2.0, puede reflejar la distribución de ese corpus (registro periodístico y literario).
- Riesgo de alucinación: al ser un modelo discriminativo de clasificación de acentos, no genera texto libre; el riesgo se limita a asignar un acento incorrecto en palabras ambiguas o raras.
- Limitaciones de contexto o idioma: solo soporta ucraniano; la precisión cae al 74,55 % en casos que requieren contexto interoracional (anáfora, catáfora, diálogo) y al 92,27 % en nombres propios y neologismos.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: la model card no especifica la longitud máxima de contexto efectiva ni el pipeline de transformers; el modelo requiere código personalizado para la VowelStressHead (no es un clasificador estándar de AutoModelForSequenceClassification), por lo que la integración con frameworks genéricos puede requerir trabajo adicional. La latencia de 8,0 ms por ítem se midió en RTX 3090 Ti; en GPUs inferiores o en CPU será mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/xlmr-large-uk-stressor
- Dataset de entrenamiento: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Modelo estudiante destilado: https://huggingface.co/skypro1111/lilstressor-uk
- Modelo profesor alternativo (LoRA 12B): https://huggingface.co/skypro1111/lapa-12b-uk-stressor-lora
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
