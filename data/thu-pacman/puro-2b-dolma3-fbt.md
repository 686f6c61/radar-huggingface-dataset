# thu-pacman/Puro-2B-Dolma3-FBT

## Resumen

Puro-2B-Dolma3-FBT es un modelo de lenguaje base de 2.040 millones de parámetros desarrollado por el grupo thu-pacman (Universidad de Tsinghua). Se trata de un modelo de continuación de Puro-2B-Base entrenado sobre el dataset allenai/dolma3_dolmino_mix-100B-1125, con un presupuesto de 116.530 millones de tokens de entrada. Su particularidad es una arquitectura de retroalimentación (feedback) de pesos compartidos: las dos pasadas del decodificador se entrenan conjuntamente minimizando la media de sus pérdidas de siguiente token.

El modelo resuelve el problema de mejorar la calidad de un modelo base sin aumentar el número de parámetros del decodificador, reutilizando las 28 capas en dos pasadas sucesivas. El módulo de retroalimentación añade solo unos 8,39 millones de parámetros, lo que lo mantiene dentro de la categoría de 2B. La ventana de contexto es de 4.096 tokens, con vocabulario de 151.936 entradas y precisión de pesos BF16.

Es relevante ahora porque ofrece dos modos de inferencia sobre el mismo checkpoint: K2 (por defecto, dos pasadas completas por token) y Fused (una sola pasada en decodificación, con la mitad de caché KV y hasta 1,99 veces más velocidad de decodificación). No está ajustado a instrucciones ni usa plantilla de chat, por lo que su uso previsto es la continuación de texto sin formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder autoregresivo con doble pasada de retroalimentación y pesos compartidos (28 capas) |
| Parametros totales | 2.040.132.608 (2,04B) |
| Parametros activos | No aplica (no es MoE); el modulo de feedback anade aproximadamente 8,39M |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder autoregresivo de 28 capas, con dimensiones ocultas de 2.048, feed-forward de 6.144, 16 cabezas de atencion y 8 cabezas de clave-valor (GQA). La innovacion principal es la arquitectura de retroalimentacion: ambas pasadas comparten las 28 capas del decodificador. En cada posicion, una compuerta residual aprendida combina la representacion de primera pasada del token anterior con el embedding del token actual para producir la segunda pasada. El desplazamiento de un token preserva la causalidad y el estado de retroalimentacion se reinicia en cada documento.

El entrenamiento consistio en una continuacion sobre el dataset allenai/dolma3_dolmino_mix-100B-1125, con 116,53 mil millones de tokens de entrada. Las dos pasadas se entrenan conjuntamente usando la media de igual peso de sus perdidas de siguiente token. No se menciona RLHF ni DPO; es un modelo base sin ajuste a instrucciones. El modo Fused, opcional en inferencia, usa la representacion final del token anterior como fuente de retroalimentacion y permite una sola pasada del decodificador por token generado.

## Capacidades

- Generacion de texto por continuacion de prompt sin formato (completion en bruto); no usa plantilla de chat.
- Razonamiento aritmetico y matematico basico (GSM8K, MATH).
- Generacion de codigo (HumanEval, MBPP) con resultados moderados.
- Comprension lectora y respuesta a preguntas de opcion multiple (MMLU, ARC, BoolQ, CommonsenseQA).
- Razonamiento de sentido comun y fisico (HellaSwag, PIQA, SocialIQA, WinoGrande).
- Razonamiento multi-paso (BBH).
- Dos modos de inferencia sobre el mismo checkpoint: K2 (dos pasadas por token) y Fused (una pasada en decodificacion).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Generacion de texto y completado de documentos: el modelo acepta prompts en bruto y genera continuaciones coherentes, adecuado para tareas de redaccion asistida y autocompletado dentro de una ventana de 4.096 tokens.
- Clasificacion por verosimilitud de candidatos: los benchmarks de opcion multiple usan puntuacion de verosimilitud de secuencia completa, por lo que el modelo puede emplearse para ranking de respuestas o etiquetado en tareas de eleccion.
- Evaluacion comparativa de tecnicas de retroalimentacion: sirve como referencia para investigar el impacto de la doble pasada frente al modelo companero Puro-2B-Dolma3-Baseline, entrenado con el mismo presupuesto de datos.
- Generacion de codigo en entornos controlados: con tasas de pass en HumanEval de 21-36 por ciento segun protocolo, es util para prototipado y autocompletado de fragmentos, no para produccion critica.
- Razonamiento matematico de nivel escolar: GSM8K en torno al 70-72 por ciento permite usarlo en tutoria o verificacion de problemas aritmeticos simples.
- Investigacion sobre eficiencia de inferencia: el modo Fused reduce la cache KV a la mitad (560 MiB frente a 1.120 MiB en la medicion de referencia) y acelera la decodificacion, lo que lo hace util para estudiar compromisos latencia-calidad en GPUs de consumo.
- Experimentos de preentrenamiento continuado: al estar liberado como modelo base con licencia Apache 2.0, puede servir de punto de partida para ajuste fino supervisado en dominios concretos.

## Benchmarks y rendimiento

Evaluacion primaria en FP16 con Transformers y PyTorch/SDPA, greedy raw completion. Porcentajes con dos decimales.

