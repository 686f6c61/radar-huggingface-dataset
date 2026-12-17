# UGREENDEV/RK182X-LLM-Qwen2.5-3B-Instruct

## Resumen

RK182X-LLM-Qwen2.5-3B-Instruct es una conversión a formato RKNN del modelo Qwen2.5-3B-Instruct de Alibaba, publicada por UGREENDEV para su ejecución en los aceleradores NPU Rockchip RK1820 y RK1828. El repositorio no distribuye los pesos originales en safetensors ni GGUF, sino artefactos cuantizados en w4a16 (4 bits de peso, 16 bits de activación) empaquetados para el runtime RKNN v1.1.0, con una ventana de contexto configurada de 2048 tokens y caché KV en fp16.

El modelo base, Qwen2.5-3B-Instruct, es un transformer decoder-only de 3.090 millones de parámetros entrenado por Qwen (Alibaba) con soporte para generación de texto, razonamiento, código y matemáticas, además de tool calling y conversación multi-turno. La versión de UGREENDEV está pensada para despliegue en hardware embebido con NPU (edge AI), no para servidores GPU convencionales.

Su relevancia radica en que permite ejecutar un LLM de 3B parámetros en dispositivos con NPU Rockchip, un nicho poco cubierto por los formatos estándar (GGUF, safetensors). Sin embargo, el contexto queda limitado a 2K tokens y la licencia del modelo base es Qwen Research, con restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 3.090 millones (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (configuración RKNN); el modelo base soporta hasta 32.768 |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache en fp16 |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen2.5 soporta inglés, chino y otros idiomas |
| Licencia | Qwen Research License (no Apache 2.0) |
| Formato de pesos | RKNN (artefactos propietarios del runtime RKNN v1.1.0); no safetensors ni GGUF |
| Chips soportados | RK1820, RK1828 |
| Núcleos NPU | 8 |
| Runtime | RKNN v1.1.0 |
| Tamaño del repositorio | 2,6 GB |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del Qwen2.5-3B-Instruct original, que emplea una arquitectura transformer decoder-only con normalización RMSNorm, atención con query/key/value bias, RoPE y activación SwiGLU en las capas feed-forward. El modelo base fue entrenado por Qwen (Alibaba) sobre un corpus de más de 18 billones de tokens, con fases de preentrenamiento, ajuste supervisado (SFT) y optimización por preferencias (DPO), según la documentación pública de Qwen2.5.

La contribución de UGREENDEV no es el entrenamiento, sino la conversión y cuantización a RKNN: pesos en w4a16 para los 8 núcleos NPU de los chips RK1820 y RK1828, con caché KV en fp16 y una ventana de contexto de 2048 tokens. No se documentan innovaciones técnicas adicionales propias del autor (no hay decodificación especulativa, atención lineal ni cambios arquitectónicos). El repositorio incluye sumas SHA-256 para verificación de integridad y un aviso de licencia (Notice) que retiene la atribución del modelo original.

## Capacidades

- Generación de texto en inglés y chino principalmente (según el modelo base Qwen2.5).
- Razonamiento y resolución de problemas de matemáticas (el modelo base Qwen2.5-3B-Instruct tiene buen rendimiento en GSM8K).
- Generación y comprensión de código (Qwen2.5-Instruct está entrenado para tareas de programación).
- Soporte de tool calling / function calling heredado del modelo base.
- Conversación multi-turno con plantilla de chat instruct.
- Capacidades de agente y razonamiento multi-paso, limitadas por el contexto de 2048 tokens de esta conversión.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode) en esta versión.
- Ejecución en NPU Rockchip RK1820/RK1828 mediante el runtime RKNN v1.1.0.

## Casos de uso

