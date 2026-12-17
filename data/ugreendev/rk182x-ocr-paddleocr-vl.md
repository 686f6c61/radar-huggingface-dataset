# UGREENDEV/RK182X-OCR-PaddleOCR-VL

## Resumen

RK182X-OCR-PaddleOCR-VL es una conversión a formato RKNN del modelo PaddleOCR-VL de PaddlePaddle, publicada por UGREENDEV para su ejecución en los aceleradores NPU Rockchip RK1820 y RK1828. El modelo original es un modelo multimodal de tipo image-text-to-text especializado en reconocimiento óptico de caracteres (OCR) y comprensión de documentos, y esta versión lo adapta para inferencia en hardware embebido con runtime RKNN v1.1.0.

La relevancia de esta ficha radica en que permite desplegar un OCR basado en modelo de lenguaje sobre SoC con NPU de bajo consumo, algo poco habitual en el ecosistema open source. La conversión aplica cuantización w4a16 (pesos en 4 bits, activaciones en 16 bits) tanto a la torre de visión como al LLM, con una resolución de entrada de 504x504 píxeles y una longitud de contexto de 4096 tokens para el componente de lenguaje.

El repositorio ocupa 0,8 GB e incluye una única configuración publicada (PaddleOCR-VL-504x504-w4a16-8-4096-normal), con sumas de verificación SHA-256 y documentación en inglés y chino. No se dispone de información sobre el número de parámetros del modelo base ni sobre benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal image-text-to-text (torre de visión + LLM); arquitectura interna del modelo base no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (LLM) |
| Tipos de cuantizacion | w4a16 en visión, LLM y Vision MLP-AR; KVCache del LLM en fp16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime RKNN v1.1.0); el repo también incluye tags de GGUF |

## Arquitectura y entrenamiento

El modelo es una derivación cuantizada de PaddlePaddle/PaddleOCR-VL, un modelo multimodal que combina una torre de visión con un modelo de lenguaje para tareas de OCR y comprensión de documentos. En esta conversión RKNN, la entrada visual se procesa a una resolución de 504x504 píxeles y tanto la torre de visión como el LLM se cuantizan a w4a16, incluyendo el bloque Vision MLP-AR. La inferencia se reparte en 8 núcleos NPU para visión, 8 para el LLM y 8 para Vision MLP-AR, según la tabla de configuración del autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones técnicas específicas más allá de la propia cuantización w4a16 y la compilación a RKNN para los chips RK1820 y RK1828.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de entrada a 504x504 píxeles.
- Comprensión de documentos image-text-to-text: el modelo recibe imagen y texto y genera texto.
- Pipeline declarado como image-text-to-text, con tag conversational, lo que indica soporte de interacción conversacional.
- Longitud de contexto de 4096 tokens para el componente de lenguaje.
- Ejecución en NPU Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Digitalización de documentos en dispositivos embebidos: el modelo puede extraer texto de imágenes de documentos directamente en un SoC con NPU RK1820 o RK1828, sin necesidad de enviar las imágenes a la nube, lo que resulta adecuado para escáneres, terminales de punto de venta o dispositivos de oficina.
- Procesamiento de formularios y recibos en el borde: con una ventana de 4096 tokens y entrada de 504x504 píxeles, el modelo puede transcribir tickets, facturas o formularios en un dispositivo local, reduciendo la latencia y los costes de conectividad.
- Lectura de matrículas o etiquetas en sistemas de control de acceso: la inferencia en NPU de bajo consumo permite integrar OCR en cámaras o terminales industriales con requisitos de tiempo real moderados.
- Automatización de archivo documental en hardware dedicado: el modelo puede alimentar pipelines de clasificación y extracción de texto en dispositivos con RK182X, donde no es viable ejecutar un LLM de gran tamaño.
- Asistencia a la accesibilidad en dispositivos locales: transcripción de texto presente en imágenes capturadas por cámara para su lectura en voz alta o su almacenamiento, ejecutándose íntegramente en el dispositivo.
- Prototipado de aplicaciones OCR con runtime RKNN: el repositorio incluye checksums SHA-256 y documentación de configuración, lo que facilita la verificación de integridad y el despliegue reproducible en entornos de desarrollo con chips RK1820/RK1828.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Chips soportados: Rockchip RK1820 y RK1828 (NPU).
- Runtime: RKNN Runtime v1.1.0, con driver y runtime coincidentes; el autor recomienda verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- VRAM estimada: no disponible. El repositorio ocupa 0,8 GB, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no aplica; el modelo está compilado para NPU Rockchip, no para GPU convencionales.
- Cabe en GPU consumer: no disponible; el formato RKNN no está pensado para GPU de consumo.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1820/RK1828. El repositorio incluye el tag gguf, pero no se documenta un flujo de despliegue con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| RK182X-OCR-PaddleOCR-VL (esta ficha) | No disponible | 4096 tokens | RKNN | Apache 2.0 | NPU RK1820/RK1828 |
| PaddlePaddle/PaddleOCR-VL (modelo base) | No disponible | No disponible | No disponible | Apache 2.0 (según repo derivado) | GPU/servidor |
| Otros OCR open source (p. ej. variantes de PaddleOCR) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de parámetros, contexto ni rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está restringido a los chips RK1820 y RK1828; no es ejecutable en GPU convencionales ni en CPU sin el runtime RKNN correspondiente.
- Es obligatorio usar el runtime y el driver RKNN en la versión v1.1.0 y verificar la versión en el dispositivo con `rknn-smi -v`; una discrepancia puede impedir la ejecución.
- Los archivos de una configuración deben usarse conjuntamente; mezclar ficheros de distintas configuraciones no está soportado.
- La cuantización w4a16 puede degradar la precisión del OCR respecto al modelo base en fp16, aunque no se publican métricas que lo cuantifiquen.
- La resolución de entrada está fijada en 504x504 píxeles; imágenes de mayor tamaño requerirán redimensionado o recorte, con la consiguiente pérdida de detalle en texto pequeño.
- La longitud de contexto de 4096 tokens limita la cantidad de texto que puede procesarse por invocación.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación del modelo base.
- La licencia Apache 2.0 del modelo base se mantiene, pero también aplican los términos de licencia del RKNN Toolkit y del RKNN Runtime; deben revisarse antes de un uso comercial.
- El repositorio incluye un fichero Notice con requisitos de uso y atribución que debe consultarse.
- No se documentan benchmarks ni métricas de rendimiento, por lo que no es posible evaluar su calidad frente a alternativas sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-OCR-PaddleOCR-VL
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL
- Documentación de configuración (inglés): PaddleOCR-VL-504x504-w4a16-8-4096-normal/README.md (dentro del repositorio)
- Documentación de configuración (chino): PaddleOCR-VL-504x504-w4a16-8-4096-normal/README_CN.md (dentro del repositorio)
- Licencia: LICENSE (raíz del repositorio)
- Aviso de atribución: Notice (raíz del repositorio)
