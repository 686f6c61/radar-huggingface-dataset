# zerodegress/Qwen4-35B-A3B-Agent-ZH-K120-GGUF

## Resumen

Qwen4-35B-A3B-Agent-ZH-K120-GGUF es una publicacion experimental de zerodegress que parte del modelo MoE Qwen4-35B-A3B de Alibaba Cloud y aplica una poda de expertos para orientarlo a agentes y llamada a herramientas en chino. La modificacion se realiza sobre la cuantizacion UD-Q4_K_M publicada por Unsloth, y en cada capa podada se conservan 120 expertos del total original. El resultado se distribuye en formato GGUF en dos ficheros (un shard principal de 12.620.136.544 bytes y un Engram Q8_0 independiente de 21.760.487.616 bytes) pensados para ejecutarse con llama.cpp.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de reduccion de un MoE de 35.000 millones de parametros totales con 3.000 millones activos, orientada a reducir huella de memoria y latencia en despliegues de agentes; por otro, advierte de que se trata de un artefacto sin descargas ni validacion publica, con un procedimiento de carga no estandar que exige una compilacion concreta de llama.cpp y el fichero Engram adicional.

Al estar construido sobre Qwen4-35B-A3B, hereda la arquitectura MoE del modelo base y su licencia Apache-2.0, pero no se publican en la informacion disponible datos de evaluacion propios tras la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen4-35B-A3B), con poda de expertos por capa |
| Parametros totales | 35B en el modelo base; tras la poda, no disponible (se retienen 120 expertos por capa podada) |
| Parametros activos | 3B en el modelo base (A3B); tras la poda, no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (shard principal, derivado de Unsloth UD-Q4_K_M) y Q8_0 para el Engram |
| Idiomas soportados | no disponibles de forma oficial; el autor indica orientacion a chino (tag `zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: shard principal y Engram Q8_0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Sobre esa base, zerodegress parte de la cuantizacion UD-Q4_K_M de Unsloth y aplica una poda de expertos: en las capas afectadas se conservan 120 expertos en lugar del total original. No se detalla en la informacion disponible cuantas capas se podan, que criterio de seleccion de expertos se emplea ni si hay un ajuste posterior tras la poda.

La carga requiere un binario de llama.cpp que soporte Qwen4 y la opcion `--ple`, pasando por separado el shard principal y el fichero Engram Q8_0. El autor indica que las pruebas se hicieron con llama.cpp b13030, en CPU, con el shard Q8_0 numerado y con MTP desactivado. No se documentan datos de entrenamiento, tokens vistos, ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Orientacion declarada a agentes y llamada a herramientas (tool calling), segun el nombre del repositorio y la descripcion del autor.
- Enfoque en chino como idioma principal de trabajo.
- Soporte de cuantizacion GGUF para inferencia local con llama.cpp.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni ventana de contexto concreta en la informacion disponible.

## Casos de uso

- Agentes de llamada a herramientas en chino: el modelo esta podado y cuantizado para ejecutar bucles de tool calling en local, reduciendo el coste de memoria frente al MoE completo de 35B.
- Automatizacion de tareas de back office en chino: clasificacion, extraccion de datos y generacion de respuestas estructuradas en flujos donde la latencia y la huella de VRAM importan.
- Asistentes de codigo en entornos con GPU limitada: al mantener solo 3B activos en el modelo base, la inferencia por token es mas barata que en un denso de 35B, aunque la poda puede degradar calidad.
- Despliegue en estaciones de trabajo con llama.cpp: el formato GGUF y la carga con `--ple` permiten ejecutar el modelo en CPU o GPU consumer sin infraestructura de servidor.
- Experimentacion academica con poda de MoE: el repositorio sirve como referencia reproducible de un pipeline de pruning sobre una cuantizacion UD-Q4_K_M.
- Evaluacion comparativa de Engram: el uso de un fichero Engram Q8_0 separado permite estudiar el impacto de esa componente en tareas de agente en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El shard principal Q4_K_M ocupa 12,62 GB y el Engram Q8_0 ocupa 21,76 GB, por lo que la huella combinada de pesos ronda los 34,4 GB antes de overhead de contexto y KV cache.
- GPU recomendadas: no disponibles. Por tamano de pesos, un despliegue completo requiere GPUs de 40-48 GB o superiores (A100 40/80 GB, H100, L40S) si se cargan ambos ficheros en VRAM.
- GPU consumer: no cabe en GPUs de 24 GB si se cargan ambos ficheros; el shard principal solo (12,6 GB) podria caber en RTX 3090/4090, pero el Engram adicional de 21,8 GB lo impide en una sola tarjeta.
- Opciones de despliegue: llama.cpp con soporte Qwen4 y `--ple` (probado con b13030). No se documenta soporte en vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles. El autor indica pruebas en CPU, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Agent-ZH-K120-GGUF | 35B totales / 3B activos (base); podado a 120 expertos por capa | no disponible | Apache-2.0 | GGUF, 2 ficheros, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Pesos originales en Hugging Face |
| Unsloth Qwen4-35B-A3B-GGUF (UD-Q4_K_M) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF con Engram incluido |

La comparativa se limita al modelo base y a la cuantizacion de Unsloth, ya que no se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto experimental con 0 descargas y 0 likes en el momento de la consulta; no hay validacion publica de calidad tras la poda.
- La poda de expertos puede degradar el rendimiento en tareas fuera del dominio de agente en chino; no se publican evaluaciones que lo cuantifiquen.
- La carga no es estandar: requiere un binario de llama.cpp con soporte Qwen4 y `--ple`, y un fichero Engram Q8_0 adicional de 21,76 GB.
- No se documentan la longitud de contexto, los idiomas oficiales ni los parametros tras la poda.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en esta version podada.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El uso de MTP esta desactivado en las pruebas del autor; no se conoce su comportamiento con MTP activo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zerodegress/Qwen4-35B-A3B-Agent-ZH-K120-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth usada como base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3260a77d6f04ad2a5b227b1915b6a1d148140fad
- Engram Q8_0 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/resolve/3260a77d6f04ad2a5b227b1915b6a1d148140fad/engram/Qwen4-35B-A3B-engram-Q8_0.gguf_file
- Instrucciones de carga del Engram: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/engram/README.md
