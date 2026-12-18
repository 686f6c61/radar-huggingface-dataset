# RikkaBotan/NexteraBERTv2-JaEn-small-jsick

## Resumen

NexteraBERTv2-JaEn-small-jsick es un modelo encoder de clasificación de texto para japonés e inglés, desarrollado por el investigador independiente RikkaBotan. Se trata de un fine-tuning de NexteraBERTv2-JaEn-small (85,8 M de parámetros) sobre el conjunto de datos JSICK de JGLUE, orientado a la tarea de inferencia de relación semántica entre pares de frases (clasificación de similitud/entailment).

El modelo parte del encoder preentrenado NexteraBERTv2-JaEn-small y se ajusta con 4.500 ejemplos de entrenamiento durante 5 épocas, con una longitud máxima de 128 tokens. Su relevancia radica en ofrecer una alternativa compacta y bilingüe (japonés-inglés) para tareas de clasificación de pares de frases, con pesos publicados en safetensors y también en GGUF cuantizado para inferencia en CPU.

Alcanza un 89,99 % de accuracy y un MCC de 81,44 en el split de test de JSICK, lo que lo sitúa como un modelo ligero y desplegable en hardware modesto para tareas de clasificación semántica en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder, con mixer BGM2S) |
| Parametros totales | 85.825.043 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | GGUF (disponible en repositorio aparte) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | CC BY-SA 4.0 (pesos); código MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en NexteraBERT v2, un encoder de la familia BERT con un componente denominado mixer BGM2S (incluye un kernel opcional de CPU en `bgm_kernels.py`). El repositorio incluye código de modelo personalizado (`modeling_nexterabert_v2.py`, `modeling_nexterabert_v2_hf.py` y `configuration_nexterabert_v2.py`), por lo que requiere `trust_remote_code=True` para cargarse con `transformers`. La tarea es de clasificación de secuencias (`AutoModelForSequenceClassification`), con una cabeza de clasificación añadida sobre el encoder.

El fine-tuning se realizó sobre el conjunto JSICK de JGLUE con los siguientes hiperparámetros: learning rate 5e-5, 5 épocas, batch size 32, weight decay 0,01, optimizador AdamW con β = (0,9, 0,98), schedule de decaimiento lineal con 5 % de warm-up, longitud máxima de 128 tokens y semilla 19. La selección de modelo se hizo por mejor puntuación media de validación, conservando la última época. El repositorio contiene un único entrenamiento sobre los 4.500 ejemplos de entrenamiento; la tabla de JGLUE del modelo base reporta 90,46 para JSICK como media de cinco semillas.

## Capacidades

- Clasificación de pares de frases (inferencia de relación semántica / similitud) en japonés e inglés.
- Clasificación de texto de una sola frase (la API de tokenizador acepta un segundo argumento opcional).
- Procesamiento bilingüe japonés-inglés en un mismo modelo.
- Inferencia en CPU mediante los kernels GGUF del proyecto NexteraBERTv2.cpp.
- No dispone de generación de texto, tool calling, agentes, visión ni modo de razonamiento: es un encoder de clasificación.

## Casos de uso

- Búsqueda semántica y deduplicación de pares de frases: el modelo clasifica si dos frases en japonés o inglés mantienen una relación semántica determinada, útil para filtrar duplicados o agrupar documentos similares en pipelines de datos.
- Sistemas de preguntas y respuestas basados en recuperación: puede puntuar la relación entre una pregunta y un pasaje candidato para reordenar resultados en un pipeline de RAG ligero.
- Moderación y filtrado de contenido: clasificación de pares de textos para detectar coincidencias o relaciones entre mensajes en plataformas bilingües japonés-inglés.
- Análisis de paráfrasis en corpus japoneses: detección de reformulaciones entre frases para tareas de aumento de datos o control de calidad de traducciones.
- Clasificación en entornos con recursos limitados: con 85,8 M de parámetros y cuantización GGUF, puede ejecutarse en CPU para tareas de clasificación por lotes sin GPU.
- Evaluación de calidad de traducción automática: comparar frases fuente y destino en pares japonés-inglés para estimar equivalencia semántica.
- Investigación en NLP japonés: punto de partida para fine-tuning adicional sobre tareas JGLUE con un encoder compacto y bilingüe.

## Benchmarks y rendimiento

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | accuracy | 89,99 |
| test | MCC | 81,44 |

Las puntuaciones están multiplicadas por 100. La tabla de JGLUE del modelo base NexteraBERTv2-JaEn-small reporta 90,46 para JSICK como media de cinco semillas; este repositorio contiene un único entrenamiento sobre los 4.500 ejemplos de entrenamiento. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (85,8 M de parámetros, aproximadamente 343 MB de pesos en fp32; ~172 MB en fp16). El tamaño del repositorio es de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere GPU de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, y GGUF mediante NexteraBERTv2.cpp (proyecto basado en ggml) para inferencia en CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-jsick | 85,8 M | 128 tokens | CC BY-SA 4.0 (pesos) | Hugging Face, GGUF |
| NexteraBERTv2-JaEn-small (base) | 85,8 M | no disponible | MIT (encoder) | Hugging Face |
| Otros modelos JSICK/JGLUE | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de clasificación, pero la salida se limita a las etiquetas definidas en el config; no genera texto.
- Limitaciones de contexto: longitud máxima de 128 tokens, lo que restringe el análisis a pares de frases cortas.
- Limitaciones de idioma: solo japonés e inglés; no se ha evaluado en otros idiomas.
- Restricciones de licencia: los pesos están bajo CC BY-SA 4.0 (obligación de compartir bajo la misma licencia y atribución), debido a que el dataset JSICK tiene esa licencia; el código del modelo es MIT.
- Caveat de producción: requiere `trust_remote_code=True` por el código personalizado del modelo, lo que implica ejecutar código del repositorio; conviene auditar `modeling_nexterabert_v2.py` antes de desplegar.
- El repositorio contiene un único entrenamiento (semilla 19) sobre los 4.500 ejemplos; la variabilidad entre semillas no está documentada en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsick
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- GGUF cuantizado: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsick-gguf
- GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
