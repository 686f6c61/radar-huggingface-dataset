# UGREENDEV/RK182X-VLM-Qwen3.5-2B

## Resumen

RK182X-VLM-Qwen3.5-2B es una conversión a formato RKNN de un modelo de visión y lenguaje (VLM) derivado de Qwen/Qwen3.5-2B, publicada por UGREENDEV. No es un modelo entrenado desde cero, sino una cuantización y adaptación del modelo base de Qwen para ejecutarse sobre el acelerador NPU RK1828 de Rockchip, con runtime RKNN v1.1.0.

El repositorio agrupa dos configuraciones de despliegue con resolución de visión fija de 384x384, cuantización w4a16 tanto en la torre de visión como en el LLM y 8 núcleos NPU asignados a cada componente. La diferencia entre ambas configuraciones está en la longitud de contexto del LLM y en el tipo de KVCache: una ofrece 132608 tokens (129,5k) con KVCache int4 y la otra 64000 tokens (62,5k) con KVCache fp16.

Su relevancia radica en que permite llevar un VLM conversacional de 2B parámetros a hardware embebido con NPU dedicada, algo poco habitual en el ecosistema open source, donde la mayoría de conversiones GGUF/ONNX se orientan a GPU o CPU. La licencia del modelo base es Apache 2.0, aunque el uso del toolkit y runtime RKNN añade sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B, VLM image-text-to-text) |
| Parametros totales | no disponible (el nombre del modelo indica 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 132608 tokens (config. kv-int4) / 64000 tokens (config. fp16) |
| Tipos de cuantizacion | w4a16 (visión y LLM); KVCache int4 o fp16 según configuración |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (modelo base); se aplican además los términos de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0); el repo también incluye tags gguf |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen/Qwen3.5-2B ni sus datos de entrenamiento, número de tokens, composición del dataset o métodos de alineación (RLHF/DPO). Lo que sí se detalla es la adaptación para el acelerador RK1828: el modelo se divide en torre de visión y LLM, cada uno cuantizado a w4a16 y ejecutado en 8 núcleos NPU. La entrada de imagen se procesa a 384x384 píxeles.

Las dos configuraciones publicadas difieren en la gestión de memoria del contexto: la variante `Qwen3.5-2B-384x384-w4a16-8-132608-kv-int4` comprime el KVCache a int4 para alcanzar 132608 tokens de contexto, mientras que `Qwen3.5-2B-384x384-w4a16-8-64000` mantiene el KVCache en fp16 y limita el contexto a 64000 tokens. El repositorio incluye `config.json` con el manifiesto de ficheros y `SHA256SUMS` para verificación de integridad antes del despliegue.

## Capacidades

- Generación de texto e interacción imagen-texto (pipeline `image-text-to-text`).
- Conversación multi-turno (tag `conversational`).
- Procesamiento de imágenes a resolución 384x384 como entrada de visión.
- Contexto largo: hasta 132608 tokens en la configuración con KVCache int4.
- Compatibilidad con endpoints (`endpoints_compatible` según los tags del repositorio).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código ni audio.

## Casos de uso

- Asistente visual en dispositivos embebidos: el modelo puede ejecutarse en hardware con NPU RK1828 para responder preguntas sobre imágenes capturadas por cámara, con contexto de hasta 129,5k tokens para mantener historial de conversación largo en el dispositivo.
- Inspección visual en automatización industrial: con entrada de 384x384 y cuantización w4a16, es adecuado para clasificación y descripción de imágenes en entornos de borde donde no hay GPU disponible.
- Atención al cliente con soporte de imágenes: el pipeline image-text-to-text permite gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos, usando la configuración de KVCache int4 para sesiones largas.
- Asistente de accesibilidad en dispositivos de consumo: descripción de imágenes para usuarios con discapacidad visual en hardware de bajo consumo con NPU integrada.
- Análisis de documentos escaneados en el borde: extracción de información de imágenes de baja resolución (384x384) en flujos de digitalización sin conexión a la nube.
- Prototipado de VLM en hardware Rockchip: el repositorio sirve como referencia para desarrolladores que quieran desplegar Qwen3.5-2B cuantizado en RK1828, con dos configuraciones de compromiso entre contexto y precisión del KVCache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chip RK1828 con NPU, runtime RKNN v1.1.0 y driver correspondiente. Verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- VRAM/GPU: no aplica; el modelo está convertido para NPU RK1828, no para GPU convencional.
- Tamaño del repositorio: 2,6 GB en total, incluyendo ambas configuraciones.
- Núcleos NPU: 8 para visión y 8 para LLM en ambas configuraciones.
- Despliegue: mediante RKNN Runtime v1.1.0; descarga con `hf download UGREENDEV/VLM-Qwen3.5-2B-T20 --revision v1.1.0` o `snapshot_download` seleccionando la configuración deseada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| RK182X-VLM-Qwen3.5-2B (este) | 2B (según nombre) | 132608 / 64000 tokens | RKNN | apache-2.0 + términos RKNN | NPU RK1828 |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | no disponible | safetensors (presumible) | apache-2.0 | GPU/CPU |
| Otras conversiones RKNN de VLMs | no disponible | no disponible | RKNN | variable | NPU RK1828 |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está soportado en el chip RK1828; no es ejecutable en GPU ni CPU convencionales sin reconversión.
- Requiere la versión exacta de RKNN Runtime (v1.1.0) y driver compatible; mezclar ficheros de distintas configuraciones puede provocar fallos.
- La resolución de visión está fijada en 384x384, lo que limita el detalle en imágenes de alta resolución.
- La cuantización w4a16 y el KVCache int4 (en la configuración de contexto largo) introducen pérdida de precisión frente al modelo base en fp16/bf16.
- Riesgo de alucinación inherente a modelos de 2B parámetros; no se han publicado evaluaciones que lo cuantifiquen.
- Idiomas soportados no documentados en la información disponible.
- Licencia Apache 2.0 para el modelo base, pero el uso de RKNN Toolkit y RKNN Runtime añade términos adicionales que deben revisarse antes de uso comercial.
- Verificar la integridad de los ficheros con `sha256sum -c SHA256SUMS` antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VLM-Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Documentación de configuración (inglés): README.md dentro de cada directorio de configuración del repositorio
- Documentación de configuración (chino): README_CN.md dentro de cada directorio de configuración del repositorio
