# staccs/Muse-Spark-Open-816B-A42B-lecore-mlx

## Resumen

Muse-Spark-Open-816B-A42B-lecore-mlx es una cuantizacion mixta de precision (2/3/4 bits) en formato MLX del modelo Muse Spark Open 816B-A42B, un transformer Mixture-of-Experts de 816 mil millones de parametros totales y 42 mil millones activos por token, desarrollado originalmente por Meta. La version publicada por el usuario staccs aplica la tecnica leCore: un analisis de sensibilidad KL exacto sobre el modelo en precision completa que prueba cada tensor a 2, 3 y 4 bits, mide su efecto sobre los logits finales y resuelve una asignacion tipo knapsack bajo un presupuesto de tamano de 260 GB.

El resultado comprime los 1531 GB del modelo BF16 original hasta 260,3 GB, un factor de 5,9x, con un promedio de 2,54 bits por peso. Es relevante porque demuestra que es posible reducir un modelo de escala frontera a un tamano manejable en hardware de estacion de trabajo de gama alta (Mac Studio de 512 GB o configuraciones multi-GPU MLX) manteniendo un 88,2% en MMLU frente al 94,7% del original, a costa de un aumento de perplejidad del 74% en WikiText-2.

La ficha cubre exclusivamente la torre de texto: las torres de vision y audio no estan incluidas. El modelo se distribuye bajo la Muse Model License de Meta y requiere cumplir su politica de uso y mostrar el aviso "Built with Muse Spark Open" en cualquier producto derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (implementacion MLX `muse_spark`) |
| Parametros totales | 819.990.552.064 (aproximadamente 820B) |
| Parametros activos | 42B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 2/3/4 bits (MLX affine, group size 64); embeddings 4 bits, LM head 6 bits, routers y norms en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Muse Model License (Muse Spark Open, Copyright 2026 Meta Platforms) |
| Formato de pesos | safetensors (33 shards, 260,26 GB) |
| Bits medios por peso | 2,54 bits (global); 2,02 bits en pesos lineales/expertos cuantizados |
| Histograma de tensores | 2 bits: 204, 3 bits: 162, 4 bits: 192 |
| Tamano del repo | 263,3 GB |
| Libreria | mlx-lm 0.32.1, mlx 0.32.4 |
| Descargas | 382 |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 816B parametros totales y 42B activos por token, lo que implica un ratio de activacion de aproximadamente el 5% del total. La cuantizacion leCore opera tensor a tensor: ejecuta una pasada de sensibilidad KL exacta sobre el modelo en precision completa probando cada tensor a 2, 3 y 4 bits, mide el impacto en los logits finales y resuelve una asignacion knapsack que minimiza la degradacion bajo un presupuesto de 260 GB. El suelo practico para este group size es de aproximadamente 257 GB con todo a 2 bits, por lo que el objetivo de 260 GB opera cerca del limite.

Los pesos cuantizados son bit-identicos a los que produce el cuantizador nativo de MLX. El repo incluye un fichero `muse_spark.py` (11,7 KB) con la implementacion MLX que debe copiarse manualmente a `mlx_lm/models/` porque mlx-lm todavia no incluye la arquitectura `muse_spark`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y conocimiento general (MMLU 5-shot del 88,2% en el subset evaluado).
- Generacion de codigo (perplejidad de 2,726 en Python stdlib frente a 1,635 del BF16).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multimodales: no incluidas en esta cuantizacion (solo torre de texto).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo de escala frontera en estacion de trabajo: en un Mac Studio de 512 GB de memoria unificada se puede cargar el modelo completo (260 GB de pesos mas KV cache) y ejecutar inferencia sin conexion, algo inviable con el BF16 de 1531 GB.
- Investigacion sobre cuantizacion extrema: el repo sirve como referencia reproducible para estudiar el trade-off entre bits por peso y degradacion de perplejidad, con mediciones pareadas BF16 frente a leCore sobre los mismos tokens.
- Generacion de codigo asistida en entornos con requisitos de privacidad: al ejecutarse localmente, el codigo no sale de la maquina; la perplejidad en Python stdlib de 2,726 sigue siendo competitiva para autocompletado y generacion de funciones.
- Evaluacion comparativa de tecnicas de cuantizacion: util para contrastar leCore (sensibilidad KL por tensor) frente a cuantizacion uniforme o NVFP4, aunque el autor no publico una linea base uniforme.
- Prototipado de asistentes conversacionales en ingles: el modelo conserva el 88,2% de MMLU del original, suficiente para tareas de pregunta-respuesta y resumen en un entorno controlado.
- Servicio de inferencia con API compatible OpenAI: la model card documenta `vllm serve` sobre los safetensors y un endpoint `/v1` mediante el runner de qwencoin, lo que permite integrar el modelo en pipelines existentes.

