# SSSASDA4353535/idk325-ckpt

## Resumen

NanoReasoner-300M es un modelo de lenguaje de 352.321.602 parámetros entrenado desde pesos aleatorios por el usuario SSSASDA4353535, orientado a razonamiento matemático y generación de código Python. El entrenamiento se realizó en GPUs Modal (B200 y H100) y Google Colab, y está diseñado explícitamente para inferencia local en una GTX 1050 Ti de 4 GB. El proyecto nace como experimento para comprobar si un agente de código basado en LLM puede diseñar, entrenar y evaluar otro LLM desde cero con un presupuesto ajustado; la versión v2 se plantea como la prueba real de calidad.

La arquitectura es un transformer decoder de 24 capas con d_model=1024, 16 cabezas de consulta y 4 de clave/valor (GQA 4:1), MLP ReLU² de 4096, QK-Norm por cabeza, skips tipo U-Net y mezclas de residuo x0. Emplea atención deslizante de 256 tokens en 18 capas y atención completa de 2048 tokens cada 4 capas con FlexAttention. El tokenizador es un SuperBPE propio de 49.152 tokens con separación de dígitos individuales y tokens de control think fijos.

El modelo se distribuye con pesos en formato PyTorch (.pt) y licencia Apache 2.0. Su relevancia actual es doble: por un lado, documenta con detalle un pipeline completo de preentrenamiento, midtraining, SFT y GRPO sobre un presupuesto mínimo; por otro, establece una línea base reproducible para estudiar optimizadores Muon, atención híbrida y decodificación con KV cache y CUDA Graphs en hardware de gama muy baja.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, 24 capas, d_model=1024, GQA 4:1, MLP ReLU², QK-Norm, skips U-Net, atención deslizante 256 en 18 capas y completa 2048 cada 4 capas (FlexAttention) |
| Parámetros totales | 352.321.602 (264,24M en bloques transformer, 50,33M en embedding ligado 49.152×1024, 37,75M en 3 tablas value_embeds compartidas, 66 escalares aprendidos) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (atención completa cada 4 capas); ventana deslizante de 256 en el resto |
| Tipos de cuantización | no disponible (solo se documenta inferencia en float32) |
| Idiomas soportados | inglés (tag `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints `pretrain_final.pt`, `midtrain_final.pt`, `sft_v4_1_final.pt`, `grpo_v4_1_final.pt`, `sft_v4_4_final.pt`) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de transformer decoder con varias decisiones poco habituales en modelos pequeños. Los 24 bloques usan d_model=1024 con 16 cabezas de consulta y 4 de clave/valor, MLP con activación ReLU² de dimensión 4096, QK-Norm por cabeza y conexiones residuales tipo U-Net con mezclas x0. La atención combina ventana deslizante de 256 tokens en 18 capas con atención completa de 2048 tokens cada 4 capas, implementada con FlexAttention. El tokenizador es un SuperBPE propio de 49.152 tokens con separación de dígitos individuales (0 a 9) y tokens de control think fijos, lo que facilita el razonamiento aritmético paso a paso.

El entrenamiento se organiza en tres etapas. El preentrenamiento cubre 65.000 pasos (8,52B tokens) sobre FineWeb-Edu, Cosmopedia v2, FineMath 4+ y CodeParrot Clean. El midtraining o cooldown añade 8.000 pasos de annealing (1,07B tokens) centrados en matemáticas, Python y ejercicios aritméticos, hasta 9,59B tokens totales. Sobre esa base se aplica SFT (1.600 pasos, val_loss=0,4751) y, en una rama temprana, 150 pasos de GRPO. El optimizador es MuonWithAdamW: Muon con ortogonalización Polar Express Newton-Schulz de 5 pasos y escalado RMS Moonlight sobre pesos 2D, más AdamW fusionado en embeddings y escalares.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, con modo de razonamiento explícito delimitado por etiquetas think.
- Generación de código Python, incluyendo resolución de problemas estilo MBPP.
- Aritmética con separación de dígitos individuales gracias al tokenizador SuperBPE.
- Razonamiento multi-paso con cierre controlado de la etiqueta think (99,01% de cierres correctos en el checkpoint SFT recomendado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: decodificación con KV cache y CUDA Graphs para inferencia local; no se documentan visión ni audio.

## Casos de uso

- Evaluación de pipelines de razonamiento matemático en local: el modelo cabe en una GTX 1050 Ti de 4 GB y permite reproducir experimentos de GSM8K con `chat.py` a 33,4–49,2 tok/s en float32, útil para validar técnicas de prompting o decodificación sin coste de nube.
- Generación de código Python en entornos con recursos mínimos: con 16,67% de Pass@4 en MBPP, sirve para autocompletar fragmentos o resolver problemas sencillos en cuadernos y scripts de formación.
- Investigación sobre optimizadores Muon: el proyecto documenta la configuración MuonWithAdamW con Polar Express Newton-Schulz y escalado Moonlight, lo que permite reproducir ablaciones sobre modelos pequeños.
- Estudio de atención híbrida deslizante/completa: la combinación de ventana de 256 en 18 capas y atención completa 2048 cada 4 capas con FlexAttention es un caso práctico para medir el equilibrio entre coste y calidad en contextos de 2K.
- Docencia y divulgación: al ser un modelo de 352M entrenado desde cero con checkpoints intermedios y benchmarks publicados, sirve para explicar las etapas de pretrain, midtrain, SFT y GRPO con datos reales.
- Base para destilación y experimentos de v2: el plan de v2 contempla destilación desde thinkingmachines/Inkling-2-Mini con vLLM y decodificación especulativa DSpark, ya probada en Modal B200 a 2.244 tok/s de salida.

## Benchmarks y rendimiento

GSM8K completo (1.319 problemas, greedy, temp=0,0, max_new_tokens=512):

| Checkpoint | Precisión estricta | Precisión flex | Cierre think | Límite 512 alcanzado |
|---|---|---|---|---|
| sft_v4_1_final.pt | 26/1319 (1,97%) | 33/1319 (2,50%) | 80,44% | 259 |
| grpo_v4_1_final.pt | 37/1319 (2,81%) | 38/1319 (2,88%) | 94,92% | 71 |
| sft_v4_4_final.pt | 92/1319 (6,97%) | 93/1319 (7,05%) | 99,01% | 11 |

Held-out 24 GSM8K + 12 MBPP (k=4, temp=0,65):

| Checkpoint | Pass@1 global | Pass@4 global | Pass@4 matemáticas | Pass@4 código | Cierre think |
|---|---|---|---|---|---|
| sft_v4_1_final.pt | 2,08% | 8,33% | 8,33% | 8,33% | 96,53% |
| grpo_v4_1_final.pt | 4,2% | 13,9% | 16,7% | 8,3% | 98,6% |
| sft_v4_4_final.pt | 7,64% | 22,22% | 25,00% | 16,67% | 100,0% |

lm-eval zero-shot (124.839 pares por checkpoint):

| Benchmark | pretrain_final.pt | midtrain_final.pt | sft_v4_1_final.pt | grpo_v4_1_final.pt |
|---|---|---|---|---|
| arc_easy | 42,17 | 45,24 | 40,03 | 39,69 |
| arc_challenge | 24,49 | 25,34 | 25,26 | 25,17 |
| piqa | 59,30 | 58,27 | 59,74 | 59,90 |
| hellaswag | 31,13 | 30,64 | 30,72 | 30,66 |
| winogrande | 49,49 | 49,72 | 48,54 | 49,72 |
| openbookqa | 26,20 | 29,00 | 27,20 | 26,80 |
| mmlu_continuation | 24,91 | 25,20 | 24,63 | 24,48 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB en float32 para los 352M parámetros, más overhead de KV cache y activaciones; el autor confirma funcionamiento en una GTX 1050 Ti de 4 GB.
- GPU recomendadas: GTX 1050 Ti (4 GB) como mínimo validado; cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060) debería funcionar con holgura.
- Cabe en GPU consumer: sí, validado en GTX 1050 Ti de 4 GB.
- Opciones de despliegue: script `chat.py` del repositorio con decodificación KV-cached y CUDA Graphs; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 33,4–49,2 tok/s en float32 sobre GTX 1050 Ti con `sft_v4_4_final.pt`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NanoReasoner-300M (sft_v4_4) | 352M | 2048 | 6,97% greedy; 25,0% Pass@4 | 16,67% Pass@4 | Apache 2.0 | Pesos .pt en Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | no disponible en la información | no disponible en la información | Apache 2.0 | Pesos safetensors, GGUF, amplio soporte |
| SmolLM2-360M | 362M | 8192 | no disponible en la información | no disponible en la información | Apache 2.0 | Pesos safetensors, GGUF, Ollama |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los datos de Qwen2.5-0.5B y SmolLM2-360M se incluyen solo como referencia de categoría y tamaño.

## Limitaciones y advertencias

- Rendimiento muy bajo en razonamiento: 6,97% de precisión estricta en GSM8K completo y 16,67% de Pass@4 en MBPP; no es adecuado para producción en tareas matemáticas o de código reales.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre FineWeb-Edu, Cosmopedia v2, FineMath 4+ y CodeParrot Clean, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: alto en preguntas abiertas; los benchmarks lm-eval muestran resultados cercanos al azar en MMLU continuation (24–25%) y HellaSwag (30–31%).
- Limitación de contexto: 2048 tokens con atención completa solo cada 4 capas; 18 capas usan ventana deslizante de 256 tokens, lo que restringe el razonamiento sobre contextos largos.
- Limitación de idioma: solo inglés según la model card; no se garantiza comportamiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no ofrece garantías de calidad para producción.
- Caveat de producción: el 25% de los pesos está fuera de los bloques transformer (88,1M en embeddings y value_embeds), lo que reduce la capacidad efectiva; el autor lo señala como cuello de botella para v2.
- Formato de pesos: solo `.pt` de PyTorch; no hay GGUF ni safetensors publicados, lo que complica el despliegue con herramientas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SSSASDA4353535/idk325-ckpt
- Metodología de benchmarks: `NANO_REASONER_V1_BENCHMARKS.md` (referenciado en la model card, no enlazado)
- Plan de v2: `NANO_REASONER_V2_600M_PLAN.md` (referenciado en la model card, no enlazado)
- Script de chat: `chat.py` (incluido en el repositorio)
- Script de destilación: `distill_test_inkling2_modal.py` (incluido en el repositorio)
