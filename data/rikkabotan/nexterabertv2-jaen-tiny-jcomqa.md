# RikkaBotan/NexteraBERTv2-JaEn-tiny-jcomqa

## Resumen

NexteraBERTv2-JaEn-tiny-jcomqa es un modelo encoder de tipo multiple-choice desarrollado por RikkaBotan, un investigador independiente japones. Se trata de un ajuste fino (fine-tuning) del encoder NexteraBERTv2-JaEn-tiny, de 52,1 millones de parametros, sobre el conjunto de datos JComQA (JCommonsenseQA) del benchmark JGLUE, orientado a tareas de seleccion de respuesta correcta en japones e ingles.

El modelo resuelve el problema de la respuesta a preguntas de sentido comun en formato de opcion multiple: dado un enunciado y varias alternativas, asigna una puntuacion a cada opcion para seleccionar la mas plausible. Su relevancia radica en que ofrece una alternativa compacta (0,2 GB en el repositorio) para tareas de comprension lectora y razonamiento en japones, con un rendimiento reportado de 78,28 de accuracy y 72,87 de MCC en el split de test.

Al estar construido sobre un encoder ligero y disponer de versiones cuantizadas en GGUF, es adecuado para entornos con recursos limitados, despliegue en CPU y escenarios de evaluacion rapida de opciones multiples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder, con mezclador BGM2S) |
| Parametros totales | 52.057.487 (52,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con longitud maxima de 64 tokens) |
| Tipos de cuantizacion | GGUF (version cuantizada publicada aparte) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); codigo del repositorio MIT |
| Formato de pesos | safetensors (model.safetensors); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo se basa en NexteraBERT v2, un encoder transformer con un componente denominado BGM2S mixer, cuyo codigo de modelo se incluye en el repositorio (requiere `trust_remote_code=True`). El repositorio incluye tambien un kernel opcional de CPU para el mezclador BGM2S (`bgm_kernels.py`). La tarea se resuelve mediante una cabeza de clasificacion multiple-choice sobre el encoder preentrenado.

El ajuste fino se realizo sobre JComQA (JCommonsenseQA) del benchmark JGLUE, con 8.939 ejemplos de entrenamiento. La receta utilizada fue: learning rate 5e-5, 2 epocas, batch size 32, weight decay 0,01, optimizador AdamW con beta = (0,9; 0,98), schedule de decaimiento lineal con 5% de warm-up, longitud maxima de 64 tokens y semilla 19. La seleccion de hiperparametros se hizo por mejor puntuacion media de validacion, conservando la ultima epoca. Este repositorio contiene la configuracion entrenada una vez sobre todos los ejemplos de entrenamiento, a diferencia de la validacion cruzada de 5 folds reportada en la model card del modelo base.

## Capacidades

- Clasificacion multiple-choice: asigna puntuaciones a opciones candidatas para seleccionar la respuesta correcta.
- Comprension de preguntas de sentido comun en japones (tarea JComQA).
- Soporte bilingue japones-ingles segun los metadatos del modelo.
- Inferencia sobre encoder con salida de logits por opcion.
- No dispone de generacion de texto libre, tool calling, modo thinking, vision ni audio.
- No es un modelo de agentes ni de razonamiento multi-paso autonomo.

## Casos de uso

- Evaluacion de sistemas de QA de sentido comun en japones: el modelo puntua cada opcion de respuesta y permite medir accuracy y MCC frente a un conjunto de referencia, util para validar pipelines de comprension lectora.
- Sistemas de seleccion de respuesta en formularios o cuestionarios: dado un enunciado y opciones predefinidas, el modelo elige la alternativa mas probable, integrable en flujos de atencion automatizada con opciones cerradas.
- Filtrado y ranking de candidatos en motores de busqueda de preguntas frecuentes: puntuar respuestas candidatas para reordenar resultados en un FAQ japones.
- Clasificacion de intenciones con opciones cerradas: usar el modelo como clasificador multiple-choice para enrutar consultas de usuarios hacia categorias predefinidas.
- Evaluacion comparativa de encoders ligeros: al ser un modelo de 52,1 M de parametros con version GGUF, sirve como baseline rapido en CPU para experimentos de investigacion en NLP japones.
- Despliegue en entornos con recursos limitados: su tamano (0,2 GB) y la disponibilidad de cuantizacion GGUF permiten ejecutarlo en CPU o en GPUs de gama baja para tareas de clasificacion en tiempo real.
- Investigacion academica reproducible: la receta de ajuste fino y la semilla estan documentadas, lo que facilita replicar o comparar experimentos sobre JGLUE.

## Benchmarks y rendimiento

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | accuracy | 78,28 |
| test | MCC | 72,87 |

La model card del modelo base NexteraBERTv2-JaEn-tiny reporta 79,02 para JComQA, correspondiente a la accuracy media de test de los cinco modelos de la validacion cruzada de 5 folds. Este repositorio contiene la misma configuracion entrenada una vez sobre todos los 8.939 ejemplos de entrenamiento, por lo que la cifra de 78,28 corresponde a ese entrenamiento unico.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 52,1 M de parametros en precision completa (fp32) el modelo ocupa aproximadamente 0,2 GB, y en cuantizacion GGUF aun menos.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090 o incluso GPUs integradas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, y tambien en CPU.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), y conversion/quantizacion GGUF mediante NexteraBERTv2.cpp basado en ggml; no se mencionan integraciones con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jcomqa | 52,1 M | no disponible (entrenado a 64 tokens) | multiple-choice (JComQA) | CC BY-SA 4.0 (pesos) | Hugging Face y GGUF |
| NexteraBERTv2-JaEn-tiny (base) | 52,1 M | no disponible | encoder preentrenado | MIT (codigo) | Hugging Face |
| Otros modelos JGLUE | no disponible | no disponible | multiple-choice / QA | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks de otros modelos comparables sobre JComQA, por lo que la comparativa se limita al modelo base y a la ausencia de datos de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre JComQA, hereda los sesgos del corpus japones de sentido comun.
- Riesgo de alucinacion: el modelo no genera texto libre, sino que puntua opciones; el riesgo se limita a seleccionar una opcion incorrecta, no a inventar contenido.
- Limitaciones de contexto: la longitud maxima usada en el ajuste fino es de 64 tokens, lo que restringe enunciados y opciones largos; no se especifica la longitud de contexto arquitectonica.
- Limitaciones de idioma: orientado a japones e ingles; el rendimiento en otros idiomas no esta documentado.
- Restricciones de licencia: los pesos se publican bajo CC BY-SA 4.0 por el uso de datos JGLUE con esa licencia; el uso comercial exige cumplir las condiciones de atribucion y compartir igual. El codigo del repositorio es MIT.
- Caveat de produccion: requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo del repositorio; conviene revisar el codigo antes de desplegarlo.
- El modelo esta disenado exclusivamente para tareas de opcion multiple; no debe usarse para generacion, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcomqa
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Version GGUF cuantizada: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcomqa-gguf
- Repositorio GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
