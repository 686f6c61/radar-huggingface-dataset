# ShiWarai/qwen3.5-2b-rkllm-rk3588-w4a8

## Resumen

ShiWarai/qwen3.5-2b-rkllm-rk3588-w4a8 es una conversión cuantizada en formato RKLLM del modelo Qwen3.5-2B de Qwen Team, optimizada para ejecutarse en el SoC Rockchip RK3588 (3 núcleos NPU). Se trata de una build solo de texto (sin codificador de visión) con cuantización W4A8 (pesos int4, activaciones int8, con `lm_head` en W8A8) generada con RKLLM-Toolkit 2.0.0 y nivel de optimización 1 orientado a precisión.

El interés de esta ficha radica en que habilita inferencia local de un LLM de 2.000 millones de parámetros en placas SBC ARM (Orange Pi 5, Rock 5, etc.) con el runtime nativo RKLLM 2.0, logrando según el autor unas 20 tok/s de decodificación y hasta ~428 tok/s de prefill, con un pico de memoria residente de ~1,58 GB. Es relevante ahora porque el runtime 2.0 mantiene el grafo completo (incluidas Gated DeltaNet y mRoPE) en la NPU, en lugar de repartirlo entre NPU y CPU como hacían los flujos basados en llama.cpp.

La conversión es específica de plataforma y de versión de runtime: requiere `librkllmrt.so >= 2.0.0` y no es cargable por runtimes 1.3.x. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 con Gated DeltaNet y mRoPE; build solo de texto (sin codificador de visión) |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 4096 tokens en la configuración de referencia del servidor demo (`-c 4096 -n 4096`); el máximo nativo no está detallado |
| Tipos de cuantizacion | W4A8 (pesos int4, activaciones int8); `lm_head` en W8A8 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (coincidente con el modelo base) |
| Formato de pesos | RKLLM (`.rkllm`, 2,24 GB), con `model.toml`, `tokenizer.json`, `tokenizer_config.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un transformer de 2.000 millones de parámetros que incorpora capas Gated DeltaNet y codificación posicional mRoPE. Esta ficha no contiene información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; esos datos corresponden a la model card de Qwen Team, no reproducida aquí.

La conversión a RKLLM es el aporte técnico diferencial: se realizó con RKLLM-Toolkit 2.0.0, con `optimization_level=1` (orientado a precisión), cuantización W4A8 y calibración basada en 16 prompts de chat (`input`+`target`) con `calib_batch_size=1`. El resultado compila el grafo completo del modelo —incluidas Gated DeltaNet y mRoPE— sobre la NPU del RK3588, lo que según las mediciones del autor multiplica por 2,8 el prefill y por 2,2 la decodificación frente a un flujo W8A8 sobre `rkllama`/llama.cpp.

## Capacidades

- Generación de texto conversacional en modo chat (pipeline `text-generation`).
- Razonamiento y generación de contenido textual; el modelo base Qwen3.5-2B incluye modo de razonamiento con etiquetas think según su model card, pero esta build no documenta su comportamiento.
- Parsing de tool calls y formato de chat mediante `tokenizer.json` y `tokenizer_config.json` incluidos en el repositorio.
- Capacidades multilingües heredadas del modelo base; el repositorio no enumera idiomas.
- Sin capacidades de visión: el codificador de visión no está incluido.
- Servible mediante API compatible con OpenAI (`/v1/chat/completions`, `/v1/models`, `/health`) usando el `rkllm_server_demo` oficial.

## Casos de uso

- Atención al cliente embebida en un dispositivo RK3588: conversaciones multi-turno con 4096 tokens de contexto sobre un servidor OpenAI-compatible local, sin dependencia de la nube y con ~20 tok/s de respuesta.
- Asistente local en una SBC Orange Pi 5: pico de ~1,58 GB de memoria residente permite convivir con otros servicios en placas de 4-8 GB de RAM.
- Prototipado de agentes con tool calling en el borde: el tokenizer incluye el parsing de formato de chat y tool calls, y el servidor demo expone `/v1/chat/completions` para integrarlo con frameworks de agentes.
- Procesamiento de texto en entornos sin conectividad o con requisitos de privacidad: la inferencia ocurre íntegramente en el SoC local.
- Clasificación y resumen de documentos cortos con llamadas por lotes: el prefill de 400+ tok/s permite procesar prompts de 1.500-3.000 tokens en 3,6-7,6 segundos.
- Evaluación comparativa de cuantizaciones W4A8 frente a W8A8 en hardware Rockchip: el autor reporta métricas de prefill/decode/TTFT que sirven de referencia reproducible.
- Integración en robotica o dispositivos industriales con RK3588: respuestas de baja latencia con TTFT de 0,30 s en prompts de ~91 tokens.

## Benchmarks y rendimiento

Mediciones del autor en RK3588 (Orange Pi 5, 3 núcleos NPU, governor `performance`, loopback):

| prompt (tokens) | TTFT (s) | prefill (tok/s) | decode (tok/s) |
|---:|---:|---:|---:|
| 91 | 0,30 | 341 | 20,0 |
| 533 | 1,24 | 403 | 19,9 |
| 1573 | 3,65 | 428 | 19,1 |
| 3133 | 7,57 | 412 | 19,0 |

Referencia comparativa en la misma placa con `rkllama`/llama.cpp en W8A8: prefill ~150 tok/s, decode ~9 tok/s, TTFT(128) ~2,2 s. Mejora reportada: ~2,8× en prefill y ~2,2× en decode. Pico de memoria residente durante inferencia: ~1,58 GB.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Plataforma objetivo: SoC Rockchip RK3588 con 3 núcleos NPU; la conversión no está probada en RK3588S ni en otros chips RK de forma explícita.
- Memoria: ~1,58 GB de RSS en pico durante inferencia; archivo `.rkllm` de 2,24 GB (tamaño del repositorio 2,3 GB).
- Runtime obligatorio: `librkllmrt.so >= 2.0.0` (generado por RKLLM-Toolkit 2.0.0). Los runtimes 1.3.x, incluida la imagen por defecto de `rkllama`, no pueden cargar el archivo; tampoco un runtime 2.0 carga modelos exportados con toolkits 1.x.
- Despliegue: `rkllm_server_demo` oficial compilado para `aarch64` (`install/linux-aarch64/`), con `LD_LIBRARY_PATH=./lib`.
- Latencia y throughput medidos en Orange Pi 5: TTFT 0,30-7,57 s según longitud del prompt; decode estable en ~19-20 tok/s.
- No aplica a GPU de escritorio (RTX 4090, A100, H100) ni a runtimes de servidor (vLLM, TGI, Ollama); es un artefacto específico de NPU Rockchip.
- Cuantizaciones en este repositorio: únicamente W4A8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B (base) | 2B | no disponible | referencia de calidad, sin datos aquí | Apache-2.0 | Hugging Face y ModelScope |
| ShiWarai/qwen3.5-2b-rkllm-rk3588-w4a8 | 2B | 4096 (config. demo) | ~20 tok/s decode, ~400 tok/s prefill en RK3588 | Apache-2.0 | Hugging Face, formato RKLLM |
| W8A8 sobre rkllama/llama.cpp en RK3588 (referencia del autor) | 2B | no disponible | ~9 tok/s decode, ~150 tok/s prefill, TTFT(128) ~2,2 s | Apache-2.0 (heredada) | local/nube según build |
| Otros modelos de 2-3B con GGUF (Q4_K_M) para ARM | 2-3B | no disponible | no disponible | variable | amplia |

## Limitaciones y advertencias

- Solo texto: el codificador de visión no está incluido, por lo que no admite entradas de imagen.
- Dependencia crítica de versión: requiere runtime RKLLM `>= 2.0.0`; un desajuste de versión impide la carga del modelo.
- Plataforma exclusiva RK3588 (3 NPU cores); no hay builds para RTX, A100 u otros SoC documentados.
- La cuantización W4A8 degrada la precisión respecto al modelo en fp16/bf16; el calibrado se hizo con solo 16 prompts de chat, lo que puede penalizar dominios alejados del chat conversacional.
- Riesgo de alucinación inherente a un modelo de 2B; verificar salidas en uso de producción.
- Idiomas soportados no documentados en el repositorio: no se garantiza comportamiento multilingüe fuera del dominio del modelo base.
- Contexto máximo no documentado más allá de los 4096 tokens usados en la configuración del servidor demo.
- El repositorio no registra descargas ni likes y fue creado el 23 de diciembre de 2026; no hay validación independiente de las métricas publicadas.
- Licencia Apache-2.0 permite uso comercial, pero cualquier uso debe respetar también los términos del modelo base Qwen3.5-2B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShiWarai/qwen3.5-2b-rkllm-rk3588-w4a8
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base en ModelScope: https://modelscope.cn/models/Qwen/Qwen3.5-2B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Ejemplo `rkllm_server_demo` de Rockchip: https://github.com/airockchip/rknn-llm/tree/main/examples/rkllm_server_demo
