# Shockem/Qwen3.8-Flash-Next-UD-abliterated-IQ3_XXS-Q8PLE-Basalt

## Resumen

Este repositorio contiene un empaquetado en formato Basalt (version 2, requiere Basalt 0.2.0 o superior) del modelo Qwen3.8-Flash-Next en su variante "abliterated", es decir, con las direcciones de rechazo eliminadas quirurgicamente respecto al modelo original de Qwen. Lo publica el usuario Shockem, que parte del GGUF cuantizado UD-IQ3_XXS de takanori-ishikawa y de los ficheros auxiliares de Unsloth para reconstruir un unico fichero `.basalt` de 103,9 GiB que integra expertos enrutados, tabla n-gram por capa, drafter MTP y proyector de vision. El modelo base es un transformer de tipo MoE de la familia Qwen3.8, aunque la informacion disponible no detalla el numero exacto de parametros totales ni activos.

La relevancia de esta publicacion es doble. Por un lado, demuestra el flujo de conversion GGUF a Basalt con secciones hibridas (expertos en IQ3_XXS, proyecciones de hiperconexion en BF16, tabla n-gram en Q8_0, drafter MTP y vision copiados byte a byte). Por otro, ofrece una variante abliterated del modelo, orientada a usuarios que necesitan eliminar los filtros de rechazo para investigacion sobre alineamiento, red teaming o generacion sin restricciones de contenido. El autor mide rendimiento en un rig de 3x RTX 5060 Ti de 16 GB con 62 GiB de RAM, alcanzando 139,9 tok/s en decodificacion de prosa y 153,9 tok/s en codigo.

Se trata de un artefacto de nicho: 1 descarga y 0 likes en el momento de la consulta, creado el 3 de diciembre de 2026. No es un modelo oficial de Qwen ni de Unsloth, sino un empaquetado de terceros que hereda la licencia Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.8-Flash-Next), con hiperconexiones, drafter MTP y proyector de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero la model card no indica el ratio de activacion) |
| Longitud de contexto | no disponible (se han medido prefills de hasta 131.074 tokens sin error) |
| Tipos de cuantizacion | Expertos y tensores densos en UD-IQ3_XXS; proyecciones de hiperconexion en BF16; tabla n-gram por capa en Q8_0; drafter MTP y proyector de vision copiados del pack stock |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Basalt `.basalt` (version 2), fichero unico de 103,9 GiB (111.536.885.832 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen3.8-Flash-Next. La model card no documenta el proceso de entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF o DPO), por lo que esos datos deben consultarse en la documentacion oficial de Qwen. Lo que si detalla el autor es la composicion del empaquetado Basalt: los expertos enrutados y tensores densos provienen de los shards 1-3 del GGUF abliterated de takanori-ishikawa, copiados byte a byte; las proyecciones de hiperconexion se almacenaban como Q8_0 en ese GGUF y se convirtieron a BF16 con `convert.py --compat-bf16` porque el motor Basalt las lee en ese formato; la tabla n-gram por capa (`per_layer_token_embd.weight`) se toma en Q8_0 del fichero engram de Unsloth, ya que el GGUF abliterated la guardaba como IQ4_NL y ese shard no se uso.

La innovacion tecnica mas destacable del empaquetado es la integracion de un drafter MTP (multi-token prediction) y un proyector de vision copiados del pack stock, dado que el GGUF abliterated no incluye bloque MTP. El vocabulario de vision (`vision/text_vocab`) se regenero a partir del tokenizer del modelo abliterated. El resultado es un fichero unico que combina decodificacion especulativa (con `--spec 8` y `relaxed-drafting 0.2` en las pruebas), atencion sobre contexto largo y capacidad multimodal, todo sobre una base con los filtros de rechazo eliminados. El proceso de conversion se realizo con el arbol Basalt en el commit `79ac7d86`.

## Capacidades

- Generacion de texto en prosa y en codigo, con velocidades medidas de 139,9 tok/s y 153,9 tok/s respectivamente en el rig del autor.
- Razonamiento multi-paso y decodificacion especulativa mediante el drafter MTP incluido en el pack.
- Procesamiento de contexto largo: se han medido prefills de 131.074 tokens a 2.302 tok/s sin errores.
- Capacidad multimodal de vision, gracias al proyector de vision copiado del pack stock y al vocabulario regenerado.
- Tabla n-gram por capa (engram) en Q8_0, pensada para mejorar la coherencia en generacion larga y el recall de secuencias.
- Comportamiento "abliterated": se han eliminado las direcciones de rechazo del modelo original, por lo que no aplica los filtros de seguridad habituales de Qwen.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque la presencia de drafter MTP y contexto largo lo hace viable.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como cambia el comportamiento al eliminar las direcciones de rechazo, comparando respuestas con el pack stock del mismo cuant (enlazado en la model card) para aislar el efecto de la abliteration.
- Red teaming y evaluacion de robustez: util para generar prompts adversarios y respuestas sin filtros que permitan medir la eficacia de clasificadores de seguridad en pipelines propios.
- Generacion de codigo en local: con 153,9 tok/s de decodificacion en el rig medido, es viable para autocompletado y generacion de parches en un equipo con 3 GPUs consumer, sin depender de APIs externas.
- Procesamiento de documentos largos: los prefills de 131.074 tokens a 2.302 tok/s permiten resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Analisis de imagenes con texto: el proyector de vision incluido permite describir, clasificar o extraer texto de imagenes en flujos de trabajo locales.
- Despliegue en hardware de gama media-alta: con 43,0 GiB de expertos residentes en page-locked memory y 62 GiB de RAM, se puede servir en un servidor con 3 GPUs de 16 GB, una configuracion mucho mas asequible que los rigs de H100 habituales para modelos de este tamano.
- Experimentacion con formatos de empaquetado: sirve como referencia practica para quien quiera convertir sus propios GGUF a Basalt con secciones hibridas y drafter especulativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que sus mediciones son "a speed check, not an accuracy benchmark". Los datos de rendimiento medidos en 3x RTX 5060 Ti 16 GB, 62 GiB RAM, Basalt `79ac7d86`, `--spec 8`, `relaxed-drafting 0.2`, con el conjunto completo de expertos residente (43,0 GiB page-locked) y medianas de 3 ejecuciones sin cache de prompt, son:

