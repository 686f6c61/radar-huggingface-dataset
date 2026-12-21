# Xylolabs/Qwen3-1.7B-MLX-3bit

## Resumen

Xylolabs/Qwen3-1.7B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen3-1.7B de Alibaba Qwen, publicada por Xylolabs. El modelo base es un transformer causal denso de 1.700 millones de parámetros (1.400 millones sin embeddings), 28 capas, atención con GQA (16 cabezas de consulta y 8 de clave/valor) y una ventana de contexto de 32.768 tokens. La cuantización se ha realizado con OBS/GPTQ y está pensada para entornos con memoria limitada en Apple Silicon, donde MLX es el runtime nativo.

El interés de esta ficha radica en que ofrece una versión extremadamente compacta (0,749 GB) de un modelo que en BF16 ocuparía varios gigabytes, manteniendo una fidelidad razonable frente a la referencia: KL de 0,38 en WikiText-2 y acuerdo top-1 del 74,52 %, con una comprobación de respuestas de 6/7 en decodificación greedy. Es, por tanto, una opción para prototipado, pruebas locales y despliegues en portátiles con memoria unificada, no para producción de alta precisión.

La relevancia actual viene del auge de Qwen3 como familia abierta con modos de razonamiento (thinking y non-thinking) y soporte multilingüe amplio; esta cuantización permite evaluar esas capacidades en hardware de consumo con un coste de memoria mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 1,7 B (1,4 B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3 bits affine (group_size 64 y 128), embeddings 4 bits, RMSNorm en BF16 |
| Idiomas soportados | No disponible en la ficha; el modelo base declara soporte de más de 100 idiomas y dialectos |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), librería mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer causal denso con 28 capas, atención con GQA (16 cabezas Q, 8 cabezas KV) y una longitud de contexto de 32.768 tokens. Se entrenó en dos fases (pretraining y post-training) según la documentación de Qwen, con mejoras en razonamiento, seguimiento de instrucciones, capacidades de agente y multilingüismo. La model card del modelo base menciona la posibilidad de alternar entre modo thinking y modo non-thinking dentro del mismo modelo, así como alineación con preferencias humanas, aunque no se detallan los volúmenes de tokens ni la composición exacta del dataset.

La cuantización de Xylolabs aplica OBS/GPTQ sobre los pesos en BF16 del modelo base (commit `70d244cc86cc`). El mapa de precisión es mixto: `embed_tokens` (con `lm_head` atado) se cuantiza a 4 bits con group_size 128; las proyecciones de atención (`q,k,v,o_proj`) a 3 bits con group_size 64; las proyecciones MLP (`gate,up,down_proj`) a 3 bits con group_size 128; y los pesos de RMSNorm se mantienen en BF16. El resultado es un fichero de 0,749 GB, por debajo de 4,5 bits por peso, orientado a usos con memoria restringida.

## Capacidades

- Generación de texto y conversación multi-turno en modo instruct.
- Razonamiento con modo thinking y modo non-thinking (etiquetas think en la salida, según la documentación del modelo base).
- Generación de código y matemáticas, con mejoras declaradas frente a QwQ y Qwen2.5 instruct.
- Soporte de tool calling y function calling en ambos modos (thinking y non-thinking).
- Capacidades de agente y razonamiento multi-paso.
- Multilingüismo amplio (más de 100 idiomas y dialectos según el modelo base).
- Seguimiento de instrucciones y alineación con preferencias humanas.
- No se declaran capacidades de visión ni audio en esta ficha.

## Casos de uso

- Prototipado local en Apple Silicon: ejecutar el modelo con `mlx_lm.generate` en un Mac con memoria unificada reducida (por debajo de 1 GB de pesos) para validar prompts, plantillas de chat y flujos de agente antes de pasar a una versión de mayor precisión.
- Asistente de código en el portátil: usar el modo thinking para tareas de refactorización o depuración y el modo non-thinking para autocompletado y consultas rápidas, aprovechando el tool calling para integrarse con el editor.
- Atención al cliente en entornos de bajo recurso: conversaciones multi-turno con contexto de hasta 32.768 tokens, útil para resúmenes de hilos largos y respuestas coherentes en varios idiomas.
- Evaluación comparativa de cuantizaciones: servir como referencia de 3 bits frente a las variantes de 4, 6 y 8 bits del mismo autor para medir el impacto de la cuantización en KL y acuerdo top-1 antes de decidir el despliegue.
- Generación de texto en dispositivos con memoria limitada: aplicaciones de escritorio o scripts de automatización que necesitan un LLM local sin GPU dedicada, con latencia aceptable en chips Apple.
- Enseñanza e investigación: reproducir experimentos de razonamiento y agentes con un modelo abierto y ligero, comparando el comportamiento de los modos thinking y non-thinking en un mismo checkpoint.
- Pipelines de extracción y clasificación de texto: tareas de resumen, etiquetado y reescritura en lotes pequeños donde el coste de memoria importa más que la precisión máxima.

