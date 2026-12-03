# Trecto/Inkling-2-Mini-Unbound-v3.1-MiniPlus-R2-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3.1-MiniPlus-R2-GGUF es una cuantizacion GGUF de la comunidad del modelo afinado nokeepai/Inkling-2-Mini-Unbound (v3.1), que a su vez deriva del modelo base thinkingmachines/Inkling-2-Mini, publicado bajo licencia Apache-2.0. La ficha corresponde al trabajo del usuario Trecto, que aplica la receta de cuantizacion "MiniPlus-R2" sobre el checkpoint BF16 de 52.226.509.504 bytes, generando un unico fichero GGUF de 13.315.429.920 bytes (12,40 GiB). El modelo es de tipo MoE con capas "looped" (etiquetadas como `inkling2_loop`), con 26.070.385.152 parametros totales segun los datos de safetensors del modelo base.

El objetivo de esta publicacion no es entrenar un modelo nuevo, sino ofrecer una cuantizacion de alta fidelidad para inferencia local con llama.cpp, reduciendo la divergencia KL respecto a la referencia BF16 en comparacion con recetas anteriores. Segun la model card, la receta R2 reduce la KLD media de 0,0323 a 0,0221 (un 32% menos) y eleva la coincidencia de top-token del 92,07% al 93,55% en el modelo base thinkingmachines/Inkling-2-Mini, medido sobre wikitext-2 con 40x512 tokens frente a referencia Q8/Q6_K.

El modelo se presenta como "uncensored" y "abliterated", es decir, un fine-tune que elimina o atenua los mecanismos de rechazo del modelo original. Esta orientacion, junto con la licencia Apache-2.0, lo hace relevante para experimentacion con modelos sin restricciones de contenido generativo, aunque con las advertencias de seguridad que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas "looped" (`inkling2_loop`); detalles completos no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta: `Q8_0` por defecto, `Q6_K` en tensores de atencion, `Q4_K` en `ffn_gate_up_exps` de bloques 6..11, `IQ4_NL` en `ffn_down_exps` no-loop |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico de 12,40 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) e incluye capas denominadas "looped" en el modelo `inkling2`, segun las etiquetas y la receta de cuantizacion. La model card no detalla el numero de expertos, la dimension oculta, el numero de capas ni la ventana de contexto; solo se confirma el total de 26.070.385.152 parametros y la presencia de tensores `ffn_gate_up_exps` y `ffn_down_exps` en las capas MoE, con distincion entre bloques "loop" (6..11) y no-loop.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF/DPO. El modelo base thinkingmachines/Inkling-2-Mini se distribuye con licencia Apache-2.0, y el fine-tune de nokeepai se presenta como "abliterated" y "uncensored", lo que implica una modificacion de los pesos orientada a eliminar el comportamiento de rechazo, aunque no se documenta el metodo exacto.