- Asistentes conversacionales en dispositivos embebidos: el modelo puede gestionar diálogos multi-turno con hasta 2048 tokens de contexto, adecuado para asistentes de voz o texto en electrodomésticos, routers o equipos industriales con NPU Rockchip.
- Automatización de atención al cliente en local: despliegue en hardware edge sin conexión a la nube, gestionando consultas frecuentes con respuestas generadas en el dispositivo y sin coste de API.
- Generación de código asistida en entornos de desarrollo offline: el modelo base Qwen2.5-3B-Instruct soporta tool calling y puede integrarse en editores o asistentes locales para autocompletado y explicación de fragmentos.
- Clasificación y extracción de información en documentos: uso del modelo para resumir, etiquetar o extraer campos de textos cortos (hasta 2K tokens) en pipelines de procesamiento documental en edge.
- Razonamiento matemático en aplicaciones educativas: resolución de problemas aritméticos y explicación paso a paso en dispositivos de bajo consumo.
- Prototipado de agentes en hardware embebido: validación de flujos de tool calling y razonamiento multi-paso antes de migrar a modelos mayores en producción.
- Traducción y reescritura de textos cortos en inglés y chino: el modelo base tiene capacidades multilingües, aunque el contexto limitado a 2K restringe textos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de UGREENDEV no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos. Los benchmarks del modelo base Qwen2.5-3B-Instruct pueden consultarse en la documentación oficial de Qwen, pero no se reproducen aquí al no estar en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2,6 GB en disco; la inferencia en NPU requiere memoria del dispositivo RK1820/RK1828, no VRAM de GPU convencional. Con cuantización w4a16, los pesos ocupan aproximadamente 1,5-2 GB.
- GPU recomendadas: no aplica; el modelo está diseñado para NPU Rockchip RK1820 y RK1828.
- Cabe en consumer GPU: no es el objetivo; no hay soporte documentado para CUDA, ROCm ni Metal.
- Opciones de despliegue: runtime RKNN v1.1.0 con driver correspondiente; verificación con `rknn-smi -v`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-LLM-Qwen2.5-3B-Instruct (este) | 3B | 2048 | RKNN (w4a16) | Qwen Research | Hugging Face, 170 descargas |
| Qwen2.5-3B-Instruct (base) | 3B | 32.768 | safetensors | Qwen Research | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3B | 128K | safetensors, GGUF | Llama 3.2 Community | Hugging Face, ampliamente usado |
| Phi-3.5-mini-instruct | 3,8B | 128K | safetensors, GGUF | MIT | Hugging Face, ampliamente usado |

La principal diferencia frente a las alternativas es el formato RKNN y el soporte NPU Rockchip, a cambio de un contexto mucho menor (2K frente a 32K-128K) y de una licencia restrictiva (Qwen Research). Para despliegue en GPU o CPU convencional, el modelo base Qwen2.5-3B-Instruct o Llama 3.2 3B son opciones más versátiles.

## Limitaciones y advertencias

- Contexto limitado a 2048 tokens en esta conversión, muy inferior a los 32.768 del modelo base; no apto para documentos largos ni conversaciones extensas.
- Licencia Qwen Research: no es Apache 2.0; restringe el uso comercial. Revisar el archivo LICENSE y Notice antes de desplegar en producción.
- Solo funciona en chips RK1820 y RK1828 con runtime RKNN v1.1.0; no es portable a GPU, CPU ni otros aceleradores sin reconversión.
- Riesgo de alucinación inherente a modelos de 3B parámetros; no recomendado para tareas críticas sin verificación humana.
- Sesgos conocidos del modelo base Qwen2.5 (sesgos de género, culturales y de idioma) no documentados específicamente en esta conversión.
- Idiomas soportados no especificados en la model card; el modelo base está optimizado para inglés y chino, con soporte limitado en otros idiomas.
- La cuantización w4a16 puede degradar la precisión respecto al modelo original en tareas de razonamiento complejo y matemáticas.
- No hay benchmarks publicados para esta conversión; el rendimiento real en NPU no está verificado públicamente.
- El repositorio tiene pocas descargas (170) y 0 likes, lo que sugiere poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-Qwen2.5-3B-Instruct
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Documentación de Qwen2.5 (blog oficial): no disponible en la información proporcionada
- RKNN Toolkit / Runtime (Rockchip): no disponible en la información proporcionada
- Licencia Qwen Research: incluida en el archivo LICENSE del repositorio
