# Xylolabs/clef-2-NVFP4

## Resumen

clef-2-NVFP4 es una cuantización en formato NVFP4 (W4A16 con micro-escalas E4M3 y tabla n-gram en FP8) del modelo Cloudflare/clef-2, publicada por Xylolabs. El modelo base es un transformer MoE multimodal de tipo image-text-to-text, etiquetado internamente como "decision-model" y asociado a la familia Qwen4. La cuantización reduce el peso de 113,87 GB en BF16 a 47,09 GB, manteniendo la cabeza de decisión (decision head) en BF16 exacto.

El interés de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño con menos de la mitad de la memoria del original, con una degradación medida muy contenida: 90,12 % de acuerdo top-1 en el backbone y 114/114 en la cabeza de decisión frente al modelo BF16 de referencia, medido en una NVIDIA H200 SXM.

Es importante señalar que, según la propia model card, este repositorio no arranca en vLLM actual (0.35.0rc1 no reconoce todas sus capas y algunas se guardaron con escalas separadas que vLLM fusiona). Hasta que haya una build corregida, se recomienda usar el modelo original o los ficheros GGUF del mismo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), familia Qwen4; 30.720 proyecciones de expertos MoE enrutados |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 W4A16 (E2M1 con micro-escalas E4M3, group_size=16) para expertos MoE; FP8 E4M3 para 128 shards de embeddings n-gram PLE; BF16 exacto para cabeza de decisión, encoder de visión, embeddings, lm_head, atención, expertos compartidos, routers y normas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt), librería transformers |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un transformer MoE multimodal con 30.720 proyecciones de expertos enrutados, más expertos compartidos, routers, capas de atención y un encoder de visión. La cuantización de Xylolabs actúa selectivamente: solo los expertos MoE enrutados se pasan a 4 bits (E2M1) con micro-escalas E4M3 de grupo 16, y los 128 shards de embeddings n-gram PLE se guardan en FP8 E4M3. Todo lo demás —cabeza de decisión (`joint_head.safetensors`), `joint_schema_model.py`, encoder de visión, embeddings, `lm_head`, atención, expertos compartidos, routers y normas— permanece en BF16 exacto del upstream.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable de esta versión es la cuantización híbrida selectiva: al mantener en BF16 las partes sensibles (cabeza de decisión, routers, atención) y cuantizar solo los expertos, se consigue una reducción del 58,6 % en tamaño con una divergencia KL media de 0,0820 en el backbone y 0,000829 en la decisión.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): el pipeline declarado acepta imagen y texto.
- Modelo de decisión ("decision-model"): incluye una cabeza de decisión específica (`joint_head`) evaluada con 114 preguntas, con 114/114 de acuerdo top-1 frente al BF16.
- Capacidades multimodales: evaluado con 5 preguntas multimodales, 5/5 de acuerdo top-1.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal de decisión en producción: el modelo está diseñado como "decision-model" con una cabeza conjunta que decide sobre entradas de imagen y texto; su tamaño reducido (47,09 GB) permite desplegarlo en GPUs de datacenter de gama alta con menos memoria que el BF16 original.
- Clasificación y enrutamiento de contenido visual: la cabeza de decisión con 100 % de acuerdo top-1 frente al BF16 lo hace adecuado para tareas de decisión binaria o multiclase sobre pares imagen-texto donde la fidelidad respecto al modelo original es crítica.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con curvas de KL y top-1 por tamaño, útil para investigadores que estudian el impacto de NVFP4 en modelos MoE.
- Despliegue en entornos con restricciones de memoria: al pasar de 113,87 GB a 47,09 GB, cabe en configuraciones de GPU única de 80 GB (H100/H200) con margen para KV cache, algo inviable en BF16 sin tensor parallelism.
- Prototipado con transformers: al usar la librería transformers y safetensors, se puede cargar con el código Python del repositorio de Cloudflare para experimentación e investigación.
- Alternativa GGUF para entornos locales: el autor publica ficheros GGUF del mismo modelo base, orientados a despliegues con llama.cpp u Ollama cuando no se dispone de GPU de datacenter.

## Benchmarks y rendimiento

Medido en NVIDIA H200 SXM frente al modelo BF16 upstream (Cloudflare/clef-2 @ `0fe0dd34811c`):

| Precisión | Tamaño | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 Qs) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 Qs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| W4A16_NVFP4 + FP8 PLE | 47,09 GB | 0,0820 | 90,12 % | 114/114 (100,00 %) | 0,000829 | 0,00313 | 5/5 (100,00 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 47,1 GB en disco; en inferencia se necesita al menos esa cantidad de VRAM para los pesos, más KV cache y activaciones. Cabe en una GPU de 80 GB (H100/H200/A100 80GB) con margen.
- GPU recomendadas: NVIDIA H200 SXM (usada para la evaluación), H100, A100 80GB. No se recomienda en GPUs consumer de 24 GB (RTX 4090) por el tamaño de los pesos.
- Cabe en consumer GPU: no, con 47,1 GB de pesos no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB).
- Opciones de despliegue: transformers con el código Python del repo de Cloudflare (recomendado por el autor); vLLM no soportado en la versión actual (0.35.0rc1 no reconoce todas las capas); alternativa GGUF del mismo autor para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| Cloudflare/clef-2 (BF16) | safetensors | 113,87 GB | Apache 2.0 | Hugging Face | Modelo base exacto; referencia de calidad |
| Xylolabs/clef-2-NVFP4 | safetensors (ModelOpt) | 47,09 GB | Apache 2.0 | Hugging Face | Esta ficha; no arranca en vLLM actual |
| Xylolabs/clef-2-GGUF | GGUF | No disponible | Apache 2.0 | Hugging Face | Alternativa recomendada por el autor para despliegue local |

No se dispone de información sobre otros modelos comparables de la misma categoría (decision-model multimodal MoE) en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con vLLM actual: el repo no arranca en vLLM 0.35.0rc1 porque no conoce todas las capas y algunas se guardaron con escalas separadas que vLLM fusiona. El autor indica que habrá una build corregida; hasta entonces, usar el modelo original o los GGUF.
- Degradación por cuantización: aunque contenida, existe una divergencia KL media de 0,0820 en el backbone y un acuerdo top-1 del 90,12 %, lo que implica que ~10 % de las predicciones del backbone difieren del BF16.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de decisión, el riesgo se concentra en decisiones incorrectas más que en texto libre.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto o idioma: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, matching con el modelo base. Verificar siempre los términos del modelo base Cloudflare/clef-2.
- Caveat de producción: el tamaño de 47,1 GB exige GPUs de datacenter; no es desplegable en hardware consumer sin cuantización adicional (los GGUF del autor cubren ese caso).
- El recuento de parámetros no está verificado y no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/clef-2-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Alternativa GGUF: https://huggingface.co/Xylolabs/clef-2-GGUF
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-2-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clef-2-NVFP4/blob/main/accuracy-by-size.csv
