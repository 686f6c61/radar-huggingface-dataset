# UGREENDEV/RK182X-VLM-LFM2.5-VL-3B

## Resumen

RK182X-VLM-LFM2.5-VL-3B es una conversión a formato RKNN del modelo visión-lenguaje LiquidAI/LFM2.5-VL-3B, publicada por UGREENDEV para su despliegue sobre los SoC Rockchip RK1820 y RK1828. El repositorio empaqueta el modelo cuantizado en pesos w4a16 (4 bits para pesos, 16 bits para activaciones) tanto para la torre de visión como para el LLM, con una resolución de entrada de 512x512 y una ventana de contexto de 16.384 tokens con KVCache en fp16.

El modelo resuelve la necesidad de ejecutar un VLM de 3.000 millones de parámetros en hardware embebido con NPU, sin depender de GPU ni de servicios en la nube: la conversión a RKNN permite inferencia local sobre aceleradores Rockchip con 8 núcleos NPU asignados a visión y 8 al LLM. Es relevante para proyectos de edge computing, robótica, cámaras inteligentes y dispositivos IoT que requieren comprensión de imagen y texto en local.

La ficha se basa en la información del repositorio de Hugging Face y de la model card; los datos no publicados se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-VL-3B; conversión RKNN para NPU Rockchip) |
| Parámetros totales | 3B (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 16.384 tokens (16k) para el LLM |
| Tipos de cuantización | w4a16 (visión y LLM); KVCache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | other (LFM Open License v1.0 del modelo fuente) |
| Formato de pesos | RKNN (runtime v1.1.0); el repo también incluye tag gguf |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura interna, datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El repositorio es una conversión cuantizada del modelo LiquidAI/LFM2.5-VL-3B a RKNN, con cuantización w4a16 aplicada a la torre de visión y al LLM, resolución de visión 512x512 y 8 núcleos NPU por componente (visión y LLM).

La innovación destacable de esta publicación es la propia conversión: empaquetado para RKNN Runtime v1.1.0 con verificación SHA-256 de los ficheros, configuración específica para los chips RK1820 y RK1828, y KVCache en fp16 para mantener precisión en la atención. El repositorio incluye LICENSE, Notice con atribución y requisitos de uso, config.json y SHA256SUMS.

## Capacidades

- Generación de texto a partir de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes en resolución 512x512.
- Conversación multi-turno (tag conversational).
- Ventana de contexto de 16.384 tokens para el LLM.
- Inferencia local sobre NPU Rockchip RK1820 y RK1828.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, visión de vídeo, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Cámaras inteligentes en edge: el modelo puede describir escenas o detectar objetos sobre imágenes de 512x512 directamente en la NPU del dispositivo, sin enviar datos a la nube, gracias a la conversión RKNN y a los 8 núcleos NPU dedicados a visión.
- Asistentes de accesibilidad en dispositivos embebidos: un dispositivo con RK1820/RK1828 puede leer texto de imágenes o describir el entorno a un usuario mediante diálogo multi-turno con contexto de 16k tokens.
- Inspección visual en línea de producción: integración en sistemas de control de calidad que capturan imágenes y piden al modelo una descripción o clasificación textual en local, reduciendo latencia y dependencia de red.
- Robótica y drones: comprensión de escenas en tiempo real para planificación de bajo nivel, aprovechando la inferencia local y la cuantización w4a16 para reducir el consumo energético.
- Documentación automática de inventario: extracción de descripciones textuales de fotografías de productos en dispositivos de almacén con NPU Rockchip.
- Kioscos interactivos y señalización: atención a usuarios que muestran imágenes o documentos, con conversaciones multi-turno de hasta 16k tokens de contexto.
- Prototipado de aplicaciones VLM en hardware Rockchip: el repositorio ofrece ficheros verificados con SHA-256 y configuraciones listas para desplegar en RK1820/RK1828.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chips Rockchip RK1820 y RK1828 con NPU.
- NPU: 8 núcleos para visión y 8 núcleos para el LLM.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar versión en el dispositivo con `rknn-smi -v`.
- VRAM/RAM estimada: no disponible; el repositorio ocupa 2,5 GB en total y los pesos están cuantizados a w4a16.
- No está pensado para GPU consumer (RTX 4090, etc.) ni para despliegue con vLLM, llama.cpp, Ollama o TGI: el formato es RKNN y requiere el runtime de Rockchip.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-VLM-LFM2.5-VL-3B (este) | 3B | 16k | RKNN (w4a16) | other (LFM Open License v1.0) | Hugging Face, para RK1820/RK1828 |
| LiquidAI/LFM2.5-VL-3B (modelo base) | 3B | no disponible | safetensors (original) | LFM Open License v1.0 | Hugging Face |
| Otros VLM de 3B en edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único comparable directo documentado es el modelo base LiquidAI/LFM2.5-VL-3B, del que esta publicación es una conversión cuantizada.

## Limitaciones y advertencias

- Solo funciona en chips RK1820 y RK1828 con RKNN Runtime v1.1.0 y driver compatible; no es portable a GPU ni a otros aceleradores sin reconversión.
- La resolución de visión está fijada en 512x512, lo que limita la lectura de detalles finos en imágenes de alta resolución.
- La cuantización w4a16 puede degradar la precisión respecto al modelo base en tareas sensibles.
- Licencia "other" sujeta a LFM Open License v1.0 del modelo fuente, además de las condiciones de RKNN Toolkit y RKNN Runtime; revisar LICENSE y Notice antes de uso comercial.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- No se documentan capacidades de tool calling ni de agentes.
- Riesgo de alucinación inherente a los VLM; no hay evaluación publicada en este repositorio.
- Los ficheros deben usarse conjuntamente desde el directorio de configuración seleccionado y verificarse con SHA-256 antes del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VLM-LFM2.5-VL-3B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Documentación de configuración (incluida en el repo): LFM2.5-VL-3B-512x512-w4a16-8-16384/README.md
- Licencia y atribución (incluidas en el repo): LICENSE, Notice