La innovacion tecnica de esta publicacion es la receta de cuantizacion: se parte de `Inkling-2-Mini-Unbound-v3.1-BF16.gguf` (52.226.509.504 bytes) y se aplica `llama-quantize` con una imatrix de calibracion (`inkling2-loop-calibration-v6`, 1770 chunks) y un mapa de tipos `types-R2.txt` con 704 tensores. La receta R2 sobrescribe la atencion a `Q6_K`, los `ffn_gate_up_exps` de las capas loop a `Q4_K` y los `ffn_down_exps` no-loop a `IQ4_NL`, manteniendo el resto en `Q8_0`. El cuantizador empleado es llama.cpp en el commit `afe77e18f`, que incluye el arreglo del bucle `inkling2` (#32704 / `19bc41dbb`).

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables de un modelo de 26B, pero no documentadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo "thinking": no disponible.
- Vision o audio: no disponible.
- Fine-tune "uncensored"/"abliterated": el modelo esta disenado para reducir rechazos en la generacion, segun los tags del autor.

## Casos de uso

- Inferencia local en estaciones de trabajo: el fichero GGUF de 12,40 GiB permite ejecutar el modelo con llama.cpp en una GPU consumer de 16 GB o en CPU con RAM suficiente, sin necesidad de infraestructura en la nube.
- Experimentacion con modelos sin censura: util para investigacion sobre comportamiento de modelos "abliterated", evaluacion de sesgos y estudio de mecanismos de rechazo, en entornos controlados.
- Generacion de texto conversacional offline: al ser un modelo de chat, puede integrarse en asistentes locales que requieran privacidad total de los datos, sin llamadas a APIs externas.
- Prototipado rapido de pipelines de generacion: la compatibilidad con llama.cpp y `endpoints_compatible` facilita desplegar el modelo detras de una API compatible con OpenAI para pruebas de integracion.
- Evaluacion de recetas de cuantizacion: el repositorio documenta la receta R2 y las metricas KLD, por lo que sirve como referencia para estudiar el impacto de cuantizaciones mixtas en modelos MoE con capas loop.
- Fine-tuning adicional o destilacion: al estar bajo Apache-2.0 y en formato GGUF, puede servir como base para experimentos, aunque para reentrenar seria necesario el checkpoint BF16 original.
- Despliegue en entornos con restricciones de red: al ser un fichero unico descargable, encaja en escenarios air-gapped donde no se permite acceso a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la divergencia KL de la cuantizacion frente a la referencia BF16 en el modelo base thinkingmachines/Inkling-2-Mini:

| Metrica | MiniPlus-V2.1 | MiniPlus-R2 (este repo) |
|---|---|---|
| KLD media (wikitext-2, 40x512) | 0,0323 | 0,0221 |
| Coincidencia top-token | 92,07% | 93,55% |
| Tamano del fichero | 12,09 GiB | 12,40 GiB |

La model card indica que la KLD no se volvio a medir sobre Unbound v3.1, por lo que estos valores corresponden al modelo base y no al fine-tune final.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,5-13,5 GB para el fichero GGUF completo, mas overhead de contexto y cache KV. Con contexto largo, la VRAM necesaria puede superar los 16 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) con contexto moderado, A100 40 GB, H100 80 GB para despliegues con contexto amplio o batching.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas (RTX 4080, RTX 4090, RTX 5080) con contexto limitado; en 12 GB no cabe el fichero completo sin offload a RAM.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), servidores compatibles con la API de llama.cpp (`endpoints_compatible`), y potencialmente vLLM o TGI si soportan el formato GGUF y la arquitectura `inkling2` (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3.1-MiniPlus-R2 (este) | 26,07B | no disponible | Apache-2.0 | GGUF 12,40 GiB | Cuantizacion R2, KLD 0,0221 en modelo base |
| Inkling-2-Mini-Unbound-APEX-I-MiniPlus-V2.1 | 26,07B (mismo base) | no disponible | Apache-2.0 | GGUF 12,09 GiB | Receta anterior, KLD 0,0323 |
| thinkingmachines/Inkling-2-Mini (base) | 26,07B | no disponible | Apache-2.0 | safetensors / GGUF | Modelo original sin fine-tune |
| nokeepai/Inkling-2-Mini-Unbound (v3.1) | 26,07B | no disponible | Apache-2.0 | BF16 GGUF 52,23 GB | Fine-tune "abliterated" del que deriva este repo |

No se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo con modelos de otros autores.

## Limitaciones y advertencias

- El modelo es un fine-tune "uncensored" y "abliterated": puede generar contenido que otros modelos rechazarian, con implicaciones legales y de seguridad en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimar su fiabilidad.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- La longitud de contexto no esta documentada; no se debe asumir una ventana concreta sin verificacion empirica.
- La licencia Apache-2.0 permite uso comercial, pero el caracter "abliterated" puede incumplir politicas de plataformas o terminos de servicio de terceros.
- La cuantizacion introduce perdida de fidelidad respecto a BF16; la KLD reportada (0,0221) corresponde al modelo base, no al fine-tune Unbound v3.1.
- El repositorio tiene muy poca traccion (774 descargas, 1 like) y fue creado recientemente; no hay validacion independiente de la calidad del GGUF.
- El modelo base tiene 26B parametros; aunque el GGUF ocupa 12,40 GiB, la inferencia en CPU puede ser lenta y requerir RAM abundante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trecto/Inkling-2-Mini-Unbound-v3.1-MiniPlus-R2-GGUF
- Modelo base (fine-tune): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- GGUF del fine-tune: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Receta MiniPlus-V2.1 de referencia: https://huggingface.co/IsValorum/Inkling-2-Mini-Unbound-APEX-I-MiniPlus-V2.1-GGUF
- llama.cpp (cuantizador, commit `afe77e18f`): https://github.com/ggml-org/llama.cpp
