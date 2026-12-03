# tpendragon/chandra-ocr-2-ONNX

## Resumen

Chandra OCR 2 ONNX es una conversión a formato ONNX y cuantización de 4 bits del modelo datalab-to/chandra-ocr-2, un fine-tune de Qwen3.5-4B especializado en reconocimiento óptico de caracteres (OCR) que devuelve el resultado en HTML. La conversión la mantiene tpendragon, no los autores originales, y está pensada para ejecutar el modelo directamente en un navegador web mediante transformers.js y WebGPU, sin servidor ni backend. El caso de uso declarado es un proyecto voluntario de digitalización de colecciones de bibliotecas, donde lectores transcriben páginas desde su propio navegador.

El modelo resuelve el problema de llevar un OCR de calidad a entornos sin infraestructura GPU dedicada: al ser una build ONNX de 4 bits (MatMulNBits, bloque 32) de aproximadamente 3,3 GB, cabe en el almacenamiento local de un navegador moderno y se ejecuta sobre WebGPU. La arquitectura subyacente es la de Qwen3.5-4B (transformer multimodal de imagen a texto), con el prompt HTML de OCR de Chandra y atención lineal fusionada en la fase de prefill.

Es relevante ahora porque demuestra que un OCR basado en un LLM multimodal de 4B parámetros puede desplegarse íntegramente en el cliente, lo que abre la puerta a procesamiento de documentos con privacidad por diseño (los datos no salen del dispositivo) y a aplicaciones de digitalización colaborativa a gran escala sin coste de servidor. La contrapartida es un consumo de memoria elevado en el navegador (11-12 GB en las pruebas del autor) y un límite práctico de resolución de página de unos 2,6 megapíxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal imagen-texto basado en Qwen3.5-4B (fine-tune para OCR), exportado a ONNX con atención lineal fusionada (com.microsoft.LinearAttention) en prefill |
| Parametros totales | 4B (modelo base Qwen3.5-4B); no se detalla el recuento exacto del fine-tune |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MatMulNBits, block size 32); pesos del decoder divididos en dos ficheros de datos |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | OpenRAIL-M modificada de Datalab (AI PUBS), con restricciones de uso comercial en el Attachment A |
| Formato de pesos | ONNX (transformers.js), con formato de datos externos para decoder_model_merged, embed_tokens y vision_encoder |

## Arquitectura y entrenamiento

El modelo original es un fine-tune de Qwen3.5-4B, un transformer multimodal de imagen a texto, orientado a OCR: recibe una imagen de página y genera su contenido en HTML siguiendo el prompt HTML de OCR de Chandra. Esta build concreta no reentrena nada: sustituye los pesos de Chandra OCR 2 dentro de los grafos ONNX de Qwen3.5-4B publicados por onnx-community, los cuantiza a 4 bits con MatMulNBits (bloque 32) y activa la atención lineal fusionada de com.microsoft para la fase de prefill. El decoder se reparte en dos ficheros de datos externos.

Una innovación técnica destacable de la conversión es que el decoder devuelve logits solo para la última posición (`[batch, 1, vocab]`), mediante una operación Slice situada delante de lm_head. El motivo es práctico: devolver los logits de todo el prompt con un vocabulario de 248k tokens suponía entre 1,6 y 3 GB de buffer, y WebGPU fallaba al descargarlo en páginas grandes. Como la generación greedy solo lee la última posición, los pesos quedan intactos y el resultado es equivalente. No se documentan en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento óptico de caracteres sobre imágenes de páginas, con salida en HTML estructurado.
- Conversión de imagen a texto conversacional (pipeline image-text-to-text), lo que permite turnos de instrucción además de la transcripción.
- Ejecución en navegador mediante transformers.js sobre WebGPU, sin backend.
- Generación greedy optimizada para la última posición del decoder.
- Procesamiento local: los datos de la imagen no se envían a ningún servidor.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio, matemáticas o razonamiento multi-paso más allá del OCR.

## Casos de uso

