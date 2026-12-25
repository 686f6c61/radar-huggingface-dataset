# reaperdoesntknow/DualMind

## Resumen

DualMind es un modelo de lenguaje de 1,7B parámetros efectivos (2,03B en los metadatos del Hub) desarrollado por reaperdoesntknow / Convergent Intelligence LLC, publicado bajo licencia Apache 2.0. Implementa lo que el autor denomina "razonamiento de doble modalidad mental": un único conjunto de pesos que genera tres fases diferenciadas por etiquetas de rol (`explore`, `examine` y `response`), de modo que el modelo primero deriva libremente, luego se critica de forma adversarial y finalmente sintetiza una respuesta limpia.

La innovación principal es estructural: en lugar de un único flujo de cadena de pensamiento, el entrenamiento SFT (vía TRL) reestructura soluciones de inferencia lógica en ese bucle de tres fases, usando detección de disparadores ("check", "verify", "however", etc.) para separar derivación de verificación, con un respaldo posicional 70/30. El modelo parte de un Qwen3-1.7B refinado y "uncensored", y está orientado a dispositivos de borde y casos de razonamiento con autocorrección.

Es relevante ahora porque propone una alternativa de bajo coste a los sistemas multi-modelo: obtener diversidad cognitiva y detección de errores dentro de una sola arquitectura de 28 capas y 40.960 tokens de contexto, en lugar de orquestar varios modelos con arquitecturas distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), con GQA |
| Parametros totales | ~2,03B en metadatos del Hub; el autor indica "1.7B efectivos" |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16; cuantizaciones GGUF/INT8 no documentadas) |
| Idiomas soportados | No disponible (no se declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); tamano del repo 4,1 GB |

Datos adicionales de arquitectura: hidden size 2048, 28 capas, 16 cabezas de atencion Q y 8 KV, precision de entrenamiento BF16.

## Arquitectura y entrenamiento

DualMind es una adaptacion SFT de `reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored`, que a su vez desciende de `Disctil-Qwen3-1.7B` y de Qwen3-1.7B, segun la cadena de destilacion documentada en la model card. La arquitectura es la estándar de Qwen3 (decoder-only con agrupación de consultas para claves y valores), sin mecanismos híbridos ni atención lineal.

El entrenamiento se realizo mediante SFT con TRL, 512 pasos, tasa de aprendizaje 5e-6, en una H100 de Colab y en BF16. El dataset listado en los metadatos es `zai-org/LongWriter-6k`, aunque la model card cita como dataset de entrenamiento `KK04/LogicInference_OA`, con problemas de inferencia lógica reestructurados al formato DualMind: atribución de oraciones de derivación al bloque `explore`, de comprobacion al bloque `examine` y de respuesta final al bloque `response`, mediante deteccion de palabras de transicion y un fallback posicional 70/30. No se documenta RLHF ni DPO, ni el numero total de tokens de entrenamiento. El autor menciona en la model card que la siguiente iteracion usa `Crownelius/Opus-4.6-Reasoning-3300x` (2.160 muestras de razonamiento de Claude Opus 4.6), sin que exista confirmacion de que ese entrenamiento se haya publicado en este repositorio.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos estructurado en tres fases (`explore`, `examine`, `response`).
- Autocorreccion y critica adversarial dentro del mismo modelo mediante etiquetas de rol.
- Inferencia logica y demostraciones formales, el dominio principal del dataset de entrenamiento.
- Generacion de codigo y matematicas: capacidad heredada de Qwen3-1.7B, pero no verificada ni documentada por el autor.
- Conexion de herramientas y llamadas a funciones: no documentada en la model card.
- Modo de agentes y planificacion multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los idiomas no estan declarados en los metadatos.
- Capacidades de vision, audio o multimodalidad: no disponibles; el pipeline es exclusivamente de generacion de texto.
- Compatibilidad con text-generation-inference y con endpoints del Hub, segun los tags.

## Casos de uso

