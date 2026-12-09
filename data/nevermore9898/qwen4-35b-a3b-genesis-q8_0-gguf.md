# Nevermore9898/Qwen4-35B-A3B-Genesis-Q8_0-GGUF

## Resumen

Qwen4-35B-A3B-Genesis es una variante de la familia Qwen4 de Alibaba (Qwen), publicada originalmente en BF16 por el usuario LuffyTheFox bajo el nombre Genesis. Se trata de un modelo MoE multimodal (image-text-to-text) con 56.376.690.560 parámetros totales en el checkpoint safetensors, de los cuales aproximadamente 3.000 millones se activan por token según la nomenclatura A3B, y con soporte de visión mediante un proyector multimodal independiente.

La aportación de Genesis no es un reentrenamiento: el autor original rescalea 10 tensores concretos (pesos de hyper-connection `up` en los bloques 0, 1, 11, 19 y 20, las convoluciones SSM de los bloques 20, 33 y 36, y la cabeza draft MTP del bloque 40) aplicando un factor único por tensor con valores entre 0,51 y 1,35. El objetivo declarado es mejorar la adherencia al system prompt, no eliminar los rechazos del modelo (no es una versión abliterated).

Esta ficha corresponde a la cuantización Q8_0 publicada por Nevermore9898, que reduce el repo de ~113 GB en BF16 a 60,9 GB en dos shards GGUF más un proyector de visión de 0,90 GB. Es relevante para quien quiera ejecutar el modelo en local con llama.cpp manteniendo una calidad prácticamente sin pérdida y conservando la capa MTP para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con capas SSM (híbrida), hyper-connections y cabeza MTP para decodificación especulativa |
| Parametros totales | 56.376.690.560 (según safetensors del repo base) |
| Parametros activos | ~3B por token (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (esta ficha); el modelo base se publica en BF16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards Q8_0 + proyector mmproj BF16); el base en BF16 |
| Tamano del repo | 60,9 GB |
| Tipos de tensor en el GGUF | 554 Q8_0, 335 F32, 22 BF16, 1 F16 |
| Sampler recomendado | temperature 1.0, top_p 0.95, top_k 20, min_p 0 |

## Arquitectura y entrenamiento

La arquitectura combina atención con hyper-connections (`hc_attn_up`, `hc_ffn_up`) y capas de espacio de estados (`ssm_conv1d`), lo que la sitúa en la categoría de modelos híbridos attention-SSM. El checkpoint incluye una tabla de embeddings n-gram por capa y una capa MTP (multi-token prediction) en el bloque 40 que actúa como cabeza draft para decodificación especulativa integrada. El componente de visión se sirve como proyector separado (`mmproj-Qwen4-35B-A3B-Genesis-BF16.gguf`), sin cambios respecto al upstream.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original de Qwen. La modificación Genesis es puramente de escalado de pesos: no añade ni elimina parámetros, no reentrena y no modifica el comportamiento de rechazo, que el autor describe como el estándar de Qwen4. La cuantización Q8_0 se generó con `llama-quantize` sin imatrix (Q8_0 no lo utiliza), verificando los shards BF16 contra los SHA-256 de Hugging Face, y se dividió con `llama-gguf-split --split-max-size 40G`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y otros idiomas (etiqueta multilingual).
- Razonamiento con modo thinking: el autor verificó aritmética con razonamiento explícito.
- Entrada de imagen (pipeline image-text-to-text) mediante el proyector multimodal incluido.
- Tool calling / function calling: probado con una llamada `get_weather` en la validación del autor.
- Decodificación especulativa nativa gracias a la cabeza MTP del bloque 40 (~168 tok/s en el setup de prueba del autor).
- Mayor adherencia a system prompts largos y detallados respecto al modelo base, según el objetivo declarado de Genesis; se incluyen dos system prompts de referencia (`System_Prompt_Base.txt`, `System_Prompt_Deep.txt`).
- Capacidad MoE con ~3B parámetros activos, lo que reduce el coste computacional por token frente a un denso del mismo tamaño.

## Casos de uso

