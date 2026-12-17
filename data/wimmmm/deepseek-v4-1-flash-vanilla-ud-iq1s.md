# wimmmm/deepseek-v4.1-flash-vanilla-ud-iq1s

## Resumen

DeepSeek-V4.1-Flash-Vanilla-UD-IQ1S es un contenedor `.rad` (formato Radiance) publicado por el usuario `wimmmm` que empaqueta el checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash-1017` con una receta de cuantizacion agresiva de tipo UD-IQ1_S. El modelo subyacente es un transformer de arquitectura MoE (mixture of experts) con capacidad image-text-to-text, orientado a inferencia en hardware AMD ROCm (RDNA4, gfx1201) mediante el motor Radiance.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de gran escala en 4 GPU de consumo profesional (Radeon AI PRO R9700) gracias a una cuantizacion mixta: expertos enrutados en iq1_s/iq2_xxs, atencion y capas compartidas en q6_K–q8_0 y tabla Engram en iq4_nl. A diferencia de la variante `uncensored-rad` del mismo autor, este contenedor no aplica ablacion, por lo que preserva el comportamiento del checkpoint oficial.

El repositorio ocupa 261,1 GB y sirve 393.216 tokens de contexto (frente a los 1.048.576 nativos), con plantilla de chat integrada. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura Radiance `deepseek41`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 393.216 tokens servidos (1.048.576 nativos) |
| Tipos de cuantizacion | UD-IQ1_S: expertos enrutados iq1_s/iq2_xxs, atencion/capas compartidas q6_K–q8_0, tabla Engram iq4_nl |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (RAD2, contenedor Radiance) |
| Tamano del repositorio | 261,1 GB (243 GiB en el contenedor) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) identificado en la model card como arquitectura `deepseek41`. La receta de cuantizacion `deepseek41-ud-iq1s.recipe` aplica precision reducida a los expertos enrutados (iq1_s e iq2_xxs) usando la matriz de importancia UD-IQ1_S de Unsloth, mientras mantiene mayor precision en atencion y capas compartidas (q6_K–q8_0) y cuantiza la tabla Engram a iq4_nl. El drafter DSpark se omite en este empaquetado.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por fases de RLHF o DPO. La model card indica que el contenedor es byte-fiel al comportamiento del checkpoint oficial, es decir, sin ablacion ni modificaciones de comportamiento. La conversion se realizo con `rad-convert` en la imagen `stilldeadcode/radiance:2.4.1` y la plantilla se regenero desde la rama `deepseek41-wip` de `bakon/radiance` (commit `b8542e34455d`).

## Capacidades

- Generacion de texto y razonamiento multietapa, con soporte de modo de pensamiento mediante etiquetas think.
- Procesamiento multimodal image-text-to-text (entrada de imagenes y texto).
- Generacion de codigo y resolucion de problemas matematicos (capacidad inferida del pipeline image-text-to-text y del modelo base, sin datos especificos en la informacion disponible).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Recuperacion de aguja en contexto largo: verificado PASS en prueba de 100k tokens.
- Decodificacion especulativa: desactivada en la configuracion recomendada (`num-speculative-tokens: 0`, `spec-ngram: 0`).

## Casos de uso

- Inferencia local en cluster AMD ROCm: el contenedor esta disenado para servir con Radiance en 4 GPU Radeon AI PRO R9700 (gfx1201) con tensor parallelism `tp: 4`, permitiendo ejecutar un MoE de gran escala sin hardware NVIDIA.
- Procesamiento de documentos largos con recuperacion: con 393.216 tokens de contexto servidos y prueba de aguja superada a 100k tokens, es adecuado para analisis de contratos, informes tecnicos o bases de codigo completas en una sola pasada.
- Atencion al cliente automatizada multi-turno: el modelo soporta conversaciones largas con contexto extendido y plantilla de chat integrada, lo que simplifica el despliegue sin jinja externo.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de captioning, extraccion de informacion de capturas o documentos escaneados.
- Generacion asistida de codigo en pipelines internos: el contexto largo y el modo de razonamiento lo hacen util para revision de repositorios y generacion de parches, siempre que se valide el comportamiento real en produccion.
- Investigacion sobre cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de iq1_s/iq2_xxs en expertos MoE frente a cuantizaciones mas conservadoras.
- Evaluacion de motores de inferencia alternativos: util para comparar Radiance frente a vLLM o llama.cpp en hardware AMD con modelos MoE cuantizados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decode, 1 stream | 71,5 tok/s |
| Decode, 4 streams | 172,7 tok/s agregado (43,2 por stream) |
| Prefill a 2k tokens | 1.234 tok/s |
| Prefill a 8k tokens | 2.489 tok/s |
| Prefill a 32k tokens | 3.412 tok/s |
| Recuperacion de aguja a 100k | PASS (2.227 tok/s prefill) |
| Sondas de humo | 6/8 limpias, 2 ruidosas pero correctas |

Medido en 4× Radeon AI PRO R9700 con limite de potencia eliminado / 300 W el 2026-12-05. La variante uncensored de la misma receta mide 69,6 tok/s en 1 stream y 171,6 tok/s en 4 streams, dentro del margen de ruido. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 243 GiB; con `placement: expert_tiered` y `weights-disk-tier: true` parte de los pesos se descargan a disco, por lo que la VRAM efectiva depende de la configuracion. No se especifica el reparto exacto por GPU.
- GPU recomendadas: 4× AMD Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm, configuracion validada por el autor con `tp: 4`.
- Compatibilidad con GPU de consumo: no disponible; el autor no reporta pruebas en GPU consumer individuales.
- Opciones de despliegue: motor Radiance mediante podman (`quay.io/wvdschel/radiance:bakon-ds41-novl-b8542e34455d`), con imagen de contenedor `wimmmm/deepseek-v4.1-flash-vanilla-ud-iq1s:latest`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de servicio recomendada: `max-model-len: 393216`, `max-num-seqs: 4`, `max-num-batched-tokens: 4096`, `kv-cache-dtype: bf16`, `host-pool-mib: 16384`, `prefix-cache-mib: 4096`, `ngram-placement: disk`.
- Latencia y throughput: 71,5 tok/s en un stream y 172,7 tok/s agregados en cuatro streams; prefill entre 1.234 y 3.412 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wimmmm/deepseek-v4.1-flash-vanilla-ud-iq1s | no disponible | 393.216 servidos (1.048.576 nativos) | 71,5 tok/s x1; 172,7 tok/s x4 | MIT | Hugging Face, contenedor `.rad` |
| bakon3/DeepSeek-V4.1-Flash-1017-uncensored-rad | no disponible | no disponible | 69,6 tok/s x1; 171,6 tok/s x4 | no disponible | Hugging Face, contenedor `.rad` |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | 1.048.576 nativos | no disponible | no disponible | Hugging Face |

La diferencia principal frente a la variante uncensored es la ausencia de ablacion, lo que preserva el comportamiento oficial; el rendimiento medido es equivalente dentro del margen de ruido. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion iq1_s en expertos enrutados es extremadamente agresiva y puede degradar la calidad frente al checkpoint oficial; las sondas de humo reportan 2 de 8 respuestas ruidosas.
- El contexto servido (393.216 tokens) es aproximadamente un tercio del nativo (1.048.576), por lo que aplicaciones que requieran ventanas mayores no son viables con esta configuracion.
- No hay datos sobre sesgos, idiomas soportados ni tasas de alucinacion; deben evaluarse empiricamente antes de uso en produccion.
- La licencia MIT se declara en el repositorio, pero no se especifica si el modelo base impone restricciones adicionales; conviene verificar la licencia del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1017` antes de uso comercial.
- El despliegue requiere ROCm y hardware AMD gfx1201; no hay soporte documentado para CUDA ni para GPU consumer.
- La configuracion usa `weights-disk-tier: true` y `ngram-placement: disk`, lo que introduce dependencia de almacenamiento y puede afectar la latencia en cargas sostenidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- La decodificacion especulativa esta desactivada, por lo que el throughput depende unicamente del batching.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-vanilla-ud-iq1s
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante uncensored de referencia: https://huggingface.co/bakon3/DeepSeek-V4.1-Flash-1017-uncensored-rad
- Imagen Radiance (fork): quay.io/wvdschel/radiance:bakon-ds41-novl-b8542e34455d
- Imagen Radiance base: stilldeadcode/radiance:2.4.1
- Rama `deepseek41-wip` de `bakon/radiance` (commit `b8542e34455d`)
