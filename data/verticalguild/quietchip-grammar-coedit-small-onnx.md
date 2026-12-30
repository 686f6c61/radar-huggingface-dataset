# verticalguild/quietchip-grammar-coedit-small-onnx

## Resumen

QuietChip Grammar Fixer (CoEdIT-Small Merged INT8 ONNX) es un export optimizado del modelo jbochi/coedit-small, que a su vez es Flan-T5-Small ajustado con el conjunto de datos CoEdIT de Grammarly. Lo publica el usuario verticalguild bajo el identificador verticalguild/quietchip-grammar-coedit-small-onnx y esta pensado para inferencia 100 % en el navegador mediante WebAssembly y Transformers.js. Resuelve la correccion gramatical y la edicion de texto controlada por instrucciones: correccion de gramatica, formalizacion, parafraseo y simplificacion.

Su relevancia tecnica inmediata esta en el empaquetado. Frente a los exports ONNX Seq2Seq estandar, que duplican los pesos del decoder (en torno a 152 MB en INT8), esta version fusiona el decoder de primer paso y el decoder con cache KV en un unico grafo cuantizado a INT8 (`QInt8`). El resultado son 90,3 MB totales: 34,0 MB de encoder y 56,3 MB de decoder fusionado, con una reduccion aproximada del 40 % en descarga y sin perdida declarada de calidad de correccion.

