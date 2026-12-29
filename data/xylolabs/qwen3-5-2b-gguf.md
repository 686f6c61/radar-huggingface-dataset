# Xylolabs/Qwen3.5-2B-GGUF

## Resumen
Xylolabs/Qwen3.5-2B-GGUF es una colección de ficheros GGUF cuantizados por Xylolabs a partir del modelo base Qwen/Qwen3.5-2B, un decodificador de texto de 2.000 millones de parámetros (1.881.825.088 pesos reales) desarrollado por Alibaba Qwen. La arquitectura combina Gated DeltaNet (atención lineal) con atención con compuertas y FFN en un diseño híbrido de 24 capas y dimensión oculta 2048. Esta distribución elimina el torreón de visión y el bloque MTP del modelo original, por lo que está pensada para inferencia de texto puro en llama.cpp sobre CUDA, Metal o CPU.

Resuelve el problema de desplegar un modelo de 2B en hardware modesta manteniendo la fidelidad numérica del BF16 original. Xylolabs publica 22 variantes de cuantización con métricas de divergencia KL y acuerdo top-1 medidas contra BF16 en WikiText-2, chat y texto reservado, lo que permite elegir el compromiso tamaño-precisión de forma informada.

Es relevante ahora porque el repo acumula 74.454 descargas, llega con soporte explícito en llama.cpp b12343 o superior y ofrece una ventana de contexto de 32.000 tokens que cabe en una GPU de 8 GB con Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)); 24 capas, dimensión oculta 2048 |
| Parametros totales | 1.881.825.088 (aproximadamente 2B) |
| Parametros activos | 2B (no es MoE) |
| Longitud de contexto | 32.768 tokens (ejemplo del autor con `-c 32768`); longitud máxima nativa no disponible |
| Tipos de cuantizacion | 22 variantes: Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | No disponible (la model card base declara 201 idiomas y dialectos para la familia Qwen3.5, pero esta ficha no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, uso con llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es un decodificador causal con dimensión oculta 2048, 24 capas y embeddings de 248.320 entradas (con relleno). El bloque Gated DeltaNet emplea 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128, intercaladas con atención con compuertas en un patrón de 3 bloques de atención lineal por cada bloque de atención estándar. La model card base menciona también un codificador de visión y un bloque MTP, que esta distribución GGUF omite deliberadamente.

Qwen declara que la familia Qwen3.5 se entrenó con fusión temprana multimodal, RL escalado a entornos de millones de agentes y cobertura de 201 idiomas y dialectos. No se especifican en la información disponible el número de tokens de preentrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en esta variante de 2B. Xylolabs indica que las variantes IQ3_M, IQ3_S, Q2_K, Q4_0, Q4_K_S y Q5_K_M se reconstruyeron el 8 de diciembre de 2026 mediante OBS/GPTQ, y que las cuantizaciones usan calibración imatrix.

## Capacidades
- Generación de texto conversacional en decodificación causal.
- Razonamiento y código heredados del modelo base Qwen3.5-2B.
- Soporte de chat con plantilla Jinja (`--jinja` en llama.cpp).
- Endpoints compatibles según los tags del Hub (`endpoints_compatible`).
- La model card base declara capacidades de agentes, razonamiento y visión; sin embargo, esta distribución GGUF omite el torreón de visión, por lo que no procesa imágenes pese a que el comando `llama-mtmd-cli` aparece en las instrucciones del autor.
- Idiomas: no disponibles para esta ficha.

## Casos de uso
- Chat local en portátil o sobremesa sin GPU dedicada: con Q4_K_M (1,340 GB en disco) el modelo corre en CPU mediante llama.cpp con `-ngl 99 -c 32768`, cubriendo conversaciones monousuario con contexto largo.
- Asistentes de código en editor: el modelo de 2B con plantilla Jinja y stack GGUF se integra en flujos de autocompletado o explicación en local, con latencia baja al caber en 8 GB de VRAM.
- Prototipado de agentes: la ventana de 32K permite mantener estado de tarea multi-paso sin servidor dedicado; el autor incluye tags de endpoints compatibles para exponerlo como API HTTP.
- Clasificación y extracción en pipelines ETL: variantes Q3_K_S (1,034 GB) o Q2_K (1,005 GB) caben en contenedores pequeños y sirven para etiquetado de texto en lote.
- Evaluación comparativa de cuantizaciones: el repositorio publica KL y acuerdo top-1 en tres corpus, útil como benchmark interno para elegir cuantización en producción.
- Despliegue en entornos con hardware restringido (edge con GPU de 8 GB): Q8_0 ocupa 2,012 GB con contexto 32K según el autor, lo que deja margen para KV cache.

## Benchmarks y rendimiento
El autor publica divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2, chat y texto reservado. En la información disponible no constan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante GGUF ni para el modelo base. Se reproducen las métricas de fidelidad numérica:

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out |
|---|---:|---:|---:|---:|
| Q8_0 | 2,012 GB | 0,001003 | 0,001149 | 0,001221 |
| Q6_K | 1,575 GB | 0,003011 | 0,003373 | 0,003675 |
| Q5_K_M | 1,435 GB | 0,004360 | 0,005456 | 0,005634 |
| Q4_K_M | 1,340 GB | 0,008638 | 0,010496 | 0,010763 |
| Q4_K_S | 1,224 GB | 0,015275 | 0,021705 | 0,020324 |
| IQ4_XS | 1,173 GB | 0,030864 | 0,037916 | 0,037749 |
| Q3_K_M | 1,111 GB | 0,040729 | 0,059116 | 0,057588 |
| Q2_K | 1,005 GB | 0,083120 | 0,114386 | 0,108705 |
| IQ2_M | 0,863 GB | 0,154919 | 0,200867 | 0,213733 |
| IQ2_XXS | 0,772 GB | 0,344426 | 0,495520 | 0,497966 |

El repositorio incluye las gráficas `accuracy-mean-kl-dark.png` y `accuracy-top1-dark.png` y un fichero BENCHMARKS.md con el acuerdo top-1 de todas las variantes y de rivales.

## Requisitos de hardware
- VRAM para inferencia: Q8_0 (2,012 GB) y Q6_K (1,575 GB) requieren menos de 2,1 GB solo para pesos; Q4_K_M (1,340 GB) y Q4_K_S (1,224 GB) por debajo de 1,4 GB; las variantes Q2 (0,77–1,00 GB) caben en menos de 1 GB.
- Contexto 32K: el autor indica que Q8_0 cabe en una GPU de 8 GB con ventana de 32K, considerando capa KV y overhead.
- GPU recomendadas: cualquier GPU de 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4090) para Q6_K y superiores; para las variantes Q2–Q4 basta una GPU de 4 GB o CPU.
- Ejecución en CPU y Apple Silicon (Metal) soportada por llama.cpp; no requiere CUDA.
- Opciones de despliegue: llama.cpp b12343 o posterior con `llama-server -hf Xylolabs/Qwen3.5-2B-GGUF:Q4_K_M --jinja -ngl 99 -c 32768`, selector `-hf` en llama-mtmd-cli, y cualquier frontend compatible con GGUF (no verificados en la información disponible: Ollama, vLLM, TGI, LM Studio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantificaciones GGUF | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3.5-2B-GGUF | 1,88B | 32K (ejemplo) | 22 variantes (Q2 a Q8) | Apache 2.0 | Hugging Face, 74.454 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No (safetensors) | Apache 2.0 (según repo cuantizado) | Hugging Face |
| Equivalentes GGUF de modelos 1–2B tipo Llama / Gemma | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada cifras de rendimiento comparativas (MMLU, HumanEval, GSM8K) entre este modelo y alternativas de su categoría.

## Limitaciones y advertencias
- Esta distribución omite el torreón de visión y el bloque MTP del modelo base; las capacidades multimodales quedan fuera del alcance.
- El tamaño de 2B limita el rendimiento en razonamiento, matemáticas avanzadas y código complejo frente a modelos de 7B o superiores.
- Las cuantizaciones de 2–3 bits (IQ2_XXS a Q3_K_M) presentan KL muy superior (0,04–0,34 en WikiText-2) y degradan de forma perceptible la calidad.
- Riesgo de alucinación propio de modelos pequeños y de ventanas de contexto largas, especialmente con cuantizaciones Q2/Q3.
- Sesgos de idioma, cultura y dominio desconocidos para esta ficha: el base declara 201 idiomas, pero la distribución GGUF no especifica evaluación por idioma.
- Licencia Apache 2.0 permite uso comercial, pero la model card base restringe el uso a prototipado, ajuste fino específico e investigación por la escala de parámetros.
- El comando `llama-mtmd-cli` que aparece en la model card puede confundir: la distribución no incluye codificador de visión, por lo que solo debe usarse la ruta de texto.
- Verificar ficheros descargados en llama.cpp b12343 o superior; versiones anteriores no cargan el conjunto completo de ficheros.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-2b-gguf/
- llama.cpp (referencia): https://github.com/ggml-org/llama.cpp
- llama.cpp b12343, implementación qwen35: https://github.com/ggml-org/llama.cpp/blob/b12343/src/models/qwen35.cpp#L81-L94
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
