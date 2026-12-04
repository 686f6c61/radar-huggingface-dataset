# yunsooJ/qwen4-35b-a3b-tenstorrent-qb2

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura híbrida desarrollado por el equipo Qwen (Alibaba). Combina capas de atención QSA con capas Gated DeltaNet y una mezcla de expertos (MoE) de 256 expertos enrutados con top-k=8, lo que da un total de 35 mil millones de parámetros con solo 3 mil millones activos por token. Su ventana de contexto nativa alcanza 1.048.576 tokens (1M), y el modelo base se distribuye con licencia Apache 2.0.

La ficha que nos ocupa, sin embargo, no es el modelo en sí, sino un port de inferencia nativo para hardware Tenstorrent: el repositorio `yunsooJ/qwen4-35b-a3b-tenstorrent-qb2` implementa el motor de serving en TTNN/TT-Metal para ejecutar los pesos oficiales de Qwen4-35B-A3B sobre 4 ASIC Blackhole P300c (QuietBox 2). No redistribuye pesos: el usuario debe descargar los pesos originales de Qwen y ejecutarlos con este motor.

Es relevante porque demuestra inferencia de un MoE de 35B con contexto de 1M sobre aceleradores no-GPU (Tenstorrent), con decodificación especulativa MTP sin pérdida (`exact=True`), decodificación de hasta 51,94 tok/s de media y 57,23 tok/s en cargas de código, y una API compatible con OpenAI y OpenCode.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 30 capas Gated DeltaNet + 10 capas QSA attention + 40 capas MoE (256 expertos, top_k=8) + 4-Stream Hyper-Connections + N-gram PLE en capa 2 + cabecera MTP de 1 capa |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) nativo, con Paged KV Cache de 8.192 × 128 bloques |
| Tipos de cuantizacion | BFP8 y BFP4 en el motor TTNN (MoE en bfloat4_b, LM head en BFP8); el modelo base admite las cuantizaciones estándar de Qwen (no detalladas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del modelo base (safetensors) cargados desde la caché de Hugging Face; el repositorio no redistribuye pesos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida poco convencional: 30 capas de Gated DeltaNet (atención lineal con estado recurrente, 16 cabezas K y 32 V, convolución causal k=4 y RMSNormGated con sigmoide) y 10 capas de atención QSA (16 cabezas Q, 2 KV, dimensión 256, M-RoPE parcial de 64 y puerta de salida sigmoide). Las 40 capas restantes son MoE con 256 expertos enrutados (top_k=8, renorm, inter=512) más un experto compartido con puerta. Además incorpora 4-Stream Hyper-Connections (hc_count=4, hc_lowrank=256), una capa N-gram PLE con vocabulario primo de ~10M entradas y una cabecera MTP (Multi-Token Prediction) de una capa que comparte embeddings y LM head con el modelo objetivo.

El repositorio es un port de inferencia, no un modelo entrenado: no hay información sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base en la información proporcionada. La innovación técnica destacable es del motor de serving: decodificación especulativa MTP nativa sin pérdida (`exact=True`, K=3, traza T=4), Paged KV Cache para 1M de contexto, prefill troceado en chunks de 1024 tokens, MoE con paralelismo de expertos EP=4 y fusión de operaciones (GEMV DRAM-sharded, topk(1) en lugar de max+argmax, rms_norm en una sola operación).

## Capacidades

- Generación de texto y razonamiento sobre contextos de hasta 1M tokens, verificado con Needle-in-a-Haystack al 100% entre 81 y 195.143 tokens.
- Generación de código: el motor reporta 57,23 tok/s en cargas de coding y está integrado con OpenCode.
- Tool calling / function calling: parser XML `<tool_call>` de Qwen4, soporte de streaming SSE, `stream_options.include_usage` y turnos multi-turno con `role="tool"`.
- Serving compatible con OpenAI API y con OpenWebUI.
- Decodificación especulativa MTP de 1 capa con aceptación en dispositivo y rollback asíncrono.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Serving de Qwen4-35B-A3B sobre hardware Tenstorrent: el motor permite desplegar el modelo en 4× Blackhole P300c con una API compatible con OpenAI, sin depender de GPUs NVIDIA.
- Análisis de repositorios y documentación extensa: con 1M de contexto nativo y Needle-in-a-Haystack al 100%, se puede cargar un árbol de código completo o un corpus documental y hacer preguntas sobre él en una sola pasada.
- Asistentes de código en IDE: la integración con OpenCode y el soporte de tool calling permiten usarlo como backend de un agente de programación que lee ficheros, ejecuta comandos y aplica parches.
- Atención al cliente multi-turno: la ventana de 1M tokens y el soporte de `role="tool"` permiten mantener historiales largos y consultar sistemas externos sin truncar el contexto.
- Procesamiento por lotes de documentos largos: con prefill de ~900–1.093 tok/s en caliente, es viable ingerir contratos, informes o expedientes completos y generar resúmenes estructurados.
- Evaluación de modelos en hardware alternativo: sirve como banco de pruebas para medir latencia y throughput de un MoE de 35B en aceleradores Tenstorrent frente a GPUs convencionales.
- Despliegue en entornos con restricciones de suministro de GPU: al ejecutarse sobre ASIC Blackhole, ofrece una vía de serving alternativa para equipos que no pueden adquirir A100/H100.

## Benchmarks y rendimiento

Los datos disponibles son del motor de inferencia sobre 4× Blackhole P300c, no benchmarks académicos del modelo base.

| Metrica | Valor |
|---|---|
| Decode greedy (K=0) | 29,34 tok/s (33,8 ms/token) |
| Decode con MTP K=3, T=4 (media) | 51,94 tok/s |
| Decode con MTP K=3, T=4 (coding) | 57,23 tok/s |
| Decode a contexto 2,85K | 60,32 tok/s |
| Decode en API live 1M (media) | 50,08 tok/s |
| Decode en API live 1M (coding) | 55,94 tok/s |
| Decode en API live 1M (tool call) | 53,57 tok/s |
| TTFT en caliente (~50–67 tok) | 136–164 ms |
| Prefill en caliente | ~900–1.093 tok/s |
| Prefill a 1.393–1.399 tokens | 261,5 tok/s |
| Needle-in-a-Haystack (50% profundidad) | PASS de 81 a 195.143 tokens |
| Huella GDDR6 por chip | ~17,3 GB (11,26 GB de KV cache 1M + 4,53 GB MoE BFP4) |
| Memoria libre por chip | ~14,7 GB de 32 GiB |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) del modelo base en la información disponible.