- Asistentes conversacionales con contexto largo y system prompts complejos: la modificación Genesis está pensada precisamente para que el modelo respete instrucciones de sistema extensas, lo que encaja en agentes de atención al cliente con políticas de negocio detalladas.
- Automatización con imágenes: clasificación y descripción de documentos escaneados, capturas de pantalla o fotos de producto usando el proyector mmproj junto con el GGUF principal en llama.cpp.
- Pipelines de agentes con tool calling: la llamada a funciones verificada permite integrar el modelo en orquestadores que necesiten consultar APIs externas (clima, calendario, bases de datos) dentro de flujos multi-paso.
- Despliegue local en estaciones de trabajo con GPU de consumo: el Q8_0 de ~56 GB cabe repartido entre varias GPU (por ejemplo, RTX 3090 + 4070 Ti SUPER con expertos en RAM del sistema, como reporta el autor) manteniendo calidad casi sin pérdida.
- Generación de código y razonamiento técnico en inglés y chino: útil para equipos que trabajan con documentación bilingüe y necesitan un modelo que alterne idiomas sin degradación grave.
- Inferencia de baja latencia con decodificación especulativa: la cabeza MTP integrada permite alcanzar ~168 tok/s en hardware mixto, adecuado para asistentes interactivos donde la latencia percibida importa.
- Investigación sobre híbridos attention-SSM: el checkpoint conserva las capas SSM y las hyper-connections, lo que permite estudiar el comportamiento de estas arquitecturas en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor de la cuantización indica explícitamente que no ejecutó evaluaciones formales ("No benchmark evals were run — there are none upstream either"). El único dato de rendimiento reportado es ~168 tok/s de decodificación con decodificación especulativa MTP en un setup de RTX 3090 + RTX 4070 Ti SUPER + RAM del sistema para los expertos.

## Requisitos de hardware

- VRAM estimada para el Q8_0: ~56 GB de pesos más overhead de contexto y caché KV; el repo completo ocupa 60,9 GB en disco.
- El autor lo sirvió con una RTX 3090 (24 GB) + una RTX 4070 Ti SUPER (16 GB) más RAM del sistema para alojar los expertos no residentes en VRAM. No cabe en una sola GPU de consumo.
- GPU de datacenter recomendadas para carga completa en VRAM: A100 80 GB, H100 80 GB o dos A6000 de 48 GB.
- Despliegue: llama.cpp (formato nativo GGUF, con soporte de shards y del proyector mmproj); no se mencionan integraciones verificadas con vLLM, TGI u Ollama en la información disponible.
- Throughput reportado: ~168 tok/s de decodificación con MTP especulativo en el setup mixto del autor.
- Para cargar la visión es necesario el archivo `mmproj-Qwen4-35B-A3B-Genesis-BF16.gguf` (0,90 GB) además del shard 1 del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Genesis Q8_0 (esta ficha) | 56,4B | ~3B | no disponible | Apache-2.0 | GGUF Q8_0 | Modificación de escalado de 10 tensores; MTP y visión incluidos |
| Qwen4-35B-A3B-Genesis BF16 (LuffyTheFox) | 56,4B | ~3B | no disponible | Apache-2.0 | BF16 (~113 GB) | Mismo modelo sin cuantizar |
| Qwen4-35B-A3B GGUF (unsloth) | 56,4B | ~3B | no disponible | Apache-2.0 | GGUF | Modelo base sin la modificación Genesis |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- No es un modelo abliterated: los rechazos y el comportamiento de seguridad son los del Qwen4 estándar, según el autor.
- La modificación Genesis solo rescalea 10 tensores; no hay evidencia publicada de que la mejora de adherencia al system prompt se generalice a todos los prompts ni de que no introduzca regresiones en otras tareas.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de factualidad para esta variante.
- Longitud de contexto no documentada en la información disponible; conviene verificarla empíricamente antes de usarla en producción con contextos largos.
- Idiomas declarados: inglés, chino y multilingual; el rendimiento en castellano no está evaluado.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria independiente.
- El despliegue requiere repartir el modelo entre varias GPU o usar RAM del sistema para los expertos, lo que degrada la latencia frente a una carga íntegra en VRAM.
- La licencia Apache-2.0 permite uso comercial, pero el autor pide atribución a LuffyTheFox (Genesis), Unsloth y Qwen.
- Los dos shards deben cargarse juntos: el shard 2 se detecta automáticamente desde llama.cpp, pero una gestión manual incorrecta provoca fallos de carga.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/Nevermore9898/Qwen4-35B-A3B-Genesis-Q8_0-GGUF
- Modelo base BF16 de Genesis: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Modelo Qwen4-35B-A3B original (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
