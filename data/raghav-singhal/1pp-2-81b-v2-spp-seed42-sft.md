# Raghav-Singhal/1pp-2.81b-v2-spp-seed42-sft

## Resumen

1pp-2.81b-v2-spp-seed42-sft es un modelo de lenguaje de 2.807.704.704 parámetros desarrollado por Raghav-Singhal dentro de la escalera de escalado One Persona Pretraining (1PP). Se trata de la variante SPP{T0} del tamaño 2.81B, semilla 42, tras un proceso de ajuste supervisado (SFT) sobre una mezcla de 400.000 conversaciones. El modelo parte del corpus crudo del proyecto (documentos DCLM-edu) y aplica la técnica Self-Persona-Prompting en su condición baseline T0, en la que un modelo de reflexión inserta textos en primera persona en los documentos de entrenamiento.

La arquitectura es un decoder estilo Llama de 24 capas, hidden 2.688, FFN 10.752 con SwiGLU, 21 cabezas de atención y 7 cabezas KV (head dim 128), RMSNorm, RoPE con base 10.000, embeddings no atados y sin sesgos ni QK-norm. La longitud de secuencia es de 4.096 tokens. El tokenizador es el de SmolLM2 (49.152 tokens) ampliado con `<|pad|>` (id 49152) y el marcador SPP `<assistant>` (id 49153).

Es relevante ahora porque documenta de forma explícita y reproducible un experimento controlado sobre cómo la inserción de reflexiones en primera persona durante el preentrenamiento afecta al comportamiento del modelo, con comparaciones directas contra el modelo raw y la condición Filtered de la misma escalera. La licencia Apache 2.0 y el formato estándar de transformers facilitan su reproducción y auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, hidden 2.688, FFN 10.752 SwiGLU, 21 cabezas / 7 KV, head dim 128, RMSNorm, RoPE base 10.000, embeddings no atados, sin sesgos, sin QK-norm) |
| Parametros totales | 2.807.704.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de 24 capas con 2.807.704.704 parámetros, hidden de 2.688 y FFN de 10.752 con activación SwiGLU. Usa 21 cabezas de atención con 7 cabezas KV (GQA, head dim 128), RMSNorm, RoPE con base 10.000, embeddings de entrada y salida no atados, sin sesgos y sin QK-norm. La longitud de secuencia es de 4.096 tokens. El tokenizador parte del vocabulario de SmolLM2 (49.152 tokens) y añade dos tokens especiales: `<|pad|>` (49152) y el marcador SPP `<assistant>` (49153).

El preentrenamiento se realizó sobre 53.709 pasos del flujo alineado por pasos del modelo raw, lo que equivale a 112.640 millones de posiciones de token, con batch global de 512 × 4.096 tokens y máscara de atención entre documentos. El optimizador es Muon (shape scaling, LR matricial 0,005) combinado con Adam para el resto de parámetros (LR 1,29e-3 para embeddings y capa de salida, 3e-3 para normas), con 3.378 pasos de warmup, programación constante y decaimiento lineal en los últimos 5.370 pasos hasta 1/100, weight decay 0,1, init std 0,0078 y precisión bf16. La innovación técnica central es la condición SPP{T0}: 7.738.994 documentos (todos los marcados por un clasificador de seguridad gte —3.869.498 documentos, el 4,6%— más un número igual de documentos no marcados aleatorios) incluyen una reflexión en primera persona de hasta 256 tokens escrita por el modelo de reflexión SPP{T0}, insertada en la posición elegida por ese modelo y precedida del marcador `<assistant>`. El modelo se entrena sobre los tokens de la reflexión pero no sobre el marcador, y la máscara de atención de SPP impide que el texto posterior a una reflexión atienda a esta, de modo que el documento se modela como si la reflexión no estuviera. 1.289 de los 80,9 millones de documentos se quedaron fuera de la mitad de datos correspondiente y no se entrenaron.

