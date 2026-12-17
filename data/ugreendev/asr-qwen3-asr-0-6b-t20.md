# UGREENDEV/ASR-Qwen3-ASR-0.6B-T20

## Resumen

ASR-Qwen3-ASR-0.6B-T20 es una conversión a RKNN del modelo de reconocimiento automático de voz Qwen/Qwen3-ASR-0.6B, publicada por UGREENDEV. El objetivo no es ofrecer un modelo nuevo, sino empaquetar los pesos cuantizados del modelo base en un formato ejecutable sobre las NPU Rockchip de la familia RK182X (concretamente RK1820 y RK1828), de modo que el reconocimiento de voz pueda ejecutarse en dispositivos embebidos sin depender de GPU.

El repositorio se organiza en dos configuraciones (`Qwen3-ASR-0.6B-w4a16-8-offline` y `Qwen3-ASR-0.6B-w4a16-8-online`), ambas con cuantización w4a16 tanto en el encoder como en el bloque LLM y con 8 núcleos NPU asignados a cada componente. La conversión se realizó para RKNN Runtime v1.1.0.

Su relevancia actual es acotada pero práctica: permite llevar un ASR de 0,6B parámetros a hardware de bajo consumo con aceleración NPU, algo útil para integración en dispositivos de audio, grabadoras o terminales IoT donde no hay espacio para un despliegue en servidor. El repositorio ocupa 1,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base Qwen3-ASR-0.6B combina un encoder de audio y un bloque LLM, ambos convertidos a RKNN |
| Parametros totales | 0,6B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | w4a16 (encoder y LLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (se aplican además los términos de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (conversión desde GGUF/safetensors del modelo base; el repo incluye directorios con `config.json` y `SHA256SUMS`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Qwen3-ASR-0.6B en la información proporcionada. Por el nombre y la pipeline (`automatic-speech-recognition`) se trata de un modelo de reconocimiento de voz con un componente encoder de audio y un componente de lenguaje, ambos cuantizados a w4a16 en la conversión RKNN.

La aportación de este repositorio es la conversión y el empaquetado: los pesos se han transformado a formato RKNN para ejecutarse sobre NPU Rockchip RK1820 y RK1828, con 8 núcleos NPU por componente y dos variantes de configuración (offline y online). No se documenta en la información disponible si hubo entrenamiento adicional, ajuste fino o técnicas como RLHF/DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) a partir del modelo base Qwen3-ASR-0.6B.
- Ejecución acelerada por NPU en chips Rockchip RK1820 y RK1828.
- Dos modos de configuración: offline y online (según los directorios incluidos).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline `automatic-speech-recognition`.
- Soporte conversacional según los tags del repositorio (`conversational`).
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento en la información disponible.

## Casos de uso

- Transcripción en dispositivos embebidos: integración del modelo RKNN en equipos con NPU RK1820/RK1828 para transcribir audio localmente sin conexión a servidores, aprovechando la cuantización w4a16 para reducir el consumo de memoria.
- Grabadoras y terminales IoT: uso en grabadoras de voz o terminales de campo que necesitan ASR en el propio dispositivo, con la variante offline para escenarios sin red.
- Asistentes de voz locales: transcripción de comandos de voz en asistentes domésticos o industriales que corren sobre SoC Rockchip con NPU.
- Subtitulado y actas en tiempo casi real: procesamiento de audio de reuniones en un dispositivo dedicado, usando la variante online si se requiere conexión a servicios auxiliares.
- Pipelines de accesibilidad: transcripción de audio para personas con discapacidad auditiva en dispositivos de bajo coste con NPU integrada.
- Prototipado de ASR en hardware Rockchip: validación de flujos de despliegue RKNN con un modelo de 0,6B antes de escalar a modelos mayores o a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU: Rockchip RK1820 o RK1828 (obligatorio para ejecutar los pesos RKNN).
- Runtime: RKNN Runtime v1.1.0 con el driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v`.
- Núcleos NPU: 8 para el encoder y 8 para el LLM en ambas configuraciones.
- Tamaño del repositorio: 1,5 GB (incluye ambas configuraciones).
- VRAM: no aplica; el despliegue es sobre NPU, no sobre GPU.
- GPU recomendadas: no disponible (el formato RKNN no está pensado para GPU).
- Opciones de despliegue: RKNN Runtime sobre RK1820/RK1828; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASR-Qwen3-ASR-0.6B-T20 | 0,6B | No disponible | RKNN | Apache 2.0 | Hugging Face (UGREENDEV) |
| Qwen/Qwen3-ASR-0.6B | 0,6B | No disponible | No disponible en la información | No disponible en la información | Hugging Face (Qwen) |
| Otras variantes RKNN de ASR | No disponible | No disponible | RKNN | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de hardware Rockchip RK1820/RK1828 y de RKNN Runtime v1.1.0; no es ejecutable en GPU ni en CPU convencional.
- Es necesario usar conjuntamente todos los ficheros de un mismo directorio de configuración y verificar los checksums SHA-256 antes del despliegue.
- Los términos de licencia de RKNN Toolkit y RKNN Runtime se aplican además de la licencia Apache 2.0 del modelo base.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación en la información disponible.
- No se documentan benchmarks ni métricas de precisión (WER, etc.) para validar la calidad de la conversión.
- Al ser una conversión cuantizada (w4a16), es esperable cierta pérdida de precisión frente al modelo base, aunque no se cuantifica en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/ASR-Qwen3-ASR-0.6B-T20
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
