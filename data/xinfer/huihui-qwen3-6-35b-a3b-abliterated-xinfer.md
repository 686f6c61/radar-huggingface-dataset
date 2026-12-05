# Xinfer/Huihui-Qwen3.6-35B-A3B-abliterated-Xinfer

## Resumen

Huihui-Qwen3.6-35B-A3B-abliterated-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo `huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated`, una variante "abliterated" (con las direcciones de rechazo eliminadas mediante edición de pesos) del Qwen3.6 de 35B con arquitectura Mixture-of-Experts. Lo publica el usuario Xinfer, autor del runtime homónimo, y no constituye un modelo nuevo sino una conversión optimizada para ejecución local en hardware de consumo.

La arquitectura subyacente combina capas Gated-DeltaNet (atención lineal con estado recurrente) con un MoE de 256 expertos de los que se activan 8 por token, lo que da lugar a la denominación 35B-A3B (35.000 millones de parámetros totales, aproximadamente 3.000 millones activos por token). El paquete incluye bancos de expertos en Q4/Q5, atención y capas GDN en Q8, y un componente MTP (multi-token prediction) para decodificación especulativa.

Su relevancia práctica reside en que permite servir un MoE de 35B en una única GPU de 16 GB (RTX 5080, arquitectura Blackwell sm_120) con 32 GB de RAM de sistema, mediante offload de expertos a CPU y caché LRU en GPU. El autor reporta 100,9 tok/s de decodificación con MTP=3 y un tamaño total de descarga de 21,97 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated-DeltaNet (atención lineal) + Mixture-of-Experts con 256 expertos y 8 activos |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | 32.768 tokens (valor recomendado en los argumentos del preset) |
| Tipos de cuantizacion | Bancos de expertos Q4/Q5, atención y GDN en Q8; KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xinfer` v1 (shards de menos de 4 GB, compresión DS14 Zstd) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que intercala capas Gated-DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste de contexto largo, con capas de mezcla de expertos. El MoE contiene 256 expertos con enrutamiento top-8, de modo que cada token activa aproximadamente 3.000 millones de parámetros de los 35.000 millones totales. El paquete incluye además un componente MTP (multi-token prediction) que actúa como cabezal de borrador para decodificación especulativa.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo original en la información proporcionada. La variante "abliterated" procede de huihui-ai, que aplica edición de direcciones de activación para eliminar los comportamientos de rechazo. La conversión a `.xinfer` aplica la receta `qwen3_6_35b_a3b`: cuantización diferenciada por componente (Q4/Q5 para expertos, Q8 para atención y GDN), empaquetado en shards con compresión Zstd y soporte de decodificación especulativa mediante MTP.

## Capacidades

- Generación de texto y razonamiento general, heredados del Qwen3.6 base.
- Generación de código y matemáticas (capacidad esperada del modelo base, sin datos de benchmark disponibles en la información proporcionada).
- Decodificación especulativa mediante MTP con 3 tokens de borrador, que acelera la generación.
- Reutilización de prefijo (`--prefix-reuse`) para conversaciones multi-turno y prompts repetidos.
- Servidor compatible con la API de OpenAI mediante `xinfer-serve.exe`.
- Ejecución con offload de expertos a CPU y caché LRU en GPU, lo que permite servir el modelo en 16 GB de VRAM.
- Comportamiento sin rechazos (uncensored/abliterated) por la edición de pesos del modelo base.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en estación de trabajo con RTX 5080: el modelo cabe en 16 GB de VRAM con offload a 32 GB de RAM, lo que permite tener un asistente de 35B-A3B ejecutándose íntegramente en local sin depender de la nube.
- Generación de texto creativo sin restricciones de contenido: la variante abliterated elimina los rechazos, lo que resulta útil en investigación sobre alineación, red teaming y análisis de sesgos, donde se necesita observar el comportamiento del modelo sin filtros.
- Servicio de inferencia compatible con OpenAI para integrar en aplicaciones existentes: `xinfer-serve.exe` expone un endpoint HTTP en el puerto 8080 que acepta peticiones con el formato de la API de OpenAI, lo que simplifica la migración desde proveedores en la nube.
- Procesamiento de documentos con contexto medio-largo: la ventana recomendada de 32.768 tokens y la reutilización de prefijo permiten analizar contratos, informes o transcripciones sin reenviar el contexto completo en cada turno.
- Experimentación con decodificación especulativa: el componente MTP integrado permite medir el impacto de distintos valores de `--draft-tokens` sobre el throughput en hardware Blackwell.
- Investigación sobre cuantización mixta: el paquete permite evaluar la pérdida de calidad de Q4/Q5 en expertos frente a Q8 en atención, un caso de estudio útil para quienes diseñan pipelines de compresión de MoE.
- Prototipado de agentes y automatización de tareas de texto en entornos aislados (air-gapped), donde no es posible usar APIs externas por requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de rendimiento del runtime:

| Metrica | Valor |
|---|---|
| Throughput de decodificación | 100,9 tok/s con MTP=3 |
| Caché de expertos en GPU | 10,4 GiB |
| Descarga total | 21,97 GB (20,46 GiB) |
| Asignaciones en host | ~17,3 GiB (HostExperts + text) |
| Hardware de referencia | RTX 5080 16 GB + 32 GB RAM, Windows 11 x64 |

## Requisitos de hardware

- VRAM estimada para inferencia: 16 GB en GPU con caché de expertos de 10,4 GiB y offload del resto a RAM.
- RAM de sistema: 32 GB o más (el autor reporta ~17,3 GiB de asignaciones en host).
- Almacenamiento: ~22 GB libres para los shards.
- GPU recomendada: NVIDIA RTX 5080 (Blackwell, sm_120). No se documenta compatibilidad con otras GPU.
- GPU de consumo: el modelo está verificado en una única RTX 5080; no hay datos para RTX 4090, 3090 u otras.
- Despliegue: runtime Xinfer (`xinfer.exe`, `xinfer-serve.exe`, `xinfer-swap.exe`) sobre Windows 11 x64. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 100,9 tok/s de decodificación con MTP=3 en el hardware de referencia.
- Argumentos recomendados: `--kv-dtype fp8 --max-context 32768 --memory-headroom 256MiB --prefill-chunk 512 --spec mtp --draft-tokens 3 --prefix-reuse --host-cache-capacity 0B --no-cuda-graph`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.6-35B-A3B-abliterated-Xinfer | 35B totales / ~3B activos | 32.768 | Apache-2.0 | `.xinfer` v1 | Pre-cuantizado, offload CPU, verificado en RTX 5080 |
| huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated | 35B totales / ~3B activos | no disponible | Apache-2.0 | safetensors (presumible) | Modelo base sin empaquetar; requiere cuantización propia |
| Qwen3.6-35B-A3B (original) | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Modelo upstream con alineación estándar |

No se dispone de datos de benchmark para establecer una comparación de rendimiento entre estas variantes.

## Limitaciones y advertencias

- El modelo es una variante abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o sesgado sin filtros. No es adecuado para aplicaciones de cara al público sin moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de evaluación en la información disponible.
- Idiomas soportados no documentados; el rendimiento fuera del inglés y el chino puede degradarse.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo en usos sensibles.
- El formato `.xinfer` es propietario del runtime Xinfer: no es portable a vLLM, llama.cpp u otros motores sin reconversión.
- Verificado únicamente en Windows 11 x64 con RTX 5080; no hay evidencia de funcionamiento en Linux, AMD u otras GPU NVIDIA.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que limita la validación comunitaria del artefacto.
- El modelo se publicó con fecha futura (2026-12-05) en los metadatos de Hugging Face, lo que conviene verificar antes de confiar en su procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xinfer/Huihui-Qwen3.6-35B-A3B-abliterated-Xinfer
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
- Runtime base ninfer: https://github.com/Neroued/ninfer
