# Xylolabs/clairic-flash-NVFP4

## Resumen

clairic-flash-NVFP4 es una cuantización en formato NVFP4 del modelo Cloudflare/clairic-flash, publicada por Xylolabs. Se trata de un checkpoint de pesos del modelo de lenguaje (sin la cabeza de salida `clair_head.safetensors` ni el runtime `clairic_runtime`), cuantizado con ModelOpt mediante GPTQ/OBS en grupos de 16 pesos, mientras que los pesos de visión y el proyector se mantienen en precisión BF16. El modelo base pertenece a la familia Qwen 3.5 (tag `qwen3_5`) y está orientado a generación de texto e image-text-to-text.

La relevancia de esta publicación radica en que ofrece una versión de 9,361 GB con cuantización FP4 de 4 bits, pensada para aceleración nativa en hardware NVIDIA Blackwell (W4A4) y ejecutable en Hopper mediante kernels de solo peso (W4A16) con activaciones BF16. Según la model card, con vLLM 0.34.0 y el kernel `HummingNvFp4LinearKernel` el modelo genera texto coherente, aunque la divergencia respecto a BF16 en dos prompts greedy fue de 0 y 1 tokens coincidentes antes de divergir.

La ficha se centra en los datos disponibles en la información proporcionada; muchos detalles del modelo base (arquitectura exacta, número de parámetros, contexto nativo) no están publicados en esta model card y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de vLLM usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4); pesos de visión y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,4 GB; checkpoint de pesos de 9,361 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento del modelo Cloudflare/clairic-flash (revisión `36ad68b99956`), realizada con ModelOpt y el método GPTQ/OBS en grupos de 16 pesos. La cuantización afecta únicamente a los pesos del modelo de lenguaje; los pesos de visión y el proyector se conservan en BF16. El modelo base está etiquetado como `qwen3_5` y su pipeline es `text-generation`, con capacidad image-text-to-text según los tags.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card tampoco describe innovaciones de arquitectura más allá de la propia cuantización NVFP4 y el uso de kernels específicos (`HummingNvFp4LinearKernel`) para GEMM FP4 weight-only con activaciones BF16 en Hopper, y aceleración W4A4 nativa en Blackwell.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Procesamiento image-text-to-text (según tags del repo), con pesos de visión en BF16.
- Ejecución compatible con endpoints (`endpoints_compatible`).
- Cuantización de 4 bits (NVFP4) con dos modos: W4A16 (solo pesos) y W4A4 (pesos y activaciones simuladas).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking ni soporte multilingüe explícito.

## Casos de uso

- Despliegue de inferencia de bajo consumo de memoria en GPUs NVIDIA: el checkpoint de 9,361 GB permite servir el modelo con menor huella de VRAM que la versión BF16, útil en entornos con presupuesto de memoria ajustado.
- Aceleración en Blackwell: el modo W4A4 aprovecha la aceleración nativa FP4 de las GPUs NVIDIA Blackwell para maximizar throughput en cargas de generación de texto.
- Servido con vLLM: la model card proporciona un comando `vllm serve` con `--quantization modelopt_fp4`, lo que facilita integrar el modelo en infraestructuras de serving existentes basadas en vLLM.
- Evaluación comparativa de cuantizaciones: el checkpoint incluye métricas de KL y top-1 frente a BF16 y frente a GGUF Q4_K_M, por lo que sirve como referencia para estudiar el impacto de NVFP4 en calidad.
- Aplicaciones multimodales ligeras: al conservar visión y proyector en BF16, puede usarse en tareas image-text-to-text donde se prioriza reducir el coste de los pesos del LLM.
- Experimentación en investigación: útil para probar kernels FP4, comparar W4A16 frente a W4A4 y medir divergencia respecto al modelo original en prompts controlados.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización (KL y top-1 frente a BF16) en WikiText-2, chat y texto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Greedy answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 9.361 GB | 0.022408 | 93.79% | 0.020975 | 93.69% | 0.029835 | 93.00% | 0.024406 | 30/33 + 7/7 |
| Xylolabs NVFP4-W4A4 | 9.361 GB | 0.067649 | 88.81% | 0.058491 | 89.74% | 0.076382 | 88.33% | 0.067508 | 31/33 + 6/7 |

Además, la model card indica que W4A16 obtuvo 37/40 con KL medio de 0,024406, frente a llama.cpp Q4_K_M con 37/40 y KL medio de 0,044530. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 9,361 GB en disco; la VRAM de inferencia depende de la longitud de contexto y del overhead del runtime (no disponible con precisión).
- GPU recomendadas: NVIDIA Blackwell para aceleración W4A4 nativa; NVIDIA Hopper para W4A16 con `HummingNvFp4LinearKernel` (probado con vLLM 0.34.0).
- GPU de consumo: no se documenta compatibilidad con GPUs consumer en la información disponible.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; no se documentan otras opciones (llama.cpp, Ollama, TGI) para este checkpoint NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs clairic-flash-NVFP4 | no disponible | no disponible | NVFP4 (W4A16/W4A4) | apache-2.0 | Hugging Face |
| Cloudflare/clairic-flash (base) | no disponible | no disponible | BF16 | apache-2.0 | Hugging Face |
| llama.cpp Q4_K_M (mismo base) | no disponible | no disponible | Q4_K_M | apache-2.0 | GGUF |

La model card compara directamente la versión NVFP4-W4A16 con llama.cpp Q4_K_M del mismo modelo base, con KL medio de 0,024406 frente a 0,044530 y ambos con 37/40 en respuestas greedy. No se dispone de comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El checkpoint contiene solo los pesos del modelo de lenguaje: no incluye `clair_head.safetensors` ni `clairic_runtime`, por lo que no es autónomo sin el resto de componentes del modelo base.
- La aceleración W4A4 nativa requiere NVIDIA Blackwell; en Hopper solo se dispone de W4A16 (weight-only).
- La divergencia respecto a BF16 en dos prompts greedy fue de 0 y 1 tokens coincidentes antes de divergir, lo que indica que la salida puede diferir del modelo original.
- No se documentan sesgos conocidos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto en la información disponible.
- La licencia apache-2.0 proviene de la revisión fijada del modelo base; conviene revisar las notas de licencia incluidas en el repo.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se documentan opciones de despliegue fuera de vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Revisión fijada del modelo base: https://huggingface.co/Cloudflare/clairic-flash/tree/36ad68b999560f56b57ef16a22180f8cb83c6d77
- Model card del modelo base: https://huggingface.co/Cloudflare/clairic-flash/blob/36ad68b999560f56b57ef16a22180f8cb83c6d77/README.md
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/clairic-flash-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantización (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
