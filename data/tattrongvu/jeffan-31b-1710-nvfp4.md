# tattrongvu/Jeffan-31b-1710-NVFP4

## Resumen

Jeffan-31b-1710-NVFP4 es una versión cuantizada en NVFP4 del modelo Jeffan-31b-1710, desarrollado por el usuario tattrongvu. No es un modelo generativo al uso: responde preguntas de decisión estructuradas (un estado y una batería de preguntas de opción múltiple) devolviendo una probabilidad por cada opción leída en un único forward pass, sin generar texto. El modelo base se construye sobre google/gemma-4-31B-it y se especializa en toma de decisiones, razonamiento de opción múltiple y clasificación.

La relevancia de esta variante es puramente de eficiencia: reduce los pesos de 62,5 GB a 32,6 GB manteniendo la precisión dentro del ruido estadístico y mejorando el rendimiento. La cuantización aplica NVFP4 (W4A4) únicamente a las capas MLP de las 60 capas del decodificador, dejando atención, embeddings, normas y torre de visión en BF16. Requiere GPUs NVIDIA Blackwell con tensor cores FP4 y solo se ejecuta en vLLM mediante el formato ModelOpt.

El modelo está pensado para despliegues de evaluación de decisiones a escala, donde el coste por consulta y la latencia importan más que la generación libre de texto. Con licencia Apache 2.0 y un tamaño real de 20.868.591.152 parámetros en safetensors, es una opción especializada frente a alternativas generativas de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Gemma-4-31B-it) con cuantización NVFP4 en capas MLP |
| Parametros totales | 20.868.591.152 (según safetensors); el modelo base declara 31,3B, de los cuales 20,8B son MLP cuantizados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base es Gemma-4-31B-it) |
| Tipos de cuantizacion | NVFP4 W4A4 (FP4 E2M1 en bloques de 16, escalas de bloque FP8 E4M3, escala global FP32); atención, embeddings, normas y torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato ModelOpt NVFP4 (solo vLLM; transformers no lo ejecuta) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder derivado de Gemma-4-31B-it, con 60 capas de decodificador. La cuantización se aplica exclusivamente a las proyecciones MLP (`mlp.gate_proj`, `up_proj`, `down_proj`) de cada capa, lo que supone 20,8B de los 31,3B parámetros del modelo base. Se mantienen en BF16 las proyecciones de atención (`q/k/v/o_proj`), los embeddings (atados a la capa de salida, desde la que se leen las respuestas), las normas y la torre de visión. El layout sigue el de nvidia/Gemma-4-31B-IT-NVFP4, pero sin su caché de atención FP8.

La cuantización se realizó con NVIDIA Model Optimizer 0.48.0 usando escalas de peso Local-Hessian (cada escala de bloque se elige para minimizar el error de salida de la capa), con batch size 1 y calibración sobre 512 prompts de decisión en el layout propio del modelo. No se documenta en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). El modelo no genera texto: lee probabilidades por opción en un único forward pass, con un mecanismo de relectura cuando la probabilidad top es inferior a 0,9.

## Capacidades

- Respuesta a preguntas de decisión estructuradas: recibe un estado y un mapa de preguntas de tipo `choice`, `noul` y `score`, y devuelve una probabilidad por cada opción.
- Clasificación de opción múltiple con hasta 255 opciones codificadas como `A`, `B`, etc., con probabilidades renormalizadas sobre los códigos de opción.
- Lectura en un único forward pass sin generación de texto (pipeline declarado: text-classification).
- Relectura automática de preguntas con probabilidad top inferior a 0,9 (desactivable con `JEFFAN_VDEC_REREAD=0`).
- Soporte de los endpoints `/v1/systemone` y `/v1/decisions` (OpenAI Decisions API) mediante el plugin `jeffan_vdec`.
- Capacidad de visión heredada del modelo base (torre de visión en BF16), aunque no se detalla su uso en la información disponible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad generativa; el modelo está orientado a decisión puntual.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de decisiones a escala: procesar grandes suites de preguntas de opción múltiple (por ejemplo, los 140.178 requests del Jev Decision Index 0.3) con un único forward pass por pregunta, aprovechando el throughput de 4,32 req/s en una RTX PRO 6000 Blackwell.
- Sistemas de puntuación y ranking de alternativas: dado un estado y un conjunto de opciones, obtener la distribución de probabilidad sobre cada una para ordenar candidatos en un pipeline de selección.
- Enrutamiento y clasificación en producción: usar las probabilidades por opción como señal de confianza para derivar solicitudes a distintos flujos, con la relectura automática como control de calidad cuando la confianza es baja.
- Investigación en toma de decisiones: reproducir experimentos del Jev Decision Index con un checkpoint de 32,6 GB que cabe en una sola GPU Blackwell de 96 GB, reduciendo el coste frente al BF16 de 62,5 GB.
- Despliegue de alta concurrencia: servir hasta 310 llamadas por hora con 16 en vuelo (frente a 230 del BF16) para aplicaciones de evaluación masiva por lotes.
- Evaluación comparativa de modelos: usar la misma configuración de servidor vLLM y el mismo cliente para comparar variantes cuantizadas y BF16 con métricas de precisión y latencia controladas.

## Benchmarks y rendimiento

