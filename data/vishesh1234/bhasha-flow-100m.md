# vishesh1234/bhasha-flow-100m

## Resumen

Bhasha Flow 100M es un modelo de lenguaje experimental de 100 millones de parámetros que emplea flow matching (difusión continua) en lugar de la generación autorregresiva token a token. Lo desarrolla el usuario vishesh1234 como artefacto de investigación y su resultado principal es negativo: el modelo no produce texto coherente. En lugar de predecir el siguiente token de izquierda a derecha, parte de ruido gaussiano en el espacio de embeddings y desruidifica una ventana completa de 256 tokens de golpe, para luego leer los tokens con una cabeza de entropía cruzada.

El modelo se entrena sobre TinyStories (un corpus sintético de cuentos infantiles simples) con una arquitectura transformer de 12 capas, anchura 768 y 12 cabezas de atención, con una longitud de contexto de 256 tokens y un tokenizador BPE de 8.192 tokens. Existen dos ejecuciones: la run 1 (Bhasha Flow) y la run 2 (BVFM), esta última inspirada en la receta FLUNG de Black Forest Labs e incorporando difusión por bloques, self-conditioning, adaLN-Zero y EMA.

Su relevancia es doble. Por un lado, documenta con métricas concretas por qué el flow matching continuo a esta escala falla como modelo de lenguaje: los tokens son legibles sin contexto y el modelo apenas aprovecha el prefijo limpio. Por otro, sirve como referencia metodológica para quienes investigan alternativas a la decodificación autorregresiva, con código, checkpoints y logs de entrenamiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con flow matching (difusión continua en espacio de embeddings); run 2 añade difusión por bloques con máscara block-causal |
| Parametros totales | 100M (aproximado, según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en bf16; no se publican GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), `model_bf16.pt` para run 1 y `bvfm/bvfm-100m.pt` para run 2; checkpoint completo en `ckpt.pt` |

## Arquitectura y entrenamiento

La run 1 es un transformer de 12 capas, anchura 768 y 12 cabezas de atención, con contexto de 256 tokens. El modelo parte de ruido gaussiano en el espacio de embeddings y aprende un campo de flujo que desruidifica la ventana completa de tokens; después una cabeza de entropía cruzada convierte los embeddings denoised en tokens. Se entrenó sobre TinyStories (~2B tokens) con un schedule de ruido uniforme en t y una escala de embedding de √d (27,7), durante 30 minutos en 8× RTX 4090.

La run 2 (BVFM) sigue la receta publicada por Black Forest Labs para FLUNG (reimplementación propia, no su código). Cambia el schedule de ruido a logit-normal centrado en la frontera de decodificabilidad con un 5% de colas, reduce la escala de embedding a 1,2 e incorpora difusión por bloques (bloque de 32, máscara block-causal), self-conditioning, adaLN-Zero y EMA 0.999. Se entrenó sobre ~1B tokens de TinyStories durante 54 minutos en el mismo hardware. El coste total del proyecto fue de aproximadamente 9 dólares en GPU alquilada.

## Capacidades

- Generación de texto: nominalmente soportada por el pipeline `text-generation`, pero en la práctica produce ensalada de palabras ("word salad") según el propio autor.
- Razonamiento, código y matemáticas: no evaluadas y no fiables dado el fallo de coherencia.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: solo inglés (tokenizador y datos en inglés).
- Capacidades especiales: ninguna. El interés es exclusivamente de investigación sobre flow matching como alternativa a la generación autorregresiva.

## Casos de uso

- Investigación sobre modelos de difusión de lenguaje: el repositorio sirve como base reproducible para estudiar por qué el flow matching continuo falla a pequeña escala, con código, checkpoints y logs disponibles.
- Reproducción de resultados negativos: permite replicar el experimento y el benchmark de gen-PPL con GPT-2 medium como evaluador, útil para validar hipótesis sobre schedules de ruido.
- Estudio de schedules de ruido: la comparación entre schedule uniforme (run 1) y logit-normal con colas (run 2) permite analizar el efecto en la decodificabilidad de tokens.
- Análisis de uso de contexto: el experimento de contexto real frente a contexto barajado (gap de ~1 nat) es un caso de estudio sobre cómo medir dependencia del prefijo en modelos no autorregresivos.
- Docencia y divulgación: ejemplo didáctico de flow matching aplicado a texto, con métricas claras y bajo coste computacional (~9 dólares).
- Punto de partida para variantes con ruido discreto: el autor sugiere que una alternativa sería un proceso de ruido discreto tipo masked diffusion, y este repositorio sirve como baseline para comparar.

