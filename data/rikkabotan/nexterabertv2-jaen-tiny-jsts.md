# RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts

## Resumen

NexteraBERTv2-JaEn-tiny-jsts es un modelo encoder de 52,1 millones de parámetros desarrollado por RikkaBotan, un investigador independiente japonés, obtenido mediante fine-tuning del encoder bilingüe japonés-inglés NexteraBERTv2-JaEn-tiny sobre el conjunto JSTS de JGLUE (Japanese General Language Understanding Evaluation). La tarea es la estimación de similitud semántica de pares de frases (regresión de una puntuación continua), una de las tareas clásicas de comprensión de lenguaje natural en japonés.

El modelo está pensado para aplicaciones que necesitan puntuar la similitud entre dos textos en japonés o inglés con un coste computacional muy bajo: búsqueda semántica, deduplicación de contenidos, filtrado de pares de preguntas-respuestas o sistemas de recomendación basados en texto. Su tamaño reducido (52,1 M de parámetros, repositorio de 0,2 GB) permite ejecutarlo en CPU y en GPU de consumo.

La relevancia actual radica en que combina una arquitectura encoder propia (NexteraBERT v2, con mixer BGM2S) con una receta de fine-tuning reproducible y publicada (semilla, hiperparámetros y selección de modelo documentados), además de ofrecer conversión a GGUF mediante el proyecto NexteraBERTv2.cpp para despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder transformer con mixer BGM2S), con cabeza de clasificación/regresión para AutoModelForSequenceClassification |
| Parámetros totales | 52.057.487 (52,1 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en fine-tuning) |
| Tipos de cuantización | GGUF (disponible en el repositorio NexteraBERTv2-JaEn-tiny-jsts-gguf); niveles concretos no disponibles |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | CC BY-SA 4.0 para los pesos; código del modelo MIT |
| Formato de pesos | safetensors (model.safetensors); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte del encoder preentrenado NexteraBERTv2-JaEn-tiny (52,1 M de parámetros, licencia MIT), una arquitectura propia del autor denominada NexteraBERT v2 que incorpora un mixer BGM2S (con un kernel opcional de CPU en `bgm_kernels.py`). Sobre ese encoder se añade una cabeza de regresión para producir una puntuación de similitud entre dos frases. El código del modelo se distribuye dentro del propio repositorio (`modeling_nexterabert_v2_hf.py`, `modeling_nexterabert_v2.py`, `configuration_nexterabert_v2.py`), por lo que es necesario cargarlo con `trust_remote_code=True`.

El fine-tuning se realizó sobre JSTS (JGLUE), con 12.451 ejemplos de entrenamiento. La receta documentada es: learning rate 5e-5, 2 épocas, batch size 32, weight decay 0,01, optimizador AdamW con β = (0,9, 0,98), schedule de decaimiento lineal con 5 % de warm-up, longitud máxima de 128 tokens y semilla 19. La selección de hiperparámetros y épocas se hizo por mejor puntuación media de validación, conservando la última época. El autor indica que el modelo de este repositorio es la misma configuración reentrenada una vez sobre los 12.451 ejemplos completos, frente a la media de 5 pliegues de validación cruzada reportada en la model card del modelo base. No se documenta en la información disponible el número de tokens de preentrenamiento del encoder base ni si hubo fases de RLHF o DPO (en un encoder de clasificación no es lo habitual).

## Capacidades

- Estimación de similitud semántica entre pares de frases (regresión de una puntuación continua), en japonés e inglés.
- Clasificación de pares de texto mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Procesamiento bilingüe ja/en, adecuado para corpus mixtos o pares de frases en ambos idiomas.
- Inferencia en CPU gracias al tamaño reducido y al kernel opcional de CPU del mixer BGM2S.
- Conversión y cuantización a GGUF mediante el proyecto NexteraBERTv2.cpp (basado en ggml) para despliegue local.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un encoder de clasificación/regresión.

## Casos de uso

