# Serveurperso/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje multimodal (texto e imagen) de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, con 95.192.439.439 parametros totales y aproximadamente 6,7B de parametros activos por token. Esta ficha cubre la conversion a GGUF publicada por el usuario Serveurperso, pensada para su uso con llama.cpp y con soporte completo de texto, vision y una cabeza MTP (Multi-Token Prediction) opcional para decodificacion especulativa.

La relevancia de esta publicacion radica en que Mistral distribuye ya los expertos enrutados (el 95% de los parametros) en formato MXFP4 mediante entrenamiento con cuantizacion consciente (QAT), por lo que la conversion a GGUF no requiere recuantizar nada: los expertos se reempaquetan tal cual y el resto de pesos permanecen en BF16 o F32. Esto explica que un modelo de 95B con pesos "BF16" ocupe solo 58 GB y que no exista una cuantizacion de mayor calidad que ofrecer.

El repositorio incluye tres ficheros: el modelo de texto en GGUF (58,0 GB), el codificador de vision en un fichero mmproj independiente (3,4 GB) y la cabeza MTP como modelo borrador opcional (5,1 GB), con un total de 66,5 GB en el repositorio. El modelo esta orientado a conversacion y a tareas image-text-to-text, con ventana de contexto de hasta 262.144 tokens (256K) segun el ejemplo de despliegue del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con cabezal MTP opcional y codificador de vision |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | Hasta 262.144 tokens (256K), segun el ejemplo de llama-server |
| Tipos de cuantizacion | MXFP4 para los expertos enrutados (formato nativo de Mistral, QAT); BF16 y F32 para el resto. No se aplica recuantizacion adicional |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp), con ficheros separados para texto, vision (mmproj) y MTP |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 95,2B parametros totales con 6,7B activos por token, lo que permite un coste computacional por token cercano al de un modelo de ~7B pese a la capacidad total de 95B. Incluye un codificador de vision (fichero mmproj de 3,4 GB) para tareas image-text-to-text y una cabeza MTP (5,1 GB) que actua como modelo borrador para decodificacion especulativa en llama.cpp mediante `--spec-type draft-mtp`.

El detalle tecnico mas relevante es el esquema de cuantizacion nativo: Mistral publica los expertos enrutados (el 95% de los parametros, 47,9 GB del fichero de texto) en MXFP4, indicado en su `params.json` como `experts_fake_quant: mxfp4`, lo que apunta a entrenamiento con cuantizacion consciente (QAT). En la conversion a GGUF, estos pesos se reempaquetan sin cambios al tipo MXFP4 de GGUF y el resto de pesos se mantienen en BF16 o F32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. El modelo soporta niveles de esfuerzo de razonamiento (`low`, `high` por defecto y `max`) configurables por peticion mediante `reasoning_effort`.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con niveles de esfuerzo de razonamiento ajustables (`low`, `high`, `max`).
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el codificador de vision incluido en el fichero mmproj.
- Soporte de contexto largo de hasta 256K tokens, verificado en el ejemplo de despliegue con `-c 262144`.
- Decodificacion especulativa mediante la cabeza MTP opcional, que funciona como modelo borrador en llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo combina el codificador de vision con una ventana de 256K tokens, lo que permite procesar informes, facturas o articulos con figuras y tablas en una sola pasada. La medicion del autor muestra 78 t/s de generacion incluso con un prompt de 193K tokens, lo que lo hace viable para resumenes y extraccion sobre documentos largos.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con contexto largo y capturas de pantalla o fotos del usuario, con 4 slots paralelos configurados en la medicion de referencia, adecuado para servicios de soporte que reciben imagenes.
- Generacion de codigo asistida con razonamiento configurable: los niveles `low`, `high` y `max` de `reasoning_effort` permiten ajustar el coste de razonamiento por peticion, usando `low` para autocompletado rapido y `max` para depuracion o diseno de algoritmos.
- Reescritura de ficheros y tareas de edicion asistida: la cabeza MTP acelera la reescritura de ficheros de 117 a 146 t/s con 3 tokens de borrador, lo que la hace adecuada para tareas de transformacion de codigo o documentos donde la salida es predecible.
- Procesamiento por lotes de prompts largos: el procesamiento de prompts a unos 5.000 t/s (3.600 t/s con 193K tokens) permite ingerir grandes volumenes de texto en pipelines de analisis, clasificacion o extraccion estructurada.
- Despliegue en estaciones de trabajo con GPU profesional unica: con 62 GiB de VRAM en una RTX PRO 6000 de 96 GB (contexto 256K, 4 slots, cache KV q8_0 y vision cargada), encaja en entornos de un solo acelerador para prototipado y produccion interna.
- Evaluacion comparativa de decodificacion especulativa: el par texto + MTP permite medir el impacto de la decodificacion especulativa en distintos tipos de salida (prosa frente a reescritura de ficheros), util para equipos que optimizan latencia de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas mediciones disponibles son de rendimiento de inferencia del autor, realizadas en una RTX PRO 6000 de 96 GB con contexto de 256K, 4 slots paralelos, cache KV q8_0 y vision cargada (unos 62 GiB de VRAM):

