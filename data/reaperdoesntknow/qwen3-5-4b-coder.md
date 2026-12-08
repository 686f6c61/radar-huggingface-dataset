# reaperdoesntknow/Qwen3.5-4B-Coder

## Resumen

Qwen3.5-4B-Coder es un ajuste fino (fine-tune) del checkpoint Qwen3.5-4B publicado por el usuario reaperdoesntknow bajo licencia Apache-2.0. El modelo base procede de la organizacion Unsloth (unsloth/Qwen3.5-4B) y conserva la arquitectura multimodal Qwen3_5ForConditionalGeneration, que combina configuracion de texto y de vision en un unico checkpoint. El nombre del repositorio sugiere una orientacion hacia tareas de programacion, aunque la model card no documenta ni el dataset de entrenamiento ni la receta utilizada.

El modelo cuenta con 4.659.865.088 parametros reales (segun los tensores en safetensors) y se distribuye en dos shards de Safetensors con un indice de pesos, tokenizer, configuracion de procesador y plantilla de chat. El repositorio ocupa 18,7 GB, coherente con un export en bfloat16 junto con los ficheros auxiliares. La longitud de contexto no esta declarada en la informacion disponible y deberia consultarse en la configuracion del modelo base.

Su relevancia actual es limitada y fundamentalmente experimental: se trata de un checkpoint de la comunidad sin evaluacion reproducible, sin benchmarks de codigo y sin receta de entrenamiento publicada. Resulta util para quien quiera experimentar localmente con un modelo de ~4,7B de parametros con capacidades multimodales declaradas, pero no debe considerarse una mejora de rendimiento demostrada frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer con configuracion de texto y vision) |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; existe un repositorio GGUF separado del mismo autor |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dos shards + indice de pesos) |

## Arquitectura y entrenamiento

La arquitectura registrada en config.json es Qwen3_5ForConditionalGeneration, con subconfiguraciones de texto y de vision. El dtype de texto configurado es bfloat16, aunque la model card advierte explicitamente que se trata de un valor de configuracion y no de una afirmacion sobre el dtype de todos los tensores almacenados; la plantilla de exportacion original etiquetaba el modelo como FP16. La configuracion guardada registra Transformers 5.3.0 como procedencia, no como version minima probada.

En cuanto al entrenamiento, la model card original identifica Unsloth y Hugging Face TRL como herramientas, pero no documenta la composicion del dataset, el preprocesado, los hiperparametros, la duracion del entrenamiento ni los criterios de seleccion de checkpoints. Tampoco se aporta informacion sobre RLHF, DPO u otras fases de alineamiento. No hay innovaciones tecnicas declaradas para este ajuste concreto mas alla de las que herede del modelo base.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5.
- Capacidades multimodales declaradas por la configuracion de vision (image-text-to-text), aunque la model card advierte que no se ha verificado su rendimiento en comprension de imagenes.
- Orientacion a asistencia en programacion segun el nombre del repositorio, sin evidencia publicada de mejora.
- Compatibilidad con text-generation-inference y transformers segun los tags del repositorio.
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles en los metadatos.

## Casos de uso

- Experimentacion local con modelos de ~4,7B: el tamano permite probar el checkpoint en una unica GPU de consumo y evaluar su comportamiento frente al modelo base antes de adoptarlo en un flujo de trabajo.
- Asistencia de codigo en editor: se puede integrar como backend de autocompletado o chat de codigo mediante transformers o TGI, revisando siempre las sugerencias antes de aplicarlas.
- Evaluacion comparativa de fine-tunes de la comunidad: sirve como punto de comparacion frente a unsloth/Qwen3.5-4B en pruebas propias de generacion de codigo.
- Prototipado de pipelines multimodales: la configuracion de vision permite experimentar con entradas image-text-to-text, siempre validando el comportamiento real del checkpoint.
- Generacion de documentacion tecnica y explicaciones de fragmentos de codigo en ingles, idioma declarado en los metadatos.
- Pruebas de integracion con Transformers 5.3.0 o superior: util para verificar la compatibilidad de la arquitectura Qwen3.5 en un stack concreto antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se incluye ninguna comparacion reproducible de codigo, baseline ni evaluacion de seguridad, y que la afirmacion generica de velocidad de entrenamiento de la plantilla original no debe interpretarse como un resultado medido para esta release.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 10 y 14 GB segun contexto y lote.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 5 GB para pesos; con 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: A100 o H100 para despliegue con contexto largo y lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para uso en bfloat16 con contexto moderado.
- GPU de consumo: cabe en tarjetas con 16 GB o mas en bfloat16; en tarjetas de 8-12 GB sera necesario recurrir a cuantizacion.
- Opciones de despliegue: transformers (version compatible con la arquitectura Qwen3.5), text-generation-inference y llama.cpp/Ollama mediante el repositorio GGUF separado del mismo autor.
- Latencia y throughput: no disponible; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reaperdoesntknow/Qwen3.5-4B-Coder | ~4,66B | no disponible | apache-2.0 | Hugging Face (671 descargas) | Fine-tune comunitario sin benchmarks publicados |
| unsloth/Qwen3.5-4B | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que deriva este checkpoint |
| reaperdoesntknow/qwen3.5-4B-Code-GGUF | no disponible | no disponible | no disponible | Hugging Face | Version GGUF del mismo autor; la relacion exacta de conversion no esta registrada |

La comparacion con alternativas de otros desarrolladores no puede completarse con la informacion disponible, ya que no se aportan datos de rendimiento ni especificaciones del modelo base.

## Limitaciones y advertencias

- No hay benchmarks ni evaluacion de seguridad publicados; el nombre "Coder" no debe interpretarse como evidencia de mejora en codigo.
- La receta de entrenamiento, el dataset y los hiperparametros no estan documentados, lo que impide reproducir el ajuste.
- Riesgo de alucinacion y de generar codigo incorrecto, inseguro o incompatible con las dependencias del usuario; la model card recomienda revisar y probar todo el codigo generado.
- No se debe ejecutar codigo o comandos generados con acceso a secretos o sistemas de produccion sin revision previa.
- La configuracion de vision no garantiza un rendimiento verificado en comprension de imagenes.
- Solo se declara soporte de ingles; el comportamiento en castellano no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero al derivar de un modelo base conviene verificar las condiciones del modelo original unsloth/Qwen3.5-4B.
- La version minima de Transformers no esta probada; la configuracion registra 5.3.0 solo como procedencia.
- La relacion exacta entre este checkpoint y el repositorio GGUF del mismo autor no esta registrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio GGUF del mismo autor: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
