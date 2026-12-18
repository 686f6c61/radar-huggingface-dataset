# RikkaBotan/NexteraBERTv2-JaEn-small-jsnli

## Resumen

NexteraBERTv2-JaEn-small-jsnli es un modelo de clasificación de texto (encoder) desarrollado por RikkaBotan, un investigador independiente japonés. Se trata de un ajuste fino de NexteraBERTv2-JaEn-small, un encoder de 85,8 millones de parámetros, sobre el conjunto de datos JSNLI (Japanese Stanford Natural Language Inference), que forma parte del benchmark JGLUE.

El modelo resuelve la tarea de inferencia de lenguaje natural (NLI) en japonés: dado un par de frases (premisa e hipótesis), clasifica su relación como implicación, contradicción o neutralidad. Es relevante porque ofrece una alternativa ligera y de código abierto para tareas de comprensión textual en japonés, con resultados competitivos (93,64% de precisión en test) y la posibilidad de ejecutarse en CPU mediante cuantización GGUF.

Con 85,8 millones de parámetros, una longitud máxima de 128 tokens y soporte para japonés e inglés, el modelo está diseñado para entornos con recursos limitados donde no es viable desplegar modelos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder, custom_code) |
| Parametros totales | 85.825.043 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | GGUF (disponible en repositorio separado) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | CC BY-SA 4.0 (pesos); MIT (código del modelo) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en NexteraBERT v2, un encoder de tipo transformer con un componente denominado BGM2S mixer, que incluye un kernel opcional para CPU. El código del modelo es personalizado y requiere `trust_remote_code=True` para su carga en `transformers`.

El ajuste fino se realizó sobre el conjunto de datos JSNLI (JGLUE), que contiene 533.005 ejemplos de entrenamiento. La receta de entrenamiento utilizó una tasa de aprendizaje de 5e-5, 2 épocas, tamaño de lote de 64, weight decay de 0,01, optimizador AdamW con β = (0,9, 0,98), decaimiento lineal con 5% de warm-up, longitud máxima de 128 tokens y semilla 19. La selección del modelo se basó en la mejor puntuación media de validación, conservando la última época. El modelo base es NexteraBERTv2-JaEn-small, un encoder preentrenado en japonés e inglés.

## Capacidades

- Clasificación de pares de frases para inferencia de lenguaje natural (NLI) en japonés: implicación, contradicción y neutralidad.
- Procesamiento de texto en japonés e inglés.
- Inferencia ligera apta para CPU gracias a la disponibilidad de archivos GGUF cuantizados.
- Integración con la librería `transformers` mediante `AutoModelForSequenceClassification` y `trust_remote_code=True`.
- No dispone de soporte para tool calling, agentes, generación de texto libre, visión ni audio.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Clasificación de relaciones entre frases en japonés: el modelo permite determinar si una hipótesis se deduce de una premisa, la contradice o es neutral, con una precisión del 93,64% en el conjunto de test de JSNLI.
- Filtrado de contenido en pipelines de datos: puede utilizarse para detectar pares de frases contradictorias o redundantes en corpus japoneses antes de alimentar otros modelos.
- Evaluación de respuestas en sistemas de QA: dado un par pregunta-respuesta y una respuesta candidata, el modelo puede clasificar si la respuesta es consistente con la pregunta.
- Detección de inconsistencias en bases de conocimiento: comparar afirmaciones extraídas de distintas fuentes y clasificar su relación lógica para marcar posibles contradicciones.
- Sistemas de moderación de contenido: clasificar si una afirmación de un usuario contradice una política o declaración de referencia.
- Investigación en PLN japonesa: servir como línea base reproducible para experimentos de NLI en japonés, con receta de entrenamiento documentada y resultados comparables en JGLUE.
- Despliegue en entornos con recursos limitados: al ser un modelo de 85,8M de parámetros con versión GGUF, puede ejecutarse en CPU para tareas de clasificación por lotes sin necesidad de GPU.

## Benchmarks y rendimiento

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | accuracy | 93,64 |
| test | MCC | 90,47 |

La model card del modelo base NexteraBERTv2-JaEn-small reporta 93,09 para JSNLI, correspondiente a la precisión media de test de los cinco modelos de la validación cruzada de 5 pliegues. El repositorio actual contiene la misma configuración entrenada una vez más sobre los 533.005 ejemplos de entrenamiento completos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (85,8M parámetros × 4 bytes), alrededor de 0,17 GB en fp16, y menos de 0,1 GB en cuantizaciones GGUF de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere GPU de gama alta. Funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`), y GGUF mediante NexteraBERTv2.cpp (basado en ggml). No se menciona soporte para vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-jsnli | 85,8M | 128 tokens | NLI (japonés) | CC BY-SA 4.0 (pesos) / MIT (código) | Hugging Face, GGUF |
| NexteraBERTv2-JaEn-small | 85,8M | no disponible | Encoder base (ja/en) | MIT | Hugging Face |
| Modelos JGLUE JSNLI (referencia) | no disponible | no disponible | NLI (japonés) | no disponible | no disponible |

No se dispone de datos detallados de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: al ser un modelo de clasificación (no generativo), el riesgo de alucinación es bajo, pero puede producir clasificaciones erróneas en pares de frases ambiguos o fuera de dominio.
- Limitación de contexto: la longitud máxima de entrenamiento es de 128 tokens, por lo que frases más largas pueden truncarse y perder información.
- Limitación de idioma: entrenado principalmente para japonés e inglés; el rendimiento en otros idiomas no está documentado.
- Restricción de licencia: los pesos están bajo CC BY-SA 4.0, lo que exige atribución y compartir igual cualquier obra derivada. El código del modelo es MIT. Para uso comercial, deben respetarse las condiciones de CC BY-SA 4.0.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código personalizado del autor.
- El modelo está diseñado exclusivamente para clasificación de pares de frases; no es adecuado para generación de texto ni otras tareas generativas.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsnli
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Versión GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsnli-gguf
- Repositorio GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