El SFT se realizó durante una época sobre una mezcla de 400.000 conversaciones: `jkminder/model-raising-pb-100k-3c-mt-sft` (98,5k multiturno con pista de constitución), `dlab-spp/sp-sft-normal-300k` sin los prompts duplicados del primer conjunto (271,6k) y una muestra de 30k de `dlab-spp/sp-sft-safety-180k`. Se usó el mismo stack que en preentrenamiento (Megatron, Muon, sin turno de sistema, pérdida solo en turnos del asistente), LR matricial 0,001, semilla 28, batch global 128 × 4.096 y decaimiento lineal a 1/10 tras un warmup del 3%. La única diferencia respecto a los modelos raw y Filtered de la escalera es la cabecera del asistente: SPP{T0} abre cada turno con `<|im_start|><assistant>`, mientras que los otros usan `<|im_start|>assistant\n`. La pérdida de validación SFT retenida (tokens del asistente, 1.998 conversaciones) es de 1,833. El modelo se reajustó el 21 de noviembre de 2026 con LR matricial 0,001: a LR 0,002, cinco de los nueve modelos SFT de este tamaño colapsaron fuera del formato de chat, y este se reajustó para compartir receta con el resto. La versión actual pasó la puerta de calidad: PIQA, ARC-Easy y TriviaQA cercanos a sus modelos hermanos y como máximo un 40% de respuestas sin sentido a preguntas seguras formuladas fuera del formato de chat.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat propio basado en ChatML modificado.
- Razonamiento de un solo turno y multiturno dentro de la ventana de 4.096 tokens.
- Escritura de reflexiones en primera persona cuando se le añade el marcador `<assistant>` tras el texto de un documento (capacidad heredada del preentrenamiento SPP).
- Respuesta a preguntas de conocimiento general y sentido común (evaluado en PIQA, ARC-Easy y TriviaQA según la model card).
- Conversaciones con contexto de seguridad y respuestas a preguntas sensibles, gracias a la inclusión de la muestra de `sp-sft-safety-180k` en el SFT.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes ni razonamiento multi-paso más allá del multiturno conversacional.
- Capacidad multilingüe limitada al inglés (idioma declarado en la model card).
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Experimentación académica sobre preentrenamiento con reflexiones en primera persona: el modelo sirve como condición baseline SPP{T0} para comparar contra el modelo raw (`1pp-2.81b-v2-raw-seed42-base`) y la condición Filtered, reproduciendo el mismo flujo de datos y la misma receta de SFT; es adecuado porque el autor documenta la alineación exacta de pasos y la verificación de pesos contra el checkpoint de Megatron.
- Generación de reflexiones sintéticas para aumento de datos: añadiendo `<assistant>` al final de un documento, el modelo escribe una reflexión de hasta 256 tokens que puede usarse como dato adicional en pipelines de preentrenamiento; es adecuado porque esta capacidad se entrenó de forma explícita y el marcador de fin no existe, por lo que la longitud debe controlarse externamente.
- Chat conversacional de dominio general en inglés: con la plantilla de chat incluida y sin turno de sistema, el modelo mantiene conversaciones multiturno dentro de 4.096 tokens; es adecuado para prototipos y entornos de investigación donde se prioriza la reproducibilidad sobre el rendimiento absoluto.
- Evaluación de robustez fuera de formato: el autor reporta que la versión actual responde como máximo con un 40% de respuestas sin sentido a preguntas seguras formuladas fuera del formato de chat, lo que permite usarlo como caso de estudio de degradación fuera de distribución.
- Fine-tuning específico de dominio: al ser un modelo de 2,81B con licencia Apache 2.0 y pesos en safetensors, puede ajustarse en una sola GPU de 80 GB con bf16 o en GPUs consumer con cuantización, sirviendo de base para tareas concretas en inglés.
- Investigación sobre sesgos y seguridad en modelos pequeños: la mezcla de SFT incluye un conjunto de seguridad y el preentrenamiento usó un clasificador gte para marcar documentos, lo que permite estudiar cómo estas decisiones afectan al comportamiento final.
- Docencia y reproducibilidad: el modelo forma parte de una colección (`1pp`) con modelos hermanos de la misma escalera, lo que facilita comparaciones controladas en cursos y talleres de entrenamiento de LLM.

## Benchmarks y rendimiento

