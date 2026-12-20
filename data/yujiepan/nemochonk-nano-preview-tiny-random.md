# yujiepan/nemochonk-nano-preview-tiny-random

## Resumen

`yujiepan/nemochonk-nano-preview-tiny-random` es un checkpoint diminuto con pesos inicializados aleatoriamente, publicado por el usuario yujiepan, que reproduce la topología del modelo multimodal de Mistral `mistralai/NemoChonk-Nano-95B-A7B-Preview` (familia Mistral 5 Nano). No es un modelo entrenado: su propósito declarado es servir como banco de pruebas para depurar kernels, parsers y rutas de ejecución de vLLM (fork de Mistral) sin necesidad de cargar el checkpoint completo de 95,2B parámetros.

El modelo conserva la arquitectura híbrida del original: bloques de atención lineal Gated DeltaProduct (GDP) combinados con bloques de atención dispersa DSA (sparse-MQA), FFN MoE con atajos latentes, residuales anchos de tres flujos, torre de visión, vocabulario Tekken de 262.144 tokens y cabeza MTP de tres tokens para decodificación especulativa. Todo ello reducido a 5 bloques y 9 subcapas con dimensión oculta de 32, lo que da un total de 17,23M elementos BF16, 4,85K F32 y 104,45K U8 (≈34,6 MB en un único `consolidated.safetensors`).

Su relevancia es exclusivamente de ingeniería: permite validar la integración de Mistral con vLLM (kernels GDP, sparse-MQA, expertos MXFP4, tokenizador Tekken, parsers de razonamiento y tool calling) en hardware modesto antes de desplegar el modelo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: 5 bloques / 9 subcapas (3 GDP + 1 sparse-attention mixers; 2 MoE + 2 dense FFN), residuales anchos de 3 flujos, torre de visión y cabeza MTP |
| Parametros totales | 17,23M elementos BF16 + 4,85K F32 + 104,45K U8 (checkpoint de 34,63 MB) |
| Parametros activos | no disponible (top-10 sobre 16 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible en el checkpoint; el ejemplo de servicio usa `--max-model-len 4096` |
| Tipos de cuantizacion | Tronco BF16 con qscales FP32 UE8M0 1x32 (convertido a MXFP8 al cargar); expertos enrutados MXFP4 empaquetado con escalas U8 E8M0 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`consolidated.safetensors`) |

## Arquitectura y entrenamiento

El checkpoint replica el patrón híbrido de Mistral 5 Nano: atención lineal Gated DeltaProduct con 2 cabezas de clave y 2 de valor (dimensiones 128/64 y 3 transformaciones de Householder), atención dispersa sparse-MQA con 2 cabezas Q y 1 KV de tamaño 256, indexador DSA de 4 cabezas x 128 con top-k 2048 en FP8, y FFN MoE con 16 expertos enrutados (top-10) más 1 compartido, con dimensión oculta 64 y latente 32. La torre de visión tiene 2 capas, anchura 32, 2 cabezas y patch 14 con merge 2. La cabeza MTP mantiene la topología del original (1 capa, profundidad 3, MoE, DSA).

No ha habido entrenamiento: los pesos son aleatorios. El autor indica explícitamente que el modelo ejercita las rutas GDP, sparse-attention, MoE y MTP pero no produce texto con sentido. No se dispone de información sobre datasets, tokens de entrenamiento ni técnicas de alineación (RLHF/DPO) porque no aplican a este checkpoint.

## Capacidades

- Ejecución de la pila completa de inferencia de Mistral vLLM: kernels GDP, sparse-MQA, expertos MXFP4 y tokenizador Tekken v6 (262.144 tokens).
- Pipeline `image-text-to-text` (multimodal texto + imagen), con torre de visión operativa a nivel estructural.
- Decodificación especulativa MTP de 3 tokens (`--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`).
- Parsers de razonamiento y tool calling de Mistral (`--reasoning-parser mistral`, `--tool-call-parser mistral`, `--enable-auto-tool-choice`).
- Nivel de razonamiento configurable vía `reasoning_effort` (`low`, `high`, `max`).
- API compatible con OpenAI (`/v1/chat/completions`).
- Generación de texto coherente: no disponible (pesos aleatorios).