## Benchmarks y rendimiento

Benchmark del autor: 16 prompts, 2 continuaciones cada uno (32 por modelo), primeras 50 palabras, puntuadas con GPT-2 medium (gen-PPL, menor es mejor).

| Modelo | gen-PPL |
|---|---|
| TinyStories-33M | 12,8 |
| TinyStories-8M | 14,6 |
| GPT-2 small | 78,4 |
| BVFM, run 2 (`bvfm/`) | 811 |
| Bhasha Flow, run 1 (raíz) | 1.202 |

Precisión de token frente a nivel de ruido, run 1 (32 ventanas de validación, sin prefijo limpio):

| Nivel de ruido t | 0,02 | 0,05 | 0,10 | 0,15 | ≥ 0,20 |
|---|---|---|---|---|---|
| Precisión de token | 10% | 22% | 73% | 97% | 100% |

Entropía cruzada del siguiente token (nats) a t=0 tras 64 tokens limpios:

| Variante | Contexto real | Contexto barajado | Diferencia |
|---|---|---|---|
| Run 1 | 5,32 | 6,86 | 1,54 |
| Anneal, sin rescale | 5,74 | 6,39 | 0,65 |
| Anneal + rescale | 5,48 | 6,66 | 1,18 |
| BVFM (run 2) | 5,19 | 6,37 | 1,18 |

Una predicción uniforme sobre el vocabulario de 8.192 tokens equivale a 9,0 nats.

## Requisitos de hardware

- VRAM estimada: el modelo de 100M en bf16 ocupa aproximadamente 200 MB de pesos; con overhead de activaciones y ventana de 256 tokens cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se hizo en 8× RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: scripts propios en PyTorch (`flowlm.py` para run 1 y `bvfm/bvfm.py` para run 2); no hay integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El tamaño del repo (7,7 GB) se debe a checkpoints de entrenamiento, no a los pesos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | gen-PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bhasha Flow 100M (run 1) | ~100M | 256 | 1.202 | MIT | Hugging Face |
| BVFM 100M (run 2) | ~100M | 256 | 811 | MIT | Hugging Face |
| TinyStories-33M | 33M | no disponible | 12,8 | no disponible | Hugging Face |
| TinyStories-8M | 8M | no disponible | 14,6 | no disponible | Hugging Face |
| GPT-2 small | 124M | 1.024 | 78,4 | MIT | Hugging Face |

La comparación es ilustrativa del fallo del enfoque: modelos autorregresivos mucho más pequeños obtienen un gen-PPL entre uno y dos órdenes de magnitud inferior.

## Limitaciones y advertencias

- El modelo no genera texto coherente; el propio autor lo declara un resultado negativo y no un LM utilizable.
- Sesgos conocidos: no evaluados; el corpus TinyStories es sintético y de dominio muy restringido.
- Riesgo de alucinación: irrelevante en la práctica porque la salida ya es incoherente.
- Limitaciones de contexto: solo 256 tokens y el modelo apenas aprovecha el prefijo (diferencia de ~1 nat frente a contexto barajado).
- Limitaciones de idioma: solo inglés.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo no es apto para producción.
- Caveat técnico: el benchmark se basa en 32 continuaciones por modelo y un evaluador (GPT-2 medium), por lo que las cifras son indicativas y no comparables con benchmarks estándar como MMLU o HumanEval.
- Advertencia de despliegue: no debe integrarse en pipelines de producción ni presentarse como generador de texto funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishesh1234/bhasha-flow-100m
- Write-up completo con gráficos interactivos: https://awww.si/understanding/bhasha-flow/
- Receta FLUNG de Black Forest Labs: https://bfl.ai/research/flung
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
