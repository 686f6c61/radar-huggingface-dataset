# waqasm86/stokastisk

## Resumen

Stokastisk no es un modelo de lenguaje, sino un SDK de inferencia empaquetado como wheel de Python. El repositorio `waqasm86/stokastisk` actúa como CDN del paquete `stokastisk` 0.1.0 (build 7), que integra vLLM 0.25.1 junto con binarios CUDA 13.0 compilados para `sm_75` y un backend de atención basado en Triton. Su objetivo es permitir la ejecución de modelos de la familia Qwen y Gemma 3 en entornos con GPU Tesla T4, concretamente en el entorno de Kaggle con dos T4, donde las dependencias habituales de vLLM (FlashAttention, FlashInfer, FlashMLA) no están disponibles.

El paquete está pensado para Python 3.13 y respeta las versiones preinstaladas en Kaggle (PyTorch 2.11.0+cu130 y Triton 3.6.0), sin sobrescribirlas. Incluye un servidor compatible con la API de OpenAI, salida estructurada, paralelismo tensorial y de pipeline, y réplicas. La licencia es Apache-2.0.

La relevancia actual del proyecto es de nicho: facilita la experimentación con vLLM en hardware antiguo (T4, compute capability 7.5) sin necesidad de recompilar ni de recurrir a backends de atención no soportados. No aporta pesos de modelo propios; los modelos se cargan desde Hugging Face (por ejemplo, `Qwen/Qwen2.5-0.5B-Instruct`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (SDK de inferencia; no es un modelo) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | configurable vía `max_model_len` (ejemplo documentado: 2048) |
| Tipos de cuantizacion | FP16 y FP32 soportados; bfloat16, FP8 y FP4 no soportados |
| Idiomas soportados | no disponible (depende del modelo cargado) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (carga modelos de Hugging Face; el artefacto propio es un wheel `.whl`) |

## Arquitectura y entrenamiento

Stokastisk es un SDK de inferencia, no un modelo entrenado. Su núcleo es vLLM 0.25.1 con un backend de atención Triton (`TRITON_ATTN`) que sustituye a FlashAttention, FlashInfer y FlashMLA, no disponibles para `sm_75`. El wheel incluye binarios CUDA 13.0 compilados para `sm_75` y un parche en `vllm/v1/attention/ops/triton_unified_attention.py` (introducido en el build 7) para que la atención global en FP32 con tamaño de cabeza 256 quepa en los 64 KiB de memoria compartida de la T4, requisito de Gemma 3.

El paquete se distribuye como wheel `cp313-cp313-linux_x86_64` de 38.057.907 bytes con SHA256 `2c3b0af1c2e8d726f91cde9d2684b6732772bb20a23b938e3e259b0e3f1964f4`, con 19 dependencias fijadas desde PyPI. No hay datos de entrenamiento, dataset ni proceso de RLHF/DPO porque no se entrena ningún modelo. El build 7 no fue ejecutado directamente en Kaggle; la validación se hizo con `0.1.0-7rc1`, equivalente salvo en la etiqueta de build y el manifiesto de ficheros.

## Capacidades

- Ejecución de modelos causales de Hugging Face mediante una API `LLM` con contexto gestionado (`StokastiskConfig`, `max_model_len`).
- Generación de texto con `complete()` y conversación multi-turno con `chat()`.
- Verificación del backend de atención activo mediante `verify_attention_backend()`, que devuelve `TRITON_ATTN`.
- Servidor compatible con la API de OpenAI, con streaming.
- Salida estructurada (validada con modelos Qwen).
- Paralelismo tensorial (TP) y de pipeline (PP), además de réplicas.
- Modelos probados: Qwen2.5-0.5B, Qwen2.5-3B y Qwen2.5-Coder-7B en FP16; Gemma 3 1B IT en FP32.
- No soporta bfloat16, FlashAttention, FlashInfer, FlashMLA, FP8/FP4, GPUs L4/SM89, modelos de la familia Mistral, exportadores OpenTelemetry ni endpoints de SageMaker.

## Casos de uso

- Experimentación con vLLM en Kaggle: permite levantar el motor de inferencia en dos Tesla T4 sin recompilar CUDA ni instalar FlashAttention, usando el wheel y el índice de paquetes del proyecto.
- Evaluación de modelos pequeños en FP16: Qwen2.5-0.5B y 3B pueden servirse en TP=1, TP=2/PP=1 o TP=1/PP=2, útil para comparar configuraciones de paralelismo en hardware limitado.
- Servicio compatible con OpenAI en notebooks: el servidor integrado permite apuntar clientes existentes (SDK de OpenAI, LangChain) a la instancia local para pruebas de integración.
- Generación de código asistida: con Qwen2.5-Coder-7B en TP=2/PP=1 se puede desplegar un endpoint de autocompletado o chat de código en dos T4.
- Salida estructurada para pipelines de datos: la validación con modelos Qwen permite generar JSON conforme a esquema en tareas de extracción o clasificación.
- Docencia y prototipado: el ejemplo de `main()` con Qwen2.5-0.5B-Instruct sirve como plantilla mínima para enseñar despliegue de LLM con vLLM.
- Observabilidad opcional: el proyecto Enigma ofrece una consola de playground y monitorización de GPU/vLLM sobre las GPUs de Kaggle, sin ser necesaria para la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: Tesla T4 (compute capability 7.5, `sm_75`), en configuraciones de 1 o 2 unidades.
- Memoria: la T4 dispone de 16 GB; el límite práctico lo marca la memoria compartida (64 KiB) para el kernel de atención Triton.
- Configuraciones validadas: TP=1, TP=2/PP=1 y TP=1/PP=2. PP=2 es experimental; TP=2 junto con PP=2 requiere más de dos GPUs y no se ofrece.
- Modelos y precisión: Qwen2.5-0.5B, 3B y Coder-7B en FP16; Gemma 3 1B IT requiere `dtype="float32"` y aceptar su licencia en Hugging Face.
- Entorno: Python 3.13, PyTorch 2.11.0+cu130, Triton 3.6.0, CUDA 13.0.
- Despliegue: el propio SDK sobre vLLM; no se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Hardware objetivo | Backend de atención | Licencia | Modelos incluidos |
|---|---|---|---|---|---|
| Stokastisk 0.1.0 | SDK de inferencia sobre vLLM | Tesla T4 (sm_75) | Triton | Apache-2.0 | No (carga de Hugging Face) |
| vLLM estándar | Motor de inferencia | Ampere/Hopper (sm_80+) | FlashAttention, FlashInfer | Apache-2.0 | No |
| llama.cpp | Motor de inferencia | CPU y GPU variadas | Propio (GGUF) | MIT | No |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no tiene pesos, vocabulario ni datos de entrenamiento propios; cualquier evaluación de calidad depende del modelo cargado.
- El build 7 no se ejecutó en Kaggle; solo se validó el Release Candidate `0.1.0-7rc1`, equivalente salvo en etiqueta de build y manifiesto.
- `stokastisk.check_model(model_id)` solo conoce las ejecuciones del build 3; un resultado `UNKNOWN_REQUIRES_EVIDENCE` no implica falta de soporte.
- Sin soporte de bfloat16, FP8, FP4, FlashAttention, FlashInfer, FlashMLA, GPUs L4/SM89, familia Mistral, exportadores OpenTelemetry ni endpoints de SageMaker.
- Gemma 3 exige FP32 y aceptación de licencia en Hugging Face, lo que incrementa el consumo de memoria.
- El uso de `--extra-index-url` expone a riesgo de dependencia confusa; el propio autor documenta una instalación alternativa con PyPI como único índice y el wheel fijado por URL y SHA256.
- El motor de vLLM debe arrancarse bajo el guard `if __name__ == "__main__":` en scripts, porque lanza un proceso hijo.
- Riesgo de alucinación y sesgos: dependen exclusivamente del modelo cargado, no del SDK.
- Licencia Apache-2.0 permite uso comercial del SDK; las licencias de los modelos cargados (Qwen, Gemma) se aplican por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/waqasm86/stokastisk
- Código fuente: https://github.com/stokastisk-ai/stokastisk
- Documentación: https://stokastisk-ai.github.io/
- Índice de paquetes: https://stokastisk-ai.github.io/stokastisk/simple/
- Guía de instalación: https://github.com/stokastisk-ai/stokastisk/blob/main/INSTALL.md
- Matriz de compatibilidad: https://github.com/stokastisk-ai/stokastisk/blob/main/docs/COMPATIBILITY.md
- Consola de observabilidad Enigma: https://github.com/stokastisk-ai/enigma