## Benchmarks y rendimiento

La model card del autor publica métricas de fidelidad frente a la referencia PyTorch BF16 (evaluada en fp16 a 8 bits) sobre WikiText-2 (80x512), chat en texto plano (39x512) y prosa reservada (40x512). La comprobación de respuestas se ejecuta con decodificación greedy en `mlx-lm` (BF16 = 6/7).

| Cuantización | Tamaño (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0,749 | 0,379982 | 74,52 % | 0,350496 | 76,42 % | 0,388331 | 72,34 % | 6/7 |
| Xylolabs MLX 8-bit | 1,828 | 0,003646 | 97,16 % | 0,002889 | 97,57 % | 0,003697 | 97,17 % | no disponible |
| Xylolabs MLX 6-bit | 1,504 | 0,005933 | 96,69 % | 0,005041 | 96,99 % | 0,006148 | 96,39 % | 6/7 |
| Xylolabs MLX 4-bit | 0,990 | 0,095176 | 85,87 % | 0,085936 | 87,73 % | 0,095957 | 85,58 % | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización concreta.

## Requisitos de hardware

- VRAM/memoria estimada: 0,749 GB de pesos en disco; en ejecución con MLX se añade el overhead de activaciones y KV cache, que con contexto de 32.768 tokens puede crecer de forma apreciable.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; el runtime MLX está optimizado para estas plataformas.
- Cabe en GPU de consumo: sí, en cualquier Mac con al menos 8 GB de memoria unificada para contextos moderados; no está pensado para CUDA.
- Opciones de despliegue: `mlx_lm.generate` y `mlx-lm` como librería; no se declaran soportes para vLLM, llama.cpp, Ollama ni TGI en esta ficha.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Tamaño en disco |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-3bit | 1,7 B | 32.768 | MLX 3-bit | Apache-2.0 | 0,749 GB |
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,7 B | 32.768 | MLX 4-bit | Apache-2.0 | 0,990 GB |
| Xylolabs/Qwen3-1.7B-MLX-6bit | 1,7 B | 32.768 | MLX 6-bit | Apache-2.0 | 1,504 GB |
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,7 B | 32.768 | MLX 8-bit | Apache-2.0 | 1,828 GB |
| Qwen/Qwen3-1.7B (base) | 1,7 B | 32.768 | Safetensors BF16 | Apache-2.0 | no disponible |

Las variantes de 4, 6 y 8 bits del mismo autor ofrecen mayor fidelidad (top-1 entre 85,58 % y 97,17 %) a cambio de más memoria; la versión de 3 bits es la más agresiva y la única por debajo de 1 GB.

## Limitaciones y advertencias

- La cuantización de 3 bits degrada notablemente la fidelidad: el acuerdo top-1 baja al 74,52 % en WikiText-2 y al 72,34 % en prosa reservada, frente a más del 96 % en 6 y 8 bits. No es adecuada para tareas que exijan precisión alta.
- Riesgo de alucinación incrementado por la pérdida de precisión en pesos de atención y MLP.
- El modelo base recomienda ajustar parámetros de muestreo y fijar `presence_penalty` a 1,5 para evitar repeticiones infinitas; con 3 bits este riesgo puede acentuarse.
- Restricción de plataforma: el formato MLX solo se ejecuta de forma nativa en Apple Silicon; no hay soporte CUDA declarado.
- La ficha no detalla los idiomas evaluados en esta cuantización; el multilingüismo declarado corresponde al modelo base y puede degradarse con 3 bits.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar el cumplimiento de las condiciones del modelo base Qwen3-1.7B.
- El recuento de parámetros de la ficha de Hugging Face no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Paper de Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Repositorio de tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