| Contexto | Generacion (t/s) |
|---|---|
| Prompt corto | 118 |
| 61K tokens | 102 |
| 116K tokens | 93 |
| 193K tokens | 78 |

Procesamiento de prompts: aproximadamente 5.000 t/s, y 3.600 t/s con un prompt de 193K tokens. Con la cabeza MTP y 3 tokens de borrador, la reescritura de un fichero pasa de 117 a 146 t/s, mientras que la prosa baja de 118 a 86 t/s.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 62 GiB con contexto de 256K, 4 slots paralelos, cache KV q8_0 y vision cargada, segun la medicion del autor en una RTX PRO 6000 de 96 GB. El fichero de texto pesa 58,0 GB, el mmproj 3,4 GB y la cabeza MTP 5,1 GB.
- GPU recomendadas: RTX PRO 6000 de 96 GB (configuracion medida por el autor). No se dispone de mediciones en A100, H100 ni otras GPU.
- GPU de consumo: no cabe en GPU de consumo convencionales por el tamano del fichero (58 GB solo el modelo de texto); no se dispone de datos de despliegue con offload a RAM o en configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `-ngl`, `-fa on`, cache KV q8_0 y decodificacion especulativa MTP mediante `-md` y `--spec-type draft-mtp`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: generacion de 118 t/s con prompt corto y 78 t/s con 193K tokens; procesamiento de prompts de ~5.000 t/s (3.600 t/s a 193K); con MTP, hasta 146 t/s en reescritura de ficheros.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoria.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (GGUF) | 95,2B | 6,7B | Hasta 256K | Mistral 5 Ecosystem Open-Weight License | GGUF en Hugging Face (este repo) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones que deben revisarse antes de cualquier uso comercial; no se detallan en la informacion disponible.
- El modelo es una version "Preview", lo que implica que puede cambiar o retirarse y que su comportamiento no esta garantizado como estable para produccion.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion; como en cualquier modelo generativo, debe validarse la salida en dominios criticos.
- La decodificacion especulativa con la cabeza MTP degrada el rendimiento en prosa (de 118 a 86 t/s) y solo mejora en tareas de reescritura de ficheros; debe activarse de forma selectiva segun el tipo de salida.
- El modelo no cabe en GPU de consumo por el tamano del fichero de pesos; el despliegue requiere hardware profesional o estrategias de offload no documentadas en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-17; se trata de una publicacion muy reciente y sin validacion comunitaria.
- La conversion depende de un PR concreto de llama.cpp (ggml-org/llama.cpp#35028, ya fusionado en master); versiones antiguas de llama.cpp pueden no soportar el tipo MXFP4 ni la cabeza MTP.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Serveurperso/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- PR de llama.cpp con el conversor: https://github.com/ggml-org/llama.cpp/pull/35028
- Perfil del autor de la conversion: https://huggingface.co/ngxson
