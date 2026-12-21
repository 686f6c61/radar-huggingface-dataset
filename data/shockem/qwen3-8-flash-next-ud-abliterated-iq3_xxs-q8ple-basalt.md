# Shockem/Qwen3.8-Flash-Next-UD-abliterated-IQ3_XXS-Q8PLE-Basalt

## Resumen

Qwen3.8-Flash-Next-UD-abliterated-IQ3_XXS-Q8PLE-Basalt es un empaquetado en formato Basalt (version 2) del modelo Qwen3.8-Flash-Next en su variante abliterated, publicado por el usuario Shockem. El paquete combina los tensores de expertos y densos del GGUF abliterated UD-IQ3_XXS de takanori-ishikawa, la tabla n-gram por capa en cuantizacion Q8_0 procedente del GGUF de Unsloth, y el drafter MTP y el proyector de vision copiados del pack stock. El resultado es un unico archivo `.basalt` de 103,9 GiB (111.536.885.832 bytes) que requiere Basalt 0.2.0 o superior.

El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) de la familia Qwen, con capacidades multimodales (proyector de vision) y decodificacion especulativa mediante un drafter MTP. La variante abliterated elimina las direcciones de rechazo del modelo original, lo que modifica su comportamiento en peticiones que el modelo stock rechazaria. El interes practico del paquete radica en que permite ejecutar un modelo MoE de gran tamano en cuantizacion agresiva (IQ3_XXS para expertos, Q8_0 para la tabla n-gram) sobre hardware de consumo multi-GPU, con velocidades de decodificacion de entre 139,9 y 153,9 tokens por segundo medidas en 3x RTX 5060 Ti 16 GB.

La relevancia actual del paquete es doble: por un lado, demuestra el flujo de conversion de GGUF a Basalt con mezcla de fuentes heterogeneas (distintos repositorios y niveles de cuantizacion); por otro, ofrece una ruta de despliegue de un MoE de gran escala con decodificacion especulativa funcional en GPUs consumer de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con proyector de vision y drafter MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido prefills de hasta 131.074 tokens) |
| Tipos de cuantizacion | IQ3_XXS (expertos), Q8_0 (tabla n-gram por capa), Q8_0 convertido a BF16 (proyecciones hyper-connection) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en metadatos) |
| Formato de pesos | Basalt version 2 (`.basalt`), requiere Basalt 0.2.0 o superior |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen3.8-Flash-Next. El paquete Basalt incluye tensores de expertos enrutados y tensores densos copiados byte a byte desde los shards 1-3 del GGUF abliterated de takanori-ishikawa, proyecciones hyper-connection almacenadas originalmente como Q8_0 en ese GGUF y convertidas a BF16 mediante `convert.py --compat-bf16`, y una tabla n-gram por capa (`per_layer_token_embd.weight`) en Q8_0 procedente del archivo engram de Unsloth. El drafter MTP y el proyector de vision se copiaron byte a byte del pack stock UD-IQ3_XXS Q8 mediante `--sections-from`, ya que el GGUF abliterated no incluye bloque MTP. El vocabulario de vision (`vision/text_vocab`) se regenero a partir del tokenizer del GGUF abliterated.

La composicion del archivo es de 45,3 GiB de expertos y 54,9 GiB en la seccion `gguf`, mayoritariamente ocupada por la tabla n-gram. La conversion se realizo con el arbol de Basalt en el commit `79ac7d86`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La variante abliterated implica una modificacion post-entrenamiento para suprimir direcciones de rechazo, pero no se documenta el metodo concreto en la informacion disponible.

## Capacidades

- Generacion de texto en modo prosa y en modo codigo, con velocidades de decodificacion medidas de 139,9 y 153,9 tokens por segundo respectivamente.
- Procesamiento multimodal mediante proyector de vision incluido en el paquete.
- Decodificacion especulativa con drafter MTP, con tasa de aceptacion de borradores de 0,83 en las mediciones realizadas.
- Prefill de contextos largos, con rendimiento medido de hasta 2.354 tokens por segundo en prefills de 32.855 tokens y 2.302 tokens por segundo en prefills de 131.074 tokens.
- Comportamiento abliterated: supresion de direcciones de rechazo respecto al modelo stock.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues especificas.

## Casos de uso

- Despliegue de un MoE de gran escala en hardware consumer multi-GPU: el paquete esta disenado para ejecutarse con el conjunto completo de expertos residente en memoria paginada (43,0 GiB page-locked en la medicion del autor), lo que permite inferencia sin acceso a SSD en configuraciones de 3x RTX 5060 Ti 16 GB con 62 GiB de RAM.
- Generacion de codigo en local: la velocidad de decodificacion en codigo (153,9 tok/s) y la tasa de aceptacion del drafter (0,83) lo hacen adecuado para asistentes de codigo en entornos donde no se puede depender de APIs externas.
- Procesamiento de documentos largos: los prefills medidos de hasta 131.074 tokens con rendimiento estable (2.302 tok/s) permiten analizar documentos extensos en una sola pasada sin degradacion significativa del throughput de prefill.
- Investigacion sobre abliteration: el paquete permite comparar el comportamiento del modelo abliterated frente al stock (Shockem/Qwen3.8-Flash-Next-UD-IQ3_XXS-Q8PLE-Basalt) con la misma mezcla de cuantizacion y el mismo motor, aislando el efecto de la abliteration.
- Evaluacion de formatos de cuantizacion mixta: la combinacion IQ3_XXS para expertos y Q8_0 para la tabla n-gram sirve como caso de estudio para medir el impacto de cuantizar agresivamente los expertos manteniendo alta precision en la tabla n-gram.
- Reproduccion de pipelines de conversion GGUF a Basalt: el comando documentado en la model card (`convert.py` con `--sections-from` y `--compat-bf16`) sirve como referencia para convertir otros modelos con bloques MTP ausentes en el GGUF de origen.
- Tareas multimodales en local: el proyector de vision incluido permite procesar imagenes junto con texto, aunque no se documentan resultados de evaluacion en tareas de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision en la informacion disponible. El autor indica explicitamente que las mediciones realizadas son una comprobacion de velocidad, no un benchmark de precision.

