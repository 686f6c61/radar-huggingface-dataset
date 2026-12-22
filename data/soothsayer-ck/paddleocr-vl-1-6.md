# Soothsayer-CK/paddleocr-vl-1.6

## Resumen

PaddleOCR-VL-1.6 es un modelo de reconocimiento optico de caracteres y comprension de documentos (OCR multimodal) desarrollado originalmente por PaddlePaddle. El repositorio analizado, `Soothsayer-CK/paddleocr-vl-1.6`, es una conversion a ONNX de ese modelo base, publicada por un tercero (Soothsayer-CK) para su uso en el proyecto Soothsayer Saga. El modelo resuelve la tarea de leer texto en imagenes de pantallas y documentos, con un pipeline `image-text-to-text`.

La relevancia de esta copia reside en su empaquetado para inferencia en produccion: pesos cuantizados a int8 para vision y decoder, embedding en bf16 y una variante fp16 del codificador visual para GPU. El repo ocupa 2,0 GB e incluye ficheros ONNX separados por componente (vision, decoder, embedding) mas tokenizer y configuracion de preprocesado. La licencia es Apache-2.0, heredada del modelo original.

No se dispone de informacion sobre arquitectura interna detallada, numero de parametros, longitud de contexto ni idiomas soportados mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de vision y texto; componentes vision, decoder y embedding separados en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (vision y decoder), bf16 (embedding), fp16 (vision para GPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`vision.int8.onnx`, `decoder.int8.onnx`, `embedding.bf16.onnx`, `gpu/vision.fp16.onnx`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original. Lo que se deduce del empaquetado es que se trata de un modelo multimodal con tres componentes diferenciados: un codificador visual (`vision`), un decoder de texto y una tabla de embeddings. El decoder cuantizado a int8 se ha re-empaquetado en bloques de 32 y, segun la model card, evalua el vocabulario solo en la ultima posicion y ya no copia las cabezas key/value a las dieciseis cabezas query, lo que sugiere un mecanismo de atencion con 16 cabezas query y group query attention en el modelo original.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card indica que los pesos de `vision.int8.onnx` proceden sin cambios de la exportacion ONNX `hb-dev/PaddleOCR-VL-1.6-ONNX`, mientras que el decoder y el embedding se regeneraron a partir de los pesos originales.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos y pantallas.
- Comprension de imagen y texto conjuntamente (pipeline `image-text-to-text`).
- Inferencia en CPU mediante ONNX con pesos int8, y en GPU usando la variante fp16 del codificador visual.
- Procesado de documentos con tokenizer y preprocesador incluidos en el repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta soporte multilingue especifico.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo extrae el texto de facturas, contratos y formularios en formato imagen, usando el pipeline `image-text-to-text` con el preprocesador incluido.
- Lectura de capturas de pantalla: permite extraer texto de imagenes de interfaces, utiles para automatizacion de pruebas o accesibilidad.
- Procesamiento por lotes en CPU: la cuantizacion int8 de vision y decoder (0,45 GB y 0,41 GB respectivamente) facilita el despliegue en servidores sin GPU.
- Inferencia en GPU con latencia reducida: la variante `gpu/vision.fp16.onnx` sustituye a la int8 en entornos con GPU, manteniendo el resto de componentes.
- Integracion en pipelines ONNX Runtime: al estar todo en ONNX, se puede incrustar en aplicaciones existentes que ya usen este runtime sin dependencias de frameworks adicionales.
- Archivado y verificacion de integridad: el repositorio incluye `SHA256SUMS` para validar cada fichero antes de desplegarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el conjunto principal de ficheros (vision int8, decoder int8, embedding bf16) suma aproximadamente 1,07 GB en disco, y la variante GPU de vision anade 0,88 GB.
- GPU recomendadas: no se especifican modelos concretos; la model card solo indica que en GPU se usa `gpu/vision.fp16.onnx` en lugar de `vision.int8.onnx`.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los ficheros, aunque no se confirma en la documentacion.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de este modelo que permitan una comparativa rigurosa con alternativas. La unica referencia disponible es el modelo original `PaddlePaddle/PaddleOCR-VL-1.6`, del que esta copia deriva y del que hereda licencia Apache-2.0. No se han encontrado en la informacion proporcionada otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Es una copia de terceros: la model card aclara que el modelo es obra de PaddlePaddle y que PaddlePaddle no respalda esta copia.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- No se especifican idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano u otros idiomas.
- No se documenta la longitud de contexto, lo que impide estimar el limite de documentos largos.
- La cuantizacion int8 del decoder introduce una perdida de precision no cuantificada en la documentacion.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar el fichero `LICENSE` incluido y las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soothsayer-CK/paddleocr-vl-1.6
- Modelo base original: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Exportacion ONNX de referencia: https://huggingface.co/hb-dev/PaddleOCR-VL-1.6-ONNX