Es relevante ahora porque permite edicion de texto privada con cero envio de datos a servidor, con un modelo de seq2seq pequeno lo bastante compacto para cargarse en navegador o en CPU sin GPU, y con una API de entrada unica donde la tarea se selecciona mediante un prefijo de instruccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Flan-T5-Small), exportado a ONNX con decoder fusionado |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base es Flan-T5-Small; numero exacto no declarado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el ejemplo de la model card limita la generacion a `max_new_tokens` de 128 y recomienda inferencia por frases |
| Tipos de cuantizacion | INT8 (`QInt8`) en encoder y decoder; tag `int8` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/encoder_model_quantized.onnx`, `onnx/decoder_model_merged_quantized.onnx`), tokenizer SentencePiece (`tokenizer.json`, `spiece.model`) |
| Tamano total de pesos ONNX | 90,3 MB (34,0 MB encoder + 56,3 MB decoder fusionado) |
| Libreria / runtime | transformers.js (`@huggingface/transformers`), ONNX Runtime Web (WASM), onnxruntime en Python |
| Pipeline en Hugging Face | `text-generation` (el uso indicado en la model card es `text2text-generation`) |
| Modelo base | jbochi/coedit-small |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un Flan-T5-Small, es decir, un transformer encoder-decoder de tipo seq2seq, ajustado sobre CoEdIT, el dataset de edicion de texto de Grammarly que cubre correccion gramatical, formalizacion, parafraseo y simplificacion. El modelo recibe un prefijo de instruccion junto con la frase y devuelve la frase editada, de modo que la tarea no se selecciona por cabeceras distintas sino por el texto del prompt. Los detalles concretos del ajuste del modelo base (`jbochi/coedit-small`) no se detallan en la informacion proporcionada.

La innovacion del export es la consolidacion del decoder. En un export seq2seq convencional se generan dos grafos de decoder (primer paso y paso con cache KV), lo que duplica pesos. Aqui se construye `decoder_model_merged_quantized.onnx`, que cubre ambos regimenes mediante la entrada booleana `use_cache_branch`, y se cuantiza todo a INT8. El grafo usa 6 cabezas de atencion y dimension de clave-valor de 64 (`num_heads=6, d_kv=64`), datos que aparecen en el ejemplo Python de la model card. No se proporciona informacion sobre composicion del dataset de ajuste, numero de tokens, uso de RLHF o DPO, ni tecnicas de decodificacion especulativa.

## Capacidades

- Correccion gramatical en ingles con prefijo `Fix grammatical errors in this sentence: `.
- Formalizacion de texto con prefijo `Write this more formally: `.
- Parafraseo con prefijo `Paraphrase this: `.
- Simplificacion de texto con prefijo `Make this easier to understand: `.
- Generacion de texto seq2seq condicionada por instruccion en una sola pasada.
- Ejecucion 100 % local en navegador via WASM, sin envio de texto a servidor.
- Ejecucion en Python con ONNX Runtime (por ejemplo `CPUExecutionProvider`).
- No se declara soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio, ni modo de pensamiento con etiquetas think.

## Casos de uso

- Revision gramatical en un editor web: el texto se procesa en el navegador con Transformers.js y el prefijo de correccion, por lo que los borradores del usuario no salen de su dispositivo. Es adecuado porque el modelo es small y el coste de descarga (90,3 MB) resulta asumible.
- Extension de correo o formularios: correccion frase a frase antes de enviar, usando la recomendacion de la model card de dividir parrafos en frases individuales.
- Normalizacion de estilo en soportes: convertir mensajes informales en texto formal con el prefijo `Write this more formally: ` antes de publicarlos o archivarlos.
- Reescribir documentacion tecnica: simplificar frases complejas con `Make this easier to understand: ` para guias de usuario o textos de accesibilidad.
- Parafraseo para diversificar contenido: generar variantes con `Paraphrase this: ` en catalogos, notas o descripciones repetitivas.
- Servicio de correccion offline en aplicaciones electron o PWA: empaquetar los ONNX y el runtime WASM para escenarios sin conectividad o con requisitos de privacidad estrictos.
- Preprocesado en pipelines de datos en Python: usar ONNX Runtime sobre CPU para limpiar y normalizar texto antes de indexar o entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluacion GEC (por ejemplo BEA-2019 o JFLEG), y la unica comparativa declarada es de tamano: 90,3 MB frente a aproximadamente 152 MB del export INT8 sin fusionar, con una reduccion de en torno al 40 % y "sin perdida de calidad" segun el autor, afirmacion no acompanada de datos.

## Requisitos de hardware

- VRAM estimada: no se requiere GPU; el modelo esta disenado para CPU y WASM. Los pesos ocupan 90,3 MB en INT8, mas overhead de runtime y cache KV.
- GPU recomendadas: no disponibles ni necesarias; el autor documenta ejecucion con `CPUExecutionProvider` en ONNX Runtime y con ONNX Runtime Web (WASM) en navegador.
- Cabe en cualquier GPU consumer (y en CPU convencional) por el tamano del modelo.
- Opciones de despliegue: Transformers.js / `@huggingface/transformers` en navegador o Node, ONNX Runtime en Python, y cualquier runtime compatible con ONNX. No se mencionan vLLM, TGI, llama.cpp ni Ollama, que no aplican directamente a este export ONNX seq2seq.
- Latencia y throughput: no disponibles. La model card solo recomienda limitar la generacion con `max_new_tokens` (128 en el ejemplo) y procesar por frases para obtener ediciones mas limpias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ONNX / navegador | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| verticalguild/quietchip-grammar-coedit-small-onnx | No disponible (base Flan-T5-Small) | No disponible | Si, INT8 90,3 MB con decoder fusionado | Ingles | Apache 2.0 | Export cuantizado para Transformers.js/WASM |
| jbochi/coedit-small | No disponible | No disponible | No consta en la informacion | Ingles | No disponible en la informacion | Modelo base del que deriva este export |
| Exports ONNX Seq2Seq sin fusionar | No disponible | No disponible | Si, unos 152 MB en INT8 | Ingles | Segun el modelo base | Duplican pesos de decoder; referencia de tamano citada por el autor |

No se dispone de datos de rendimiento comparado con otros modelos de correccion gramatical, por lo que la comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- Solo soporta ingles; el tag de idioma es `en` y no se declara multilingue.
- El modelo base es un Flan-T5-Small: la calidad en frases largas o parrafos completos es menor, y la propia model card recomienda dividir en frases individuales.
- No hay benchmarks publicados que respalden la afirmacion de "sin perdida de calidad" tras la fusion y cuantizacion INT8.
- Riesgo de alucinacion y de ediciones no solicitadas inherente a un modelo generativo seq2seq: puede reescribir contenido que no debia tocar.
- La eleccion de tarea depende por completo del prefijo de instruccion; un prefijo mal escrito o ausente degrada la salida.
- Longitud de contexto no documentada, lo que dificulta fijar limites seguros de entrada en produccion.
- Idoneidad para produccion no verificada por terceros: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la documentacion de uso en Python aparece truncada en la model card.
- La URL del ejemplo de Transformers.js en la model card apunta al espacio de vikasghodke/quietchip-grammar-coedit-small-demo y al repositorio vikasghodke/... mientras el repo publicado es verticalguild/...: conviene verificar rutas y nombres antes de integrar.
- Licencia Apache 2.0: permite uso comercial siempre que se conserven avisos y atribuciones; no se declaran restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/verticalguild/quietchip-grammar-coedit-small-onnx
- Modelo base: https://huggingface.co/jbochi/coedit-small
- Demo (referenciada en la model card): https://huggingface.co/spaces/vikasghodke/quietchip-grammar-coedit-small-demo
- Sitio del proyecto QuietChip: https://quietchip.com/grammar-fixer/
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- CDN citado en la model card: https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2
- Paper referenciado en los tags (arXiv:2305.09857): https://arxiv.org/abs/2305.09857
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil del autor del export en X (referenciado en la model card): https://x.com/vikasfrontend
