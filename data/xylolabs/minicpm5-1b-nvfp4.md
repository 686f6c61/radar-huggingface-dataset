# Xylolabs/MiniCPM5-1B-NVFP4

## Resumen

MiniCPM5-1B-NVFP4 es una versión cuantizada a NVFP4 del modelo openbmb/MiniCPM5-1B, publicada por Xylolabs. Se trata de un checkpoint de pesos en formato ModelOpt NVFP4 diseñado para inferencia eficiente en GPUs NVIDIA, con el objetivo de reducir el espacio en memoria y habilitar aceleración nativa W4A4 en hardware Blackwell. El modelo base es un transformer de 1.080.632.832 parámetros (aproximadamente 1,08 mil millones) orientado a generación de texto conversacional.

La cuantización se ha realizado mediante Full-Hessian Block-OBS combinado con GPTQ intra-bloque con grupos de 16 pesos. Las proyecciones fusionadas por vLLM comparten sus escalas globales FP4. El repositorio ocupa 1,2 GB y se distribuye bajo licencia Apache 2.0, heredada de la revisión fijada del modelo upstream. La relevancia de esta ficha radica en que documenta una de las primeras aplicaciones de NVFP4 sobre un modelo pequeño de la familia MiniCPM, con métricas de degradación (KL y top-1) frente al modelo BF16.

El checkpoint está pensado para su uso con vLLM 0.34.0 o superior mediante el flag `--quantization modelopt_fp4`. La aceleración nativa W4A4 requiere hardware Blackwell; en Hopper se ejecuta como GEMM FP4 weight-only con activaciones BF16. La model card reporta que el modelo genera texto coherente en dos prompts greedy, aunque con divergencia temprana respecto a BF16 (8 y 9 tokens coincidentes respectivamente).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-1B; detalles de arquitectura del upstream no disponibles en la información proporcionada) |
| Parámetros totales | 1.080.632.832 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de despliegue usa `--max-model-len 1024`) |
| Tipos de cuantización | NVFP4 (W4A16 y W4A4), grupos de 16 pesos, escalas globales FP4 compartidas en proyecciones fusionadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint openbmb/MiniCPM5-1B en la revisión `ac83f813ba7d`. La arquitectura subyacente corresponde al modelo base MiniCPM5-1B, del que no se detallan en la información proporcionada datos sobre composición del dataset, número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La información disponible se centra exclusivamente en el proceso de cuantización.

La innovación técnica destacable es el pipeline de cuantización NVFP4 de Xylolabs: Full-Hessian Block-OBS para la asignación de escalas y GPTQ intra-bloque con grupos de 16 pesos. Las proyecciones que vLLM fusiona comparten escalas globales FP4, lo que mantiene la compatibilidad con los kernels de inferencia. Se ofrecen dos variantes: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4 simuladas con escalas de entrada calibradas). La aceleración nativa W4A4 solo está disponible en NVIDIA Blackwell; en Hopper se ejecuta mediante `HummingNvFp4LinearKernel` como GEMM FP4 weight-only con activaciones BF16.

## Capacidades

- Generación de texto conversacional en formato chat, según el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y generación de texto general heredados del modelo base MiniCPM5-1B (capacidades específicas del upstream no detalladas en la información proporcionada).
- Compatibilidad con Text Generation Inference (tag `text-generation-inference`) y endpoints compatibles.
- Despliegue mediante vLLM con cuantización `modelopt_fp4`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo thinking para esta versión cuantizada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de bajo coste en GPUs Blackwell: el checkpoint NVFP4 permite ejecutar un modelo de 1,08B parámetros con aceleración nativa W4A4, reduciendo el coste por token en servicios de generación de texto a gran volumen.
- Prototipado rápido de asistentes conversacionales: con 1,2 GB de repositorio, el modelo cabe en memoria de GPUs de gama media y permite iterar sobre prompts y plantillas de chat sin infraestructura pesada.
- Evaluación de pipelines de cuantización en producción: útil para equipos que comparan la degradación de NVFP4 frente a BF16 usando las métricas KL y top-1 reportadas (KL media 0,051818 en W4A16).
- Servicios de inferencia con vLLM: integrable mediante `vllm serve Xylolabs/MiniCPM5-1B-NVFP4 --quantization modelopt_fp4`, aprovechando el batching continuo de vLLM para cargas concurrentes.
- Pruebas de regresión de calidad tras cuantización: el repositorio incluye `BENCHMARKS.md` con comparativas frente a GGUF Q4_K_M de llama.cpp (24/40 frente a 22/40 en respuestas greedy), lo que facilita validar degradación en pipelines propios.
- Investigación sobre cuantización FP4: el uso de Full-Hessian Block-OBS y GPTQ intra-bloque con grupos de 16 pesos sirve como referencia metodológica para replicar el proceso en otros modelos pequeños.
- Entornos con restricciones de memoria: la variante W4A16 (1,185 GB) permite servir el modelo en GPUs Hopper con menor huella de VRAM que el checkpoint BF16, manteniendo activaciones en BF16.

