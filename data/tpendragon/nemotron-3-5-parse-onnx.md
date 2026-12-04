# tpendragon/Nemotron-3.5-Parse-ONNX

## Resumen

Nemotron-3.5-Parse-ONNX es una conversión no oficial a formato ONNX del modelo nvidia/Nemotron-3.5-Parse, publicada por el usuario tpendragon. El modelo original es un sistema de OCR y parsing de documentos de NVIDIA que combina un codificador visual C-RADIOv4 con un decodificador mBART de 10 capas para convertir imágenes de documentos en bloques de texto etiquetados con coordenadas y clases. Esta versión ONNX está pensada específicamente para ejecutarse en el navegador mediante onnxruntime-web y WebGPU, lo que la hace adecuada para aplicaciones web de OCR sin backend.

La conversión se ha realizado a mano, ya que transformers.js no dispone de una clase para la arquitectura RadioMBartPrefixForCausalLM del modelo original. Se ha dividido en tres grafos (vision_encoder, embed_tokens y decoder_model_merged) y se ha cuantizado a 4 bits con MatMulNBits (bloque de 32), ofreciendo también un codificador visual alternativo en 8 bits. El resultado es un paquete de aproximadamente 460 MB de descarga y unos 3 GB de memoria pico, con una velocidad de 50-58 tokens por segundo en GPU de Apple M-series.

La relevancia de esta ficha radica en que permite desplegar OCR de calidad en el cliente, sin depender de servidores, algo útil para proyectos de digitalización de colecciones bibliotecarias y para aplicaciones que requieren privacidad de los documentos procesados. No obstante, al ser una conversión no oficial, el soporte y la garantía de calidad recaen en el autor de la conversión, no en NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual C-RADIOv4 + decodificador mBART de 10 capas (RadioMBartPrefixForCausalLM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MatMulNBits, bloque 32); codificador visual alternativo en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | ONNX (tres grafos: vision_encoder, embed_tokens, decoder_model_merged) |

## Arquitectura y entrenamiento

El modelo original sigue una arquitectura híbrida multimodal: un codificador visual C-RADIOv4 con un cuello de conexión que procesa la imagen y un decodificador de lenguaje mBART de 10 capas con caché KV. La conversión ONNX separa la atención por cabeza en el codificador visual para evitar buffers demasiado grandes en WebGPU, y expone la máscara causal como una entrada (attention_bias) en el decodificador. El preprocesamiento (ajuste a 2048×1664, parches de 16 px y remuestreo de la rejilla de posiciones) y el bucle de decodificación voraz se implementan en el runner JavaScript (nemotron.js), no en los grafos ONNX.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La conversión no incluye reentrenamiento: solo cambio de formato y cuantización de pesos a 4 bits. El prompt utilizado por el runner es `</s><s><predict_bbox><predict_classes><output_markdown><predict_text_in_pic>`, y la salida son bloques etiquetados de Nemotron Parse con coordenadas y clases.

## Capacidades

