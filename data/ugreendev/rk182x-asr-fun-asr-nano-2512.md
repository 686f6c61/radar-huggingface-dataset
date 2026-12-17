# UGREENDEV/RK182X-ASR-Fun-ASR-Nano-2512

## Resumen

RK182X-ASR-Fun-ASR-Nano-2512 es una conversión a formato RKNN del modelo de reconocimiento automático de voz Fun-ASR-Nano-2512, desarrollado originalmente por FunAudioLLM y adaptado por UGREENDEV para su ejecución sobre los aceleradores NPU Rockchip RK1820 y RK1828. El repositorio distribuye los pesos cuantizados y la configuración necesaria para desplegar ASR en dispositivos de borde con hardware Rockchip, en lugar de en GPU o CPU genéricas.

La arquitectura subyacente es un modelo ASR de tipo encoder-decoder: un encoder de audio en fp16 y un decodificador LLM cuantizado en w4a16 (pesos de 4 bits, activaciones de 16 bits), con una longitud de contexto de 2048 tokens y caché KV en fp16. El paquete está etiquetado como compatible con RKNN Runtime v1.1.0 y se distribuye bajo licencia Apache 2.0, heredada del modelo original.

Su relevancia radica en que permite transcribir voz localmente en placas Rockchip RK1820/RK1828 sin depender de la nube, con un consumo de memoria reducido gracias a la cuantización w4a16 y al reparto de la carga entre 8 núcleos NPU para el encoder y 8 para el LLM. El tamaño total del repositorio es de 1,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR encoder-decoder (encoder de audio + decodificador LLM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (LLM) |
| Tipos de cuantizacion | Encoder: fp16; LLM: w4a16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0) |
| Caché KV | fp16 |
| Núcleos NPU | Encoder: 8; LLM: 8 |
| Chips soportados | RK1820, RK1828 |
| Modelo base | FunAudioLLM/Fun-ASR-Nano-2512 |
| Tamaño del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada de FunAudioLLM/Fun-ASR-Nano-2512. La arquitectura sigue el esquema encoder-decoder propio de los sistemas ASR basados en LLM: un encoder procesa la señal de audio y un decodificador de tipo LLM genera la transcripción. En esta versión RKNN, el encoder se mantiene en fp16 y el LLM se cuantiza a w4a16, lo que reduce el peso en memoria del decodificador a costa de una posible pérdida de precisión en la generación.

La conversión está pensada para ejecutarse sobre la NPU de los chips Rockchip RK1820 y RK1828, con 8 núcleos asignados al encoder y 8 al LLM, y una caché KV en fp16. El repositorio no proporciona detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si el modelo original empleó RLHF o DPO; esos datos corresponden al modelo base FunAudioLLM/Fun-ASR-Nano-2512 y no están incluidos en la información disponible.

## Capacidades

- Reconocimiento automático de voz (ASR) con pipeline `automatic-speech-recognition`.
- Transcripción de audio a texto mediante encoder de audio y decodificador LLM.
- Ejecución local en NPU Rockchip RK1820 y RK1828 con RKNN Runtime v1.1.0.
- Contexto de 2048 tokens en el decodificador, adecuado para segmentos de audio de duración moderada.
- Cuantización w4a16 en el LLM para reducir el uso de memoria.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en las etiquetas del repositorio).
- No se documentan capacidades de visión, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Transcripción local en dispositivos de borde: integración en placas con RK1820/RK1828 para convertir voz en texto sin enviar audio a la nube, útil en entornos con requisitos de privacidad o conectividad limitada.
- Subtitulado y actas de reuniones en equipos empotrados: el contexto de 2048 tokens permite transcribir intervenciones de duración media en un único pase.
- Asistentes de voz offline: el modelo puede alimentar un pipeline de comandos por voz en dispositivos domésticos o industriales que ejecutan inferencia en la NPU local.
- Dictado y notas de voz en aplicaciones de escritorio o móviles con hardware Rockchip: la cuantización w4a16 reduce el espacio en disco (repositorio de 1,3 GB) y la memoria en ejecución.
- Procesamiento por lotes de grabaciones en servidores con aceleradores RK182X: permite transcribir archivos de audio en entornos donde no hay GPU disponible.
- Integración en sistemas de atención al cliente en kioscos o terminales físicos: la inferencia local evita latencia de red y costes de API en despliegues de alto volumen.
- Verificación de integridad en despliegues: el repositorio incluye `SHA256SUMS` para validar los ficheros antes de poner el modelo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: chips Rockchip RK1820 y RK1828 con NPU; no está pensado para GPU convencional.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v`.
- Memoria: el repositorio ocupa 1,3 GB; el encoder en fp16 y el LLM en w4a16 reducen el consumo frente a una versión en fp16 completa, aunque no se especifica la VRAM/RAM exacta necesaria.
- Núcleos NPU: 8 para el encoder y 8 para el LLM.
- Despliegue: mediante RKNN Runtime sobre el dispositivo Rockchip; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-ASR-Fun-ASR-Nano-2512 (este) | ASR encoder-decoder para NPU Rockchip | 2048 tokens | Encoder fp16, LLM w4a16 | Apache 2.0 | Hugging Face (UGREENDEV) |
| FunAudioLLM/Fun-ASR-Nano-2512 | ASR encoder-decoder (modelo base) | no disponible | no disponible | Apache 2.0 | Hugging Face (FunAudioLLM) |
| Otros modelos ASR de borde | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base FunAudioLLM/Fun-ASR-Nano-2512, del que esta versión es una derivada cuantizada y adaptada a RKNN. No se dispone de datos de benchmarks que permitan comparar el rendimiento de ambas versiones.

## Limitaciones y advertencias

- Solo funciona en chips Rockchip RK1820 y RK1828; no es portable a GPU o CPU sin reconversión.
- Requiere RKNN Runtime v1.1.0 y el driver correspondiente; versiones distintas pueden fallar.
- La cuantización w4a16 del LLM puede degradar la precisión de la transcripción frente al modelo base en fp16.
- El contexto de 2048 tokens limita la duración máxima de audio procesable en un solo pase.
- No se especifican los idiomas soportados en la información disponible.
- Riesgo de alucinación y errores de transcripción en audio ruidoso o con acentos no representados en el entrenamiento; no hay datos publicados al respecto.
- La licencia Apache 2.0 del modelo base se mantiene, pero también aplican los términos de licencia de RKNN Toolkit y RKNN Runtime, que deben revisarse antes de uso comercial.
- Los ficheros de una configuración deben usarse conjuntamente y verificarse con `SHA256SUMS` antes del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK182X-ASR-Fun-ASR-Nano-2512
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Documentación de configuración (inglés): https://huggingface.co/UGREENDEV/RK182X-ASR-Fun-ASR-Nano-2512/tree/main/Fun-ASR-Nano-2512-w4a16-8-normal
- Licencia: https://huggingface.co/UGREENDEV/RK182X-ASR-Fun-ASR-Nano-2512/blob/main/LICENSE
