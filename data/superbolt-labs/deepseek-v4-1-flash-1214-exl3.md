# superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3 es una cuantizacion de precision mixta en formato ExLlamaV3 (EXL3) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, realizada por SuperBolt Labs. El modelo base es un transformer MoE (mezcla de expertos) con 40 capas, 384 expertos enrutados por capa, torre de vision y un borrador especulativo MTP de 3 capas. Los pesos completos registrados en el Hub suman 110.282.462.034 parametros, aunque la model card no desglosa cuantos estan activos por token.

La cuantizacion aplica 3,05 bits por peso (bpw) de forma efectiva, con un esquema selectivo que mantiene a mayor precision los componentes criticos: atencion MLA y expertos compartidos a 7,00 bpw, embeddings y `lm_head` a 6,00 bpw, torre de vision a 6,00 bpw, cabezas MTP a 4,00 bpw y las tablas Engram/PLE sin cuantizar. El resultado es un backbone de 205,52 GiB mas 188,83 GiB de tablas Engram nativas, con una ventana de contexto de 1M tokens segun las etiquetas del repositorio.

Su relevancia radica en que permite ejecutar un MoE multimodal de gran tamano en hardware de consumo o estaciones de trabajo mediante el almacenamiento en SSD/RAM de las tablas Engram. La model card reporta verificacion de calidad frente al modelo oficial FP8+MXFP4, con KLD de 0,0406 nats en dominio y 0,0487 nats en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA, 40 capas, 384 expertos enrutados por capa, torre de vision, borrador especulativo MTP de 3 capas y tablas Engram/PLE |
| Parametros totales | 110.282.462.034 (metadatos del Hub); 423,5 GB de repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun etiquetas "1m-context" y "long-context") |
| Tipos de cuantizacion | EXL3 (v1.7.0, mul1), 3,05 bpw efectivos; precision mixta: routed experts 3,00 bpw, MLA y shared experts 7,00 bpw, embeddings/lm_head 6,00 bpw, vision tower 6,00 bpw, MTP 4,00 bpw, router gates BF16, Engram/PLE sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, 42 shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con atencion MLA (Multi-head Latent Attention) y 384 expertos enrutados por capa, mas expertos compartidos. Incorpora una torre de vision para entrada de imagen y texto, un borrador especulativo MTP de 3 capas para decodificacion especulativa y tablas Engram/PLE almacenadas de forma nativa en SSD/RAM, que no consumen VRAM. No se disponen de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La cuantizacion EXL3 de SuperBolt Labs emplea una receta de precision mixta con los flags `-b 3.00 -hq 2 -mae 0.01 --scaled_hessian --out_scales auto`, calibrada con una traza de 13 dominios. Se mantienen sin cuantizar las tablas Engram/PLE, los router gates MoE en BF16 y una precision elevada en MLA, expertos compartidos, embeddings, `lm_head`, torre de vision y cabezas MTP. La model card reporta verificacion SHA256 de los 42 shards y metricas de KLD frente a la referencia oficial: 0,0406 nats (+1,37% PPL) en 6 dominios y 0,0487 nats (+3,20% PPL) en WikiText-2 (10x2048).

## Capacidades

- Generacion de texto multimodal (image-text-to-text) mediante la torre de vision.
- Procesamiento de contexto largo de hasta 1M tokens.
- Razonamiento multi-paso y flujos de agente mediante el borrador especulativo MTP de 3 capas.
- Cuantizacion selectiva que preserva la calidad de atencion y expertos compartidos para tareas sensibles.
- Soporte de ejecucion con ExLlamaV3 y almacenamiento de tablas Engram en SSD/RAM.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal de gran escala en estaciones de trabajo con GPU consumer o unificadas: las tablas Engram en SSD/RAM y el backbone EXL3 de 205,52 GiB permiten ejecutar el modelo fuera de clusters de datacenter.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar libros, expedientes o repositorios completos en una sola pasada sin fragmentacion.
- Asistentes con entrada de imagen: la torre de vision a 6,00 bpw habilita tareas de descripcion, extraccion de informacion y respuesta sobre imagenes.
- Investigacion sobre cuantizacion: el esquema de precision mixta y las metricas KLD publicadas sirven como referencia para evaluar el impacto de EXL3 en MoE de gran escala.
- Servicio de inferencia con decodificacion especulativa: las cabezas MTP de 3 capas a 4,00 bpw permiten acelerar la generacion en despliegues ExLlamaV3.
- Prototipado de agentes de contexto largo: el modelo puede mantener estado a lo largo de conversaciones o tareas extensas gracias a la ventana de 1M tokens y a la precision preservada en atencion.
- Evaluacion comparativa de modelos cuantizados: util para medir degradacion frente a la referencia FP8+MXFP4 en dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye graficas de throughput en doble GB10 con Flare v0.7.5 (C=1..16) y de KLD por dominio, pero sin valores numericos detallados en el texto proporcionado, salvo las metricas de KLD ya citadas:

| Metrica | Valor |
|---|---|
| KLD en dominio (6 dominios) | 0,0406 nats (+1,37% PPL) |
| KLD WikiText-2 (10x2048) | 0,0487 nats (+3,20% PPL) |
| Referencia de calidad GOLD | < 0,05 nats |

## Requisitos de hardware

- Backbone cuantizado: 205,52 GiB en GPU VRAM o RAM unificada.
- Tablas Engram/PLE nativas: 188,83 GiB en SSD/RAM, sin consumo de VRAM.
- Total en disco: 394,35 GiB (42 shards) mas el repositorio de 423,5 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: la model card reporta pruebas en doble GB10 con Flare v0.7.5; no se confirma compatibilidad con otras GPU consumer.
- Opciones de despliegue: ExLlamaV3 (formato EXL3); vLLM, llama.cpp, Ollama o TGI no estan soportados para este formato segun la informacion disponible.
- Latencia y throughput: la model card incluye graficas de throughput C=1..16 en doble GB10, sin valores numericos en el texto proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3 (este) | 110.282.462.034 | 1M | EXL3 3,05 bpw | MIT | Hugging Face, 377 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | FP8+MXFP4 (referencia) | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 3,05 bpw introduce degradacion medible: +1,37% PPL en dominio y +3,20% PPL en WikiText-2 frente a la referencia.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se dispone de evaluaciones de fidelidad en la informacion proporcionada.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Requiere ExLlamaV3; no es directamente compatible con otros motores de inferencia habituales.
- El despliegue exige 205,52 GiB de VRAM/RAM unificada mas 188,83 GiB de almacenamiento SSD/RAM para Engram, lo que limita el hardware viable.
- Licencia MIT: no se identifican restricciones comerciales en la informacion disponible, pero conviene revisar la licencia del modelo base.
- El modelo tiene pipeline image-text-to-text; el comportamiento con entradas solo de texto no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Banner e imagenes de la model card: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3/resolve/main/assets/
