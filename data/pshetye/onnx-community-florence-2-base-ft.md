# pshetye/onnx-community-Florence-2-base-ft

## Resumen

Florence-2-base-ft es un modelo multimodal de vision-lenguaje desarrollado originalmente por Microsoft, distribuido en formato ONNX por la organizacion onnx-community y replicado aqui por el usuario pshetye como espejo para la plataforma TinyBench.Tools. El repositorio que nos ocupa es una copia byte a byte de la revision `e88a44eaf3791a35eae0c5a47b3dbcd36e67eb6f` de `onnx-community/Florence-2-base-ft`, sin modificaciones, y su proposito es servir como fuente de descarga verificable mediante SHA-256 para pruebas de rendimiento.

El modelo resuelve tareas de vision por computador y comprension visual mediante una unica arquitectura secuencial: recibe una imagen y un prompt de texto, y genera texto como respuesta. Florence-2 unifica tareas como captioning, deteccion de objetos, segmentacion, OCR y respuesta a preguntas visuales bajo un mismo paradigma de "prompt como tarea", eliminando la necesidad de cabezas especificas por tarea. La variante base dispone de aproximadamente 230 millones de parametros y un contexto de 1024 tokens, lo que la situa en el segmento ligero de modelos multimodales.

Su relevancia actual radica en la disponibilidad en formato ONNX cuantizado, que permite ejecutar el modelo en CPU y en entornos sin GPU dedicada, algo poco habitual en modelos vision-lenguaje. El repositorio ocupa 0,3 GB e incluye los cuatro subgrafos ONNX (vision encoder, embed tokens, encoder de texto y decoder merged) ya cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-encoder + text-encoder/decoder (DaViT vision backbone + transformer seq2seq) |
| Parametros totales | aproximadamente 230 millones (variante base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | int8 (los ficheros ONNX del repo llevan el sufijo `quantized`) |
| Idiomas soportados | no disponible (entrenamiento predominantemente en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (vision_encoder, embed_tokens, encoder_model, decoder_model_merged) + tokenizer.json |

## Arquitectura y entrenamiento

Florence-2 emplea una arquitectura secuencial que combina un codificador visual basado en DaViT (que procesa la imagen en multiples escalas) con un encoder-decoder transformer de texto. El modelo trata cada tarea como una secuencia de generacion: el prompt de texto indica la tarea (por ejemplo, `<OD>` para deteccion de objetos o `<CAPTION>` para descripcion) y el decoder produce la salida correspondiente. Esta unificacion permite cubrir decenas de tareas con un unico conjunto de pesos.

El entrenamiento original de Florence-2 (documentado por Microsoft en el paper FLD-5B) se realizo sobre el dataset FLD-5B, con aproximadamente 5.400 millones de anotaciones visuales y 126 millones de imagenes, generadas mediante un pipeline de anotacion automatica supervisado. La variante `-ft` corresponde a un ajuste fino supervisado sobre el modelo base. No se dispone en la informacion proporcionada de detalles sobre el uso de RLHF o DPO. La innovacion principal es la formulacion unificada de tareas mediante prompts y el uso de anotaciones masivas generadas automaticamente.

## Capacidades

- Generacion de descripciones de imagen (captioning) en formato corto y detallado.
- Deteccion de objetos con bounding boxes a partir del prompt `<OD>`.
- Deteccion con regiones y descripcion combinadas (`<DENSE_REGION_CAPTION>`).
- Segmentacion de instancias guiada por texto.
- OCR y reconocimiento de texto en imagenes.
- Respuesta a preguntas visuales (VQA) sobre el contenido de una imagen.
- Grounding de frases: localizacion de regiones descritas en texto.
- Generacion de texto condicionada a imagen; no es un modelo de texto puro.
- No dispone de tool calling ni function calling documentado.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles en la informacion proporcionada.

## Casos de uso

- Moderacion de contenido visual: clasificar y describir imagenes subidas por usuarios para detectar contenido no deseado, aprovechando el captioning y la deteccion de objetos con un modelo ligero que corre en CPU.
- Accesibilidad: generar descripciones automaticas de imagenes para lectores de pantalla en aplicaciones web, usando el modo caption detallado y el OCR para texto incrustado.
- Digitalizacion de documentos: extraer texto mediante OCR y localizar campos o regiones relevantes en facturas, formularios o tickets escaneados.
- Inventario y retail: deteccion de objetos y segmentacion para contar productos en estanterias o verificar stock a partir de fotografias.
- Etiquetado de datasets: pre-anotar bounding boxes y descripciones para acelerar el etiquetado humano en proyectos de vision por computador, gracias a la salida estructurada de `<OD>`.
- Busqueda visual: indexar imagenes por sus descripciones generadas y permitir busqueda semantica sobre el catalogo resultante.
- Analisis de imagenes medicas o industriales de baja complejidad: inspeccion visual asistida donde el modelo actua como primer filtro antes de la revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de aproximadamente 230 millones de parametros cuantizado a int8, la inferencia requiere del orden de 0,3-0,5 GB de memoria, por lo que cabe en CPU y en GPUs de gama baja.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050 en adelante); tambien funciona en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en Raspberry Pi o entornos CPU-only.
- Opciones de despliegue: ONNX Runtime (principal), transformers.js para navegador, y cualquier runtime compatible con ONNX. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Formato |
|---|---|---|---|---|---|
| Florence-2-base-ft (este repo) | ~230 M | 1024 | Captioning, OD, segmentacion, OCR, VQA | MIT | ONNX int8 |
| Florence-2-large-ft | ~770 M | 1024 | Las mismas, mayor precision | MIT | safetensors / ONNX |
| BLIP-2 (OPT-2.7B) | ~3,4 B | 512 | Captioning y VQA | BSD-3 | safetensors |
| Qwen2-VL-2B | ~2 B | 32 768 | Vision-lenguaje general, VQA, OCR | Apache 2.0 | safetensors |

Florence-2-base-ft destaca por su tamano reducido y su licencia permisiva, aunque su contexto de 1024 tokens y su enfoque en tareas especificas lo hacen menos flexible que modelos vision-lenguaje generales como Qwen2-VL.

## Limitaciones y advertencias

- Modelo entrenado predominantemente en ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion en descripciones y en OCR cuando la imagen es de baja calidad o contiene texto poco legible.
- Contexto limitado a 1024 tokens, insuficiente para conversaciones multi-turno largas o imagenes con muchas regiones.
- No es un modelo de texto general: sin imagen de entrada su utilidad es marginal.
- La cuantizacion int8 puede degradar ligeramente la precision respecto a los pesos originales en fp32/fp16.
- Este repositorio es un espejo no oficial mantenido por un tercero; para produccion se recomienda usar el repositorio original de onnx-community o los pesos de Microsoft.
- Licencia MIT permite uso comercial, pero conviene verificar los terminos del modelo original de Microsoft y de los datos de entrenamiento subyacentes.

## Enlaces

- Repositorio espejo: https://huggingface.co/pshetye/onnx-community-Florence-2-base-ft
- Repositorio original ONNX: https://huggingface.co/onnx-community/Florence-2-base-ft
- Revision original: https://huggingface.co/onnx-community/Florence-2-base-ft/tree/e88a44eaf3791a35eae0c5a47b3dbcd36e67eb6f
- Modelo original de Microsoft: https://huggingface.co/microsoft/Florence-2-base-ft
- Paper FLD-5B / Florence-2: https://arxiv.org/abs/2311.06242
- TinyBench.Tools: https://tinybench.tools