## Benchmarks y rendimiento

La model card reporta métricas de degradación frente al modelo BF16 (self-KL) y comparación con GGUF Q4_K_M de llama.cpp:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL media | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 1,185 GB | 0,049090 | 87,37% | 0,056729 | 88,88% | 0,049635 | 87,65% | 0,051818 | 20/33 + 4/7 |
| Xylolabs NVFP4-W4A4 | 1,185 GB | 0,178348 | 76,44% | 0,187053 | 79,51% | 0,172801 | 77,13% | 0,179400 | 19/33 + 4/7 |

Comparativa adicional reportada: W4A16 obtuvo 24/40 con KL media 0,051818, frente a 22/40 y KL media 0,099265 de llama.cpp Q4_K_M. Las puntuaciones W4A4 usan activaciones FP4 simuladas con las escalas de entrada calibradas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB para los pesos NVFP4; la VRAM total dependerá de la longitud de contexto y del tamaño de lote.
- GPUs recomendadas: NVIDIA Blackwell para aceleración nativa W4A4; NVIDIA Hopper (H100, H200) para ejecución W4A16 mediante `HummingNvFp4LinearKernel`.
- GPU de consumo: la información proporcionada no confirma compatibilidad con GPUs consumer (Ada Lovelace, Ampere); el kernel documentado se ejecutó en Hopper.
- Opciones de despliegue: vLLM 0.34.0 o superior con `--quantization modelopt_fp4`; compatible con Text Generation Inference según los tags.
- Latencia y throughput: no disponibles en la información proporcionada.
- Ejemplo de despliegue: `vllm serve Xylolabs/MiniCPM5-1B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024`.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-NVFP4 | 1,08B | NVFP4 (W4A16 / W4A4) | No disponible | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-1B (BF16) | 1,08B | BF16 | No disponible | Apache 2.0 (según upstream) | Hugging Face |
| GGUF Q4_K_M de MiniCPM5-1B (llama.cpp) | 1,08B | Q4_K_M | No disponible | Apache 2.0 | Hugging Face / llama.cpp |

El checkpoint NVFP4 W4A16 muestra menor degradación (KL media 0,051818, 24/40 en respuestas greedy) que la cuantización Q4_K_M de llama.cpp (KL media 0,099265, 22/40). La comparativa con otros modelos de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Divergencia temprana respecto a BF16: en las dos pruebas greedy documentadas, el número de tokens coincidentes antes de divergir fue de 8 y 9, lo que indica que la generación puede separarse del modelo original en secuencias cortas.
- Degradación medible: la variante W4A4 presenta una KL media de 0,179400 y un top-1 de 76-79%, notablemente peor que W4A16; no debe asumirse equivalencia entre ambas variantes.
- Aceleración nativa limitada a Blackwell: en Hopper solo se ejecuta como weight-only FP4 con activaciones BF16, sin el beneficio completo de W4A4.
- Compatibilidad de kernel restringida: requiere vLLM 0.34.0 o superior y el flag `--quantization modelopt_fp4`; otros runtimes (llama.cpp, Ollama, TGI nativo) no están confirmados en la información disponible.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe sin validación adicional.
- Riesgo de alucinación: inherente al modelo base; no se reportan evaluaciones específicas de factualidad en la información disponible.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se hereda de la revisión fijada del upstream; conviene verificar los avisos incluidos en el repositorio.
- Longitud de contexto no confirmada: el ejemplo de despliegue limita `--max-model-len` a 1024, por lo que no se debe asumir un contexto mayor sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Revisión fijada del upstream: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Model card upstream: https://huggingface.co/openbmb/MiniCPM5-1B/blob/ac83f813ba7da263c51a9f3ec37c2072597e54af/README.md
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/MiniCPM5-1B-NVFP4/blob/main/BENCHMARKS.md
