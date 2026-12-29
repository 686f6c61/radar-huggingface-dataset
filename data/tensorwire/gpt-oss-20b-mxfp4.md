# tensorwire/gpt-oss-20b-mxfp4

## Resumen

`tensorwire/gpt-oss-20b-mxfp4` es una conversion del modelo `openai/gpt-oss-20b` al formato de ficheros del motor Tensorwire. OpenAI es el autor del modelo original y de su cuantizacion MXFP4; Tensorwire solo ha reorganizado los tensores en ficheros separados por capa y ha convertido a FP16 las matrices que en el original estaban en BF16. El resultado es un conjunto de 14,01 GB distribuido en 24 ficheros `L00000.safetensors` a `L00023.safetensors` (uno por capa) mas `skeleton.safetensors` para los tensores fuera de bloque.

El modelo base es un transformer de 20.000 millones de parametros (20B) de la familia GPT-OSS de OpenAI, orientado a generacion de texto conversacional y publicado bajo licencia Apache-2.0. La relevancia de esta variante es operativa: mantiene intactos los codigos y escalas MXFP4 de los expertos (10,15 GB, 96 tensores) y reduce el resto a FP16, de modo que el modelo cabe en un espacio de 14 GB y puede servirse con el motor Tensorwire.

Es importante tener en cuenta que estos ficheros **no son un GGUF** ni un checkpoint cargable por `transformers` o vLLM: requieren el motor Tensorwire. Quien necesite esos runtimes debe usar el repositorio original de OpenAI. Los benchmarks publicados en la model card original corresponden a los pesos originales y al software de OpenAI, no a esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (el autor cita 24 capas); numero de expertos y dimensiones no disponibles en la informacion proporcionada |
| Parametros totales | 20B (segun el nombre del modelo; el recuento de parametros de la ficha de HF no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (codigos y escalas de los expertos) + FP16 + FP32 para sesgos y attention sinks |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors por capas (`L00000.safetensors` a `L00023.safetensors`) + `skeleton.safetensors`; layout propietario de Tensorwire |

Desglose de almacenamiento segun la model card del autor:

| Tipo almacenado | Tensores | GB |
|---|---|---|
| Codigos y escalas MXFP4 de los expertos (originales de OpenAI) | 96 | 10,15 |
| F16 | 291 | 3,60 |
| F32 | 72 | 0,03 |
| Total | 459 | 14,01 |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer de arquitectura Mixture-of-Experts con 24 capas segun la disposicion de ficheros de esta conversion. La model card de esta variante no detalla el numero de expertos, la dimension oculta ni el numero de cabezas de atencion, y tampoco aporta informacion sobre la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron etapas de RLHF o DPO. La ficha de la variante hereda las limitaciones, riesgos y recomendaciones de uso de la model card original de OpenAI.

La innovacion de esta publicacion no es arquitectonica sino de empaquetado y precision. Los codigos y escalas MXFP4 de los expertos se han copiado byte a byte, sin recuantizar. Las matrices de atencion, el router, el embedding, la cabeza de salida y las normalizaciones se han convertido de BF16 a FP16, lo que introduce perdida de bits en valores muy pequenos. Los sesgos de los expertos y los attention sinks se conservan en FP32. Los ficheros auxiliares del autor (`config.json`, `generation_config.json`, `tokenizer.json`, `chat_template.jinja`, `special_tokens_map.json`, `tokenizer_config.json`, `USAGE_POLICY`) se mantienen sin cambios, y se anaden `chain-freeze.json` (formato, origen y forma de cada tensor), `model.safetensors.index.json` (indice de ficheros) y `MANIFEST.md5` (sumas MD5 para verificar integridad). La fuente es `openai/gpt-oss-20b` en la revision `6cee5e81ee83917806bbde320786a8fb61efebee`.

## Capacidades

- Generacion de texto y conversacion multiturno, segun el pipeline declarado (`text-generation`).
- Plantilla de chat incluida (`chat_template.jinja`) para formatear dialogos.
- El modelo base GPT-OSS esta disenado para tareas de razonamiento y codigo; en la model card original se documentan modos de razonamiento con etiquetas think, pero esta variante no describe su comportamiento concreto.
- No disponible: soporte detallado de tool calling, function calling, agentes o razonamiento multi-paso en la informacion de esta variante.
- No disponible: capacidades multilingues, vision o audio.
- Nota: al ser una conversion de pesos, las capacidades efectivas dependen del motor Tensorwire y pueden diferir ligeramente de las del original.

## Casos de uso

- Despliegue con el motor Tensorwire: servir el modelo en entornos donde ya se opera este runtime, aprovechando el layout por capas y la carga selectiva de ficheros.
- Verificacion de integridad en produccion: `md5sum -c MANIFEST.md5` permite comprobar que los 14 GB de pesos no se han corrompido tras la distribucion.
- Auditar la conversion: `chain-freeze.json` e `model.safetensors.index.json` permiten inspeccionar origen, forma y precision de cada tensor antes de aprobarlo en un pipeline interno.
- Generacion de texto y chat en aplicaciones internas que requieran un modelo de 20B bajo Apache-2.0 y con pesos de 14 GB.
- Comparacion de comportamiento frente al original: ejecutar las mismas peticiones con ambos modelos para medir la deriva introducida por el paso de BF16 a FP16.
- Investigacion sobre cuantizacion MXFP4: los codigos y escalas originales permiten estudiar el impacto de la cuantizacion de expertos sin volver a cuantizar.
- Base para nuevas conversiones: los ficheros por capa y el manifiesto facilitan generar otros formatos (GGUF, por ejemplo) a partir de esta disposicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte expresamente de que las puntuaciones publicadas en la tarjeta del modelo original corresponden a los pesos originales ejecutados con el software de OpenAI, no a esta conversion.

## Requisitos de hardware

- El repositorio ocupa 14,01 GB, por lo que la carga completa de los pesos requiere al menos esa cantidad de memoria (VRAM o RAM) mas overhead de activaciones y KV cache.
- No disponible: VRAM exacta para inferencia segun cuantizacion; esta variante solo publica el layout MXFP4+FP16+FP32.
- Las matrices no expertas estan en FP16 y los expertos en MXFP4, lo que reduce el peso respecto a un checkpoint BF16 completo.
- No disponible: GPUs recomendadas, compatibilidad con tarjetas consumer o cifras de latencia y throughput.
- Despliegue: exclusivamente mediante el motor Tensorwire. No es cargable por llama.cpp, transformers ni vLLM en este layout; para esos runtimes debe usarse `openai/gpt-oss-20b`.
- Integridad: ejecutar `md5sum -c MANIFEST.md5` tras la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtimes | Notas |
|---|---|---|---|---|---|
| `tensorwire/gpt-oss-20b-mxfp4` | 20B (nombre) | no disponible | Apache-2.0 | solo Tensorwire | Layout por capas, expertos MXFP4, resto FP16, 14,01 GB |
| `openai/gpt-oss-20b` | 20B | no disponible en la informacion proporcionada | Apache-2.0 | transformers, vLLM y otros segun el autor | Pesos originales; benchmarks publicados por OpenAI |
| Otros modelos de ~20B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Requiere el motor Tensorwire: los `.safetensors` se abren con cualquier lector de safetensors, pero transformers y vLLM no pueden cargar este layout como modelo.
- La conversion BF16 a FP16 de matrices no expertas, embedding y normalizaciones pierde bits en valores muy pequenos; las respuestas pueden diferir de las del modelo original.
- Los benchmarks de la model card original no son validos para esta variante.
- Los codigos y escalas MXFP4 no han sido recuantizados, pero la ejecucion depende de que el motor Tensorwire implemente correctamente ese formato.
- Se heredan los sesgos, riesgos de alucinacion y restricciones de uso del modelo base OpenAI; la model card no los detalla y remite a la original.
- Idiomas soportados y longitud de contexto no se indican en la ficha de esta variante.
- Licencia Apache-2.0 con los ficheros `LICENSE` y `USAGE_POLICY` originales de OpenAI; la conversion es trabajo de Tensorwire y no ha sido revisada por OpenAI.
- Ficha con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni de estabilidad en produccion.
- En modelos MoE de este tipo, la inferencia puede consumir mas memoria que el total del repo si se cargan los expertos en precision superior; no se dispone de datos de consumo real.

## Enlaces

- Repositorio de la conversion: https://huggingface.co/tensorwire/gpt-oss-20b-mxfp4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Revision de origen: `6cee5e81ee83917806bbde320786a8fb61efebee` (en el repositorio base)
