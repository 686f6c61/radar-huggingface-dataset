# UGREENDEV/RK182X-LLM-glm-edge-1.5b-chat

## Resumen

RK182X-LLM-glm-edge-1.5b-chat es una conversión y cuantización a formato RKNN del modelo THUDM/glm-edge-1.5b-chat, publicada por UGREENDEV para su ejecución en los aceleradores NPU RK1820 y RK1828 de Rockchip. El repositorio no contiene pesos en safetensors ni GGUF estándar, sino artefactos propietarios del RKNN Toolkit con cuantización w4a16 (pesos de 4 bits, activaciones de 16 bits) y 8 núcleos NPU asignados.

El modelo conserva las capacidades conversacionales del GLM-Edge 1.5B original, con una ventana de contexto de 8192 tokens y caché KV en fp16. Está pensado para despliegue en dispositivos edge con NPU Rockchip, no para servidores GPU convencionales, lo que lo hace relevante para integración de asistentes locales en hardware embebido.

El repositorio ocupa 1,2 GB, tiene 119 descargas y 0 likes, y se distribuye bajo la licencia GLM-Edge (no Apache 2.0), con la versión de runtime RKNN v1.1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (GLM-Edge, base THUDM/glm-edge-1.5b-chat) |
| Parametros totales | 1.5B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | GLM-Edge License (no Apache 2.0) |
| Formato de pesos | RKNN (propietario de Rockchip), no safetensors ni GGUF |
| Runtime | RKNN Runtime v1.1.0 |
| Chips soportados | RK1820, RK1828 |
| Nucleos NPU | 8 |
| KVCache | fp16 |
| Tamano del repo | 1.2 GB |

## Arquitectura y entrenamiento

El modelo es una derivación cuantizada del GLM-Edge 1.5B de Zhipu AI / THUDM, una familia de transformers ligeros orientados a dispositivos edge. La conversión a RKNN aplica cuantización w4a16 sobre los pesos y mantiene las activaciones y la caché KV en fp16, lo que reduce la huella de memoria a costa de una posible pérdida de precisión en la generación.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable de esta ficha es la propia conversión a RKNN con 8 núcleos NPU y soporte de contexto de 8192 tokens, que permite ejecutar un LLM de 1.5B en hardware Rockchip RK1820/RK1828.

## Capacidades

- Generación de texto conversacional en formato chat.
- Razonamiento y respuesta a instrucciones (heredado del modelo base GLM-Edge 1.5B-chat).
- Soporte de contexto de hasta 8192 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en dispositivos embebidos con NPU Rockchip RK1820/RK1828: el modelo puede gestionar diálogos multi-turno con hasta 8192 tokens de contexto, adecuado para interfaces de voz o texto en hardware con recursos limitados.
- Automatización de atención al cliente en equipos locales: la ventana de 8k tokens permite mantener el historial de una conversación sin salir del dispositivo, evitando enviar datos a la nube.
- Generación de texto en aplicaciones de electrónica de consumo (electrodomésticos, routers, cámaras): el formato RKNN y la cuantización w4a16 reducen el consumo de memoria y permiten ejecución en NPU dedicada.
- Procesamiento de documentos cortos en edge: resúmenes, extracción de información y clasificación de texto con contexto de hasta 8k tokens en dispositivos sin GPU.
- Prototipado de asistentes locales para investigación en IA edge: permite evaluar el comportamiento del GLM-Edge 1.5B en NPU Rockchip antes de escalar a modelos mayores.
- Integración en pipelines de voz a texto + LLM en dispositivos IoT: el modelo actúa como capa de razonamiento sobre transcripciones generadas localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la información proporcionada; el repo ocupa 1,2 GB y la cuantización w4a16 reduce la huella respecto al modelo fp16 original.
- GPU recomendadas: no aplica; el modelo está diseñado para NPU Rockchip RK1820 y RK1828.
- Compatibilidad con GPU consumer: no disponible; el formato RKNN no es ejecutable en GPUs NVIDIA/AMD convencionales.
- Opciones de despliegue: RKNN Runtime v1.1.0 con driver y toolkit de Rockchip; requiere verificar la versión del dispositivo con `rknn-smi -v`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisitos adicionales: usar los ficheros de la configuración `glm-edge-1.5b-chat-w4a16-8-8192` de forma conjunta, con la plantilla de chat y el demo de inferencia correspondientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-LLM-glm-edge-1.5b-chat (este) | 1.5B | 8192 | RKNN (w4a16) | GLM-Edge | Hugging Face (UGREENDEV) |
| THUDM/glm-edge-1.5b-chat (base) | 1.5B | no disponible | safetensors | GLM-Edge | Hugging Face |
| Otros LLM edge 1.5B (p. ej. Qwen2.5-1.5B) | 1.5B | variable | safetensors/GGUF | variable | Hugging Face |

El modelo base THUDM/glm-edge-1.5b-chat es la alternativa directa si se dispone de GPU o CPU convencional; esta versión RKNN solo es útil en hardware Rockchip RK1820/RK1828. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Licencia GLM-Edge, no Apache 2.0: es necesario revisar los términos del fichero LICENSE y Notice antes de uso comercial.
- El formato RKNN es propietario y solo funciona en chips RK1820 y RK1828; no es portable a GPUs ni a otros aceleradores.
- Requiere RKNN Runtime v1.1.0 y driver compatible; una versión incorrecta puede impedir la ejecución.
- La cuantización w4a16 puede degradar la calidad de generación respecto al modelo base en fp16.
- Riesgo de alucinación inherente a un modelo de 1.5B; no se han publicado evaluaciones específicas de esta conversión.
- Idiomas soportados no disponibles en la información proporcionada; verificar antes de desplegar en producción multilingüe.
- No se han publicado benchmarks ni datos de latencia/throughput para esta conversión.
- El repositorio tiene muy pocas descargas (119) y 0 likes, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-glm-edge-1.5b-chat
- Modelo base: https://huggingface.co/THUDM/glm-edge-1.5b-chat
- Repositorio alternativo citado en la model card: https://huggingface.co/UGREENDEV/LLM-glm-edge-1.5b-chat-T20
