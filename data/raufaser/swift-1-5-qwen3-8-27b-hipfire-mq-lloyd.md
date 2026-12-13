# Raufaser/Swift-1.5-Qwen3.8-27b-hipfire-MQ-Lloyd

## Resumen

Swift-1.5-Qwen3.8-27b-hipfire-MQ-Lloyd es un conjunto de seis cuantizaciones del modelo Swift 1.5 Qwen3.8-27B, un fine-tune por RL post-entrenamiento de Qwen3.8-27B realizado por UkisAI. El repositorio lo publica Raufaser y su aportacion no es un nuevo modelo de lenguaje, sino un cambio de formato numerico: convierte los pesos BF16 del fine-tune a formatos de cuantizacion propietarios del motor hipfire (MQ4G256V2Lloyd y MQ3G256Lloyd), aplicando ademas escalas de activacion AWQ derivadas de la matriz de importancia de Swift 1.5.

La relevancia de esta publicacion es doble. Por un lado, demuestra que sustituir la rejilla uniforme de 4 y 3 bits por un codebook Lloyd-Max de 16 niveles por tensor reduce la divergencia KL respecto al profesor entre un 10,5% y un 22,4% al mismo regimen de bits. Por otro, sirve como ejemplo de un ecosistema de cuantizacion especifico para GPUs AMD (ROCm/HIP), con un formato que llama.cpp no puede leer.

