# psychometrics-ai/seedling-124m-mamba

## Resumen

Seedling-124m-mamba es un modelo de lenguaje de 125,2 millones de parámetros desarrollado por psychometrics-ai como parte de la suite Seedling, un conjunto de modelos de comparación controlada destinado a la investigación psicométrica de arquitecturas de lenguaje. El modelo emplea una arquitectura puramente Mamba-2 (state space model), sin capas de atención ni capas feed-forward independientes, lo que lo convierte en una alternativa no transformer dentro de un experimento diseñado para aislar el efecto de la arquitectura.

La relevancia del modelo es metodológica: todos los modelos de la suite Seedling vieron exactamente los mismos 20.000 millones de tokens, en el mismo orden, con el mismo tokenizador y la misma semilla aleatoria (1974), lo que permite comparar arquitecturas (Mamba-2 frente a transformers) sin la confusión habitual de diferencias en datos o entrenamiento. El modelo se publica sin ajuste de instrucciones y con 11 checkpoints intermedios accesibles como ramas del repositorio, pensados para estudiar cómo emergen ciertos comportamientos durante el pretraining.

La ventana de contexto de entrenamiento es de 1.024 tokens, el repositorio ocupa 5,5 GB y la licencia es MIT, lo que facilita su uso en investigación y experimentación sin restricciones comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mamba-2 (state space model), 23 bloques con RMSNorm + mixer Mamba-2 |
| Parámetros totales | 125.236.600 (125,2 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar vía Transformers) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo consta de 23 bloques, cada uno de los cuales aplica RMSNorm seguido de un mixer de espacio de estados Mamba-2. No contiene capas de atención ni capas feed-forward separadas, y las embeddings de entrada y salida comparten pesos. Las dimensiones internas son: 768 dimensiones de embedding, 24 cabezas de espacio de estados, dimensión de cabeza 64 y dimensión de estado 128. La longitud de secuencia durante el entrenamiento fue de 1.024 tokens.

El entrenamiento utilizó una mezcla al 50 % de FineWeb y FineWeb-Edu (ambos bajo licencia ODC-By 1.0), con un tokenizador BPE a nivel de byte entrenado sobre OpenWebText, compartido por toda la suite Seedling. Se realizaron 76.293 pasos de 262.144 tokens cada uno (20.000 millones de tokens en total). El optimizador fue AdamW con weight decay 0,1 y betas (0,9; 0,95); la tasa de aprendizaje subió linealmente hasta 0,0006 en 200 pasos y después siguió un schedule coseno hasta 0,00006. El entrenamiento se ejecutó en una NVIDIA H100 80GB HBM3 durante 38,09 horas, con un coste estimado de 168,38 USD (165,80 USD correspondientes solo a los pasos de entrenamiento). No se menciona RLHF ni DPO: es un modelo únicamente preentrenado.

## Capacidades

- Generación de texto autoregresiva en inglés, sin ajuste de instrucciones (modelo base).
- Razonamiento básico de secuencias y completado de patrones (90,9 % de acierto en la tarea "Next in a sequence" con 3 ejemplos).
- Conocimiento gramatical y sintáctico del inglés (81,0 % en BLiMP, 0-shot).
- Razonamiento matemático elemental limitado (20,0 % en matemáticas escritas y 45,0 % en matemáticas con opciones, 3-shot).
- Comprensión de sentido físico y ciencia elemental (66,2 % en PIQA, 53,2 % en ARC-Easy, 0-shot).
- No dispone de soporte de tool calling ni function calling (modelo base sin ajuste).
- No dispone de capacidades de agente ni de razonamiento multi-paso entrenado.
- Capacidades multilingües limitadas al inglés.
- No tiene modo de razonamiento (thinking), visión ni audio.
- Ofrece 11 checkpoints intermedios (0, 10M, 30M, 100M, 300M, 1B, 3B, 7B, 10B, 15B y 20B) para estudiar la evolución del comportamiento durante el pretraining.

## Casos de uso

- Investigación psicométrica del pretraining: el modelo permite estudiar en qué punto del entrenamiento emergen patrones de respuesta a ítems de tests psicológicos, gracias a los 11 checkpoints intermedios accesibles como ramas del repositorio.
- Comparación controlada de arquitecturas: al compartir datos, orden, tokenizador y semilla con el resto de la suite Seedling, sirve para aislar el efecto de Mamba-2 frente a transformers en tareas de lenguaje.
- Evaluación de modelos de espacio de estados en contextos cortos: con 1.024 tokens de contexto, es adecuado para experimentos sobre eficiencia computacional y escalado de SSMs en lugar de atención.
- Generación de texto de dominio general en inglés: puede usarse como modelo base para completar texto o generar continuaciones en tareas de investigación, aunque sin garantías de calidad para producción.
- Estudio de bits per byte y perplejidad: su rendimiento de 0,944 bits per byte en WikiText-2 lo convierte en una referencia reproducible para comparar métricas de compresión de lenguaje.
- Docencia y reproducción de experimentos: el código de entrenamiento y los checkpoints permiten reproducir el pipeline completo (tokenizador, datos, hiperparámetros) con un coste de GPU de aproximadamente 168 USD en una H100.
- Punto de partida para fine-tuning: al ser un modelo base con licencia MIT, puede servir como inicialización para experimentos de ajuste supervisado en tareas concretas de investigación.