- Digitalización ciudadana de fondos bibliotecarios: voluntarios abren una página escaneada en el navegador y el modelo la transcribe a HTML sin subir el documento a ningún servidor, lo que encaja con el proyecto para el que se creó la conversión.
- Procesamiento de documentos confidenciales en el cliente: contratos, informes médicos o expedientes que no pueden salir de la máquina del usuario se transcriben localmente sobre WebGPU, con la garantía de que no hay tráfico de red con la imagen.
- Aplicaciones web de accesibilidad: un lector de pantalla o una extensión de navegador puede convertir páginas escaneadas en HTML semántico navegable, ejecutando el modelo en el propio dispositivo del usuario.
- Archivística y preservación digital en pequeñas instituciones: bibliotecas sin GPU propia pueden ofrecer una herramienta de transcripción a sus usuarios sin coste de infraestructura, ya que el cómputo recae en el navegador del voluntario.
- Prototipado rápido de pipelines OCR: al cargarse con `AutoModelForImageTextToText.from_pretrained` en transformers.js, sirve para validar flujos de extracción de texto antes de invertir en un despliegue servidor con el modelo original.
- Educación e investigación: estudiantes pueden experimentar con un OCR basado en LLM multimodal en su propio portátil con GPU integrada compatible con WebGPU, sin depender de claves de API ni cuotas.
- Extracción de tablas y estructura de documentos: la salida HTML permite reconstruir tablas y jerarquías de secciones a partir de escaneos, útil para migrar formularios en papel a formatos estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Descarga de aproximadamente 3,3 GB de pesos ONNX.
- Memoria pico en navegador de 11-12 GB según las pruebas del autor, muy por encima de la VRAM típica de una GPU de consumo.
- Requiere un navegador con soporte de WebGPU y una GPU compatible; no se especifican modelos concretos en la información disponible.
- Límite práctico de resolución: las páginas deben recortarse a unos 2,6 megapíxeles como máximo, ya que por encima el codificador de visión agota la memoria de WebAssembly.
- Despliegue mediante transformers.js con `device: "webgpu"`, `dtype: "q4"` y formato de datos externos para `decoder_model_merged: 2`, `embed_tokens: 1` y `vision_encoder: 1`.
- No se documentan latencia ni throughput estimados en la información disponible.
- Alternativas de despliegue en servidor no documentadas para esta build; para entornos con GPU dedicada conviene usar el modelo original en lugar de la conversión ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecución |
|---|---|---|---|---|---|
| tpendragon/chandra-ocr-2-ONNX | 4B (Qwen3.5-4B) | No disponible | ONNX 4 bits | OpenRAIL-M modificada (Datalab) | Navegador (WebGPU) |
| datalab-to/chandra-ocr-2 | 4B (Qwen3.5-4B) | No disponible | Pesos originales | OpenRAIL-M modificada (Datalab) | Servidor con GPU |
| Qwen3.5-4B (onnx-community) | 4B | No disponible | ONNX | Según el modelo base | Navegador o servidor |

La comparación directa con otros OCR basados en LLM no está disponible en la información proporcionada. La diferencia principal frente al modelo original es el formato (ONNX cuantizado frente a pesos nativos) y el entorno de ejecución (navegador frente a servidor); el comportamiento de reconocimiento debería ser equivalente salvo el efecto de la cuantización a 4 bits, no cuantificado en la model card.

## Limitaciones y advertencias

- No es una release oficial de Datalab: los problemas de la conversión deben reportarse al autor de la build ONNX, no a los autores originales.
- Licencia OpenRAIL-M modificada de Datalab: las restricciones de uso del Attachment A, incluidos los límites de uso comercial, se aplican al modelo, a lo construido sobre él y a su salida. El uso comercial requiere licencia de pago a través de datalab.to.
- Consumo de memoria muy elevado para un navegador (11-12 GB pico), lo que excluye muchos equipos de consumo y puede provocar cierres de pestaña.
- Límite de resolución de página de aproximadamente 2,6 MP por agotamiento de memoria del codificador de visión en WebAssembly.
- La cuantización a 4 bits puede degradar la fidelidad de la transcripción respecto al modelo original; no se han publicado métricas que lo cuantifiquen.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar texto o estructura HTML en páginas de baja calidad, manuscritos o layouts complejos.
- No se documentan idiomas soportados ni sesgos conocidos en la información disponible.
- La salida es HTML generado, por lo que conviene validarla y sanitizarla antes de insertarla en un DOM o en un pipeline de publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tpendragon/chandra-ocr-2-ONNX
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Grafos ONNX de Qwen3.5-4B: https://huggingface.co/onnx-community/Qwen3.5-4B
- Licencias comerciales de Datalab: https://www.datalab.to/