## Requisitos de hardware

- Hardware objetivo: 4× ASIC Tenstorrent Blackhole P300c en configuración `1×4` `FABRIC_1D`, con 128 GB de GDDR6 y 256 GB de DDR5 de host (QuietBox 2).
- VRAM por chip: ~17,3 GB de GDDR6 ocupados, incluyendo 11,26 GB de KV cache para 1M de contexto y 4,53 GB de MoE en BFP4; quedan ~14,7 GB libres por chip.
- Memoria de host: la capa N-gram PLE (40,96 GB en BF16, 128 shards) reside íntegramente en DDR5 del host y no consume GDDR6.
- GPU consumer: no aplica; este motor no está pensado para GPUs. Para GPUs habría que usar los pesos originales con vLLM, llama.cpp, Ollama o TGI, con requisitos no detallados en la información disponible.
- Opciones de despliegue: motor TTNN/TT-Metal propio con servidor OpenAI-compatible en el puerto 8000; integración con OpenCode y OpenWebUI.
- Latencia y throughput: TTFT en caliente de 136–164 ms, decode de 29,34 tok/s sin especulación y hasta 51,94–57,23 tok/s con MTP K=3.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware de referencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este port) | 35B | 3B | 1M | Apache 2.0 | 4× Blackhole P300c |
| Qwen4-35B-A3B (base, en GPU) | 35B | 3B | 1M | Apache 2.0 | GPUs NVIDIA (vLLM/TGI) |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento fiable.

## Limitaciones y advertencias

- El repositorio no redistribuye pesos: es solo un motor de inferencia; requiere descargar los pesos oficiales de Qwen4-35B-A3B y aceptar su licencia.
- Dependencia de hardware muy específico: solo funciona sobre 4× Blackhole P300c con TT-Metal/TTNN; no es portable a GPUs ni a otras configuraciones sin adaptación.
- Los datos de rendimiento proceden del autor y no han sido verificados de forma independiente.
- El modelo base puede presentar sesgos y alucinaciones; no se documentan en la información disponible.
- Idiomas soportados no especificados: no hay garantía de calidad multilingüe más allá de lo que declare el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de las dependencias de TT-Metal.
- El contexto de 1M consume 11,26 GB de KV cache por chip; reducir la ventana libera memoria pero requiere reconfigurar el motor.
- No hay información sobre el modo thinking, visión o audio en este port.

## Enlaces

- Repositorio del port: https://huggingface.co/yunsooJ/qwen4-35b-a3b-tenstorrent-qb2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tenstorrent: no disponible en la información proporcionada
- Paper, blog o demo del modelo base: no disponible en la información proporcionada