## Benchmarks y rendimiento

| Metrica | BF16 original | leCore 260 GB | Delta |
|---|---|---|---|
| Perplejidad WikiText-2 test (32704 tokens, ventanas de 512) | 2,956 | 5,149 | +74,2% |
| Perplejidad codigo Python stdlib (8176 tokens) | 1,635 | 2,726 | +66,7% |
| MMLU accuracy (5-shot, 228 preguntas, 57 materias) | 94,7% | 88,2% | -6,5 puntos |

El autor advierte que el subset de MMLU es pequeno (228 preguntas, ruido de muestreo de aproximadamente ±2-3 puntos) y que las perplejidades se miden en ventanas cortas de 512 tokens, por lo que no son comparables con cifras publicadas de otros modelos. No se midieron MMLU completo, GSM8K, contexto largo, multimodal ni benchmarks de agentes o tool use.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 273 GB o mas solo para pesos, mas KV cache; el autor recomienda 512 GB de clase Mac Studio o configuracion multi-GPU MLX.
- No cabe en una maquina de 128 GB ni de 192 GB.
- GPU recomendadas: configuraciones Apple Silicon de memoria unificada alta (Mac Studio de 512 GB) o multi-GPU con MLX; no se documentan resultados en A100/H100.
- No hay soporte GGUF: llama.cpp no implementa la arquitectura `muse_spark`, por lo que no es posible ejecutarlo en GPU de consumo de 24 GB como la RTX 4090.
- Opciones de despliegue: MLX (mlx-lm 0.32.1 con `muse_spark.py` copiado a `mlx_lm/models/`), vLLM sobre safetensors, SGLang y Transformers segun la tabla del autor; runner `uvx qwencoin run` con endpoint compatible OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia |
|---|---|---|---|---|
| Muse-Spark-Open-816B-A42B (BF16) | 816B totales / 42B activos | no disponible | BF16, 1531 GB | Muse Model License |
| Muse-Spark-Open-816B-A42B NVFP4 | 816B totales / 42B activos | no disponible | NVFP4, 496 GB | Muse Model License |
| Muse-Spark-Open-816B-A42B-lecore-mlx | 816B totales / 42B activos | no disponible | MLX mixto 2/3/4 bits, 260,3 GB | Muse Model License |

No se dispone de informacion sobre modelos de otros desarrolladores comparables en tamano o tarea dentro de la documentacion proporcionada.

## Limitaciones y advertencias

- Degradacion medible de calidad: perplejidad +74,2% en WikiText-2 y +66,7% en codigo, con perdida de 6,5 puntos en el subset de MMLU.
- Solo torre de texto: vision y audio no estan incluidos en esta cuantizacion.
- Solo ingles segun la model card; no se documenta soporte multilingue.
- Requiere copiar manualmente `muse_spark.py` a `mlx_lm/models/`; sin ese paso mlx-lm no carga la arquitectura.
- Sin soporte GGUF ni llama.cpp, lo que excluye GPU de consumo y limita el despliegue a hardware de memoria unificada alta o multi-GPU MLX.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero la degradacion de perplejidad sugiere mayor probabilidad de errores que el BF16.
- Restricciones de licencia: obligacion de cumplir la Usage Policy, mostrar "Built with Muse Spark Open" en productos y documentacion, y notificar a Meta y firmar acuerdo separado si el proveedor de Model-as-a-Service supera 20 millones de USD de ingresos brutos en 12 meses.
- El modelo incluye circuitos Qwencoin `SHA-256` y `QWork/1` residentes en pesos, cuyo proposito y efectos sobre el comportamiento no se detallan en la informacion proporcionada.
- El subset de evaluacion es demasiado pequeno para conclusiones firmes; no hay mediciones de contexto largo, agentes ni tool use.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Muse-Spark-Open-816B-A42B-lecore-mlx
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- Chat en navegador: https://aichat.fyi/?model=staccs/Muse-Spark-Open-816B-A42B-lecore-mlx
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Muse-Spark-Open-816B-A42B-lecore-mlx
- Script de arranque: https://aichat.fyi/run.sh