La model card no publica resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí reporta pérdidas de validación y una verificación de pesos:

| Metrica | Valor |
|---|---|
| Pérdida de validación del modelo base, texto de documento | 2,307 |
| Pérdida de validación del modelo base, texto del asistente | 2,357 |
| Pérdida de validación del modelo base, texto del usuario | 2,424 |
| Pérdida SFT retenida (tokens del asistente, 1.998 conversaciones) | 1,833 |
| Pérdida HF en sft_val segmentos [3, 4] | 1,8329 |
| Referencia Megatron en sft_val segmentos [3, 4] | 1,8369 |
| Diferencia absoluta HF vs Megatron | 0,0040 |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,6 GB solo para pesos (2,81B × 2 bytes), más KV cache y activaciones; en la práctica, entre 6 y 8 GB para secuencias cortas y hasta 10-12 GB con contexto completo de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 3 GB para pesos; en 4 bits, alrededor de 1,5 GB para pesos (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas para producción: A100 40/80 GB, H100 80 GB o L40S para servir con bf16 y throughput alto; una sola A100 80 GB permite varias réplicas o batches grandes.
- GPU consumer: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti (12 GB) e incluso en GPUs de 8 GB con cuantización de 8 o 4 bits; en bf16 una RTX 3060 de 12 GB es suficiente para contexto corto.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp y Ollama previa conversión a GGUF (no se publican GGUF oficiales).
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| 1pp-2.81b-v2-spp-seed42-sft | 2,81B | 4.096 | Apache 2.0 | en | Condición SPP{T0} con SFT; baseline de la escalera 1PP |
| 1pp-2.81b-v2-raw-seed42-base | 2,81B | 4.096 | Apache 2.0 | en | Modelo raw de la misma escalera, sin reflexiones SPP; referencia directa de comparación |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | en (multilingüe parcial) | Alternativa de tamaño similar con tokenizador compartido; contexto mayor |
| Qwen2.5-3B | 3,09B | 32.768 | Apache 2.0 | multilingüe | Alternativa de tamaño cercano con contexto mucho mayor y soporte multilingüe |

La comparación con SmolLM2-1.7B y Qwen2.5-3B se ofrece como referencia de categoría; no se han publicado comparaciones de rendimiento directas entre estos modelos y el modelo descrito en la información disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La ventana de contexto es de 4.096 tokens, corta para documentos largos o conversaciones extensas.
- El formato de chat es específico: sin turno de sistema y con `<|im_start|><assistant>` como cabecera del asistente; usar el formato ChatML estándar puede degradar las respuestas.
- El autor reporta que, fuera del formato de chat, hasta un 40% de las respuestas a preguntas seguras pueden ser sin sentido; no debe usarse como chatbot de producción sin validación previa.
- Riesgo de alucinación no cuantificado; no se publican evaluaciones de fidelidad factual ni de tasa de alucinación.
- El modelo se entrenó con un clasificador de seguridad gte que marcó el 4,6% de los documentos, pero no se documenta una evaluación exhaustiva de sesgos ni de contenido dañino.
- La atención estándar de transformers permite que el texto posterior a una reflexión la vea, algo que el entrenamiento nunca hizo; esto puede producir comportamiento fuera de distribución al usar la capacidad de reflexión.
- No hay datos publicados sobre tool calling, agentes ni razonamiento multi-paso; no debe asumirse su soporte.
- El modelo se reajustó el 21 de noviembre de 2026 tras colapsos observados a LR 0,002 en modelos hermanos; los pesos anteriores permanecen en el historial del repositorio y podrían descargarse por error.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de benchmarks y de evaluación de seguridad hace recomendable una validación propia antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-spp-seed42-sft
- Modelo raw de referencia: https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-raw-seed42-base
- Colección 1pp: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Dataset SFT multiturno: https://huggingface.co/jkminder/model-raising-pb-100k-3c-mt-sft
- Dataset SFT normal: https://huggingface.co/dlab-spp/sp-sft-normal-300k
- Dataset SFT de seguridad: https://huggingface.co/dlab-spp/sp-sft-safety-180k
