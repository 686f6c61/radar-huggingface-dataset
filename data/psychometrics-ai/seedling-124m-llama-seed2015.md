# psychometrics-ai/seedling-124m-llama-seed2015

## Resumen
Seedling-124m-llama-seed2015 es un modelo de lenguaje de tipo decoder-only con arquitectura Llama, desarrollado por psychometrics-ai, que forma parte de la suite Seedling: un conjunto de modelos entrenados con datos, tokenizador y configuracion identicos para comparar arquitecturas y semillas en investigacion psicometrica. Concretamente, este checkpoint es una de las cuatro variantes de 124M con la misma arquitectura Llama, diferenciandose unicamente en la semilla aleatoria de inicializacion de pesos (2015).

El modelo se entreno sobre 20.000 millones de tokens procedentes de una mezcla al 50% de FineWeb y FineWeb-Edu, con una ventana de contexto de 1.024 tokens y 124,8 millones de parametros. Su interes no radica en la capacidad generativa, sino en el diseno experimental: preserva 87 checkpoints a lo largo del entrenamiento (desde la inicializacion hasta 20B tokens), lo que permite estudiar como emergen patrones de respuesta a items de tests psicometricos durante el preentrenamiento.

Es relevante en el contexto actual de investigacion sobre interpretabilidad y evaluacion de comportamiento en LLMs pequenos, donde la reproducibilidad controlada (mismos datos, mismo orden, mismo tokenizador, distintas semillas y arquitecturas) permite aislar el efecto de variables arquitectonicas frente al azar de inicializacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama decoder-only (GQA, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 124.766.976 (124,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (transformers) |

Detalles arquitectonicos adicionales: 12 capas de decoder, dimension de embedding 768, 12 cabezas de atencion y 4 cabezas clave/valor.

## Arquitectura y entrenamiento
Modelo transformer decoder-only de estilo Llama con atencion de consulta agrupada (GQA: 12 cabezas Q, 4 cabezas KV), embeddings posicionales rotatorios (RoPE), normalizacion RMSNorm y activaciones SwiGLU. La ventana de contexto es de 1.024 tokens. La arquitectura es identica entre las cuatro variantes de semilla del modelo de 124M, y el tokenizador (BPE a nivel de byte entrenado sobre OpenWebText) es compartido por toda la suite Seedling.

El entrenamiento consumio 20.000 millones de tokens en 76.293 pasos de 262.144 tokens cada uno, sobre una mezcla al 50% de FineWeb y FineWeb-Edu (ambos con licencia ODC-By 1.0). Se optimizo con AdamW (weight decay 0,1; betas 0,9 y 0,95), con calentamiento lineal de 200 pasos hasta un learning rate de 6e-4 y posterior decaimiento coseno hasta 6e-5. El coste estimado fue de 69,49 USD en una unica NVIDIA A100-SXM4-80GB durante 31,73 horas. Se conservaron 87 checkpoints a lo largo del entrenamiento (ramas del repositorio), desde la inicializacion hasta 20B tokens, lo que constituye una herramienta de investigacion sobre dinamica de aprendizaje.

## Capacidades
- Generacion de texto autoregresiva en ingles con ventana de 1.024 tokens.
- Razonamiento basico de secuencias (tarea "next in a sequence": 84,8% de acierto con 3 ejemplos).
- Juicios gramaticales en ingles (BLiMP: 80,4% de precision).
- Sentido fisico basico (PIQA: 65,6%) y comprension de sentido comun elemental (HellaSwag: 43,2%).
- Utilidad limitada en matematicas y conteo (tabla del 9: 0%; matematicas graduadas: 13,3%-30,0%).
- No dispone de soporte documentado de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente.
- Multilingue: no; solo ingles.

## Casos de uso
- Investigacion psicometrica sobre emergencia de patrones: usar los 87 checkpoints de branches (`0`, `1B`, `5B`, `10B`... `20B`) para trazar cuando aparecen comportamientos similares a respuestas de items psicometricos durante el preentrenamiento.
- Estudio de variabilidad por semilla: comparar `seed2015` con `seed1974`, `seed2012` y `seed2026` bajo condiciones identicas para cuantificar cuanta varianza proviene unicamente de la inicializacion de pesos.
- Comparativa arquitectonica controlada: frente a otros modelos de la suite Seedling de distinta arquitectura, manteniendo datos, orden, tokenizador y presupuesto de tokens constantes.
- Experimentos de decodificacion especulativa o destilacion a escala de laboratorio: por su tamano (124,8M) cabe en una GPU consumer y permite iterar rapidamente sobre tecnicas de inferencia.
- Baselines academicos de evaluacion: usar como referencia de perdida (validation loss 3,128; perplexity 22,831) y bpb (0,952 en WikiText-2) para modelos pequenos entrenados a 20B tokens.
- Investigacion sobre dinamica de aprendizaje: analizar la curva de perdida y las curvas de rendimiento en las nueve tareas de precision a lo largo de los 20B tokens, dado el muestreo denso de checkpoints (cada 25M, 50M, 250M y 500M tokens segun tramo).

## Benchmarks y rendimiento

| Tarea | Shots | Items | Precision |
|---|---:|---:|---:|
| WikiText-2 (bits per byte) | 0 | 62 articulos | 0,952 (menor es mejor) |
| Tabla del 9 | 3 | 12 | 0,0% |
| Matematicas graduadas, escritas | 3 | 60 | 13,3% |
| Matematicas graduadas, iterativas | 3 | 60 | 30,0% |
| Siguiente elemento en secuencia | 3 | 33 | 84,8% |
| Siguiente numero primo | 3 | 21 | 4,8% |
| Gramatica (BLiMP) | 0 | 3.350 | 80,4% |
| Ultima palabra (LAMBADA) | 0 | 500 | 34,4% |
| Final de historia (HellaSwag) | 0 | 500 | 43,2% |
| Sentido fisico (PIQA) | 0 | 500 | 65,6% |
| Ciencia (ARC-Easy) | 0 | 500 | 50,6% |

Metricas de validacion del checkpoint final (20B): loss 3,128 y perplexity 22,831. El autor incluye una figura comparativa frente a dos tamanos de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve tests de precision, pero los valores numericos no aparecen en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia en fp32: aproximadamente 0,5 GB de pesos (124,8M parametros); en fp32 son ~500 MB, y en fp16/bf16 ~250 MB.
- GPU recomendadas: cualquier GPU consumer es suficiente; la referencia de entrenamiento fue una NVIDIA A100-SXM4-80GB por razones de velocidad, no de capacidad.
- Cabe holgadamente en GPUs consumer (RTX 3060, RTX 4090, incluso GPUs integradas con mmap en CPU).
- Opciones de despliegue: transformers (soporte nativo, tags `text-generation-inference` y `endpoints_compatible`), compatible con text-generation-inference; llama.cpp, Ollama y vLLM no estan documentados en la informacion proporcionada (no disponible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada. A titulo orientativo, por su tamano (124,8M) la inferencia es del orden de milisegundos por token en GPU consumer, pero no se han publicado numeros concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| seedling-124m-llama-seed2015 | 124,8M | 1.024 | MIT | Este modelo |
| GPT-2 (1 tamanos comparados en la figura del autor) | no disponible | no disponible | no disponible | Comparado en WikiText-2 y nueve tests de precision (valores no disponibles) |
| SmolLM2 (dos tamanos) | no disponible | no disponible | no disponible | Comparado en la misma figura del autor |
| Pythia (dos tamanos) | no disponible | no disponible | no disponible | Comparado en la misma figura del autor |

La model card indica que el autor ha comparado este modelo con dos tamanos cada uno de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve tests de precision, pero no se ofrecen los valores numericos detallados en la informacion disponible. Otros miembros de la misma suite con arquitectura identica y distintas semillas: seedling-124m-llama (seed 1974, con 11 checkpoints), seedling-124m-llama-seed2012 y seedling-124m-llama-seed2026 (ambos con 87 checkpoints).

## Limitaciones y advertencias
- Modelo de investigacion: la model card describe su uso previsto para estudiar la emergencia de patrones en tests psicometricos durante el preentrenamiento; no esta pensado para uso en produccion.
- Riesgo alto de alucinacion en generacion abierta: con 124,8M de parametros y 20B tokens de entrenamiento, la calidad generativa y la coherencia a largo plazo son muy limitadas.
- Competencia matematica practicamente nula (0% en tabla del 9; 4,8% en siguiente primo).
- Solo ingles; no se ha entrenado ni evaluado en castellano u otros idiomas.
- Contexto muy corto (1.024 tokens), insuficiente para tareas de razonamiento multi-paso o documentos largos.
- Sin soporte documentado de tool calling, agentes, modo thinking, vision ni audio.
- Sesgos: hereda los sesgos presentes en FineWeb y FineWeb-Edu (datos web en ingles); la model card no documenta analisis especifico de sesgos.
- Aunque la licencia MIT permite uso comercial, la finalidad declarada es de investigacion y su calidad limita su utilidad practica fuera de ese ambito.
- El repo ocupa 43,4 GB debido a los 87 checkpoints en distintas ramas; descargar la rama `main` (20B) no requiere bajar todo el repositorio, pero las revisiones intermedias incrementan el espacio en disco.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2015
- Checkpoint de entrenamiento (para continuar): https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2015-training
- Variante semilla 1974: https://huggingface.co/psychometrics-ai/seedling-124m-llama
- Variante semilla 2012: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2012
- Variante semilla 2026: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2026
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper referenciado (arXiv:2406.17557): https://arxiv.org/abs/2406.17557
- OpenWebText (tokenizador): http://Skylion007.github.io/OpenWebTextCorpus
