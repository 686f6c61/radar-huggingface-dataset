# Tileward-Inc/Tileward-Qwen3.6-35B-A3B-TWX3

## Resumen

Tileward-Qwen3.6-35B-A3B-TWX3 es una version cuantizada del modelo Qwen3.6-35B-A3B, desarrollada por Tileward-Inc mediante su metodo de compresion propietario TWX3. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) orientado a generacion de texto, derivado del modelo base Qwen/Qwen3.6-35B-A3B publicado bajo licencia Apache-2.0.

El principal valor del modelo es la reduccion de tamano: los pesos ocupan 20,08 GB, lo que representa un 72 % menos (3,6 veces menor) que el modelo original de 71,9 GB y un 14 % menos que la build NVFP4 de NVIDIA (23,4 GB). Segun el autor, mantiene un rendimiento en MMLU (5-shot) de 83,2, ligeramente por encima de su propia build TWX4 (83,0) pese a ocupar menos espacio en disco.

Es relevante porque demuestra que la cuantizacion agresiva de un MoE de 35B puede reducir el peso a un tamano manejable en hardware de consumo o en una unica GPU de datacenter sin degradar la precision en benchmarks de conocimiento general. No obstante, los pesos no estan publicados en Hugging Face: el modelo se ofrece bajo solicitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de Qwen3.6-35B-A3B |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TWX3 (metodo propietario de Tileward); el modelo base tambien tiene builds TWX4 y NVFP4 de terceros |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos no publicados; disponibles bajo solicitud) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B, un transformer con capas Mixture-of-Experts en el que solo una fraccion de los parametros se activa por token. Tileward aplica sobre ese modelo base su esquema de compresion TWX3, que reduce el almacenamiento de pesos a 20,08 GB frente a los 71,9 GB del original. El autor no detalla en la informacion disponible la tecnica exacta de cuantizacion (por ejemplo, numero de bits, granularidad de grupos o calibracion) ni el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

La innovacion destacable es la propia compresion TWX3: segun la model card, logra un tamano un 14 % inferior a la build NVFP4 de NVIDIA manteniendo un MMLU de 83,2, y supera ligeramente a la build TWX4 de Tileward (83,0) con menos peso en disco. Ambas builds TWX4 y TWX3 se evaluaron en una misma sesion y en una misma tarjeta grafica, segun indica el autor.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas concretos no disponibles).
- Razonamiento y conocimiento general, evidenciado por un MMLU (5-shot) de 83,2.
- Capacidad de codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking mode): no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Despliegue en una unica GPU de consumo o de gama media: al ocupar 20,08 GB, el modelo puede cargarse en tarjetas con 24 GB de VRAM (por ejemplo, RTX 4090) o en GPUs de datacenter con 24 GB o mas, algo inviable con el modelo original de 71,9 GB.
- Servicio de generacion de texto en produccion con presupuesto de memoria ajustado: la reduccion del 72 % en peso permite servir el modelo en infraestructura mas pequena manteniendo un MMLU de 83,2, adecuado para tareas de conocimiento general y respuesta a preguntas.
- Evaluacion interna y prototipado de MoE cuantizados: util para equipos que quieran comparar el rendimiento de TWX3 frente a TWX4 o NVFP4 en la misma tarjeta, como hizo el autor en su evaluacion.
- Asistentes conversacionales de dominio general: el MMLU de 83,2 sugiere solidez en conocimiento factual; la longitud de contexto real no esta documentada, por lo que el uso en conversaciones largas requiere verificacion previa.
- Pipelines de generacion de texto por lotes (batch) en entornos con VRAM limitada: el menor tamano de pesos reduce la presion de memoria y puede permitir mayor concurrencia, aunque el throughput no esta documentado.
- Investigacion sobre compresion de modelos MoE: el modelo sirve como referencia reproducible para estudiar el compromiso entre tamano en disco y precision en MMLU.
- Despliegue on-premise con requisitos de soberania de datos: al ser Apache-2.0 y poder ejecutarse en hardware modesto, encaja en escenarios donde no se puede enviar trafico a APIs externas, siempre que se obtenga acceso a los pesos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Modelo | Tamano en disco | MMLU (5-shot) |
|---|---|---|
| Qwen3.6-35B-A3B (original) | 71,9 GB | no disponible |
| Tileward 35B-A3B TWX4 | 24,1 GB | 83,0 |
| Qwen3.6-35B-A3B-NVFP4 (NVIDIA) | 23,4 GB | no disponible |
| Tileward 35B-A3B TWX3 | 20,08 GB | 83,2 |

TWX4 y TWX3 se evaluaron en una misma sesion y en una misma tarjeta grafica, segun la model card. No se han publicado en la informacion disponible resultados de otros benchmarks (HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 20,08 GB solo para los pesos; con overhead de activaciones y KV cache se recomienda un minimo de 24 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o GPUs de datacenter con 24 GB o mas (por ejemplo, A10, L4, L40S, A100 40/80 GB, H100). No cabe en tarjetas de 16 GB sin tecnicas adicionales de offloading.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) y previsiblemente en RTX 3090 (24 GB); no en GPUs de 16 GB o menos.
- Opciones de despliegue: no disponible. La model card no especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ni el formato de pesos publicado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tileward-Qwen3.6-35B-A3B-TWX3 | 35B (MoE) | no disponible | 83,2 | Apache-2.0 | Bajo solicitud |
| Qwen3.6-35B-A3B (original) | 35B (MoE) | no disponible | no disponible | Apache-2.0 | Publico en Hugging Face |
| Tileward-Qwen3.6-35B-A3B (TWX4) | 35B (MoE) | no disponible | 83,0 | Apache-2.0 | Bajo solicitud |
| Qwen3.6-35B-A3B-NVFP4 (NVIDIA) | 35B (MoE) | no disponible | no disponible | no disponible | no disponible |

La ventaja de TWX3 es el menor tamano en disco (20,08 GB frente a 24,1 GB de TWX4 y 23,4 GB de NVFP4) con precision comparable o superior en MMLU. La desventaja principal es la disponibilidad: el modelo original y sus variantes publicas son accesibles directamente, mientras que TWX3 requiere solicitud.

## Limitaciones y advertencias

- Pesos no publicados: el modelo solo esta disponible bajo solicitud mediante una reunion con un ingeniero de Tileward; no se puede descargar directamente desde Hugging Face.
- Metodo de cuantizacion propietario: TWX3 no esta documentado en detalle, lo que dificulta auditar el proceso de compresion y reproducir los resultados.
- Resultados no verificados: el dato de MMLU 83,2 esta marcado como `verified: false` en el model-index; no hay evaluacion independiente.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; el modelo base Qwen3.6-35B-A3B no tiene documentacion de riesgos en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al no publicarse los pesos, el acceso efectivo depende de las condiciones que imponga Tileward.
- Caveat para produccion: la falta de datos sobre formato de pesos, compatibilidad con motores de inferencia y latencia impide planificar un despliegue en produccion sin validacion previa con el proveedor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Qwen3.6-35B-A3B-TWX3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Build TWX4 de Tileward: https://huggingface.co/Tileward-Inc/Tileward-Qwen3.6-35B-A3B
- Web de Tileward: https://tileward.com
- Articulo de investigacion (16 GB, comparativa con NVFP4): https://tileward.com/research/a-16gb-qwen3-6-35b-a3b/
- Repositorio de investigacion de Tileward: https://tileward.com/research/
- Enlace de solicitud de acceso: https://calendar.app.google/hg2DzFTxKJgwFWm19