- OCR y parsing de documentos: extrae texto de imágenes de páginas y lo estructura en bloques etiquetados con coordenadas y clases.
- Generación de Markdown estructurado a partir de la imagen, con marcas de posición y clasificación de bloques.
- Procesamiento de imágenes de hasta 2048×1664 píxeles con parches de 16 px.
- Ejecución en navegador mediante onnxruntime-web y WebGPU, sin necesidad de backend.
- Decodificación voraz con caché KV para generación de texto token a token.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, visión general (más allá del OCR), audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de colecciones bibliotecarias en el navegador: voluntarios pueden leer páginas escaneadas en su propio navegador y obtener texto estructurado sin enviar imágenes a un servidor, gracias a la ejecución local con WebGPU y al tamaño de descarga de ~460 MB.
- Aplicaciones web de OCR sin backend: integración de un editor o visor de documentos que extrae texto y bloques directamente en el cliente, reduciendo costes de infraestructura y mejorando la privacidad.
- Procesamiento de documentos confidenciales: al ejecutarse localmente, los documentos no salen del dispositivo del usuario, lo que encaja en entornos con requisitos de privacidad estrictos.
- Extracción de estructura de páginas para archivos históricos: el modelo devuelve coordenadas y clases de bloque, útil para reconstruir el layout de periódicos, revistas o manuscritos digitalizados.
- Prototipado rápido de pipelines de OCR en web: desarrolladores pueden probar la calidad del parsing de Nemotron Parse sin montar un servidor GPU, usando el runner nemotron.js como referencia.
- Herramientas de accesibilidad: conversión de imágenes de documentos a texto Markdown estructurado que puede ser leído por lectores de pantalla, ejecutándose en el propio navegador del usuario.
- Investigación en conversión de modelos: sirve como ejemplo de exportación manual de arquitecturas no soportadas por transformers.js a ONNX con cuantización 4 bits para WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de ejecución: 50-58 tokens/s en GPU de Apple M-series, ~460 MB de descarga (q4) y ~3 GB de memoria pico. El codificador visual en 8 bits añade 516 MB adicionales si se carga en lugar del de 4 bits.

## Requisitos de hardware

- VRAM/memoria estimada: ~3 GB de memoria pico durante la inferencia (según la model card).
- GPU recomendadas: GPU de Apple M-series (probado con 50-58 tokens/s); se requiere WebGPU, por lo que son necesarias GPU compatibles con WebGPU en el navegador (por ejemplo, GPUs integradas o dedicadas recientes en Chrome/Edge).
- Cabe en GPU de consumo: sí, siempre que el navegador soporte WebGPU; el requisito de memoria (~3 GB) es asequible para equipos de consumo actuales.
- Opciones de despliegue: onnxruntime-web 1.31 con WebGPU; el runner nemotron.js gestiona preprocesamiento, prompt y decodificación voraz. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para esta conversión.
- Latencia y throughput: 50-58 tokens/s en Apple M-series; no se dispone de datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Parse-ONNX (esta ficha) | no disponible | no disponible | ONNX (4 bits) | OpenMDW 1.1 | Hugging Face, conversión no oficial |
| nvidia/Nemotron-3.5-Parse (original) | no disponible | no disponible | safetensors (presumiblemente) | OpenMDW 1.1 | Hugging Face, oficial de NVIDIA |
| Alternativas de OCR multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (OCR multimodal) en parámetros, contexto o rendimiento. Se indica "no disponible" en aquellos campos sin datos.

## Limitaciones y advertencias

- Conversión no oficial: el autor de la conversión no es NVIDIA; los problemas deben reportarse al conversor, no a los autores originales.
- Licencia OpenMDW 1.1: es necesario revisar los términos para uso comercial; la model card indica que los archivos LICENSE, THIRD_PARTY_NOTICES.md y TOKENIZER_ATTRIBUTION.md de NVIDIA se incluyen sin cambios.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo generativo de texto puede producir contenido incorrecto en el OCR, especialmente en imágenes de baja calidad.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Dependencia de WebGPU: solo funciona en navegadores y hardware compatibles con WebGPU; no se documentan alternativas de ejecución en CPU.
- Preprocesamiento y decodificación fuera de los grafos: el runner debe implementar correctamente el ajuste a 2048×1664, parches de 16 px, remuestreo de rejilla y el bucle voraz; errores en esta parte afectan a la calidad.
- Memoria pico de ~3 GB: puede ser problemática en dispositivos con poca memoria o en pestañas con muchas otras aplicaciones abiertas.
- Sin datos de benchmarks: no hay evidencia publicada de precisión frente a otros sistemas de OCR en la información disponible.

## Enlaces

- Hugging Face (conversión ONNX): https://huggingface.co/tpendragon/Nemotron-3.5-Parse-ONNX
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
