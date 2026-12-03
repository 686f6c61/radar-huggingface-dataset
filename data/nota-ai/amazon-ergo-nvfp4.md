# nota-ai/Amazon-Ergo-NVFP4

## Resumen

Amazon-Ergo-NVFP4 es una versión cuantizada en NVFP4 del modelo Amazon-FMR/Ergo, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado originalmente por Amazon FMR. La cuantización ha sido realizada por Nota AI (Nota Inc.) utilizando NVIDIA ModelOpt, con el objetivo de reducir el tamaño del checkpoint y aumentar la capacidad de servicio en hardware Blackwell (B200) sin degradar significativamente la calidad. El modelo resultante ocupa 615 GiB frente a los 659,9 GB del repositorio, y está pensado para despliegues de alto rendimiento en vLLM con decodificación especulativa DSpark.

El modelo base maneja un contexto de hasta 1 millón de tokens y está orientado a generación de texto conversacional, razonamiento y código, con soporte para inglés y coreano. Su relevancia actual radica en que demuestra una ruta práctica de cuantización de expertos en FP4 para modelos MoE de gran escala, manteniendo una media de rendimiento muy cercana al original (87,16 frente a 88,18 en el conjunto de benchmarks reportado).

La ficha se centra en la versión NVFP4, que requiere una imagen específica de vLLM y un parche para cargar los pesos cuantizados de los expertos enrutados. No es una versión oficial de Amazon y está sujeta a la licencia Amazon Ergo Open-Weights.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer; cuantización NVFP4 en expertos enrutados |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados); checkpoint de 615 GiB; KV cache en FP8 |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | amazon-ergo-open-weight-license (incluye Acceptable Use Policy) |
| Formato de pesos | safetensors (vLLM, ModelOpt) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 1,1 billones de parámetros totales. La versión NVFP4 cuantiza únicamente los expertos enrutados a formato NVFP4 mediante NVIDIA ModelOpt, manteniendo el resto de componentes en sus precisiones originales. El checkpoint resultante pesa 615 GiB. El modelo base original se distribuye en bf16 (Amazon-FMR/Ergo-bf16) y existe una variante MXFP4 de referencia empleada en las comparativas de rendimiento.

La innovación técnica principal de este artefacto es la integración de los pesos NVFP4 de los expertos con el kernel FlashInfer TRT-LLM MoE, algo que el código de Ergo en vLLM no soporta de forma nativa y que requiere un parche sobre la imagen oficial `vllm/vllm-openai:amazon-fmr-ergo`. El despliegue recomendado emplea decodificación especulativa DSpark (modelo borrador Amazon-FMR/Ergo-dspark, 8 tokens especulativos), atención FlashInfer con TRT-LLM attention, KV cache FP8 y expert parallel sobre 8 GPU B200 (TP8). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento avanzado, incluyendo matemáticas y preguntas de dominio científico (evaluado en GPQA-Diamond y AIME 2026).
- Generación y razonamiento sobre código (evaluado en LiveCodeBench v6).
- Seguimiento de instrucciones (IFEval, IFBench).
- Soporte de tool calling / function calling: el despliegue en vLLM activa `--enable-auto-tool-choice`, parser `ergo` y `--tool-strict-level function`.
- Soporte de agentes y razonamiento multi-paso mediante parser de razonamiento `ergo` y modo de pensamiento (reasoning) con longitud máxima de generación de 65.536 tokens incluyendo razonamiento.
- Capacidades multilingües limitadas a inglés y coreano.
- Decodificación especulativa DSpark para acelerar la inferencia.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 1M tokens) gracias a su ventana de contexto, adecuado para historiales de cliente extensos y documentación de soporte.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generación, revisión y corrección de código, con evaluación reportada en LiveCodeBench v6.
- Asistentes de razonamiento científico: su rendimiento en GPQA-Diamond (90,91) y AIME 2026 (96,67) lo hace apto para tareas de resolución de problemas técnicos y matemáticos.
- Agentes autónomos multi-paso: el soporte de parser de razonamiento y tool calling estricto permite construir agentes que encadenan llamadas a herramientas con trazas de pensamiento.
- Procesamiento de documentos largos: con 1M de contexto puede resumir, extraer y responder preguntas sobre corpus extensos en una sola pasada.
- Servicio bilingüe inglés-coreano: adecuado para aplicaciones de atención al cliente o generación de contenido en ambos idiomas, con benchmarks específicos (BenchMAX IFEval-ko, KoBALT, CLIcK).
- Despliegue de alto throughput en clúster: con cuantización NVFP4 y decodificación especulativa, permite servir hasta 2,7 veces más peticiones de 1M de contexto que el original en 8×B200.

