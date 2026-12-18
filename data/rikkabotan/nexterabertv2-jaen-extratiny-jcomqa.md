# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcomqa

## Resumen

NexteraBERTv2-JaEn-extratiny-jcomqa es un modelo encoder de tipo multiple-choice desarrollado por RikkaBotan, un investigador independiente japones. Se trata de un fine-tuning del encoder bilingue japones-ingles NexteraBERTv2-JaEn-extratiny (31,5 millones de parametros) sobre el conjunto de datos JComQA, perteneciente al benchmark JGLUE (Japanese General Language Understanding Evaluation). El modelo resuelve tareas de seleccion de respuesta correcta entre varias opciones dadas una pregunta en japones, y su relevancia radica en ofrecer una alternativa compacta (0,1 GB de repositorio) para evaluacion de comprension lectora y sentido comun en japones con un rendimiento competitivo (74,44 de accuracy en test).

El modelo emplea una arquitectura encoder con un mixer propietario denominado BGM2S, codigo personalizado que requiere `trust_remote_code=True` para cargarse en `transformers`. Se distribuye bajo licencia CC BY-SA 4.0 en los pesos (heredada del dataset JGLUE) y MIT en el codigo, con soporte para cuantizacion GGUF a traves del proyecto NexteraBERTv2.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer con mixer BGM2S (NexteraBERT v2) |
| Parametros totales | 31.469.327 (31,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | GGUF (disponible en repositorio separado NexteraBERTv2-JaEn-extratiny-jcomqa-gguf) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); MIT (codigo del modelo y encoder preentrenado) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en el encoder preentrenado NexteraBERTv2-JaEn-extratiny, una arquitectura encoder con un componente denominado BGM2S mixer que sustituye o complementa la atencion estandar. El codigo del modelo (`modeling_nexterabert_v2.py`, `configuration_nexterabert_v2.py`) se incluye en el repositorio y requiere `trust_remote_code=True`. El repositorio incluye tambien un kernel opcional de CPU para el mixer BGM2S (`bgm_kernels.py`).

El fine-tuning se realizo sobre JComQA (JCommonsenseQA, parte de JGLUE) con los siguientes hiperparametros: learning rate 5e-5, 2 epocas, batch size 32, weight decay 0,01, optimizador AdamW con beta = (0,9, 0,98), schedule de decaimiento lineal con 5% de warm-up, longitud maxima de 64 tokens y semilla 19. El conjunto de entrenamiento contiene 8.939 ejemplos. La seleccion de hiperparametros se hizo por mejor puntuacion media de validacion, conservando la ultima epoca. No se mencionan tecnicas de RLHF ni DPO, propias de modelos generativos, al tratarse de un encoder discriminativo.

## Capacidades

- Seleccion de respuesta multiple (multiple-choice) en japones e ingles: dado un enunciado y varias opciones, devuelve logits por opcion.
- Comprension de sentido comun en japones (tarea JComQA de JGLUE).
- Clasificacion de pares (pregunta, opcion) mediante `AutoModelForMultipleChoice`.
- Soporte bilingue ja/en heredado del encoder preentrenado.
- Inferencia en CPU mediante kernel opcional BGM2S (`bgm_kernels.py`).
- Exportacion y cuantizacion a GGUF mediante NexteraBERTv2.cpp.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un encoder discriminativo.

## Casos de uso

- Evaluacion automatica de comprension lectora en japones: el modelo puntua opciones de respuesta a preguntas de sentido comun, adecuado por su tamano reducido (31,5 M) y su entrenamiento especifico en JComQA.
- Sistemas de quiz o examenes automatizados en japones: integrado en un pipeline que formule preguntas con opciones y seleccione la de mayor logit.
- Clasificacion de intenciones con opciones cerradas: dado un texto y un conjunto de etiquetas candidatas, el modelo puntua cada una como par (enunciado, opcion), util para enrutamiento de consultas en japones.
- Filtrado de respuestas en pipelines de QA: combinado con un modelo generativo, se usa como reranker de opciones candidatas en japones.
- Investigacion en NLP japones: punto de partida ligero para fine-tuning en otras tareas de JGLUE (JSTS, JNLI, JSQuAD) con recursos modestos.
- Despliegue en entornos con recursos limitados: al ocupar 0,1 GB y disponer de GGUF, puede ejecutarse en CPU o en dispositivos embebidos para tareas de seleccion cerrada.
- Baseline en experimentos de eficiencia: referencia para comparar arquitecturas encoder compactas frente a BERT-base en japones.

## Benchmarks y rendimiento

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | accuracy | 74,44 |
| test | MCC | 68,05 |

La model card del encoder base NexteraBERTv2-JaEn-extratiny reporta 75,07 en JComQA, correspondiente a la accuracy media de test de los cinco modelos de la validacion cruzada 5-fold. Este repositorio contiene la misma configuracion entrenada una vez mas sobre los 8.939 ejemplos de entrenamiento completos.

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (31,5 M de parametros, ~126 MB de pesos); con cuantizacion GGUF, decenas de MB.
- GPU recomendadas: cualquier GPU consumer es suficiente; no requiere GPU dedicada, funciona en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, y NexteraBERTv2.cpp (basado en ggml) para GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JComQA (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jcomqa | 31,5 M | 64 tokens | 74,44 accuracy / 68,05 MCC | CC BY-SA 4.0 (pesos) | Hugging Face + GGUF |
| NexteraBERTv2-JaEn-extratiny (base) | 31,5 M | no disponible | 75,07 (media 5-fold) | MIT (encoder) | Hugging Face |
| Otros modelos JGLUE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables (como BERT japones o modelos JGLUE de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo discriminativo: no genera texto ni mantiene conversaciones; solo puntua opciones.
- Longitud de contexto limitada a 64 tokens, lo que restringe preguntas y opciones largas.
- Rendimiento en test (74,44) ligeramente inferior a la media 5-fold del encoder base (75,07), esperable al entrenar una sola vez sobre el conjunto completo.
- Riesgo de sesgos heredados del corpus de preentrenamiento y de JCommonsenseQA, no cuantificados en la informacion disponible.
- Licencia CC BY-SA 4.0 en los pesos: obliga a compartir derivados bajo la misma licencia y a dar atribucion; el uso comercial es posible pero con esas condiciones.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; revisar `modeling_nexterabert_v2.py` antes de desplegar en produccion.
- Soporte bilingue ja/en, pero el fine-tuning es especifico de japones; el rendimiento en ingles no esta documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcomqa
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- GGUF cuantizado: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcomqa-gguf
- GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