| Carga de trabajo | tok/s |
|---|---:|
| Prefill de 545 tokens | 976 |
| Prefill de 4.133 tokens | 1.844 |
| Prefill de 32.855 tokens | 2.354 |
| Prefill de 131.074 tokens | 2.302 |
| Decodificacion de prosa (512 tokens) | 139,9 (aceptacion del drafter: 0,83) |
| Decodificacion de codigo (512 tokens) | 153,9 (aceptacion del drafter: 0,83) |

El autor senala que estas tasas coinciden con las del pack stock UD-IQ3_XXS Q8 en el mismo motor, lo que confirma que la sustitucion del drafter y de la tabla n-gram no degrada la velocidad.

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa 103,9 GiB, pero el autor reporta 43,0 GiB de expertos residentes en page-locked memory y 54,9 GiB en la seccion `gguf` (mayoritariamente la tabla n-gram). El reparto exacto entre VRAM y RAM depende de la configuracion del motor Basalt.
- Configuracion medida: 3x RTX 5060 Ti de 16 GB (48 GB de VRAM total) mas 62 GiB de RAM del sistema, con el conjunto completo de expertos residente y nada en SSD.
- GPU recomendadas: el rig medido son 3x RTX 5060 Ti 16 GB. No hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en el rig de 3 GPUs de 16 GB descrito, siempre que se disponga de al menos 62 GiB de RAM.
- Opciones de despliegue: motor Basalt 0.2.0 o superior (requisito del formato version 2). No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con este fichero `.basalt`.
- Latencia y throughput: 976-2.354 tok/s en prefill segun longitud y 139,9-153,9 tok/s en decodificacion, con aceptacion del drafter de 0,83 en ambos casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shockem/Qwen3.8-Flash-Next-UD-abliterated-IQ3_XXS-Q8PLE-Basalt | no disponible | no disponible (prefill verificado a 131k) | 139,9-153,9 tok/s decode en 3x RTX 5060 Ti | Qwen Community License 1.0 | 1 descarga, 0 likes |
| Shockem/Qwen3.8-Flash-Next-UD-IQ3_XXS-Q8PLE-Basalt (pack stock) | mismo modelo base | mismo | identico segun el autor | Qwen Community License 1.0 | pack de referencia del autor |
| takanori-ishikawa/Qwen3.8-Flash-Next-Abliterated-UD-IQ3_XXS-GGUF | mismo modelo base | mismo | no medido en la informacion disponible | Qwen Community License 1.0 | GGUF origen de los expertos |
| unsloth/Qwen3.8-Flash-Next-GGUF | mismo modelo base | mismo | no medido en la informacion disponible | Qwen Community License 1.0 | GGUF origen de la tabla n-gram |

No se dispone de datos de benchmarks de calidad para ninguno de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado las direcciones de rechazo, por lo que puede generar contenido que el modelo original rechazaria. No es apto para produccion orientada al publico sin una capa de moderacion propia.
- Sesgos conocidos: no documentados en la model card; al heredar el comportamiento del modelo base, es probable que arrastre los sesgos del entrenamiento original de Qwen, pero no hay datos concretos.
- Riesgo de alucinacion: no cuantificado. No se han publicado evaluaciones de fidelidad ni de tasa de alucinacion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta declarada y los idiomas soportados no estan disponibles. Las pruebas de prefill llegan a 131.074 tokens, pero eso no garantiza que el modelo mantenga calidad a esa distancia.
- Restricciones de licencia: Qwen Community License 1.0. Conviene revisar el fichero `LICENSE` antes de cualquier uso comercial, ya que esta licencia impone condiciones adicionales a las licencias open source estandar.
- Empaquetado de terceros: no es un fichero oficial de Qwen, Unsloth ni takanori-ishikawa. El autor advierte que "a pack you convert yourself is not the official file", y el drafter incluido es el del pack stock, no uno especifico del modelo abliterated.
- Dependencia de version: el formato Basalt version 2 exige Basalt 0.2.0 o superior, lo que limita la portabilidad a otros motores de inferencia.
- Adopcion minima: 1 descarga y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Sin benchmarks de calidad: el autor solo aporta mediciones de velocidad, no de precision, por lo que no hay evidencia publica de que la abliteration no degrade las capacidades del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shockem/Qwen3.8-Flash-Next-UD-abliterated-IQ3_XXS-Q8PLE-Basalt
- Pack stock del mismo cuant: https://huggingface.co/Shockem/Qwen3.8-Flash-Next-UD-IQ3_XXS-Q8PLE-Basalt
- GGUF abliterated de origen: https://huggingface.co/takanori-ishikawa/Qwen3.8-Flash-Next-Abliterated-UD-IQ3_XXS-GGUF
- GGUF de Unsloth (tabla n-gram): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Referencia del formato Basalt: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
