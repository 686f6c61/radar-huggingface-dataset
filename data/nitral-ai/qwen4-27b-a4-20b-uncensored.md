# Nitral-AI/Qwen4-27B-A4.20B-Uncensored

## Resumen

Qwen4-27B-A4.20B-Uncensored es un modelo multimodal de tipo image-text-to-text derivado del checkpoint Qwen4-35B-A3B-Uncensored publicado por OpenUncensored, a su vez basado en el Qwen4-35B-A3B de Qwen. Lo desarrolla Nitral-AI y se distribuye con licencia Apache 2.0. Se trata de una variante "uncensored" (sin las capas de alineamiento de seguridad del modelo original) a la que se ha aplicado una poda de expertos mediante la tecnica REAP, reduciendo el numero de expertos enrutados por capa de 256 a 192.

El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original: 40 capas en el backbone de lenguaje, un experto compartido por capa y un cabezal de prediccion multi-token (MTP). La poda elimina 64 expertos por capa (8.05B parametros de expertos enrutados en total) y reduce el checkpoint BF16 de 113.65 GB a 97.13 GB, un ahorro de 16.52 GB (aproximadamente el 14,5%). Ademas, el release eleva el top-k de enrutamiento de 8 a 15 expertos por token, lo que incrementa los parametros activos por token generado.

La designacion "A4.20B" indica unos 4.20B de parametros activos del backbone de lenguaje por cada token de texto generado, contando expertos enrutados seleccionados, experto compartido y pesos densos, pero excluyendo la tabla de embeddings de entrada, el modulo Engram (tabla de embeddings n-gram de 20.48B pesos escalares y 40.96 GB en BF16), el modulo de vision y el cabezal MTP. El modelo mantiene el limite de posiciones del original en 1.048.576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con modulo de vision y cabezal MTP |
| Parametros totales | 27.425.871.728 (indexados en safetensors); 48.56B incluyendo Engram, vision y MTP |
| Parametros activos | ~4.20B por token de texto generado (backbone de lenguaje) |
| Longitud de contexto | 1.048.576 tokens (limite de configuracion; longitud practica segun runtime y memoria) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 33 shards indexados) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas en el backbone de lenguaje. Cada capa contiene 192 expertos enrutados (frente a los 256 del modelo base) mas un experto compartido. El enrutamiento selecciona 15 expertos enrutados por token, frente a los 8 del original, lo que anade aproximadamente 881M parametros de expertos por token. El cabezal MTP tambien conserva 192 expertos enrutados y fue actualizado a partir de la revision de pesos de Qwen. El checkpoint incluye los pesos de vision y la tabla de embeddings n-gram completa (Engram), que suma 20.48B pesos escalares y ocupa 40.96 GB en BF16.

El proceso de poda empleo la implementacion REAP de Unsloth con soporte local para Qwen4. La calibracion se realizo por capas, puntuando los expertos enrutados y eliminando 64 por capa de lenguaje, lo que supone 8.05B parametros de expertos enrutados eliminados del backbone. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. El autor indica que los resultados comparativos de calidad, precision en contexto largo, precision de vision y throughput estan pendientes de publicacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con pesos de vision incluidos en el checkpoint.
- Razonamiento multi-paso y generacion de codigo, heredados del modelo base Qwen4 (no verificados de forma independiente en esta variante).
- Prediccion multi-token (MTP) mediante cabezal dedicado, orientada a decodificacion especulativa y aceleracion de generacion.
- Soporte de contexto muy largo segun configuracion (hasta 1.048.576 posiciones), sujeto a memoria disponible en el runtime.
- Modo "uncensored": ausencia de las capas de rechazo y alineamiento de seguridad del modelo original.
- Soporte de tool calling y function calling: no confirmado de forma explicita en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre poda de expertos en MoE: el modelo sirve como caso de estudio reproducible de la tecnica REAP aplicada a un MoE multimodal de 40 capas, permitiendo comparar la variante top-15 con la variante top-8 companion release sobre los mismos pesos almacenados.
- Experimentacion con contexto largo: con un limite de configuracion de 1.048.576 tokens, es adecuado para tareas de resumen y analisis de documentos extensos o corpus de codigo, siempre que el hardware soporte la ventana efectiva.
- Analisis de imagenes y texto combinados: el checkpoint incluye los pesos de vision, por lo que puede emplearse en tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados o respuesta a preguntas sobre capturas, en ingles.
- Generacion de texto sin filtros de seguridad para investigacion de alineamiento: util para estudiar comportamientos del modelo sin capas de rechazo, en entornos controlados y con supervision.
- Evaluacion comparativa de eficiencia: la reduccion de 113.65 GB a 97.13 GB en BF16 permite medir el impacto de la poda en latencia y calidad frente al modelo base de 35B.
- Prototipado de pipelines multimodales con transformers: al estar en formato safetensors y libreria transformers, se integra directamente en flujos de experimentacion con Python.
- Decodificacion especulativa con MTP: el cabezal de prediccion multi-token podado puede emplearse para estudiar tecnicas de aceleracion de inferencia en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados comparativos de calidad, precision en contexto largo, precision de vision y throughput estan pendientes.

