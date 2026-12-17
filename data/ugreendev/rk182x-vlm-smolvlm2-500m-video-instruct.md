# UGREENDEV/RK182X-VLM-SmolVLM2-500M-Video-Instruct

## Resumen

RK182X-VLM-SmolVLM2-500M-Video-Instruct es una conversión a formato RKNN del modelo SmolVLM2-500M-Video-Instruct de HuggingFaceTB, publicada por UGREENDEV para su ejecución sobre los SoC Rockchip RK1820 y RK1828. El modelo original es un VLM (vision-language model) ligero de aproximadamente 500 millones de parámetros, orientado a tareas de imagen-texto y vídeo-texto, con capacidad de procesar secuencias de vídeo además de imágenes estáticas.

La relevancia de esta ficha radica en que no se distribuye el modelo en formato estándar (safetensors o GGUF para GPU), sino como artefacto cuantizado y compilado para la NPU integrada en los chips RK182X. Esto lo convierte en una opción para despliegue en dispositivos embebidos y edge computing, no para servidores con GPU convencionales. La cuantización aplicada es w4a16 (pesos en 4 bits, activaciones en 16 bits) tanto en el encoder de visión como en el LLM, con una resolución de visión de 512x512 y una longitud de contexto de 8192 tokens.

El repositorio ocupa 0.4 GB, tiene licencia Apache 2.0 heredada del modelo base y se publica bajo el identificador de modelo VLM-SmolVLM2-500M-Video-Instruct-T20, con runtime RKNN v1.1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (encoder de visión + LLM transformer), conversión RKNN del modelo SmolVLM2-500M-Video-Instruct |
| Parametros totales | Aproximadamente 500M (según el nombre del modelo base; no se detalla desglose en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (LLM) |
| Tipos de cuantizacion | w4a16 (visión y LLM); KVCache en fp16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0), con configuración 512x512-w4a16-8-8192 |

## Arquitectura y entrenamiento

El modelo base SmolVLM2-500M-Video-Instruct es un vision-language model de la familia SmolVLM2 de HuggingFaceTB, diseñado para procesar imágenes y vídeo y generar texto descriptivo o conversacional. La arquitectura combina un encoder de visión con un LLM de pequeño tamaño (aproximadamente 500M de parámetros en total). La versión distribuida en este repositorio no es el modelo original entrenado, sino una conversión y cuantización realizada con el toolkit RKNN de Rockchip para ejecutarse en la NPU de los chips RK1820 y RK1828.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta release es la cuantización w4a16 con 8 núcleos NPU asignados tanto a visión como a LLM, y una KVCache en fp16 que permite mantener 8192 tokens de contexto en un dispositivo embebido. La resolución de visión se fija en 512x512.

## Capacidades

- Generación de texto a partir de imágenes (image-text-to-text) y de vídeo (video instruct).
- Comprensión visual de escenas, objetos y contenido de fotogramas.
- Procesamiento de secuencias de vídeo como entrada multimodal.
- Conversación multi-turno (etiqueta conversational en el repositorio).
- Longitud de contexto de 8192 tokens para el LLM, adecuada para descripciones extensas o diálogos con historial.
- Ejecución en NPU de chips Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inspección visual en dispositivos embebidos: el modelo puede analizar imágenes capturadas por una cámara conectada a un SoC RK1820/RK1828 y generar descripciones o respuestas en lenguaje natural, aprovechando la cuantización w4a16 para caber en la NPU del chip.
- Videovigilancia y análisis de fotogramas: al ser un modelo Video-Instruct, puede procesar secuencias de vídeo para resumir eventos o detectar contenido relevante en un dispositivo edge sin necesidad de enviar el vídeo a la nube.
- Asistencia a personas con discapacidad visual en dispositivos portátiles: integrado en un wearable o dispositivo con cámara y SoC Rockchip, el modelo describe el entorno en tiempo real con un contexto de hasta 8192 tokens para mantener conversaciones.
- Automatización de inventario o control de calidad en fábrica: el modelo puede clasificar y describir piezas o productos a partir de imágenes capturadas en la línea de producción, ejecutándose localmente en el chip RK182X.
- Documentación automática de imágenes en aplicaciones de campo: en escenarios sin conectividad, el modelo genera descripciones o metadatos de imágenes capturadas por el dispositivo, con la ventaja de no requerir GPU dedicada.
- Prototipado de asistentes multimodales en edge: desarrolladores que trabajan con placas Rockchip pueden usar este artefacto RKNN para validar flujos de conversación imagen-texto antes de escalar a modelos mayores.
- Análisis de vídeo en robots o drones con SoC RK182X: el modelo puede interpretar el flujo de cámara para tareas de navegación asistida o reconocimiento de escenas, con la restricción de la resolución 512x512 y el contexto de 8192 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chips Rockchip RK1820 y RK1828 con NPU; no está pensado para GPU convencionales (A100, H100, RTX 4090) ni para ejecución en CPU con llama.cpp o vLLM.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; se recomienda verificar la versión del dispositivo con `rknn-smi -v` antes de ejecutar.
- VRAM/RAM estimada: no disponible en la información proporcionada; el repositorio ocupa 0.4 GB y la cuantización w4a16 reduce el peso del modelo, pero no se detalla el consumo en el chip.
- Núcleos NPU: 8 para visión y 8 para LLM según la configuración 512x512-w4a16-8-8192.
- Opciones de despliegue: RKNN Runtime sobre RK1820/RK1828; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| RK182X-VLM-SmolVLM2-500M-Video-Instruct (este) | ~500M | 8192 tokens | Apache 2.0 | RKNN (NPU Rockchip RK1820/RK1828) |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | ~500M | No disponible en esta ficha | Apache 2.0 | Safetensors / transformers (GPU/CPU) |
| SmolVLM2-2.2B-Video-Instruct | ~2.2B | No disponible en esta ficha | Apache 2.0 | Safetensors / transformers |

La comparativa principal es con el modelo base original: este repositorio es una versión cuantizada y compilada para NPU, por lo que no compite en rendimiento bruto con el modelo en GPU, sino en eficiencia y despliegue en edge. No se dispone de datos de benchmarks para comparar numéricamente.

## Limitaciones y advertencias

- Solo es ejecutable en chips Rockchip RK1820 y RK1828 con RKNN Runtime v1.1.0; no es compatible con GPU convencionales ni con runtimes estándar como vLLM o llama.cpp.
- La cuantización w4a16 puede degradar la precisión respecto al modelo base en tareas de percepción visual fina.
- La resolución de visión está fijada en 512x512, lo que limita la lectura de detalles pequeños en imágenes.
- El contexto máximo es de 8192 tokens; conversaciones o vídeos más largos requerirán truncamiento o resumen.
- Riesgo de alucinación inherente a modelos de 500M de parámetros: la capacidad de razonamiento y la fidelidad factual son limitadas en comparación con modelos mayores.
- No se documentan idiomas soportados; no se puede asumir un buen rendimiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse también los términos de licencia del RKNN Toolkit y RKNN Runtime, y las notas de atribución del archivo Notice.
- Es necesario verificar los checksums SHA-256 antes del despliegue y usar conjuntamente los archivos de la configuración seleccionada.
- No se dispone de información sobre sesgos conocidos del modelo base en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VLM-SmolVLM2-500M-Video-Instruct
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Documentación de configuración en el repositorio: directorio `SmolVLM2-500M-Video-Instruct-512x512-w4a16-8-8192/README.md` y `README_CN.md`
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