## Benchmarks y rendimiento

| Benchmark | Original MXFP4 (B200 × 8) | NVFP4 (B200 × 8) | Δ |
|---|---|---|---|
| IFEval (inglés) | 94,82 | 93,90 | -0,92 |
| IFBench (inglés) | 68,33 | 70,00 | +1,67 |
| GPQA-Diamond (inglés) | 91,41 | 90,91 | -0,50 |
| AIME 2026 (inglés) | 100,00 | 96,67 | -3,33 |
| LiveCodeBench v6 (inglés) | 84,07 | 79,67 | -4,40 |
| BenchMAX IFEval-ko (coreano) | 95,10 | 94,87 | -0,23 |
| KoBALT (coreano) | 80,00 | 79,29 | -0,71 |
| CLIcK (coreano) | 91,68 | 91,98 | +0,30 |
| **Media** | **88,18** | **87,16** | **-1,02** |

Condiciones: longitud máxima de generación de 65.536 tokens (incluyendo razonamiento), temperatura 1,0, top-p 0,99. El original se ejecutó en B200 × 8 (DP2 × TP4) con los mismos ajustes.

## Requisitos de hardware

- VRAM estimada: el checkpoint NVFP4 ocupa 615 GiB; se requiere un clúster multi-GPU. El despliegue de referencia usa 8× NVIDIA B200 con tensor parallel 8 y expert parallel.
- GPU recomendadas: NVIDIA B200 (imprescindible para NVFP4 y los kernels FlashInfer TRT-LLM MoE); no se documenta soporte en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo.
- Opciones de despliegue: vLLM con la imagen oficial `vllm/vllm-openai:amazon-fmr-ergo` (vLLM `0.1.dev26190+g7fd7b0f93`) más el parche de Nota AI (`patch/apply_patch.py`); se requiere `VLLM_USE_RUST_FRONTEND=1`, `NCCL_CUMEM_ENABLE=1` y `VLLM_ENGINE_READY_TIMEOUT_S=3600`.
- Configuración de servicio: `--max-model-len 1048576`, `--max-num-seqs 64`, `--max-num-batched-tokens 8192`, `--kv-cache-dtype fp8`, `--moe-backend flashinfer_trtllm`, `--attention-backend FLASHINFER`, decodificación especulativa DSpark con 8 tokens.
- Latencia y throughput: se reporta una capacidad de 2,7 veces más peticiones de 1M de contexto que el original en 8×B200; no se publican cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon-Ergo-NVFP4 (esta ficha) | 1,1 B | 1M | NVFP4 (expertos) | amazon-ergo-open-weight-license | Hugging Face, vLLM con parche |
| Amazon-FMR/Ergo-bf16 | 1,1 B | 1M | bf16 | amazon-ergo-open-weight-license | Hugging Face |
| Amazon-FMR/Ergo (MXFP4) | 1,1 B | 1M | MXFP4 | amazon-ergo-open-weight-license | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y coreano; no hay evidencia de capacidades en castellano.
- Degradación de rendimiento respecto al original: media de -1,02 puntos, con caídas notables en LiveCodeBench v6 (-4,40) y AIME 2026 (-3,33).
- Requiere una imagen específica de vLLM y un parche no oficial; el soporte de Ergo no está en una release estable de vLLM, lo que implica riesgo de mantenimiento y compatibilidad.
- Dependencia de hardware Blackwell (B200) y de kernels FlashInfer TRT-LLM MoE; no es desplegable en GPU de consumo ni en generaciones anteriores.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; no se documentan evaluaciones específicas de sesgo en la información disponible.
- Licencia Amazon Ergo Open-Weights con Acceptable Use Policy: es necesario revisar `LICENSE.md` antes de uso comercial; Nota AI solicita contacto para uso comercial de los componentes comprimidos y no es una release oficial de Amazon.
- El modelo no está avalado por Amazon y no debe interpretarse como tal.
- Contexto de 1M tokens con KV cache FP8 implica requisitos de memoria muy elevados; el ajuste `--max-num-seqs 64` limita la concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nota-ai/Amazon-Ergo-NVFP4
- Modelo base bf16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Modelo base original: https://huggingface.co/Amazon-FMR/Ergo
- Modelo borrador DSpark: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Contacto Nota AI: contact@nota.ai
- Parche de vLLM: `patch/README.md` dentro del repositorio del modelo
