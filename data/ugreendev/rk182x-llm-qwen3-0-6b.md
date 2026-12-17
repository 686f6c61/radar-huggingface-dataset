# UGREENDEV/RK182X-LLM-Qwen3-0.6B

## Resumen

RK182X-LLM-Qwen3-0.6B es una conversión a formato RKNN del modelo Qwen/Qwen3-0.6B, publicada por UGREENDEV para su despliegue en el chip NPU RK1828 de Rockchip. El repositorio no contiene pesos en safetensors ni GGUF convencionales, sino artefactos RKNN cuantizados en w4a16 (pesos de 4 bits, activaciones de 16 bits) optimizados para ejecutarse en la NPU de 8 núcleos del RK1828 mediante RKNN Runtime v1.1.0.

El modelo hereda la arquitectura y capacidades de Qwen3-0.6B, un transformer de 0,6 mil millones de parámetros con soporte para razonamiento (etiquetas think) y generación de texto multilingüe. Su relevancia radica en que permite ejecutar un LLM de forma local en hardware embebido de bajo consumo, con dos configuraciones de contexto: 37.376 tokens con KVCache en fp16 y 82.432 tokens con KVCache en int4.

El repositorio ocupa 0,8 GB e incluye dos directorios de configuración, documentación en inglés y chino, ficheros config.json y sumas SHA-256 para verificación de integridad. La licencia del modelo base es Apache 2.0, aunque el uso de RKNN Toolkit y RKNN Runtime añade sus propios términos de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B, modelo base) |
| Parametros totales | 0,6 mil millones (heredados de Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 37.376 tokens (KVCache fp16) o 82.432 tokens (KVCache int4) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache fp16 o int4 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (modelo base); licencia de RKNN Toolkit y Runtime tambien aplica |
| Formato de pesos | RKNN (artefactos para NPU RK1828), no safetensors ni GGUF |
| Runtime | RKNN Runtime v1.1.0 |
| Chips soportados | RK1828 (8 nucleos NPU) |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización y conversión del Qwen/Qwen3-0.6B original a formato RKNN. La arquitectura subyacente es la de Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros. El proceso de conversión aplica cuantización w4a16: pesos en 4 bits y activaciones en 16 bits, ejecutándose sobre los 8 núcleos NPU del chip RK1828.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La conversión a RKNN no implica reentrenamiento: se trata de una transformación de formato y cuantización del modelo original. La innovación técnica destacable es la doble configuración de KVCache: una versión con KVCache en fp16 que soporta 37.376 tokens de contexto y otra con KVCache en int4 que amplía el contexto hasta 82.432 tokens a costa de mayor compresión de la caché.

## Capacidades

- Generación de texto en formato conversacional (pipeline text-generation, tag conversational).
- Razonamiento con modo de pensamiento (etiquetas think heredadas de Qwen3).
- Generación de código y matemáticas (capacidades heredadas de Qwen3-0.6B).
- Soporte multilingüe (heredado del modelo base; los idiomas concretos no están listados en la información proporcionada).
- Ejecución local en NPU RK1828 con RKNN Runtime v1.1.0.
- Dos perfiles de contexto: 36,5k tokens con KVCache fp16 y 80,5k tokens con KVCache int4.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistentes conversacionales en dispositivos embebidos: el modelo puede gestionar conversaciones multi-turno en hardware RK1828 de bajo consumo, con hasta 37.376 tokens de contexto en la configuración fp16, adecuado para dispositivos IoT o electrodomésticos inteligentes con interfaz de voz o texto.
- Procesamiento de documentos largos en el borde: la configuración con KVCache int4 y 82.432 tokens permite resumir o extraer información de documentos extensos sin enviar datos a la nube, útil en escenarios de privacidad.
- Automatización de atención al cliente local: con 36,5k tokens de contexto, el modelo puede mantener el historial de conversación y la base de conocimiento en el propio dispositivo.
- Generación de código asistida en entornos embebidos: las capacidades de Qwen3-0.6B permiten autocompletado y generación de fragmentos de código en herramientas de desarrollo locales.
- Clasificación y extracción de información estructurada: el modelo puede procesar texto y devolver respuestas en formato JSON para pipelines de datos en el borde.
- Prototipado de agentes con razonamiento: el modo de pensamiento (etiquetas think) permite cadenas de razonamiento multi-paso en aplicaciones de planificación sencilla.
- Evaluación de modelos en NPU: el repositorio sirve como referencia para desarrolladores que quieran medir el rendimiento de Qwen3-0.6B cuantizado en RK1828 antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: chip NPU RK1828 de Rockchip, con 8 núcleos NPU.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar versión en el dispositivo con `rknn-smi -v`.
- VRAM estimada: no disponible en la información proporcionada; el modelo está diseñado para ejecutarse en la memoria del NPU RK1828, no en GPU convencional.
- GPU recomendadas: no aplica; el formato RKNN es específico para NPU RK1828 y no se ejecuta en GPU NVIDIA/AMD.
- Cabe en consumer GPU: no, el formato RKNN no es compatible con GPUs de consumo.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Verificación de integridad: ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuración antes del despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| RK182X-LLM-Qwen3-0.6B (este) | 0,6B | 37.376 / 82.432 tokens | RKNN w4a16 | Apache 2.0 | NPU RK1828 |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible en la informacion | Safetensors | Apache 2.0 | GPU / CPU |
| Otros modelos RKNN de 0,6B | No disponible | No disponible | RKNN | No disponible | NPU RK1828 |

La comparativa con alternativas concretas de la misma categoría (modelos RKNN para RK1828) no está disponible en la información proporcionada. Frente al Qwen3-0.6B original, la diferencia principal es el formato de despliegue: RKNN w4a16 para NPU frente a safetensors para GPU/CPU, con la doble configuración de KVCache como añadido específico de esta conversión.

## Limitaciones y advertencias

- El modelo solo se ejecuta en el chip RK1828 con RKNN Runtime v1.1.0; no es portable a GPU, CPU ni otros aceleradores sin reconversión.
- Es obligatorio usar el runtime y el driver correspondientes; una versión incorrecta provoca fallos de ejecución.
- Los ficheros de un directorio de configuración deben usarse conjuntamente; mezclar ficheros de distintas configuraciones no está soportado.
- La cuantización w4a16 puede degradar la precisión respecto al modelo base en tareas sensibles.
- La configuración con KVCache int4 (82.432 tokens) introduce mayor compresión de la caché, con posible pérdida de calidad en contextos muy largos.
- Al ser un modelo de 0,6B parámetros, el riesgo de alucinación es relevante en tareas de conocimiento factual; se recomienda validación en producción.
- Los sesgos conocidos del modelo base Qwen3-0.6B no están documentados en la información proporcionada.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero los términos de licencia de RKNN Toolkit y RKNN Runtime también aplican y deben revisarse.
- Los idiomas soportados no están listados en la información proporcionada; conviene verificar el rendimiento en castellano antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-Qwen3-0.6B
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Documentación de configuración (inglés): `Qwen3-0.6B-w4a16-8-37376/README.md` y `Qwen3-0.6B-w4a16-8-82432-kv-int4/README.md` dentro del repositorio
- Documentación de configuración (chino): `Qwen3-0.6B-w4a16-8-37376/README_CN.md` y `Qwen3-0.6B-w4a16-8-82432-kv-int4/README_CN.md` dentro del repositorio
- Descarga: `hf download UGREENDEV/LLM-Qwen3-0.6B-T20 --revision v1.1.0 --local-dir ./LLM-Qwen3-0.6B-T20`