| Benchmark | Baseline | FBT K2 | FBT Fused |
|---|---:|---:|---:|
| GSM8K | 70,81 | 70,58 | 71,27 |
| MATH | 33,90 | 34,04 | 34,10 |
| MBPP | 53,31 | 54,47 | 53,31 |
| HumanEval | 28,05 | 21,34 | 20,73 |
| MMLU | 55,22 | 56,81 | 56,81 |
| MMLU-Pro | 24,14 | 26,08 | 26,11 |
| ARC-C | 70,17 | 75,25 | 75,25 |
| ARC-E | 81,31 | 84,66 | 84,66 |
| BoolQ | 77,55 | 80,09 | 80,09 |
| CommonsenseQA | 64,46 | 68,47 | 68,47 |
| HellaSwag | 59,67 | 63,09 | 63,09 |
| PIQA | 75,79 | 76,88 | 76,88 |
| SocialIQA | 63,51 | 68,88 | 68,88 |
| WinoGrande | 61,96 | 63,14 | 63,14 |
| BBH | 42,47 | 42,27 | 42,85 |
| Media (15 tareas) | 57,49 | 59,07 | 59,04 |

Evaluacion adicional en BF16 (ARC con ejemplos de test, MMLU ponderado por ejemplos, BBH macro por subttarea, limite de 1.024 tokens en MMLU-Pro; Fused no medido):

| Benchmark | Baseline | FBT K2 |
|---|---:|---:|
| GSM8K | 69,90 | 72,40 |
| MATH | 33,10 | 33,56 |
| MBPP | 49,03 | 51,75 |
| HumanEval | 30,49 | 32,32 |
| MMLU | 52,59 | 54,71 |
| MMLU-Pro | 20,79 | 22,54 |
| ARC-C | 69,88 | 74,06 |
| ARC-E | 84,09 | 87,42 |
| BoolQ | 75,81 | 79,97 |
| CommonsenseQA | 66,34 | 68,06 |
| HellaSwag | 60,86 | 62,62 |
| PIQA | 76,82 | 77,31 |
| SocialIQA | 62,85 | 68,58 |
| WinoGrande | 56,27 | 54,85 |
| BBH | 32,54 | 24,27 |
| Media (15 tareas) | 56,09 | 57,63 |

HumanEval con tres ejemplos sin vallas de codigo: 34,76 / 35,98 / 36,59 para baseline / K2 / Fused. Eficiencia de inferencia medida en RTX 5090 con FP16/SDPA, batch 16, prompt de 256 tokens y 64 tokens de continuacion fijos:

| Modo | Latencia de decodificacion (ms/paso) | Tiempo total por peticion (s) | Cache KV (MiB) |
|---|---:|---:|---:|
| K2 | 38,73 | 2,63 | 1.120 |
| Fused | 19,49 | 1,40 | 560 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 4,1 GB de pesos, mas cache KV (560 MiB en modo Fused y 1.120 MiB en K2 para el escenario medido de batch 16 y 256+64 tokens).
- Cabe en GPUs de consumo: la medicion oficial se realizo en una RTX 5090; tambien deberia caber en RTX 4090, RTX 4080, RTX 3090 y GPUs con 16 GB o mas, dependiendo del tamano de batch y de la longitud de contexto.
- GPU recomendadas para produccion: A100, H100 o L40S para mayor throughput; RTX 4090 o RTX 5090 para desarrollo y despliegue en una sola tarjeta.
- Opciones de despliegue: transformers 4.57.1 con PyTorch 2.9.1 y CUDA 13.0 segun el entorno probado; requiere custom_code. No se indica soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 38,73 ms por paso en K2 y 19,49 ms por paso en Fused (RTX 5090, FP16, batch 16); 1,99 veces de aceleracion de decodificacion en Fused en la medicion de longitud fija.
- Recomendacion operativa: iniciar una cache nueva por peticion y seleccionar el modo al cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Puro-2B-Dolma3-FBT | 2,04B | 4.096 | Apache 2.0 | Doble pasada con feedback; media de 59,07 en 15 tareas (FP16, K2) |
| Puro-2B-Dolma3-Baseline | 2,04B (estimado) | 4.096 | Apache 2.0 | Modelo companero sin feedback; media de 57,49 en 15 tareas (FP16) |
| Puro-2B-Base | 2,04B (estimado) | No disponible | Apache 2.0 | Modelo base del que deriva la continuacion |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros autores (por ejemplo, familias de 2B de otros laboratorios), por lo que la comparativa se limita a los modelos de la misma familia.

## Limitaciones y advertencias

- No esta ajustado a instrucciones ni usa plantilla de chat: debe emplearse con prompts de continuacion en bruto.
- Riesgo de alucinacion inherente a un modelo base sin alineacion; no se han publicado evaluaciones de veracidad.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no declarados; el dataset de entrenamiento es Dolma3/Dolmino, con predominio esperado de ingles, pero no se confirma cobertura multilingue.
- El modo Fused intercambia calidad por velocidad: empeora HumanEval en la evaluacion primaria (20,73 frente a 21,34 en K2) y altera ligeramente otras tareas generativas.
- BBH cae en BF16 con K2 (24,27 frente a 32,54 del baseline), lo que sugiere sensibilidad al protocolo de evaluacion en razonamiento multi-paso.
- El modelo companero baseline tiene el mismo presupuesto de datos pero menos computo de entrenamiento; las comparaciones directas deben hacerse dentro del mismo protocolo.
- Requiere custom_code en transformers, lo que complica el despliegue en entornos estandar y puede limitar la compatibilidad con servidores de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias ni evaluaciones de seguridad para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thu-pacman/Puro-2B-Dolma3-FBT
- Modelo base: https://huggingface.co/thu-pacman/Puro-2B-Base
- Modelo companero (baseline): https://huggingface.co/thu-pacman/Puro-2B-Dolma3-Baseline
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1125