Rendimiento medido en 3x RTX 5060 Ti 16 GB, 62 GiB RAM, Basalt `79ac7d86`, `--spec 8`, `relaxed-drafting 0.2`, prompt split off, conjunto completo de expertos residente (43,0 GiB page-locked), medianas de 3 ejecuciones sin aciertos de cache de prompt:

| Carga de trabajo | tok/s |
|---|---:|
| Prefill de 545 tokens | 976 |
| Prefill de 4.133 tokens | 1.844 |
| Prefill de 32.855 tokens | 2.354 |
| Prefill de 131.074 tokens | 2.302 |
| Decodificacion de prosa (512 tokens) | 139,9 (aceptacion de borrador 0,83) |
| Decodificacion de codigo (512 tokens) | 153,9 (aceptacion de borrador 0,83) |

## Requisitos de hardware

- VRAM/RAM: el archivo ocupa 103,9 GiB en disco; en la medicion del autor, el conjunto de expertos residente ocupa 43,0 GiB page-locked en RAM del sistema, con 62 GiB de RAM totales.
- GPU recomendadas: la configuracion medida es 3x RTX 5060 Ti 16 GB (48 GB de VRAM agregada). No se documentan mediciones en A100, H100 u otras GPUs de datacenter.
- GPU consumer: si cabe en configuraciones multi-GPU de 16 GB por tarjeta; no se documenta si cabe en una sola GPU consumer.
- Opciones de despliegue: Basalt 0.2.0 o superior (unico motor documentado). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 976 a 2.354 tok/s segun longitud; decodificacion de 139,9 tok/s (prosa) y 153,9 tok/s (codigo) con `--spec 8` y `relaxed-drafting 0.2`.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Shockem/Qwen3.8-Flash-Next-UD-abliterated-IQ3_XXS-Q8PLE-Basalt | Basalt v2 | IQ3_XXS + Q8_0 | 103,9 GiB | qwen-community-license-1.0 | Variante abliterated, drafter del pack stock |
| Shockem/Qwen3.8-Flash-Next-UD-IQ3_XXS-Q8PLE-Basalt | Basalt v2 | IQ3_XXS + Q8_0 | no disponible | qwen-community-license-1.0 | Version stock no abliterated del mismo quant |
| takanori-ishikawa/Qwen3.8-Flash-Next-Abliterated-UD-IQ3_XXS-GGUF | GGUF | IQ3_XXS | no disponible | no disponible | Fuente de los expertos abliterated; sin bloque MTP |
| unsloth/Qwen3.8-Flash-Next-GGUF | GGUF | Q8_0 (engram) | no disponible | no disponible | Fuente de la tabla n-gram Q8_0 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en precision frente a estas alternativas.

## Limitaciones y advertencias

- La variante abliterated suprime direcciones de rechazo del modelo original; su comportamiento en peticiones sensibles difiere del modelo stock y puede producir respuestas que el modelo original rechazaria. No se documenta una evaluacion de seguridad de la abliteration.
- No hay benchmarks de precision publicados; las mediciones del autor son exclusivamente de velocidad.
- El paquete requiere Basalt 0.2.0 o superior; no se documenta compatibilidad con otros motores de inferencia.
- El autor advierte que un pack convertido por el usuario no es el archivo oficial, y que el drafter utilizado es el del pack stock, lo que explica que la velocidad de decodificacion coincida con el.
- La licencia qwen-community-license-1.0 impone restricciones de uso comercial que deben revisarse en el archivo LICENSE antes de desplegar en produccion.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni riesgos de alucinacion especificos de esta variante.
- El paquete mezcla fuentes de cuantizacion heterogeneas (expertos IQ3_XXS, tabla n-gram Q8_0, proyecciones hyper-connection convertidas a BF16); no se documenta el impacto de esta mezcla en la precision final.
- El tamano del archivo (103,9 GiB) y la necesidad de mantener los expertos residentes en RAM (43,0 GiB page-locked) limitan el despliegue a equipos con al menos 62 GiB de RAM y multiples GPUs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shockem/Qwen3.8-Flash-Next-UD-abliterated-IQ3_XXS-Q8PLE-Basalt
- Pack stock de referencia: https://huggingface.co/Shockem/Qwen3.8-Flash-Next-UD-IQ3_XXS-Q8PLE-Basalt
- GGUF abliterated de origen: https://huggingface.co/takanori-ishikawa/Qwen3.8-Flash-Next-Abliterated-UD-IQ3_XXS-GGUF
- GGUF de Unsloth (tabla n-gram Q8_0): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Repositorio Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
