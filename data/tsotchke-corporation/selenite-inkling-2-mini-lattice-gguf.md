# Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-GGUF

## Resumen

Selenite-Inkling-2-Mini-Lattice-GGUF es un repositorio de cuantizaciones GGUF nativas del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicado por Tsotchke Corporation. Incluye cuatro variantes del modelo en formato GGUF (dos builds "Flagship" con cuantización TCVQ-256 y dos builds Pure-PTQ, en tamaños de 9,41 GB y 10,30 GB) y un proyector de visión compartido (`mmproj`) de 257 MiB. Según la model card, la arquitectura subyacente es un modelo MoE multimodal con capas "looped" (`inkling2_loop`), procesado con un pipeline `image-text-to-text`.

La particularidad de estas builds es que preservan bit a bit los tensores `TCVQ-256` (`row_zero` trellis, `k=3..7`) y `NVFP4` del formato original de Tsotchke, en lugar de recuantizar con los k-quants genéricos de GGUF. Esto requiere el fork específico `Tsotchke-Corporation/georefine-llamacpp` para ejecutar los tipos `GGML_TYPE_GEOREFINE_TCVQ256_K3..K7` y las capas `inkling2_loop`. La model card reporta paridad de kernels verificada en CPU, Apple Silicon Metal y NVIDIA Blackwell SM120 CUDA, además de mediciones de VRAM y throughput reales sobre una RTX PRO 6000 Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con capas "looped" (`inkling2_loop`), derivada de `thinkingmachines/Inkling-2-Mini`; pipeline `image-text-to-text` |
| Parametros totales | no disponible (el recuento del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de la model card usan `-c 4096`, `-c 8192` y `-c 16384`) |
| Tipos de cuantizacion | TCVQ-256 (`row_zero` trellis, `k=3..7`, `GGML_TYPE_GEOREFINE_TCVQ256_K3..K7`) y NVFP4; builds "Healed" (QAT) y Pure-PTQ; proyector de visión en q6 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (heredada de `thinkingmachines/Inkling-2-Mini`) |
| Formato de pesos | GGUF (librería `gguf`), más `mmproj` q6 para visión |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini` (pinned en el commit `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`), un MoE multimodal con capas con bucle (`inkling2_loop`) que la model card etiqueta como `moe`, `multimodal` y `vision`. Este repositorio no entrena el modelo base, sino que produce compresiones "Selenite v6 Lattice" en formato GGUF: los tensores originales TCVQ-256 y NVFP4 se preservan bit a bit (la model card reporta error de roundtrip `0.0e+00`). Los builds "Flagship" y "Ultra-Compact" aplican además un "healing" con 14,99M de parámetros, mientras que las variantes Pure-PTQ no aplican QAT (`0` QAT) y están calibradas con el profesor.

Los cuatro `.gguf` comparten el proyector de visión `mmproj-Selenite-Inkling-2-Mini-q6.gguf` (257 MiB), con los 422 tensores de visión intactos. La model card reporta paridad de kernels `462/462` en CPU, Apple Silicon Metal y NVIDIA Blackwell SM120 CUDA (`max_abs < 1e-5`) y `12/12` comprobaciones cruzadas contra el códec Python `glcu_tcvq256_codec.py` (`max_abs <= 1.07e-6`). El ejecutor necesario es el fork `Tsotchke-Corporation/georefine-llamacpp`.

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline `conversational`).
- Comprensión de imagen + texto (`image-text-to-text`) mediante `llama-mtmd-cli` o `llama-server` con `--mmproj` y `--jinja`.
- Codificación de imagen medida en 40 ms en RTX PRO 6000 Blackwell CUDA.
- Plantilla de chat multimodal personalizada que requiere `--jinja`.
- Soporte de `llama-cli`, `llama-mtmd-cli` y `llama-server` (API compatible con OpenAI) en el fork Georefine.
- Cuantizaciones de dos familias de precisión (TCVQ-256 y NVFP4) con builds QAT y Pure-PTQ.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitado a inglés (`en`).

## Casos de uso

- Inferencia local multimodal en GPU de 12-16 GB: las mediciones de la model card muestran que la build de 9,41 GB cabe en 12 GB+ (10,27 GiB de VRAM pico en texto) y la de 10,30 GB cabe en 16 GB+ (12,20 GiB con visión), lo que la hace adecuada para estaciones de trabajo con una RTX 4090 o similar.
- Atención al cliente con contexto moderado: el `llama-server` con `--jinja` y `-c 16384` permite conversaciones multi-turno en inglés integradas por API compatible con OpenAI.
- Análisis de documentos e imágenes en local: el proyector `mmproj` q6 con codificación de 40 ms permite flujos de pregunta-respuesta sobre capturas o diagramas sin salir del entorno.
- Prototipado y evaluación de capacidades visión-lenguaje: las variantes QAT frente a Pure-PTQ permiten comparar fidelidad (KL `Top-1` de 96,22% frente a 96,03%) y servir de referencia para validar pipelines cuantizados.
- Despliegue en servidor interno con API OpenAI: `llama-server` en el puerto 8080 con `-ngl 99` y contexto 16k ofrece un endpoint compatible para integrar en aplicaciones internas.
- Investigación sobre cuantización de precisión mixta: los tipos `GGML_TYPE_GEOREFINE_TCVQ256_K3..K7` y NVFP4 con paridad de kernels verificable hacen del repositorio una base reproducible para estudiar compresión bit-exact.
- Escenarios con requisitos de verificación de integridad: el repositorio proporciona `SHA256SUMS.txt`, útil en auditorías de artefactos y despliegues controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí reporta métricas de fidelidad de cuantización (KL `raw_64k`, Top-1) y de rendimiento en hardware (ver tabla de requisitos).

| Build | Tamaño | Training | KL (`raw_64k`) | Top-1 |
|---|---|---|---:|---:|
| `Selenite-Inkling-2-Mini-Lattice-10.3GB.gguf` | 10,30 GB | 14,99M Healed | 0,014509 | 96,22% |
| `Selenite-Inkling-2-Mini-Lattice-10.3GB-PTQ.gguf` | 10,32 GB | 0 QAT | 0,015763 | 96,03% |
| `Selenite-Inkling-2-Mini-Lattice.gguf` | 9,41 GB | 14,99M Healed | 0,019364 | 95,67% |
| `Selenite-Inkling-2-Mini-Lattice-PTQ.gguf` | 9,42 GB | 0 QAT | 0,022121 | 95,32% |

## Requisitos de hardware

- VRAM estimada según las mediciones de la model card (RTX PRO 6000 Blackwell CUDA, `-ngl 99 -c 4096`):
  - Build 9,41 GB en texto: búfer CUDA0 de 9.814 MiB (9.236 + 371 + 206) y pico `nvidia-smi` de 10.521 MiB (10,27 GiB / 11,03 GB).
  - Build 9,41 GB + `mmproj`: pico de 11.541 MiB (11,27 GiB / 12,10 GB), 40 ms de codificación de imagen.
  - Build 10,30 GB en texto: búfer CUDA0 de 10.774 MiB y pico de 11.479 MiB (11,21 GiB / 12,04 GB).
  - Build 10,30 GB + `mmproj`: pico de 12.497 MiB (12,20 GiB / 13,10 GB).
- GPU recomendadas: 12 GB+ para las builds de 9,41 GB (incluido multimodal) y 16 GB+ para las de 10,30 GB con visión.
- Cabe en GPU de consumo: sí, las builds de 9,41 GB caben en una GPU de 12 GB; las de 10,30 GB con visión requieren 16 GB o más.
- Opciones de despliegue: exclusivamente el fork `Tsotchke-Corporation/georefine-llamacpp` para tipos `GGML_TYPE_GEOREFINE_TCVQ256_K3..K7` y capas `inkling2_loop`. Soporte documentado para CUDA (NVIDIA Blackwell SM120), Apple Silicon Metal y CPU, con `llama-cli`, `llama-mtmd-cli` y `llama-server` (API compatible con OpenAI).
- Throughput medido en RTX PRO 6000 Blackwell CUDA: 86,9 t/s de prefill y 65,0 t/s de generación (build 9,41 GB); 97,7 t/s de prefill y 66,2 t/s de generación (build 10,30 GB). No hay mediciones de latencia o throughput en GPUs de consumo ni en Apple Silicon.
- Requisitos de software: compilación con `cmake` y `-DGGML_CUDA=ON` o `-DGGML_METAL=ON`; `--jinja` obligatorio para la plantilla multimodal; `sha256sum -c SHA256SUMS.txt` para verificar integridad.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de modelos comparables en la misma categoría.

## Limitaciones y advertencias

- El repositorio está exclusivamente en inglés (`language: en`); no hay idiomas adicionales documentados.
- No se han publicado benchmarks (MMLU, HumanEval, GSM8K, etc.) ni evaluación de riesgo de alucinación.
- Requiere un fork no estándar de llama.cpp (`Tsotchke-Corporation/georefine-llamacpp`); no hay compatibilidad documentada con el llama.cpp upstream, vLLM, Ollama ni TGI.
- La plantilla multimodal necesita `--jinja`; sin ella, los flujos de visión no funcionarán correctamente.
- Es un modelo cuantizado derivado de `thinkingmachines/Inkling-2-Mini`: la fidelidad medida es KL `Top-1` entre 95,32% y 96,22%, lo que implica cierta pérdida frente al modelo base (aunque el roundtrip de tensores es `0.0e+00`).
- La licencia Apache 2.0 permite uso comercial, pero los derechos y restricciones efectivas dependen íntegramente de la licencia del modelo base `thinkingmachines/Inkling-2-Mini`.
- El recuento de parámetros no está verificado; no deben inferirse tamaños ni VRAM a partir de él.
- Los datos de rendimiento se limitan a NVIDIA Blackwell SM120; el comportamiento en GPUs más antiguas (por ejemplo, RTX 30/40) no está medido en la model card.
- Sin documentación de sesgos conocidos ni límites de contexto determinados.
- El repositorio tiene 0 descargas y 0 likes; no hay validación externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork de ejecución: https://github.com/Tsotchke-Corporation/georefine-llamacpp
- Colección Selenite-Inkling-2-Mini-Lattice: https://huggingface.co/Tsotchke-Corporation
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
