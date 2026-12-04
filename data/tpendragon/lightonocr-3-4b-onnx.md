# tpendragon/LightOnOCR-3-4B-ONNX

## Resumen

LightOnOCR-3-4B-ONNX es una conversión no oficial a ONNX cuantizada a 4 bits del modelo LightOnOCR-3-4B de LightOn, publicada por el usuario tpendragon. Su propósito es ejecutar un modelo de OCR de 4.000 millones de parámetros directamente en el navegador mediante transformers.js y WebGPU, sin necesidad de servidores ni GPU dedicadas en el lado del usuario. El autor lo emplea en un proyecto voluntario de digitalización de colecciones bibliotecarias, donde los lectores procesan páginas escaneadas en su propio navegador.

El modelo original emplea una arquitectura multimodal de tipo Qwen3.5 (transformer con atención lineal en el prefill) que combina un codificador de visión con un decodificador de lenguaje, y está especializado en la transcripción de texto presente en imágenes. Esta conversión reutiliza los grafos ONNX de onnx-community para Qwen3.5-4B, sustituyendo los pesos por los del modelo de OCR, ya que comparten dimensiones.

La relevancia de esta ficha radica en que demuestra un patrón de despliegue de OCR de alta calidad completamente en el cliente: unos 3,3 GB de descarga y un pico de memoria de aproximadamente 12 GB en Chrome sobre WebGPU para una página a 1024 píxeles. Es una opción interesante para aplicaciones de privacidad estricta, donde el documento nunca abandona el dispositivo del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5, con atencion lineal en el prefill y codificador de vision |
| Parametros totales | 4B (heredados del modelo base LightOnOCR-3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MatMulNBits, block size 32) en formato ONNX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con datos externos divididos en ficheros `_data` y `_data_1`) |

## Arquitectura y entrenamiento

La conversión mantiene la arquitectura del modelo original LightOnOCR-3-4B, que según la model card de esta conversión se corresponde con la familia Qwen3.5: un transformer multimodal con codificador de visión y decodificador de lenguaje, donde el prefill utiliza atención lineal implementada mediante el operador fusionado `com.microsoft.LinearAttention` para que WebGPU pueda ejecutarla. El proceso de conversión sustituye los pesos de Qwen3.5-4B por los de LightOnOCR-3-4B en los grafos ONNX de onnx-community, al compartir dimensiones, y posteriormente cuantiza a 4 bits con MatMulNBits y bloques de 32.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si hubo fases de RLHF o DPO, ya que la model card de esta conversión no los detalla. La innovación técnica destacable de esta build es de ingeniería de despliegue: los pesos del decodificador se reparten en dos ficheros de datos externos porque los navegadores no admiten un único búfer superior a 2 GB, y se inserta una operación `Slice` delante de `lm_head` para que el decodificador devuelva logits solo de la última posición (`[batch, 1, vocab]`), evitando que el navegador retenga durante el prefill un búfer de longitud de prompt × vocabulario en fp32. Según el autor, la salida es idéntica y los pesos no cambian.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos y páginas escaneadas.
- Generación de texto a partir de imágenes (pipeline image-text-to-text).
- Conversión conversacional: la etiqueta `conversational` sugiere soporte de interacción por turnos, aunque no se detalla su alcance.
- Ejecución en navegador mediante transformers.js con backend WebGPU.
- Procesamiento local en el dispositivo, sin envío de imágenes a servidores externos.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, multilingüismo explícito, modo de razonamiento ni soporte de audio.

## Casos de uso

- Digitalización ciudadana de fondos bibliotecarios: voluntarios abren páginas de colecciones digitalizadas en su navegador y el modelo transcribe el texto localmente, sin subir imágenes a ningún servidor, lo que encaja con el proyecto descrito por el autor.
- Aplicaciones web de OCR con privacidad estricta: documentos médicos, legales o financieros que no pueden salir del dispositivo del usuario se procesan íntegramente en el navegador gracias a WebGPU.
- Extracción de texto en herramientas de accesibilidad: convertir imágenes de documentos en texto legible por lectores de pantalla directamente en el cliente.
- Digitalización de archivos personales: escanear facturas, contratos o apuntes desde una aplicación web sin backend, aprovechando la descarga única de 3,3 GB y el procesamiento posterior offline.
- Prototipado rápido de pipelines de OCR: al no requerir infraestructura de servidor, permite validar la calidad de transcripción del modelo LightOn antes de desplegar la versión completa en producción.
- Integración en aplicaciones de escritorio basadas en web (Electron, Tauri con webview): reutilizar el mismo bundle ONNX para ofrecer OCR local en herramientas ofimáticas.
- Investigación sobre eficiencia en el borde: estudiar el rendimiento de un modelo de 4B cuantizado a 4 bits ejecutándose en WebGPU con un pico de memoria de unos 12 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica el tamaño de descarga (~3,3 GB) y el pico de memoria en Chrome sobre WebGPU (~12 GB para una página a 1024 px), sin cifras de precisión, latencia ni throughput.

## Requisitos de hardware

- Descarga del modelo: aproximadamente 3,3 GB (cuantización 4 bits, datos externos repartidos).
- Memoria pico: unos 12 GB en Chrome con WebGPU para procesar una página a 1024 píxeles, según el autor.
- GPU: se requiere un navegador con soporte WebGPU; no se especifican modelos concretos de GPU. El pico de 12 GB de memoria hace improbable su ejecución en GPUs de consumo con menos VRAM dedicada, aunque el comportamiento exacto depende de la implementación de WebGPU y de la gestión de memoria del navegador.
- Opciones de despliegue: transformers.js con `device: "webgpu"` y `dtype: "q4"`, cargando con `use_external_data_format: { decoder_model_merged: 2, embed_tokens: 1, vision_encoder: 1 }`.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-4B-ONNX (esta ficha) | 4B | no disponible | ONNX q4 para transformers.js | Apache-2.0 | Hugging Face, 34 descargas |
| lightonai/LightOnOCR-3-4B (original) | 4B | no disponible | safetensors (presumiblemente) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (grafo base de onnx-community) | 4B | no disponible | ONNX | no disponible en esta informacion | Hugging Face |

No se dispone de información suficiente para comparar rendimiento de OCR con alternativas como PaddleOCR, Tesseract o Donut, por lo que esa comparación se marca como no disponible.

## Limitaciones y advertencias

- No es una release oficial de LightOn: los problemas de esta conversión deben reportarse al autor de la conversión, no a los autores originales.
- El decodificador devuelve logits solo de la última posición, lo que limita el uso a generación greedy; no se ha validado para otros modos de decodificación.
- El reparto de pesos en ficheros de datos externos y la necesidad de indicar `use_external_data_format` complican la carga y pueden romperse con cambios en transformers.js.
- El pico de memoria de ~12 GB en Chrome para una página a 1024 px puede superar la capacidad de muchos equipos de consumo y provocar fallos o degradación del navegador.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación del modelo original.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de una conversión no oficial conviene verificar la licencia y condiciones del modelo base antes de un despliegue en producción.
- No hay datos publicados de benchmarks que permitan estimar la precisión del OCR en dominios concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tpendragon/LightOnOCR-3-4B-ONNX
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Grafos ONNX de referencia de Qwen3.5-4B: https://huggingface.co/onnx-community (referenciado en la model card, sin URL exacta)
- Repositorio de transformers.js: https://github.com/huggingface/transformers.js (referencia general, no citado en la model card)
