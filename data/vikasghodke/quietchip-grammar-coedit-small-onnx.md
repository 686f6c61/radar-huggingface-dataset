# vikasghodke/quietchip-grammar-coedit-small-onnx

## Resumen

QuietChip Grammar Fixer es una exportacion ONNX cuantizada en INT8 de `jbochi/coedit-small`, un modelo Flan-T5-Small ajustado con el dataset CoEdIT (CoEdit) de correccion de texto. Lo publica el usuario vikasghodke bajo el paraguas del proyecto QuietChip, con el objetivo de ofrecer edicion de texto 100 % local en el navegador mediante WebAssembly y Transformers.js, sin enviar datos a ningun servidor.

La aportacion tecnica principal es la fusion de los dos decodificadores habituales en las exportaciones Seq2Seq (el de primer paso y el de KV-cache) en un unico grafo cuantizado, lo que reduce el tamano total a 90,3 MB (34,0 MB de encoder y 56,3 MB de decoder) frente a los ~152 MB de una exportacion INT8 sin fusionar, es decir, un 40 % menos de descarga.

Es relevante porque demuestra que un modelo de correccion gramatical y edicion controlada por instrucciones puede ejecutarse integramente en cliente con un peso por debajo de 100 MB, lo que lo hace viable para extensiones de navegador, editores web y aplicaciones con requisitos estrictos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Flan-T5-Small, base de CoEdIT) |
| Parametros totales | No disponible en la informacion proporcionada (Flan-T5-Small tiene ~77 M, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (`QInt8`) en ONNX; el codigo de ejemplo usa `dtype: "q8"` en Transformers.js |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`), tokenizer SentencePiece (`tokenizer.json`, `spiece.model`) |

## Arquitectura y entrenamiento

El modelo es un Flan-T5-Small (arquitectura transformer encoder-decoder con atencion completa, no MoE ni SSM) ajustado sobre el dataset CoEdIT de Grammarly, orientado a edicion de texto controlada por instrucciones. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion no esta disponible.

La innovacion tecnica de esta exportacion es la fusion del decodificador: en lugar de distribuir dos grafos separados (primer paso y decodificacion con KV-cache), se entrega un unico `decoder_model_merged_quantized.onnx` cuantizado en INT8. Segun la model card, esto recorta el tamano alrededor de un 40 % sin perdida de calidad en la correccion gramatical. El encoder tiene 6 cabezas de atencion y dimension de clave/valor de 64 (`num_heads=6, d_kv=64`), datos que aparecen en el ejemplo de inferencia con ONNX Runtime.

## Capacidades

- Correccion gramatical en ingles mediante el prefijo `Fix grammatical errors in this sentence: `.
- Formalizacion de texto con el prefijo `Write this more formally: `.
- Parafraseo con el prefijo `Paraphrase this: `.
- Simplificacion de frases con el prefijo `Make this easier to understand: `.
- Edicion controlada por instrucciones (text-to-text) heredada de CoEdIT.
- Ejecucion 100 % en cliente via ONNX Runtime Web (WASM) y Transformers.js.
- Inferencia tambien en Python con `onnxruntime` y `transformers`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Extension de navegador para correccion gramatical: el modelo se carga una vez (90,3 MB en INT8) y procesa cada frase localmente con Transformers.js, sin enviar texto a ningun servidor, lo que encaja con requisitos de privacidad.
- Editores web y formularios: correccion en tiempo real de textos introducidos por el usuario antes de enviarlos, aprovechando que la inferencia ocurre en el dispositivo y no anade latencia de red.
- Reescritura de correos y mensajes: aplicar el prefijo de formalizacion para convertir texto informal en registro profesional dentro de una aplicacion de correo o mensajeria.
- Simplificacion de documentacion tecnica: usar el prefijo de simplificacion para reescribir frases complejas en lenguaje llano en herramientas de ayuda o bases de conocimiento.
- Parafraseo en herramientas de escritura: generar variantes de una frase para evitar repeticiones en asistentes de redaccion.
- Procesamiento por lotes en Python: con `onnxruntime` y `CPUExecutionProvider` se pueden corregir grandes volumenes de frases en un servidor sin GPU, dividiendo el texto en oraciones individuales.
- Aplicaciones offline o de bajo consumo: al pesar menos de 100 MB y ejecutarse en CPU/WASM, es adecuado para entornos sin conectividad o con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal, ya que la inferencia se ejecuta en CPU via ONNX Runtime Web (WASM) o `CPUExecutionProvider`; el peso total en INT8 es de 90,3 MB.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~1 GB de memoria libre, aunque no es el escenario objetivo.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`, `dtype: "q8"`), ONNX Runtime Web (WASM) en navegador, ONNX Runtime en Python con `CPUExecutionProvider`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| QuietChip Grammar Fixer (este) | No disponible (~77 M segun Flan-T5-Small, no confirmado) | No disponible | ONNX INT8 (90,3 MB) | Apache 2.0 | Decoder fusionado, orientado a navegador |
| `jbochi/coedit-small` | No disponible | No disponible | Pesos originales (no ONNX) | No disponible en la informacion | Modelo base del que deriva esta exportacion |
| Exportaciones ONNX Seq2Seq estandar | No disponible | No disponible | ONNX INT8 (~152 MB) | Variable | Decodificadores duplicados, ~40 % mas pesadas |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La model card recomienda procesar frase por frase: Flan-T5-Small produce ediciones mas limpias a nivel de oracion que sobre bloques largos de varias frases.
- Riesgo de alucinacion y de reescrituras no deseadas inherente a un modelo generativo pequeno; conviene revisar las salidas en produccion.
- La longitud de contexto no esta documentada, lo que dificulta dimensionar entradas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `jbochi/coedit-small` y el dataset CoEdIT tienen sus propias condiciones que deben verificarse antes de un despliegue comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion en produccion.
- El ejemplo de Python de la model card aparece truncado en la informacion proporcionada; habra que consultar el repositorio para el codigo completo.

## Enlaces

- Hugging Face: https://huggingface.co/vikasghodke/quietchip-grammar-coedit-small-onnx
- Modelo base: https://huggingface.co/jbochi/coedit-small
- Demo en HF Spaces: https://huggingface.co/spaces/vikasghodke/quietchip-grammar-coedit-small-demo
- Sitio del proyecto: https://quietchip.com/grammar-fixer/
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Paper CoEdIT (arXiv:2305.09857): https://arxiv.org/abs/2305.09857
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