- Resolucion de problemas logicos y demostraciones: el modelo esta entrenado para responder a partir de un prompt que abre el bloque `explore`, completando la derivacion, la critica y la respuesta final. Es adecuado para ejercicios de inferencia logica formateados con esas etiquetas de rol.
- Verificacion automatica de argumentos: la fase `examine` permite reutilizar el modelo como critico de sus propias derivaciones o de derivaciones ajenas que se le presenten dentro del bloque `explore`, con menor coste que desplegar un segundo modelo.
- Generacion con autocorreccion en entorno de borde: con 1,7B parámetros efectivos y 2,03B totales, cabe en una GPU de consumo mediante cuantizacion, lo que permite desplegarlo en estaciones de trabajo o equipos locales con pesos en BF16 o cuantizacion no documentada.
- Pipeline de razonamiento en dos pasadas: el bucle `explore` / `examine` / `response` se puede usarse como plantilla fija en tareas de matematicas o programacion, seleccionando la salida del bloque `response` como respuesta al usuario y descartando los bloques internos.
- Investigacion sobre estructura dialectica en LLM: el modelo permite estudiar si la diversidad cognitiva se puede inducir mediante condicionamiento por rol en pesos compartidos frente a sistemas multi-modelo, con una sola arquitectura a batir.
- Generacion conversacional de texto general: hereda las capacidades de Qwen3-1.7B para chat y redaccion, aunque el ajuste se ha realizado sobre un dominio muy concreto de inferencia logica.
- Destilacion y ajuste de seguimiento: el repositorio sirve como base para experimentos que sustituyan la separacion heuristica de oraciones por datos con columnas separadas de razonamiento y solucion, como la iteracion descrita por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el diseno y el entrenamiento, pero no incluye datos de MMLU, HumanEval, GSM8K ni ninguna comparativa numerica.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 4,1 GB solo para pesos, más memoria para la caché de claves y valores; con el contexto completo de 40.960 tokens, la memoria adicional dependerá del tamaño de lote y puede superar al propio peso del modelo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM en BF16, o cantidades inferiores si se cuantiza (cuantizaciones no documentadas por el autor). El entrenamiento se realizo en H100.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX A5000 y similares, e incluso en GPUs de 8 GB con cuantizacion de 8 o 4 bits, aunque no se publican pesos GGUF en el repo.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference y endpoints del Hub segun los tags. No se documentan vLLM, llama.cpp, Ollama ni TGI con instrucciones propias.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DualMind | ~2,03B totales (1,7B efectivos) | 40.960 tokens | Apache 2.0 | Hugging Face, transformers, TGI |
| Qwen3-1.7B | 1,7B | 32.768 tokens (segun la familia Qwen3) | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768-131.072 tokens segun configuracion | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la tabla se limita a parámetros, contexto y licencia. DualMind se diferencia de sus comparables por la estructura de tres bloques con etiquetas de rol, orientada a autocorreccion, aunque sus capacidades generales no estan evaluadas en benchmarks publicos.

## Limitaciones y advertencias

- El ajuste se ha realizado sobre un dataset muy específico de inferencia lógica y con un único formato de prompt; fuera de ese formato, el bucle de tres bloques puede degradarse.
- No se declaran idiomas, por lo que el soporte multilingüe es incierto y debe validarse antes de usarlo en producción.
- Riesgo de alucinacion en la fase `explore`, que por diseño es libre y puede especular; solo la fase `response` debería exponerse al usuario, pero no hay garantía de que el modelo detecte todos los errores en `examine`.
- La model card menciona "uncensored" en el modelo base; aunque la licencia es Apache 2.0, las aplicaciones moderadas deben añadir filtros propios.
- Las cuantizaciones no están documentadas y no se han publicado pesos GGUF, lo que complica el despliegue en equipos con poca VRAM.
- El autor describe una iteración de entrenamiento en curso con otro dataset; los pesos actuales pueden quedar desactualizados y no hay indicación de estabilidad de la API de los bloques.
- No hay benchmarks ni evaluaciones independientes: la adopción en producción debería ir precedida de una evaluación propia sobre las tareas objetivo.
- Las descargas son de 2.141 con 0 likes, lo que indica poca validación comunitaria; el modelo procede de una organización de investigación pequeña.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind
- Modelo base: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base SFT: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Dataset citado en la model card: https://huggingface.co/datasets/KK04/LogicInference_OA
- Dataset de la siguiente iteracion: https://huggingface.co/datasets/Crownelius/Opus-4.6-Reasoning-3300x
- Dataset listado en metadatos: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Repositorio del autor con experimentos de colisión de arquitecturas: https://huggingface.co/reaperdoesntknow
- Monografía DISC citada: "On the Formal Analysis of Discrepancy Calculus" (CIx, 2026); no se proporciona enlace, solo referencia textual en la model card.
