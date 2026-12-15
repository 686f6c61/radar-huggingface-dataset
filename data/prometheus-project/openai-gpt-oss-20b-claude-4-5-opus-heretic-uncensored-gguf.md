# Prometheus-Project/OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored-GGUF

## Resumen

OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored-GGUF es una publicacion de cuantizaciones GGUF del modelo DavidAU/OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored, un fine-tune del modelo gpt-oss-20B de OpenAI realizado por DavidAU sobre el dataset TeichAI/claude-4.5-opus-high-reasoning-250x. El modelo base tiene 20.914.757.184 parametros (aproximadamente 20,9 mil millones) y sigue la arquitectura del gpt-oss-20B original, con capacidad de razonamiento en modo pensamiento.

La relevancia de esta publicacion es practica: se trata de una version "abliterated" o "heretic" (sin los mecanismos de rechazo del modelo original) cuantizada en multiples formatos GGUF para su ejecucion en local con llama.cpp y derivados. La cuantizacion la ha realizado mradermacher, y la publica el usuario Prometheus-Project en el Hub de Hugging Face.

El repositorio contiene 12 cuantizaciones distintas que van desde Q2_K (12,2 GB) hasta Q8_0 (22,4 GB), lo que permite desplegar el modelo en hardware de consumo con distintas relaciones calidad/tamano. La licencia declarada es Apache 2.0 y el unico idioma soportado oficialmente es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en OpenAI gpt-oss-20B) |
| Parametros totales | 20.914.757.184 (aproximadamente 20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, x-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de OpenAI gpt-oss-20B, una arquitectura transformer de aproximadamente 20,9 mil millones de parametros. El fine-tune lo realizo DavidAU usando Unsloth (segun las etiquetas del repositorio) sobre el dataset TeichAI/claude-4.5-opus-high-reasoning-250x, que contiene 250 ejemplos de razonamiento de alta calidad generados con Claude 4.5 Opus. El modelo ha sido sometido a una tecnica de "abliteration" o "heretic" que elimina o reduce los mecanismos de rechazo del modelo original, de ahi las etiquetas "uncensored" y "abliterated".

Esta publicacion concreta no es un entrenamiento nuevo, sino una cuantizacion en formato GGUF realizada por mradermacher a partir del modelo fine-tuneado de DavidAU. Las cuantizaciones disponibles cubren desde Q2_K hasta Q8_0, incluyendo variantes IQ (IQ4_XS), lo que permite elegir el compromiso entre tamano en disco y calidad de inferencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO en el proceso de fine-tuning.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de formato instruct.
- Razonamiento de multiples pasos y modo pensamiento (etiquetas think), heredado del modelo base gpt-oss-20B.
- Fine-tuning orientado a razonamiento de alta calidad (dataset Claude 4.5 Opus High Reasoning).
- Modelo "uncensored" / "abliterated": no aplica los filtros de rechazo del modelo original.
- Capacidad de ejecucion local mediante llama.cpp y derivados (Ollama, LM Studio, etc.).
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente o soporte multimodal en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un modelo de razonamiento de 20B en hardware de consumo: las cuantizaciones Q4_K_M (15,9 GB) o Q4_K_S (14,8 GB) permiten ejecutar el modelo en una GPU con 16-24 GB de VRAM o en CPU con RAM suficiente, usando llama.cpp u Ollama.
- Experimentacion con modelos sin filtros de rechazo: para investigacion sobre comportamiento de modelos abliterated, evaluacion de sesgos y estudio de los efectos de la eliminacion de mecanismos de seguridad.
- Generacion de texto en ingles en entornos offline o con requisitos de privacidad: al ejecutarse en local, los datos no salen de la maquina, adecuado para prototipos con datos sensibles.
- Fine-tuning posterior o adaptacion con LoRA: al estar disponible en formato GGUF y en el modelo base original, se puede usar como punto de partida para ajustes especificos en ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion para medir el impacto de la compresion en la calidad de salida en tareas de razonamiento.
- Despliegue en entornos con recursos limitados mediante cuantizaciones agresivas: Q2_K o Q3_K_S (12,2 GB) permiten ejecutar el modelo en GPUs de 12-16 GB o en CPU, a costa de perdida de calidad.
- Uso como modelo de chat instructivo en ingles para tareas de generacion de texto general y asistencia conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K/Q3_K_S aproximadamente 12,2 GB; Q4_K_M aproximadamente 15,9 GB; Q6_K aproximadamente 22,3 GB; Q8_0 aproximadamente 22,4 GB. A estos valores hay que sumar el espacio para el contexto KV cache.
- GPU recomendadas: para Q4_K_M, GPUs con 16-24 GB de VRAM (RTX 4080/4090, RTX 3090, A5000). Para Q8_0, GPUs con 24 GB o mas (RTX 4090, A6000, A100). Para cuantizaciones Q2/Q3, GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M, Q5_K_M o Q6_K; en RTX 4080 (16 GB) con Q4_K_S; en GPUs de 12 GB con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base tambien es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored-GGUF (este) | 20,9 B | no disponible | apache-2.0 | GGUF | Fine-tune abliterated, solo ingles |
| OpenAI gpt-oss-20B (original) | 20,9 B | no disponible | no disponible en la informacion | HF / GGUF | Modelo base con filtros de seguridad |
| DavidAU/OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored | 20,9 B | no disponible | apache-2.0 | HF | Modelo base sin cuantizar del que deriva este repo |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" / "abliterated": se han eliminado o reducido los mecanismos de rechazo, por lo que puede generar contenido inapropiado, peligroso o sesgado sin filtros. No es adecuado para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Solo soporta ingles oficialmente; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, agravado por el fine-tuning sobre un dataset pequeno (250 ejemplos).
- El fine-tuning se ha realizado sobre un dataset de 250 ejemplos, lo que puede limitar la generalizacion y provocar sobreajuste a ese estilo de razonamiento.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo base gpt-oss-20B de OpenAI tiene sus propias condiciones que deben verificarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar aplicaciones que requieran ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Prometheus-Project/OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored
- Cuantizaciones i1/weighted de mradermacher: https://huggingface.co/mradermacher/OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored-i1-GGUF
- Lista de cuantizaciones de mradermacher: https://huggingface.co/mradermacher/OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored-GGUF
- Pagina de vision general de cuantizaciones: https://hf.tst.eu/model#OpenAI-gpt-oss-20B-Claude-4.5-Opus-Heretic-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