## Casos de uso

- Depuración de kernels CUDA: validar en SM90 (Hopper) que los kernels GDP, sparse-MQA, MXFP4 y MTP compilan y ejecutan correctamente antes de desplegar el modelo de 95,2B.
- Integración continua de vLLM: usar el checkpoint de 34,6 MB en tests de regresión del fork de Mistral (commit 16916ca) para detectar roturas en carga de pesos, tokenizador Tekken y parsers sin consumir GPU de gran memoria.
- Validación de pipelines multimodales: comprobar el flujo `image-text-to-text` y la torre de visión con peticiones que incluyan imagen, verificando que el preprocesado (patch 14, merge 2) y la proyección funcionan.
- Pruebas de tool calling y agentes: ejercitar los parsers de Mistral y el modo `--enable-auto-tool-choice` con solicitudes que simulen llamadas a funciones y razonamiento multi-paso.
- Benchmark de decodificación especulativa: medir la ganancia de throughput de la cabeza MTP (3 tokens) frente a decodificación estándar en un entorno controlado y reproducible.
- Formación de equipos: material didáctico para estudiar cómo se estructura un MoE híbrido con atención lineal y dispersa, inspeccionando `consolidated.safetensors` y `.meta/model.log`.
- Verificación de entornos CUDA: comprobar la cadena de compilación (CUDA 12.9, GCC 13, DeepGEMM JIT, driver 560) con un modelo que carga en segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte que los pesos aleatorios no generan texto significativo, por lo que cualquier métrica de calidad sería irrelevante.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el checkpoint (34,6 MB de pesos) más el overhead del runtime vLLM; el ejemplo de servicio reserva KV cache para `--max-model-len 4096`.
- GPU recomendadas: el fork de Mistral publica wheels solo para CUDA 13 y el autor compila kernels para SM90 (Hopper), por lo que el entorno de referencia es H100/H200. No se documenta soporte en GPUs consumer.
- GPU consumer: no disponible; el procedimiento descrito exige toolchain CUDA 12.9, GCC 13 y `TORCH_CUDA_ARCH_LIST=9.0`.
- Opciones de despliegue: vLLM (fork `github.com/mistral/Mistral5-NemoChonk-Preview`, commit 16916ca) con `--tokenizer-mode mistral --config-format mistral --load-format mistral --trust-remote-code`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `yujiepan/nemochonk-nano-preview-tiny-random` | 17,23M BF16 + 4,85K F32 + 104,45K U8 | no disponible (ejemplo con 4096) | no disponible | Hugging Face, 13 descargas |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95,2B totales, 7B activos (MoE) | no disponible | no disponible | Hugging Face (checkpoint de 63,29 GB en 4 ficheros) |
| Otros checkpoints "tiny-random" de la misma familia | no disponible | no disponible | no disponible | no disponible |

La única comparación directa es con el modelo base: el tiny reproduce su topología (mismo patrón híbrido, mismos IDs de vocabulario, misma torre de visión y MTP) con dimensiones reducidas, pero carece de capacidad generativa.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: no produce texto ni respuestas coherentes; cualquier salida es ruido.
- No apto para producción ni para evaluación de calidad; su único uso es depuración e integración.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Idiomas soportados no disponibles.
- Dependencia estricta del fork de vLLM de Mistral (commit 16916ca) y de CUDA 12.9/GCC 13 para compilar kernels SM90; los wheels oficiales son solo CUDA 13 y no cargan en drivers CUDA 12.2.
- El procedimiento de compilación requiere parches manuales en `requirements/cuda.txt` (torchaudio, torchvision, nvidia-cutlass-dsl, humming-kernels).
- Longitud de contexto real del checkpoint no documentada; el valor 4096 es solo una opción de servicio del ejemplo.
- Riesgo de alucinación: no aplica en sentido estricto, pero las salidas son impredecibles por construcción.

## Enlaces

- Hugging Face: https://huggingface.co/yujiepan/nemochonk-nano-preview-tiny-random
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Script de creación: `.meta/create_model.py` (en el repositorio)
- Log de estructura: `.meta/model.log` (en el repositorio)
- Entorno: `.meta/env.json` (en el repositorio)