Resultados medidos por el autor en una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), con vLLM 0.34.0rc1.dev238+g2e9a6ad81. No es un resultado oficial de leaderboard.

| Metrica | Jeffan-31b-1710 (BF16) | Jeffan-31b-1710-NVFP4 |
|---|---:|---:|
| Índice público, suite completa 0.3 | 73,12 | 73,00 |
| Índice muestra kit (4.150 requests, sin HLE) | 73,45 | 73,41 |
| Top-1 accuracy en preguntas held-out (14.822) | 84,93% | 84,79% |
| Misma respuesta top que BF16 (held-out) | – | 97,85% |
| Latencia mediana / media / p95 (una request a la vez) | 125 / 346 / 1.593 ms | 79 / 217 / 996 ms |
| Pico de requests/s (700 requests, 1 a 128 en vuelo) | 2,57 | 4,32 |
| Un estado de ~7.000 tokens con 400 preguntas (una llamada a la vez) | 13,7 s | 9,9 s |
| Llamadas por hora con 16 en vuelo | 230 | 310 |
| Pesos en GPU | 57,9 GiB | 30,1 GiB |
| Espacio para caché de atención con `--gpu-memory-utilization 0.85` | 19,8 GiB | 47,4 GiB |

La diferencia en el índice público es de 0,12 puntos (intervalo del 95%: −0,32 a +0,04, bootstrap pareado), y el NVFP4 da la misma respuesta top que BF16 en el 98,2% de las 323.259 preguntas. La mayor variación por área es Arts & Human Taste (63,0 frente a 63,5). En vLLM 0.33.0 el build NVFP4 coincide con el build de referencia en el 99,75% / 99,63% de las 1.608 preguntas de 300 requests de decisión.

## Requisitos de hardware

- VRAM estimada para inferencia: 30,1 GiB de pesos en GPU; con `--gpu-memory-utilization 0.85` quedan 47,4 GiB para caché de atención en una GPU de 96 GB.
- GPU recomendadas: NVIDIA Blackwell con tensor cores FP4; medido en NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB). Otras GPUs Blackwell son compatibles en principio; GPUs sin FP4 no pueden ejecutar el checkpoint.
- Cabe en GPU consumer: no disponible en la información proporcionada; el requisito de tensor cores FP4 limita la compatibilidad a la generación Blackwell.
- Opciones de despliegue: exclusivamente vLLM (el checkpoint está en formato ModelOpt NVFP4 y transformers no lo ejecuta). El plugin `jeffan_vdec` (dos archivos Python, Apache 2.0) se añade a `PYTHONPATH` con `JEFFAN_VDEC=1`; no requiere instalación adicional.
- Latencia y throughput: mediana de 79 ms, media de 217 ms y p95 de 996 ms por request a una en vuelo; pico de 4,32 req/s; 310 llamadas por hora con 16 en vuelo.
- Flags relevantes: `--block-size 16` para que las preguntas de una request compartan bloque; `JEFFAN_VDEC_REREAD=0` desactiva la relectura.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Precisión (índice público 0.3) | Latencia mediana | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jeffan-31b-1710-NVFP4 | 20,87B (safetensors) | NVFP4 W4A4 | 73,00 | 79 ms | Apache 2.0 | Hugging Face, solo vLLM |
| Jeffan-31b-1710 (BF16) | 31,3B | BF16 | 73,12 | 125 ms | Apache 2.0 | Hugging Face |
| nvidia/Gemma-4-31B-IT-NVFP4 | no disponible | NVFP4 | no disponible | no disponible | no disponible | Hugging Face |
| google/gemma-4-31B-it | 31B (base) | BF16 | no disponible | no disponible | no disponible en la información | Hugging Face |

El modelo comparable más directo es su propio base BF16: misma precisión dentro del ruido, 1,7× el throughput pico y 37% menos latencia mediana. Frente a nvidia/Gemma-4-31B-IT-NVFP4 comparte layout de cuantización, pero Jeffan añade el motor de decisión y la lectura de probabilidades por opción.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo probabilidades por opción sobre preguntas estructuradas; no sirve para chat, redacción ni código.
- Solo se ejecuta en vLLM con el formato ModelOpt NVFP4; transformers no lo carga.
- Requiere GPUs NVIDIA Blackwell con tensor cores FP4; no es desplegable en arquitecturas anteriores.
- La cuantización introduce una degradación pequeña pero medible: 0,12 puntos en el índice público y respuestas top distintas al BF16 en el 2,15% de las preguntas held-out.
- Los resultados de benchmarks son mediciones del autor, no un resultado oficial de leaderboard, y dependen de la build de vLLM y de los flags usados.
- Idiomas soportados no documentados; el modelo base es Gemma-4, pero no se detalla cobertura multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar de Gemma-4-31B-it, pueden persistir sesgos del modelo base.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden ser poco calibradas en dominios fuera de la distribución de calibración (512 prompts de decisión).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma-4-31B-it.
- El plugin de inferencia y la relectura automática añaden complejidad operativa; la relectura se ejecuta cuando la probabilidad top es inferior a 0,9.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tattrongvu/Jeffan-31b-1710-NVFP4
- Modelo base: https://huggingface.co/tattrongvu/Jeffan-31b-1710
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Layout de cuantización de referencia: https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Plugin de inferencia: `inference/vllm_decisions/` (incluido en el repositorio del modelo)