## Requisitos de hardware

- VRAM estimada en BF16: el checkpoint ocupa 97.13 GB en disco (33 shards), por lo que la inferencia en BF16 requiere al menos esa cantidad de memoria, mas overhead de activaciones y cache KV; en la practica, varios cientos de GB para contextos largos.
- GPU recomendadas en BF16: configuraciones multi-GPU con A100 80GB, H100 80GB o superiores; no cabe en una sola GPU de 80 GB en BF16.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090 con 24 GB) en BF16; requeriria cuantizacion, de la que no se dispone informacion publicada para esta variante.
- Opciones de despliegue: transformers (libreria declarada), con soporte de endpoints compatibles segun tags; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor senala que dependen del runtime y del hardware, y que el aumento de top-8 a top-15 incrementa los parametros activos por token en unos 881M.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-27B-A4.20B-Uncensored | 27.43B (48.56B con Engram, vision y MTP) | ~4.20B | 1.048.576 | apache-2.0 | Variante podada con REAP, top-15 |
| Qwen4-35B-A3B-Uncensored (modelo base) | 35.04B backbone (56.82B con Engram, vision y MTP) | ~3B (top-8) | 1.048.576 | no disponible en esta ficha | 256 expertos enrutados por capa, 113.65 GB BF16 |
| Qwen4-27B-A3B-Uncensored (companion release) | 27B (mismos pesos almacenados) | ~3B (top-8) | 1.048.576 | no disponible en esta ficha | Misma poda, enrutamiento top-8; mismo footprint BF16 |

Los datos de rendimiento comparativo entre estas variantes no estan publicados en la informacion disponible.

## Limitaciones y advertencias

- Modelo "uncensored": carece de las capas de rechazo y alineamiento de seguridad del original, lo que implica riesgo de generar contenido danino, ofensivo o ilegal; no apto para despliegue publico sin moderacion externa.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La poda de expertos y el cambio de top-8 a top-15 pueden alterar el comportamiento de generacion respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de fidelidad publicadas para esta variante.
- El limite de contexto de 1.048.576 tokens es una restriccion de configuracion; la longitud practica depende del runtime y de la memoria disponible, y puede ser muy inferior.
- El modelo base es a su vez un finetune "uncensored" de Qwen4-35B-A3B, por lo que hereda posibles sesgos del modelo original y de su proceso de finetune, no documentados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad legal y etica sobre el contenido generado.
- El checkpoint es BF16 de gran tamano (97.13 GB); no se dispone de cuantizaciones publicadas, lo que limita su despliegue en hardware modesto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad ni reportes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nitral-AI/Qwen4-27B-A4.20B-Uncensored
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Model card upstream de Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision de pesos MTP de Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Companion release top-8: https://huggingface.co/Nitral-AI/Qwen4-27B-A3B-Uncensored