## Benchmarks y rendimiento

El checkpoint final (20B) obtuvo 0,944 bits per byte en los 62 artículos del conjunto de test de WikiText-2 (zero-shot) y una pérdida de validación de 3,090 (perplejidad 21,966).

| Tarea | Shots | Ítems | Precisión |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0 % |
| Matemáticas graduadas, escritas | 3 | 60 | 20,0 % |
| Matemáticas graduadas, con opciones | 3 | 60 | 45,0 % |
| Siguiente en una secuencia | 3 | 33 | 90,9 % |
| Siguiente primo | 3 | 21 | 28,6 % |
| Gramática (BLiMP) | 0 | 3.350 | 81,0 % |
| Última palabra (LAMBADA) | 0 | 500 | 33,4 % |
| Final de historia (HellaSwag) | 0 | 500 | 41,8 % |
| Sentido físico (PIQA) | 0 | 500 | 66,2 % |
| Ciencia (ARC-Easy) | 0 | 500 | 53,2 % |

BLiMP cubre 50 pares de frases por subtest en 67 subtests. LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 ítems de cada uno; HellaSwag se limita a ActivityNet y tanto HellaSwag como PIQA usan precisión normalizada por longitud. La model card incluye una figura comparativa con seis modelos abiertos (dos tamaños de GPT-2, SmolLM2 y Pythia) en WikiText-2 y nueve tests de precisión, pero los valores numéricos de esa comparación no se detallan en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en float32 (125 M de parámetros), alrededor de 0,25 GB en fp16/bf16 y menos de 0,2 GB con cuantización de 8 o 4 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo se validó en CPU con Transformers 5.27.1.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en hardware integrado.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` y `AutoTokenizer` (verificado con código remoto desactivado); al ser una arquitectura Mamba-2, la compatibilidad con vLLM, llama.cpp u Ollama no está confirmada en la información disponible.
- Latencia y throughput estimados: no disponibles; el tamaño de 125 M permite inferencia muy rápida en CPU y GPU, pero no se publican cifras concretas.
- Coste de entrenamiento de referencia: 38,09 horas en una NVIDIA H100 80GB HBM3, unos 168,38 USD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| seedling-124m-mamba | 125,2 M | 1.024 tokens | Mamba-2 (SSM) | MIT | Hugging Face, 11 checkpoints |
| GPT-2 (small) | 124 M | 1.024 tokens | Transformer | MIT | Hugging Face |
| SmolLM2 (135M) | 135 M | 2.048 tokens (según versión) | Transformer | Apache 2.0 | Hugging Face |
| Pythia (160M) | 162 M | 2.048 tokens | Transformer | Apache 2.0 | Hugging Face |

La model card indica que el modelo se comparó con dos tamaños de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve tests de precisión, pero los resultados numéricos de esa comparación no están disponibles en el texto proporcionado. La diferencia clave frente a las alternativas es la arquitectura Mamba-2 sin atención, y el diseño experimental controlado (mismos datos, orden y semilla) que los modelos comparables no ofrecen.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: puede generar texto inexacto o sesgado y no sigue instrucciones de forma fiable.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para tareas que requieran contexto largo.
- Solo entrenado en inglés; no hay soporte multilingüe.
- Riesgo de alucinación alto por su tamaño y ausencia de ajuste; los resultados en matemáticas (0 % en la tabla del 9, 20 % en matemáticas escritas) y en LAMBADA (33,4 %) son bajos.
- La model card advierte explícitamente de que las respuestas del modelo no demuestran que tenga rasgos psicológicos humanos y de que no está validado para evaluar personas.
- Cada arquitectura de la suite tiene una única semilla de entrenamiento, por lo que los resultados no cuantifican la variación entre semillas.
- Licencia MIT: permite uso comercial, pero el modelo no está validado para producción y su calidad es propia de un modelo de investigación de 125 M.
- Los pesos están en safetensors con librería transformers; la compatibilidad con motores de inferencia optimizados para Mamba-2 no está documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-mamba
- Checkpoint para continuar entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-training
- Colección de la suite Seedling: https://huggingface.co/collections/psychometrics-ai/the-seedling-suite
- Código fuente y de entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/mamba
- Sitio del autor: https://psychometrics.ai/
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Corpus OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2406.17557
