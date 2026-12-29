# zdh2026/MLA-NonLoop-450M-20B

## Resumen

MLA-NonLoop-450M-20B es un modelo de lenguaje de tipo base (pretrained, solo para prediccion del siguiente token) desarrollado por el usuario zdh2026 en el marco del proyecto TALA, cuyo paper asociado es "Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents" (arXiv:2611.39694v2). Se trata de la variante sin bucle (non-loop, una sola pasada) de un modelo de 18 capas fisicas con atencion multi-head latente (MLA) de rango de contenido 264 por capa y 32 dimensiones posicionales.

El modelo tiene 421.404.048 parametros unicos y se entrenó sobre 20.000.014.336 posiciones procesadas (20B tokens) de FineWeb-Edu con atencion causal empaquetada y reseteo de posiciones, a lo largo de 38.147 actualizaciones con decaimiento WSD final. Su ventana de contexto es de 4.096 tokens y emplea el vocabulario GPT-2 de 50.257 tokens. Es relevante porque forma parte de un estudio comparativo sobre cuellos de botella de memoria KV en transformers con recurrencia: declara 10.656 bytes por token de almacenamiento logico KV en BF16, y ofrece puntos de comparacion frente a la variante TALA con bucle.

El checkpoint liberado es el endpoint de la continuacion de 20B, que arranca en el paso 17.166 a partir de la fase pre-decay estable del run de 10B. No ha recibido ajuste por instrucciones (RLHF/DPO): es un modelo base de completado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion multi-head latente (MLA), 18 capas fisicas, sin bucle (1 pasada) |
| Parametros totales | 421.404.048 unicos (218 tensores en FP32 en la release) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (solo pesos nativos safetensors; el ejemplo de referencia usa FP32 en CPU) |
| Idiomas soportados | no disponible (entrenamiento en FineWeb-Edu, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1.685.639.032 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo de 18 capas fisicas y una recurrencia (configuracion "NonLoop" con una sola pasada, frente a la variante TALA que itera). Usa atencion multi-head latente con rango de contenido 264 por capa, 32 dimensiones posicionales, historial completo y vocabulario GPT-2 de 50.257 tokens. La configuracion resuelta publicada define 421.404.048 parametros unicos y un coste declarado de 10.656 bytes por token de almacenamiento logico KV en BF16.

El entrenamiento se realizo sobre FineWeb-Edu con atencion causal empaquetada y reseteo de posiciones: 20.000.014.336 posiciones procesadas en 38.147 actualizaciones, con decaimiento WSD final. Este run de 20B continua desde la fase pre-decay estable del run de 10B, ramificandose en el paso 17.166. No se documenta RLHF, DPO ni ajuste por instrucciones: el objetivo de entrenamiento es prediccion del siguiente token. El paper v2 reporta 56 EFLOPs de entrenamiento para esta variante, frente a 60 EFLOPs de la TALA equivalente.

## Capacidades

- Generacion de texto por completado de siguiente token (modelo base, sin modo chat ni instrucciones).
- Razonamiento y conocimiento cero-shot evaluado en nueve tareas (CS9), incluyendo LAMBADA y MMLU en formato de continuacion.
- Recuperacion de aguja en contexto (needle retrieval) evaluada con NIAH6 sobre RULER a 4K.
- Ventana de contexto de 4.096 tokens con historial completo.
- Vocabulario GPT-2 (50.257 tokens), compatible con tokenizadores tipo tiktoken.
- Sin soporte documentado de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el corpus de entrenamiento (FineWeb-Edu) es fundamentalmente en ingles.

## Casos de uso

- Investigacion comparativa de arquitecturas: sirve como punto de referencia no-loop frente a la variante TALA con bucle en estudios de eficiencia de KV cache y recurrencia, gracias a su configuracion resuelta publicada y metricas v1/v2.
- Estudio de cuellos de botella de memoria KV: su coste declarado de 10.656 bytes/token en BF16 a 4K permite medir empíricamente el ahorro frente a transformadores estandar en escenarios de contexto medio.
- Reproduccion de resultados del paper: el bundle incluye `resolved_config.json` y `release_manifest.json` con hash SHA-256, y la guia de evaluacion documenta el protocolo original de validacion empaquetada y tareas downstream.
- Pruebas de infraestructura de inferencia en CPU: el modelo cabe en equipo de sobremesa (~1,69 GB) y el proyecto publica un ejemplo de completado greedy en CPU con salida esperada, util para validar instalaciones de PyTorch/safetensors.
- Docencia y experimentacion sobre modelos base: al ser un LM de 421M sin ajuste por instrucciones, es adecuado para explicar perplejidad, decodificacion greedy y evaluacion zero-shot en condiciones controladas.
- Linea base para ablaciones de preentrenamiento: su receta (FineWeb-Edu, 20B posiciones, decaimiento WSD, reseteo de posiciones) y los 94 checkpoints publicos del proyecto permiten estudiar curvas de entrenamiento y la transicion 10B→20B.

## Benchmarks y rendimiento

Resultados publicados en el paper v2 (tablas 19–21; en v1, tablas 15–17), en el endpoint de 20B:

| Modelo | Parametros unicos | KV BF16 B/token | EFLOPs de entrenamiento | Validation NLL | CS9 % | NIAH6 % |
|---|---:|---:|---:|---:|---:|---:|
| MLA non-loop | 421.404.048 | 10.656 | 56 | 2.618 | 46.85 | 60.82 |
| TALA non-loop | 455.245.200 | 10.656 | 60 | 2.582 | 48.19 | 75.81 |

CS9 es la media de nueve tareas zero-shot (incluye LAMBADA en sus dos variantes y MMLU en formato de continuacion). NIAH6 es la media de seis tareas de recuperacion de aguja de RULER a 4K. No se han publicado benchmarks adicionales (MMLU estandar, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,69 GB en FP32 (tamano del archivo de pesos); en BF16, aproximadamente la mitad de los parametros mas el KV cache (10.656 bytes/token en el almacenamiento logico declarado, es decir, ~44 MB para 4.096 tokens).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos ~2 GB de VRAM libre es suficiente en precision nativa o cuantizada.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, 4060, 4090 o superiores; tambien se ha verificado ejecucion en CPU.
- Opciones de despliegue: el proyecto publica `tala.release` con `load_pretrained` y `generate_reference` (Python 3.12, PyTorch 2.10.0, safetensors 0.8.0, tiktoken 0.14.0). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte de que el comportamiento de serving y el pico de memoria en dispositivo requieren mediciones separadas; el ejemplo de CPU usa forwards de prefijo completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLA-NonLoop-450M-20B | 421.404.048 | 4.096 | NLL 2.618; CS9 46.85 %; NIAH6 60.82 % | Apache 2.0 | Hugging Face (zdh2026) |
| TALA-NonLoop-450M-20B | 455.245.200 | 4.096 | NLL 2.582; CS9 48.19 %; NIAH6 75.81 % | Apache 2.0 (segun coleccion TALA) | Hugging Face (zdh2026) |
| Otros modelos de ~400M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante dentro de la informacion disponible es con su variante TALA con bucle, que obtiene mejor NLL, CS9 y NIAH6 a cambio de un 8 % mas de parametros y 60 EFLOPs de entrenamiento. No se aportan datos de modelos comparables de otros desarrolladores.

## Limitaciones y advertencias

- Es un modelo base de siguiente token: no esta ajustado por instrucciones ni por preferencias (sin RLHF/DPO), por lo que no debe usarse como asistente conversacional sin ajuste posterior.
- Ventana de contexto limitada a 4.096 tokens; el protocolo de evaluacion usa paquetes de documentos con reseteo de posiciones, por lo que el comportamiento fuera de ese regimen no esta caracterizado.
- Riesgo de alucinacion y sesgos propios de un LM de 421M entrenado un epoca sobre FineWeb-Edu; el corpus y la distribucion de datos no se detallan (el bundle solo aporta agregados y excluye el orden original de los datos).
- Idiomas soportados no documentados: el entrenamiento es predominantemente en ingles, por lo que el rendimiento en castellano u otros idiomas no esta evaluado.
- Rendimiento inferior en NIAH6 (60,82 %) frente a la variante TALA (75,81 %), lo que aconseja no usarlo para tareas de recuperacion de aguja en contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es experimental y de investigacion; la model card no ofrece garantias de serving ni de pico de memoria medido.
- Requiere codigo del repositorio TALA en un commit fijado (`c21d902...`) para la carga de referencia; no se documentan formatos GGUF ni integraciones de servidores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zdh2026/MLA-NonLoop-450M-20B
- Checkpoint TALA equivalente: https://huggingface.co/zdh2026/TALA-NonLoop-450M-20B
- Todos los checkpoints del paper: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints
- Indice por tabla del paper: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/blob/main/INDEX.md
- Ajustes del modelo: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/blob/main/SETTINGS.md
- Inicio rapido en CPU: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints#run-a-real-checkpoint-on-cpu
- Coleccion de modelos TALA: https://huggingface.co/collections/zdh2026/tala-research-models
- Paper v2: https://arxiv.org/abs/2611.39694v2 (arXiv:2611.39694)
- Paper v1: https://arxiv.org/abs/2611.39694v1
- Pagina del proyecto: https://ddshif.github.io/TALA/
- Seccion de reproduccion: https://ddshif.github.io/TALA/#reproduce
- Repositorio TALA: https://github.com/ddshif/TALA
- Guia de I/O del modelo: https://github.com/ddshif/TALA/blob/c21d902430ae15808b721544eadce13285ce4851/docs/model_io.md
- Guia de evaluacion: https://github.com/ddshif/TALA/blob/c21d902430ae15808b721544eadce13285ce4851/docs/evaluation.md
- Configuracion resuelta: https://github.com/ddshif/TALA/blob/c21d902430ae15808b721544eadce13285ce4851/configs/paper/nonloop/continuations/resolved/02_mla_s_20b.json
- Resultados v1: https://github.com/ddshif/TALA/tree/main/reproducibility/v1
