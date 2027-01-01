# powerkick/openquil-paraphraser-v8-onnx

## Resumen

OpenQuil paraphraser-v8-onnx es la exportación cuantizada en ONNX de un modelo T5 ajustado para parafrasear texto en inglés, publicado por el usuario powerkick y pensado para inferencia en navegador con Transformers.js. Deriva de google/flan-t5-base y está orientado a la aplicación OpenQuil, donde se ejecuta de forma local y sin servidor.

El modelo ofrece ocho modos de escritura controlados mediante prefijos en el prompt (parafraseo estándar, fluidez, formal, académico, simple, creativo, expansión y acortamiento), lo que permite un único checkpoint para varias tareas de reescritura. Su entrenamiento se basa en datasets públicos de origen humano, sin pares sintéticos generados por LLM de terceros.

Es relevante porque demuestra un flujo de cuantización dinámica a QUInt8 con decodificador fusionado (merged KV-cache) para despliegue web ligero, reduciendo el peso a unos 0,3 GB de repositorio. El idioma soportado es únicamente inglés y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), base google/flan-t5-base |
| Parametros totales | Aproximadamente 248 millones (modelo base flan-t5-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (flan-t5-base usa posiciones relativas; el límite de entrada/salida no se especifica en la model card) |
| Tipos de cuantizacion | QUInt8 (cuantización dinámica INT8 de encoder y decoder fusionado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX cuantizado (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx) para Transformers.js |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de google/flan-t5-base, un transformer encoder-decoder de tipo T5 con aproximadamente 248 millones de parámetros. La exportación incluye un encoder y un decoder fusionado con KV-cache, cuantizados dinámicamente a QUInt8 antes de la fusión para cubrir con INT8 tanto la codificación como la decodificación. Esto habilita la ejecución en navegador mediante WebAssembly con la librería @huggingface/transformers.

El ajuste se realizó sobre datasets públicos de texto humano: TaPaCo, GLUE (MRPC, STS-B, QQP), PAWS, JFLEG, ASSET y WikiAuto. La model card indica explícitamente que no se emplearon pares sintéticos generados por LLM de terceros. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO; esos datos son no disponibles.

## Capacidades

- Parafraseo de texto en inglés en modo estándar mediante el prefijo `paraphrase: `.
- Modo de fluidez (`fluency: `), que también se emplea para corrección gramatical.
- Cinco estilos adicionales controlados por prefijo: `formal: `, `academic: `, `simple: `, `creative: `.
- Operaciones de edición de longitud: `expand: ` para expandir y `shorten: ` para acortar.
- Generación texto-a-texto (pipeline text2text-generation) compatible con Transformers.js.
- Ejecución totalmente local en navegador (WASM), sin llamadas a servidor.
- Capacidad de tool calling, agentes, visión, audio o modo de razonamiento: no disponible (no se mencionan en la model card).

## Casos de uso

- Corrección gramatical y de estilo en editores web: el modo `fluency: ` reescribe frases para mejorar su corrección, ejecutándose íntegramente en el navegador sin enviar texto a un servidor.
- Reescritura formal de comunicaciones: con el prefijo `formal: `, el modelo convierte borradores informales en texto profesional para correos o documentos internos.
- Simplificación de textos: el modo `simple: ` permite reducir la complejidad léxica y sintáctica de párrafos técnicos para audiencias no expertas.
- Adaptación académica: el modo `academic: ` reformula frases para ajustarlas a un registro académico en ensayos o borradores de artículos.
- Ajuste de longitud de resúmenes: los modos `expand: ` y `shorten: ` permiten adaptar un párrafo a un límite de caracteres o palabras en interfaces con restricciones (por ejemplo, meta descripciones).
- Aplicaciones de privacidad estricta: al ejecutarse localmente con Transformers.js, es adecuado para herramientas de reescritura de documentos sensibles donde no se permite salida de datos del cliente.
- Generación de variantes para pruebas de NLP: permite producir paráfrasis controladas para aumentar datasets de entrenamiento o validación en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa unos 0,3 GB con pesos QUInt8; la inferencia en WASM consume memoria del navegador, aunque no se especifica una cifra exacta.
- GPU recomendadas: el modelo está orientado a ejecución en CPU del navegador (WASM); no se indican GPU concretas.
- Cabida en GPU de consumo: no disponible; el diseño apunta a inferencia en navegador con WebAssembly, no a ejecución en GPU de escritorio.
- Opciones de despliegue: Transformers.js (@huggingface/transformers) con dtype q8 y device wasm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| powerkick/openquil-paraphraser-v8-onnx | ~248 M (flan-t5-base) | No disponible | No disponible | Apache 2.0 | Hugging Face (ONNX) |
| google/flan-t5-base | ~248 M | No disponible | No disponible en la información | Apache 2.0 | Hugging Face |
| powerkick/openquil-paraphraser-v8 | ~248 M | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa con alternativas fuera de la familia flan-t5 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No existen datos de benchmarks que permitan estimar la calidad objetiva del parafraseo ni compararla con otros modelos.
- Riesgo de alucinación o de alterar el significado original al reescribir: la model card no documenta mecanismos de control semántico ni métricas de fidelidad.
- Sesgos: al entrenarse con datasets públicos en inglés (GLUE, PAWS, etc.), puede heredar sesgos de dichas fuentes; no se documenta análisis de sesgo.
- La longitud máxima de contexto no está especificada, lo que obliga a validar empíricamente el comportamiento con entradas largas.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias de los datasets de entrenamiento (GLUE, TaPaCo, PAWS, JFLEG, ASSET, WikiAuto) antes de uso comercial.
- La cuantización QUInt8 puede introducir degradación de calidad frente al modelo original en fp32; no se publican métricas comparativas.
- El repo tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/powerkick/openquil-paraphraser-v8-onnx
- Modelo base en Hugging Face: https://huggingface.co/powerkick/openquil-paraphraser-v8
- Modelo original: https://huggingface.co/google/flan-t5-base
- Aplicación OpenQuil: https://openquil.vercel.app/
- Librería Transformers.js: https://github.com/huggingface/transformers.js
