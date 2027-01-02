# powerkick/openquil-paraphraser-v7-onnx

## Resumen

OpenQuil paraphraser-v7 Lite es la exportacion ONNX cuantizada (`QUInt8`) del parafraseador `paraphraser-v7` de OpenQuil, derivado de `google-t5/t5-small` (60 millones de parametros). Lo publica el usuario powerkick en Hugging Face con el identificador `powerkick/openquil-paraphraser-v7-onnx` y esta pensado para inferencia en navegador mediante transformers.js, con descarga inicial reducida (~93 MB frente a ~264 MB de la variante `v8`).

El modelo resuelve la tarea de reescritura de texto en ingles mediante prefijos de prompt que seleccionan hasta ocho modos de escritura (parafraseo estandar, fluidez, formal, academico, simple, creativo, expansion y acortamiento). Su relevancia radica en que permite ejecutar un parafraseador en cliente, sin servidor ni coste de API, integrado en la aplicacion web OpenQuil (https://openquil.vercel.app/).

El repo ocupa 0,1 GB, se distribuye bajo licencia Apache 2.0, fue creado y actualizado el 2 de enero de 2027 y no registra descargas ni likes en el momento de la consulta. La model card indica que la variante de mayor calidad (`google/flan-t5-base`, 248M) esta disponible en `powerkick/openquil-paraphraser-v8-onnx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5 (base: google-t5/t5-small) |
| Parametros totales | 60M (segun la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QUInt8 (cuantizacion dinamica antes de fusionar el decodificador con KV-cache) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX cuantizado (`encoder_model_quantized.onnx` y `decoder_model_merged_quantized.onnx`) |
| Libreria | transformers.js |
| Tamano del repo | 0,1 GB |
| Tarea | text2text-generation (paraphrase) |

## Arquitectura y entrenamiento

El modelo es un T5-small (encoder-decoder, 60M de parametros) exportado a ONNX. El export utiliza un decodificador con KV-cache fusionado (`decoder_model_merged_quantized.onnx`), cuantizado dinamicamente a QUInt8 antes de la fusion, lo que reduce el tamano de descarga y la memoria de inferencia a costa de una ligera perdida de calidad frente a precision completa.

La model card no detalla el corpus de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La unica informacion sobre el entrenamiento/ajuste del parafraseador es la existencia de ocho modos de escritura activados mediante prefijos de prompt: `paraphrase: `, `fluency: ` (que tambien realiza correccion gramatical), `formal: `, `academic: `, `simple: `, `creative: `, `expand: ` y `shorten: `.

## Capacidades

- Parafraseo de texto en ingles en modo estandar (`paraphrase: `).
- Reescritura por estilo: formal, academico, simple y creativo.
- Correccion gramatical y mejora de fluidez (`fluency: `).
- Expansion y acortamiento de texto manteniendo el contenido.
- Ejecucion en navegador con transformers.js sobre ONNX cuantizado.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio segun la informacion disponible.
- No se documentan capacidades multilingues: el modelo declara unicamente ingles.

## Casos de uso

- Parafraseo en cliente dentro de una aplicacion web: el modelo se carga en el navegador con transformers.js y permite reescribir texto sin enviar datos a un servidor, gracias al ONNX QUInt8 de ~93 MB.
- Correccion gramatical y de fluidez en editores de texto online: el prefijo `fluency: ` activa la reescritura orientada a correccion, adecuada para revisiones rapidas en ingles.
- Adaptacion de tono en herramientas de comunicacion: los modos `formal: ` y `simple: ` permiten convertir un mismo texto en una version formal o simplificada para correos, documentacion o resumenes.
- Generacion de variantes para SEO o marketing: el modo `creative: ` y `paraphrase: ` permiten producir reformulaciones de titulos y descripciones sin depender de una API externa.
- Expansion de notas breves a parrafos: el modo `expand: ` sirve para convertir bullets o frases cortas en texto corrido en aplicaciones de toma de notas.
- Acortamiento de textos en interfaces con limites de caracteres: el modo `shorten: ` ayuda a condensar descripciones o bios antes de publicarlas.
- Prototipado y demos offline: al ejecutarse en navegador y pesar 0,1 GB, es adecuado para demostraciones sin backend ni costes de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 0,1 GB y el modelo base tiene 60M de parametros, por lo que la huella en memoria es muy reducida tras la cuantizacion QUInt8.
- GPU recomendadas: no se especifican en la model card; al estar orientado a navegador, la ejecucion puede realizarse en CPU o GPU via WebGPU/WebAssembly segun el soporte de transformers.js.
- Cabe en GPU consumer: si, por el tamano reducido del repo (0,1 GB) y los 60M de parametros; no se indican modelos concretos de GPU.
- Opciones de despliegue: transformers.js (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card afirma que la carga se completa en menos de un segundo una vez cacheado, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| powerkick/openquil-paraphraser-v7-onnx | 60M (T5-small) | No disponible | No disponible | Apache 2.0 | Hugging Face (transformers.js/ONNX) |
| powerkick/openquil-paraphraser-v8-onnx | 248M (flan-t5-base, segun la model card) | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| google-t5/t5-small | 60M | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de contexto de ventana para realizar una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no hay indicios de capacidades multilingues.
- La cuantizacion QUInt8 puede degradar la calidad de la reescritura respecto al modelo base en precision completa.
- No se documentan sesgos, pero al derivar de T5-small puede heredar sesgos del corpus original de pretrained.
- Riesgo de alucinacion y de cambios de significado al usar modos como `expand: ` o `creative: `; conviene revisar la salida en produccion.
- No se especifica longitud maxima de secuencia en la model card; textos largos pueden requerir troceado.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales del dataset de ajuste del parafraseador (no disponible).
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/powerkick/openquil-paraphraser-v7-onnx
- Variante v8: https://huggingface.co/powerkick/openquil-paraphraser-v8-onnx
- Aplicacion OpenQuil: https://openquil.vercel.app/
- Modelo base: google-t5/t5-small (https://huggingface.co/google-t5/t5-small)