El modelo subyacente tiene 27 mil millones de parametros y esta afinado para reducir el numero de tokens de razonamiento (thinking) respecto al Qwen3.8 base, lo que lo hace atractivo para despliegues con latencia ajustada. Los ficheros ocupan entre 12,6 y 16,5 GB, lo que permite ejecutar un modelo de 27B en GPUs de consumo con 16-24 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), con atencion lineal en algunas capas (mencionada en el proceso AWQ) |
| Parametros totales | 27 mil millones (27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MQ4G256V2Lloyd (qt 52, grupos de 136 bytes, codebook Lloyd-Max de 16 niveles) y MQ3G256Lloyd (qt 20, grupos de 112 bytes); tres tiers por formato: base, pro, xt |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (licencia "other" del modelo base) |
| Formato de pesos | HFQ propietario de hipfire (`.mq4l`, `.mq3l`); no compatible con GGUF ni con llama.cpp |
| Tamano de ficheros | 12,59 GB (mq3l-xt) a 16,46 GB (mq4l-pro) |
| Fecha de publicacion | 19 de noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es Swift 1.5 Qwen3.8-27B, un fine-tune de Qwen3.8-27B mediante RL post-entrenamiento orientado a reducir los tokens de thinking. La model card de este repositorio no describe la arquitectura interna del modelo original; solo se infiere, por la referencia al mapeo de cabezas V de atencion lineal en el proceso AWQ, que la red combina atencion estandar con capas de atencion lineal. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion empleadas en el fine-tune.

La contribucion tecnica de este repositorio es el pipeline de cuantizacion. Se parte de los safetensors BF16 y se aplica el cuantizador de hipfire con la matriz de importancia `imatrix-swift15-v1mix.gguf` publicada por UkisAI. Las escalas de activacion AWQ se escriben por grupo en el fichero HFQ, y el flag `--awq-fix-la-head-order` reordena las entradas de las cabezas V de atencion lineal del imatrix de llama.cpp al orden de Hugging Face; sin estos flags, segun el autor, la ventaja en KLD desaparece. Los formatos MQ4 usan rotacion FWHT sobre el contenedor MQ4V2 con grupos de 136 bytes, y los MQ3 usan el cuerpo MQ3G256Lloyd con grupos de 112 bytes. En ambos casos un codebook Lloyd-Max de 16 niveles por tensor sustituye a la rejilla uniforme de cuantizacion.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del fine-tune Swift 1.5, orientado a producir menos tokens de thinking que el Qwen3.8 base.
- Razonamiento multi-paso: el modelo base esta entrenado con RL post-entrenamiento, lo que sugiere soporte de cadenas de razonamiento, aunque la model card no lo detalla.
- Codigo y matematicas: no se documenta explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades agenticas: no disponible.
- Multilingue: no disponible.
- Capacidades especiales (vision, audio): no disponible; el pipeline declarado es text-generation.

Nota: las capacidades funcionales pertenecen al fine-tune de UkisAI, no a este repositorio, que solo altera el formato numerico de los pesos.

## Casos de uso

- Inferencia de un modelo de 27B en GPU AMD de consumo: los ficheros mq3l-xt (12,59 GB) caben en una RX 7900 XTX de 24 GB con margen para cache KV en q8, lo que permite ejecutar un 27B en hardware de gama alta de escritorio sin GPU de datacenter.
- Despliegue con presupuesto de VRAM estricto: el formato MQ3-Lloyd reduce el peso del modelo un 20-25% respecto a BF16 y mantiene una divergencia KL de 0,115-0,145, aceptable para tareas de generacion asistida donde la fidelidad exacta no es critica.
- Evaluacion comparativa de tecnicas de cuantizacion: los seis ficheros con sus hashes SHA-256 y los resultados `.kldseq` permiten reproducir el experimento de Lloyd-Max frente a rejilla uniforme con un corpus y evaluador fijos.
- Razonamiento con latencia ajustada: el fine-tune reduce tokens de thinking, adecuado para pipelines interactivos donde cada token de cadena de pensamiento añade coste.
- Prototipado en entornos ROCm/HIP: util para equipos que ya trabajan con el stack AMD (HIP 7.16, TheRock 10.1) y necesitan un modelo de 27B cuantizado a 3-4 bits con soporte nativo del motor.
- Investigacion sobre decodificacion y calidad numerica: la diferencia de KLD entre tiers (base, pro, xt) permite estudiar el impacto de subir selectivamente el regimen de bits de determinados roles de tensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de divergencia KL frente al profesor, medidas sobre la rebanada WT2 (24 fragmentos de 2048 tokens, 24.552 tokens puntuados) con `eval_hipfire` en gfx1100 (RX 7900 XTX):

| Formato | Tier | KLD uniforme | KLD Lloyd | Reduccion |
|---|---|---:|---:|---:|
| MQ4 | base | 0,045480 | 0,039636 | 12,8% |
| MQ4 | pro | 0,041214 | 0,036888 | 10,5% |
| MQ4 | xt | 0,052699 | 0,045637 | 13,4% |
| MQ3 | base | 0,149566 | 0,123417 | 17,5% |
| MQ3 | pro | 0,137845 | 0,115308 | 16,3% |
| MQ3 | xt | 0,187093 | 0,145113 | 22,4% |

El profesor es `Swift-1.5-Qwen3.8-27b.mq5v2-pro.hfq`, cuantizado del mismo checkpoint BF16. El autor advierte que estas cifras solo son comparables entre si y no con los valores publicados en `hipfire-models/qwen3.8-27b`, que usan otro profesor.

## Requisitos de hardware

- VRAM estimada: entre 12,6 GB (mq3l-xt) y 16,5 GB (mq4l-pro) solo para pesos; hay que añadir la cache KV, que en modo q8 para contexto largo puede sumar varios GB.
- GPU recomendadas: el autor valida en gfx1100 (Radeon RX 7900 XTX) con HIP 7.16 y TheRock 10.1. Al ser un formato hipfire, el soporte esta orientado a GPUs AMD con ROCm/HIP; no se documenta soporte CUDA.
- GPU de consumo: si, cabe en RX 7900 XTX (24 GB) y en GPUs AMD de 16 GB para el tier mq3l-xt, con contexto limitado.
- Opciones de despliegue: exclusivamente hipfire (build con soporte Lloyd, qt 52). llama.cpp no puede leer estos ficheros. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor solo reporta tiempos de cuantizacion (214-217 s por tier uniforme de 3 bits, 287-288 s por tier Lloyd de 3 bits, un 33% mas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Este repo (Swift 1.5 Qwen3.8-27B MQ-Lloyd) | 27B | no disponible | HFQ (hipfire) | swift-open-license-1.0 | Solo hipfire |
| ukisai/Swift-1.5-Qwen3.8-27b (BF16) | 27B | no disponible | safetensors | swift-open-license-1.0 | Generico |
| ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF | 27B | no disponible | GGUF | swift-open-license-1.0 | llama.cpp y derivados |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors | no disponible | Generico |

La comparativa se limita a variantes del mismo modelo porque la informacion proporcionada no incluye modelos alternativos de otros autores. La diferencia practica entre las filas es el formato y el ecosistema de inferencia, no la capacidad del modelo.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo cargan en hipfire con soporte Lloyd; llama.cpp y el resto del ecosistema GGUF no pueden leerlos, lo que limita su portabilidad.
- Licencia: swift-open-license-1.0 es una licencia "other"; hay que revisar sus terminos antes de cualquier uso comercial, ya que la model card no detalla restricciones.
- Idiomas: no se documenta que idiomas soporta el modelo, por lo que no se puede garantizar calidad multilingue.
- Contexto: no se indica la longitud de contexto soportada, un dato critico para planificar despliegues con conversaciones largas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen para este fine-tune.
- Sesgos: no disponibles; no se ha publicado informacion sobre sesgos del modelo base ni del fine-tune.
- Perdida de calidad por cuantizacion: el tier mq3l-xt presenta la mayor KLD (0,145113), y el autor advierte que sin los flags AWQ correctos la ventaja de Lloyd desaparece.
- Metricas no extrapolables: los valores KLD solo son comparables entre los ficheros de este repositorio con el mismo profesor y evaluador.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Raufaser/Swift-1.5-Qwen3.8-27b-hipfire-MQ-Lloyd
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Matriz de importancia (GGUF): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Documentacion de cuantizacion de hipfire: https://github.com/warpfront/hipfire/blob/master/docs/QUANTIZATION.md
- Pull request de referencia sobre MQ4: https://github.com/warpfront/hipfire/pull/768