- Búsqueda semántica y recuperación de documentos: el modelo puntúa la similitud entre una consulta y los pasajes candidatos en japonés o inglés; con 128 tokens de contexto es adecuado para frases cortas, títulos y fragmentos breves, y su tamaño permite indexar y reordenar resultados en CPU.
- Deduplicación de contenidos: comparar títulos o resúmenes de noticias, fichas de producto o entradas de FAQ para detectar duplicados o cuasi-duplicados mediante un umbral sobre la puntuación de similitud.
- Filtrado de pares pregunta-respuesta: en la construcción de datasets de entrenamiento o en sistemas de FAQ, puntuar la correspondencia entre pregunta del usuario y respuesta candidata para descartar pares poco relacionados.
- Sistemas de recomendación basados en texto: calcular la afinidad entre descripciones de artículos, perfiles o publicaciones y el historial textual del usuario, usando la puntuación como señal de ranking.
- Clasificación de pares en pipelines de moderación o control de calidad: detectar si dos afirmaciones o dos versiones de un texto son semánticamente equivalentes, por ejemplo para verificar traducciones o parafraseos.
- Evaluación de sistemas de paráfrasis o traducción: usar la puntuación de similitud como métrica automática complementaria en pipelines de evaluación de modelos de generación o traducción ja-en.
- Despliegue en entornos con recursos limitados: al ser un encoder de 52,1 M de parámetros con versión GGUF, puede ejecutarse en servidores sin GPU o en dispositivos edge para tareas de puntuación de similitud en tiempo real.

## Benchmarks y rendimiento

Resultados publicados en la model card (puntuaciones multiplicadas por 100) sobre el split de test de JSTS:

| Split | Métrica | Puntuación |
|---|---|---:|
| test | Pearson | 89,99 |
| test | Spearman | 85,75 |

La model card del modelo base NexteraBERTv2-JaEn-tiny reporta 85,63 para JSTS, correspondiente a la media de Spearman en test de los cinco modelos de la validación cruzada de 5 pliegues. Este repositorio contiene la misma configuración reentrenada una vez sobre los 12.451 ejemplos de entrenamiento. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que además no aplican a un encoder de similitud.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (52,1 M de parámetros, unos 208 MB de pesos) y en torno a 100-150 MB en cuantizaciones GGUF de 4-8 bits; el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, GPUs de portátil e incluso en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual y en GPUs integradas; también en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el código propio del modelo), y GGUF mediante NexteraBERTv2.cpp (basado en ggml) para ejecución local. No se documenta soporte para vLLM, TGI, Ollama o llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo y la longitud máxima de 128 tokens, se espera una latencia muy baja en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks de modelos comparables (por ejemplo, otros encoders japonés-inglés ajustados a JSTS), por lo que la comparativa cuantitativa no está disponible. A modo de referencia estructural:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jsts | 52,1 M | 128 tokens | Regresión de similitud (JSTS) | CC BY-SA 4.0 (pesos), MIT (código) | Hugging Face + GGUF |
| NexteraBERTv2-JaEn-tiny (base) | 52,1 M | no disponible | Encoder preentrenado ja/en | MIT | Hugging Face |
| Otros encoders ja/en ajustados a JSTS | no disponible | no disponible | Regresión de similitud | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado sobre JGLUE (JSTS), hereda las características y posibles sesgos del corpus.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la puntuación de similitud es una estimación y puede ser poco fiable en pares con negación, ambigüedad o dominio muy alejado del corpus de entrenamiento.
- Limitaciones de contexto e idioma: la longitud máxima usada en fine-tuning es de 128 tokens, por lo que textos más largos se truncan; el soporte se limita a japonés e inglés.
- Restricciones de licencia: los pesos se distribuyen bajo CC BY-SA 4.0 (porque JGLUE/JSTS es CC BY-SA 4.0), lo que implica obligaciones de atribución y compartir igual para obras derivadas; el código del modelo es MIT. Verificar la compatibilidad con el uso comercial previsto.
- Caveats para producción: es obligatorio cargar el modelo con `trust_remote_code=True` porque el código del modelo está incluido en el repositorio; conviene revisar dicho código antes de desplegarlo. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa. No se documentan niveles concretos de cuantización GGUF ni métricas de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Versión GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts-gguf
- Repositorio GitHub (NexteraBERTv2.cpp, conversión y cuantización GGUF): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
