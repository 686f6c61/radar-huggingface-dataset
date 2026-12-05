# vcruz305/Inkling-2-Mini-SAGE-REXL3-2.92bpw

## Resumen

Inkling-2-Mini SAGE REXL3 2.92bpw es una cuantizacion EXL3/REXL3 del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por el usuario vcruz305. El modelo base lo desarrolla Thinking Machines Lab y se libero el 20 de noviembre de 2026 bajo licencia Apache 2.0. Se trata de un modelo de proposito general que acepta texto e imagenes y genera texto, orientado a aplicaciones agénticas, asistentes de codigo, chatbots y sistemas RAG. Esta version cuantizada comprime los pesos a 2.92 bits por peso, reduciendo el checkpoint a 10.00 GiB residentes en dispositivo, lo que permite ejecutarlo en GPU de consumo.

La arquitectura del modelo base es `Inkling2LoopForConditionalGeneration`, un transformer MoE con 24 capas y 48 pasadas en bucle, con un codificador de vision (ViT) y un cabezal de decodificacion especulativa (MTP draft) como sidecar. El modelo declara 26.4B parametros totales y 3.4B activos por pasada, con 5.4B activos efectivos a lo largo de las 3 pasadas del bucle. La cuantizacion SAGE es un metodo de precision mixta propio del autor cuyo algoritmo no esta publicado.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un modelo multimodal de ~26B con contexto nativo de 262.144 tokens (ampliable a 1M con cache KV Q4) en una unica GPU de 24 GB, manteniendo un 96.33% de acuerdo top-1 y una divergencia KL media de 0.0196 frente al checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Inkling2LoopForConditionalGeneration`: MoE con 24 capas y 48 pasadas en bucle, ViT multimodal y cabezal MTP de decodificacion especulativa |
| Parametros totales | 26.4B (modelo base); 5.250.100.608 tensores en safetensors de la cuantizacion |
| Parametros activos | 3.4B por pasada; 5.4B efectivos a lo largo de 3 pasadas del bucle |
| Longitud de contexto | 262.144 tokens nativos; hasta 1M con cache KV Q4 en GPU de 24 GB o mas |
| Tipos de cuantizacion | EXL3/REXL3 a 2.92 bits por peso (metodo SAGE de precision mixta, no publicado) |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors EXL3 (2 shards de tronco + `mtp.safetensors`), cargable con `exllamav3` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con bucle de pasadas: 24 capas fisicas ejecutadas en 48 pasadas, con enrutamiento disperso que activa 3.4B parametros por pasada y 5.4B efectivos en las 3 pasadas del bucle. Incorpora un codificador de vision (ViT) para entrada de imagenes y un cabezal MTP (multi-token prediction) que actua como borrador especulativo para acelerar la decodificacion. El contexto nativo es de 262.144 tokens, con 8 pasadas de atencion completa y ventana deslizante en el resto.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La cuantizacion SAGE reduce la precision de los tensores a 2.92 bpw mediante un esquema de precision mixta con distintos valores de `K` de EXL3 por tensor; los kernels leen `K` directamente del tensor trellis en tiempo de carga. El pack incluye el checkpoint base en la revision `6e7c8248f75265bdd4fbab5273304243b5d8c2cb`.

## Capacidades

- Generacion de texto y conversacion multi-turno con instrucciones.
- Razonamiento multimodal: acepta imagenes junto con texto (pipeline `image-text-to-text`).
- Generacion de codigo en multiples lenguajes de programacion.
- Soporte de tool calling y function calling para sistemas agénticos.
- Razonamiento multi-paso y uso en pipelines de agentes.
- Capacidades multilingues generales, con ingles como idioma principal.
- Decodificacion especulativa integrada mediante el cabezal MTP (`mtp.safetensors`) para reducir latencia.
- Contexto largo de hasta 1M tokens con cache KV Q4 en GPU de 24 GB o superior.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens nativos (1M con Q4 KV), lo que permite mantener historiales largos y documentacion de referencia en la misma ventana.
- Asistentes de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y explicacion de errores en multiples lenguajes.
- Analisis de documentos con imagenes: al aceptar entradas `image-text-to-text`, puede procesar capturas, diagramas o graficos junto con texto para extraer informacion estructurada.
- Sistemas RAG de contexto largo: la ventana de 262K-1M tokens permite inyectar grandes volumenes de fragmentos recuperados sin truncamiento agresivo, reduciendo la perdida de contexto en la respuesta.
- Agentes autonomos multi-paso: la combinacion de tool calling, razonamiento en bucle y decodificacion especulativa lo hace adecuado para tareas que requieren planificacion y ejecucion de acciones encadenadas.
- Despliegue en estaciones de trabajo con una sola GPU: con 10.00 GiB de pesos y cache KV Q4 de 8.704 B/token, cabe en una RTX 4090 (24 GB) con contexto completo de 1M, lo que habilita prototipos y servicios internos sin infraestructura de centro de datos.
- Fine-tuning y experimentacion: al estar bajo Apache 2.0 y disponible en Tinker, sirve como base para ajuste fino en dominios especializados.

## Benchmarks y rendimiento

Calidad de la cuantizacion frente al checkpoint fuente `thinkingmachines/Inkling-2-Mini` (logits en float64, vocabulario completo):

| Metrica | Valor |
|---|---:|
| Acuerdo top-1 (greedy) | 96.33% |
| Divergencia KL media | 0.0196 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card del modelo base no incluye tablas de evaluacion en el extracto proporcionado.

## Requisitos de hardware

- Pesos: 10.00 GiB residentes en dispositivo (10.737.283.336 bytes), en 2 shards de tronco mas `mtp.safetensors`.
- Cache KV Q4: 8.704 B/token para las 8 pasadas de atencion completa; 9.792 B/token incluyendo la capa de borrador especulativo. Ademas, ~0.17 GiB de estado fijo de ventana deslizante/convolucion y ~1.5 GiB de scratch de runtime.
- GPU de 16 GB (RTX 4080 / 5080): contexto maximo estimado de ~355K con borrador y ~400K sin borrador; no cabe el contexto completo de 1M (requeriria ~20.2-21.2 GiB).
- GPU de 24 GB (RTX 4090 / 3090): contexto completo de 1M (hasta ~1.19M-1.34M); VRAM total estimada ~20.2 GiB sin borrador y ~21.2 GiB con borrador.
- GPU de 32 GB (RTX 5090): contexto completo de 1M con cache KV Q4 o Q8; ~20.2-21.2 GiB con Q4 y ~27.8-29.8 GiB con Q8.
- Despliegue: la libreria indicada es `exllamav3` (carga via `Model.from_directory`). No se mencionan otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini SAGE REXL3 2.92bpw (este) | 26.4B totales / 3.4B activos | 262K nativo, 1M con Q4 KV | Apache 2.0 | safetensors EXL3 | Cuantizacion a 2.92 bpw, 10.00 GiB, multimodal |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B totales / 3.4B activos | 262K nativo | Apache 2.0 | safetensors (NVFP4/MXFP8 mixto) | Checkpoint original de ~20 GB, sin cuantizar |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE no esta publicado, lo que impide auditar el proceso de precision mixta y reproducir la cuantizacion desde el checkpoint fuente.
- La cuantizacion introduce una divergencia respecto al modelo original: 96.33% de acuerdo top-1 y KLD media de 0.0196, lo que implica que aproximadamente un 3.7% de las predicciones greedy difieren del checkpoint fuente.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas especificas en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- El soporte multilingue es general, con ingles como idioma principal; el rendimiento en otros idiomas no esta cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base remite a la Model Acceptable Use Policy de Thinking Machines Lab, que debe revisarse para produccion.
- El despliegue esta ligado a `exllamav3`; no se documentan rutas de inferencia alternativas (vLLM, llama.cpp, Ollama, TGI).
- El contexto completo de 1M no cabe en GPU de 16 GB; en esas tarjetas el contexto maximo ronda 355K-400K.
- El rendimiento y la latencia reales no estan medidos en la informacion disponible.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/vcruz305/Inkling-2-Mini-SAGE-REXL3-2.92bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
