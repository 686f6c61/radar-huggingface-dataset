# positron-ai/Inkling-2-Mini

## Resumen
Repositorio espejo (mirror) del modelo `thinkingmachines/Inkling-2-Mini`, republicado por Positron AI como fuente de descarga fijada y anonima para sus pipelines de integracion continua. El modelo subyacente es un transformer de tipo `inkling2_loop` del que no se dispone de informacion publica detallada en este repositorio: no se especifican numero de parametros, longitud de contexto ni idiomas. Segun el model card, la unica modificacion respecto al upstream es el fichero `README.md`; el resto de ficheros son byte-identicos a la revision `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c` de `thinkingmachines/Inkling-2-Mini`.

Este repositorio no debe considerarse el canal canonico de adquisicion de pesos ni una fuente bf16: el sujeto canonico es el repositorio upstream. El interes actual radica en su naturaleza de espejo fijado para CI (inmune a cambios, gating y rate limits del upstream) y en que se distribuye en cuantizacion de 8 bits con `modelopt` bajo licencia Apache 2.0.

El taman de repositorio es de 20,2 GB, con pesos en un unico `safetensors` de 19.526.019.168 bytes y un fichero adicional `mtp.safetensors` (635.801.416 bytes) asociado a prediccion multi-token. La arquitectura indicada por los tags es `inkling2_loop` y el formato de cuantizacion es 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (etiqueta `8-bit`, configuracion `hf_quant_config.json` con `modelopt`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (un shard principal de 19,5 GB + `mtp.safetensors`) |

Datos adicionales del repositorio: incluye `config.json` (2722 bytes), `generation_config.json`, `chat_template.jinja`, `tokenizer.json`, tokenizer tipo `tiktoken`, `processor_config.json` y un fichero de resultados de evaluacion `.eval_results/Inkling-2-Mini.yaml` (2293 bytes), cuyos contenidos no estan disponibles en la informacion proporcionada.

## Arquitectura y entrenamiento
El tag de arquitectura indica `inkling2_loop`, lo que sugiere un transformer con mecanismo de bucle o repeticion de capas, si bien el repositorio no detalla el diseno interno, el numero de capas, la dimension oculta ni la atencion utilizada. El repositorio es un mirror del modelo upstream `thinkingmachines/Inkling-2-Mini` en la revision `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`; todos los ficheros salvo el README son byte-identicos al upstream (verificado via sha256 de LFS y sha1 de git blob).

Se distribuye en cuantizacion de 8 bits procedente de `modelopt` (fichero `hf_quant_config.json` de 67.924 bytes). Incluye un fichero `mtp.safetensors` que respalda capacidades de prediccion multi-token (MTP), potencialmente ligadas a decodificacion especulativa. No se dispone de informacion sobre el dataset de entrenamiento, tokencount, composicion ni si hubo RLHF/DPO.

## Capacidades
- Generacion de texto y conversacion con plantilla de chat propia (`chat_template.jinja`).
- Prediccion multi-token (MTP) segun la presencia de `mtp.safetensors`, util para decodificacion especulativa o aceleracion de inferencia.
- Tokenizer tipo `tiktoken` con `tokenizer.json` y modelo `tiktoken/tokenizer.model`.
- Capacidades adicionales especificas: no disponible.
- Soporte de vision, audio, tool calling, agentes o thinking mode: no disponible.

## Casos de uso
- Integracion continua (CI): el proposito declarado del repositorio es servir como fuente de descarga fijada y anonima para pipelines internos de CI, evitando rate limits y gating del upstream. Es adecuado porque los ficheros estan fijados a una revision concreta y verificados por hash.
- Replica reproducible de evaluaciones: al ser byte-identico al upstream, permite reruns deterministas de benchmarks y comparaciones sin depender de cambios en el modelo canonico.
- Descarga anonima sin autenticacion: util para entornos efimeros (contenedores de build, runners) donde configurar credenciales de Hugging Face resulta problematico.
- Comparativa de cuantizaciones 8 bits: al distribuirse con `modelopt` en 8 bits, sirve para medir calidad y throughput frente a la fuente bf16 upstream (aunque el propio README advierte que este repo no es `bf16_source`).
- Prototipado de pipelines con MTP: el fichero `mtp.safetensors` permite experimentar con decodificacion especulativa en entornos de investigacion.
- Auditoria de procedencia: la tabla de OIDs (LFS sha256 / git sha1) permite verificar la integridad y trazabilidad de los pesos en entornos regulados.
- Base para fine-tuning sobre un checkpoint congelado: al ser Apache 2.0 y estar disponible el safetensors, puede usarse como punto de partida, siempre que se respete el upstream como sujeto canonico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene `.eval_results/Inkling-2-Mini.yaml`, pero su contenido no se incluye en la informacion suministrada y, segun el README, no se deben atribuir resultados a este espejo.

## Requisitos de hardware
- VRAM estimada: no disponible con precision. El shard `safetensors` ocupa 19,53 GB y el fichero MTP 0,64 GB; en cuantizacion 8 bits, los pesos rondarian los 19-20 GB, por lo que se requeriria aproximadamente 22-24 GB de VRAM para inferencia con overhead, aunque esta cifra es una cota practica a partir del tamano del fichero y no un dato oficial.
- GPU recomendadas: no disponibles. Orientativamente (no confirmado), encajaria en GPUs con >= 24 GB (RTX 3090/4090), A100 40/80 GB, H100 o L40S si se confirma el requisito anterior.
- Cabe en consumer GPU: previsiblemente en RTX 3090/4090 de 24 GB con cuantizacion 8 bits, condicionado a los requisitos reales de contexto y KV cache (no confirmado).
- Opciones de despliegue: `vLLM`, `llama.cpp` o `Ollama` no estan confirmados en la informacion; la distribucion es solo en safetensors, no en GGUF, por lo que convertir haria falta para llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento del modelo base.

## Limitaciones y advertencias
- Este repositorio es un mirror de CI y no el sujeto canonico; el README advierte explicitamente de que no es canal de adquisicion de pesos ni `bf16_source`.
- No se deben atribuir resultados de evaluacion a este repositorio; los contenidos de `.eval_results` no se han verificado aqui.
- Informacion de parametros, contexto, idiomas y capacidades ausente en la informacion disponible.
- La cuantizacion 8 bits puede introducir perdida de calidad frente al checkpoint bf16 upstream.
- No disponibilidad de cuantizaciones GGUF/AWQ/GPTQ documentadas, lo que limita despliegue en stacks que dependen de esas librerias.
- Licencia Apache 2.0: uso comercial permitido con atribucion y avisos de licencia, pero conviene verificar la licencia y condiciones del upstream en caso de duda.
- Riesgo de alucinacion y sesgos: no disponible por falta de documentacion.

## Enlaces
- Repositorio (mirror): https://huggingface.co/positron-ai/Inkling-2-Mini
- Repositorio upstream (canonico): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision upstream fijada: `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`
- Fichero de evaluacion: `.eval_results/Inkling-2-Mini.yaml` (en el repositorio)
- Model card upstream preservado: `README.upstream.md` (en el repositorio)
- Otros enlaces (papers, blogs, demos): no disponibles.
