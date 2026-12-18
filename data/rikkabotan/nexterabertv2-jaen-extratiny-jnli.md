# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli

## Resumen

NexteraBERTv2-JaEn-extratiny-jnli es un modelo encoder de clasificación de texto en japonés e inglés, desarrollado por el investigador independiente RikkaBotan. Se trata de un ajuste fino del encoder NexteraBERTv2-JaEn-extratiny sobre la tarea JNLI del benchmark JGLUE (inferencia de relación entre frases en japonés), con 31,5 millones de parámetros totales. El modelo resuelve la clasificación de relaciones textuales (inferencia, contradicción y neutralidad) entre dos frases, una tarea fundamental para sistemas de búsqueda semántica, verificación de hechos y detección de duplicados.

Su relevancia radica en que ofrece una alternativa muy ligera (31,5M de parámetros, repositorio de 0,1 GB) con un rendimiento sólido en JNLI: 87,84 de accuracy y 78,78 de MCC en el split de test, frente al 87,16 reportado como media de validación cruzada de 5 folds en el modelo base. Está pensado para despliegue en entornos con recursos limitados, incluyendo CPU, y dispone de conversión a GGUF mediante el proyecto NexteraBERTv2.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder transformer con mezclador BGM2S) |
| Parámetros totales | 31.469.841 (~31,5M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 128 tokens) |
| Tipos de cuantización | GGUF (disponible en repositorio separado NexteraBERTv2-JaEn-extratiny-jnli-gguf) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | CC BY-SA 4.0 (pesos); MIT (código del modelo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en NexteraBERT v2, un encoder de la familia transformer con un componente denominado mezclador BGM2S (incluye un kernel opcional de CPU en `bgm_kernels.py`). El modelo base fue preentrenado en japonés e inglés, y este repositorio contiene el ajuste fino sobre JNLI (JGLUE), una tarea de clasificación de pares de frases con tres etiquetas (inferencia, contradicción, neutralidad).

El ajuste fino se realizó con los siguientes hiperparámetros: learning rate 5e-5, 2 épocas, batch size 64, weight decay 0,01, optimizador AdamW con β = (0,9, 0,98), schedule de decaimiento lineal con 5% de warm-up, longitud máxima de 128 tokens y semilla 19. El conjunto de entrenamiento JNLI contiene 20.073 ejemplos. La selección de modelo se hizo por mejor puntuación media de validación, conservando la última época. El modelo base reportaba 87,16 de accuracy media en validación cruzada de 5 folds; este repositorio entrena una configuración idéntica sobre todos los ejemplos de entrenamiento.

## Capacidades

- Clasificación de pares de frases en japonés e inglés (inferencia, contradicción, neutralidad) mediante `AutoModelForSequenceClassification`.
- Inferencia de relación textual (NLI) para verificación de hechos y detección de contradicciones.
- Procesamiento de texto monolingüe y bilingüe japonés-inglés.
- Ejecución en CPU gracias a su tamaño reducido y al kernel opcional de CPU del mezclador BGM2S.
- Conversión y cuantización a GGUF mediante NexteraBERTv2.cpp para despliegue ligero.
- No dispone de tool calling, capacidades de agente, generación de texto libre, visión ni audio; es un encoder de clasificación.

## Casos de uso

- Verificación de hechos en japonés: dado un par de frases (afirmación y evidencia), el modelo clasifica si la evidencia implica, contradice o es neutral respecto a la afirmación, útil en pipelines de fact-checking con corpus en japonés.
- Búsqueda semántica y reordenación de resultados: integrado como modelo de NLI en un pipeline de reranking, puntúa pares consulta-documento para mejorar la relevancia de resultados de búsqueda en japonés.
- Detección de duplicados y contenido contradictorio: en foros, bases de conocimiento o sistemas de atención al cliente, identifica pares de frases con relación de implicación o contradicción para fusionar o marcar entradas.
- Clasificación de pares en sistemas de preguntas y respuestas: valida si una respuesta candidata está respaldada por un pasaje de contexto, con coste de inferencia muy bajo (31,5M de parámetros, contexto de 128 tokens).
- Filtrado de datos de entrenamiento: en la construcción de datasets en japonés, detecta pares de ejemplos redundantes o contradictorios antes de incluirlos en el corpus.
- Despliegue en entornos con recursos limitados: al caber en CPU y disponer de GGUF cuantizado, es adecuado para servicios en dispositivos periféricos o contenedores sin GPU que necesiten clasificación de pares en japonés.
- Moderación de contenido basada en coherencia textual: comprueba si un mensaje de usuario contradice una política o una respuesta previa en conversaciones multi-turno (dentro del límite de 128 tokens por par).

## Benchmarks y rendimiento

| Split | Métrica | Puntuación |
|---|---|---:|
| test | accuracy | 87,84 |
| test | MCC | 78,78 |

Las puntuaciones están multiplicadas por 100. El modelo base reporta 87,16 de accuracy media en JNLI (media de los cinco modelos de validación cruzada de 5 folds); este repositorio entrena una configuración idéntica sobre los 20.073 ejemplos de entrenamiento completos. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB en fp32 (31,5M de parámetros, ~126 MB de pesos); aún menor en cuantización GGUF.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobrada; el modelo está diseñado para ejecutarse también en CPU.
- Cabe en cualquier GPU consumer y en CPU sin problemas; el repositorio incluye un kernel opcional de CPU para el mezclador BGM2S.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (código incluido en el repositorio), y GGUF mediante NexteraBERTv2.cpp (construido sobre ggml). No se mencionan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | JNLI (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jnli | 31,5M | 128 tokens (entrenamiento) | 87,84 (test) | CC BY-SA 4.0 (pesos) / MIT (código) | Hugging Face + GGUF |
| NexteraBERTv2-JaEn-extratiny (base) | 31,5M | No disponible | 87,16 (media CV 5 folds) | MIT (código) | Hugging Face |
| Otros modelos NLI en japonés (p. ej. BERT japonés ajustado en JGLUE) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables externos en la información proporcionada; la comparativa se limita al modelo base del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; al ser un ajuste sobre JNLI, hereda los sesgos del corpus JGLUE y del preentrenamiento bilingüe japonés-inglés.
- Riesgo de alucinación: al ser un encoder de clasificación, no genera texto libre; el riesgo se limita a clasificaciones erróneas en pares ambiguos o fuera de dominio.
- Limitaciones de contexto e idioma: longitud máxima de entrenamiento de 128 tokens por par de frases; solo soporta japonés e inglés; el rendimiento fuera de estos idiomas no está garantizado.
- Restricciones de licencia: los pesos se distribuyen bajo CC BY-SA 4.0 (obligación de compartir bajo la misma licencia y atribución), porque el ajuste se realizó sobre JGLUE (JNLI), también CC BY-SA 4.0. El código del modelo es MIT. Para uso comercial, revisar las obligaciones de share-alike de CC BY-SA 4.0.
- Caveats para producción: requiere `trust_remote_code=True` al cargar el modelo con `transformers`, lo que implica ejecutar código del repositorio; el modelo tiene 0 descargas y 0 likes en el Hub, por lo que carece de validación comunitaria; el repositorio ocupa 0,1 GB y la fecha de creación/actualización es diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Versión GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli-gguf
- Repositorio GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
