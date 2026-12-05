# TheDrainFlorist/GLM-5.3-Flash-VQ-3.1bpw

## Resumen

GLM-5.3-Flash-VQ-3.1bpw es una conversión cuantizada mediante vector quantization (VQ) sin datos de calibración del modelo multimodal GLM-5.3-Flash, desarrollado originalmente por zai-org (Zhipu AI). La publica el usuario TheDrainFlorist para ejecución en Apple Silicon a través de MLX, y resuelve el problema de desplegar un modelo de aproximadamente 40.400 millones de parámetros en equipos Mac con memoria unificada limitada: reduce el checkpoint bf16 original de 598,5 GiB a 116,3 GiB sin necesidad de corpus de calibración.

La innovación principal es el uso de codebooks vectoriales ajustados a los propios pesos en lugar de la cuantización afín clásica. Los expertos del MoE se almacenan uniformemente a d=4 / K=2048 (códigos empaquetados de 11 bits), mientras que atención, embeddings y cabeza de salida permanecen en 8 bits afín, y normas, routers y la torre de visión completa (347 tensores) se mantienen en bf16. El modelo base es multimodal (image-text-to-text), con arquitectura `glm5_next` soportada en mlx-vlm 0.6.17.

Es relevante ahora porque demuestra empíricamente que VQ supera a la cuantización afín a bytes iguales por debajo de 6 bits: este build es 13 GiB más pequeño que un q3 afín y un 47 % mejor en divergencia KL (199,53 frente a 377,08 mnats/token). Está pensado para clústeres multi-Mac y equipos de clase 192 GB, no para una sola máquina de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm5_next (transformer multimodal con MoE y capa MTP) |
| Parametros totales | 40.402.818.878 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vector quantization (VQ) d=4/K=2048 en expertos MoE (11 bits empaquetados); 8 bits afín en atención, embeddings y cabeza de salida; bf16 en normas, routers y torre de visión |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (librería MLX), con `model.py` incluido en el checkpoint |
| Tamano del repo | 131,4 GB |
| Tamano de pesos efectivo | 116,3 GiB |
| Torre de vision | 347 tensores en bf16 |
| Capa MTP | `layers.45`, nunca cuantizada |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer multimodal de tipo image-text-to-text con mezcla de expertos (MoE) y una capa de multi-token prediction (MTP) identificada como `layers.45`. La torre de visión consta de 347 tensores. La arquitectura `glm5_next` está integrada en la versión publicada de mlx-vlm 0.6.17, por lo que no requiere forks ni parches.

Esta conversión no entrena el modelo: parte del checkpoint bf16 de 598,5 GiB y aplica vector quantization sin corpus de calibración (data-free), con codebooks ajustados directamente a los pesos. Los expertos MoE usan grupos de dimensión d=4 con K=2048 entradas de codebook; atención, embeddings y output head quedan en 8 bits afín; normas, routers y visión en bf16. El runtime VQ se incluye dentro del checkpoint como `model.py`, declarado mediante `model_file` en `config.json`, y resuelve tanto bajo `mlx-lm` como bajo `mlx_vlm`. El método y sus resultados están descritos en el paper del autor, que compara VQ frente a afín a bytes iguales por debajo de 6 bits.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento multimodal image-text-to-text: `config.json` incluye `vision_config` e `image_token_id`, y la torre de visión se distribuye en bf16.
- Razonamiento y generación de código (evaluados en el informe mediante perplejidad sobre corpus de código público).
- Decodificación especulativa mediante la capa MTP, disponible si el repo incluye `mtp-head-q6.safetensors` y se usa la rama `mtp-stage1` del fork de exo.
- Ejecución distribuida multi-nodo mediante pipeline (exo) sobre Thunderbolt.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el modelo está diseñado para Macs de clase 192 GB o para repartir los 116,3 GiB de pesos entre varios equipos, permitiendo ejecutar un modelo de 40.400 millones de parámetros en hardware de consumo profesional sin GPU dedicada.
- Clústeres multi-Mac con pipeline: mediante exo y Thunderbolt se puede servir el modelo repartiendo capas entre dos o más nodos (por ejemplo, M3 Ultra 96 GB + M4 Max 128 GB), lo que hace viable el despliegue en laboratorios con equipos Apple heterogéneos.
- Procesamiento de documentos con imagen y texto: la torre de visión en bf16 y el pipeline image-text-to-text permiten tareas de descripción de imágenes, extracción de información de capturas o análisis de documentos escaneados en local.
- Evaluación de técnicas de cuantización: sirve como referencia práctica para investigadores que comparan VQ frente a afín a bytes iguales, con métricas de KL, acuerdo top-1 y perplejidad publicadas contra el profesor bf16.
- Generación de código asistida en entornos sin conectividad: al ejecutarse íntegramente en local, es adecuado para desarrolladores que necesitan autocompletado o generación de código sin enviar datos a servicios externos.
- Prototipado de asistentes conversacionales bilingües inglés-chino: el soporte nativo de ambos idiomas permite construir demos de atención al cliente o asistentes internos sin depender de APIs.
- Investigación en decodificación especulativa: la capa MTP y el sidecar `mtp-head-q6.safetensors` permiten experimentar con drafting en MLX, aunque con la limitación de servir peticiones secuencialmente.

## Benchmarks y rendimiento

Referee de 2048 tokens; prosa = WikiText, código = corpus público de MLX, literario = Gutenberg. KL medida contra los logits top-64 cacheados del profesor bf16 (masa capturada 0,9906 en todas las filas).

| Build | Tamano | KL a bf16 (mnats/tok) | Acuerdo top-1 | PPL prosa | PPL codigo | PPL literario |
|---|---|---|---|---|---|---|
| VQ 2.7bpw (mixed best-8) | 101,9 GiB | 293,84 | 85,7 % | 2,4014 | 1,6671 | 1,4811 |
| **Este modelo (d4/K2048)** | **116,3 GiB** | **199,53** | **88,6 %** | **2,1954** | **1,6187** | **1,3402** |
| Afín q3 (propio) | 129 GiB | 377,08 | 83,1 % | 2,6824 | 1,7842 | 1,4731 |
| VQ 3.6bpw (d4/K8192) | 134,0 GiB | 94,54 | 92,1 % | 2,0379 | 1,5475 | 1,2154 |
| Afín q4 (propio) | 166 GiB | 98,34 | 91,9 % | 2,0263 | 1,5718 | 1,2025 |
| Afín q6 (propio) | 239 GiB | 13,47 | 97,1 % | 1,9285 | 1,4929 | 1,1660 |
| Profesor bf16 | 598,5 GiB | 0 | 100 % | 1,9024 | 1,4888 | 1,1580 |

Rendimiento relativo medido el 2026-10-01 en dos Macs (M3 Ultra 96 GB + M4 Max 128 GB, pipeline sobre Thunderbolt) frente a GLM-5.3-Flash-4bit en los mismos dos equipos, con prompt de ~1.900 tokens y 128 tokens generados sin drafting:

| Métrica | Este modelo vs GLM-5.3-Flash-4bit |
|---|---|
| Decode | 0,76× |
| Prefill | 0,92× |

No se publican cifras absolutas de throughput para una sola máquina, ya que este build supera la memoria de cualquier equipo individual de la línea de referencia.

## Requisitos de hardware

- VRAM/memoria unificada: 116,3 GiB de pesos más overhead de contexto y activaciones; no cabe en un Mac de 128 GB junto con el resto del sistema.
- Equipos objetivo: Macs de clase 192 GB o superiores, o reparto en clúster.
- Verificación realizada en pipeline exo de 2 nodos (M3 Ultra 96 GB + M4 128 GB) sobre Thunderbolt, con comprobación de identidad de copias por rango (hashes de runtime, config e índice y tamaño de cada shard).
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este build, que es específico de MLX y Apple Silicon.
- Despliegue: `mlx-vlm>=0.6.17` (instalación estándar por pip); el runtime VQ viaja dentro del checkpoint como `model.py` y resuelve bajo `mlx-lm` y `mlx_vlm`; para multi-Mac se usa Knurlogic o el fork de exo con rama `mtp-stage1`.
- Decodificación especulativa: requiere `mtp-head-q6.safetensors` y `exo --mtp` (o `EXO_MTP=1`); con MTP activo exo sirve peticiones secuencialmente, por lo que se desaconseja para cargas concurrentes o multi-agente.
- Latencia y throughput absolutos: no disponibles; solo se publican ratios relativos.
- Mejoras de prefill en la revisión del 2026-10-01: hasta 1,46× en geometrías de codebook grande, hasta 1,34× en la relajación de subvectores, brazo fusionado d8 y memo de routing (~2 %), aplicables solo donde la geometría activa esas rutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL a bf16) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.3-Flash-VQ-3.1bpw (este) | 40,4 B | no disponible | 199,53 mnats/tok | 116,3 GiB | MIT | MLX / Apple Silicon |
| GLM-5.3-Flash-VQ-3.6bpw | 40,4 B (base) | no disponible | 94,54 mnats/tok | 134,0 GiB | MIT | MLX / Apple Silicon |
| GLM-5.3-Flash afín q4 (propio) | 40,4 B (base) | no disponible | 98,34 mnats/tok | 166 GiB | MIT | MLX / Apple Silicon |
| GLM-5.3-Flash-4bit | 40,4 B (base) | no disponible | no disponible | no disponible | MIT (base) | MLX / Apple Silicon |
| GLM-5.3-Flash bf16 (base) | 40,4 B | no disponible | 0 (referencia) | 598,5 GiB | MIT | MLX / Apple Silicon |

La comparativa se limita a los builds del mismo autor y al modelo base, únicos con datos publicados en la información disponible. No se dispone de comparación con modelos de otras familias.

## Limitaciones y advertencias

- La calidad queda por debajo de la clase q4: el propio autor indica que si se necesita calidad de q4, conviene usar el rung de 3.6bpw, que iguala o supera al q4 afín en todos los ejes con 32 GiB menos.
- No cabe en una sola máquina de 128 GB; requiere clúster o Mac de 192 GB, lo que añade complejidad operativa y dependencia del enlace entre nodos.
- Las puntuaciones de perplejidad no son comparables entre familias de modelos: el profesor bf16 ha memorizado casi literalmente los corpus públicos usados (probabilidad top-1 media de 0,857 en prosa), por lo que la perplejidad absoluta está dominada por contaminación. Solo la KL frente al profesor es una métrica válida.
- El rendimiento en decode es un 24 % inferior al de GLM-5.3-Flash-4bit en la configuración medida de dos Macs; el prefill es un 8 % inferior.
- Con MTP activado, exo sirve peticiones de forma secuencial, lo que limita cargas concurrentes y multi-agente.
- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está documentado.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el riesgo genérico de los modelos generativos.
- Licencia MIT, que permite uso comercial, pero conviene verificar las condiciones del modelo base zai-org/GLM-5.3-Flash y del paper asociado (CC BY 4.0) si se redistribuye o se cita.
- Build de nicho con 108 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria amplia más allá del smoke test del autor.
- Requiere `mlx-vlm>=0.6.17`; versiones anteriores no soportan la arquitectura `glm5_next`.

## Enlaces

- Hugging Face: https://huggingface.co/TheDrainFlorist/GLM-5.3-Flash-VQ-3.1bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Rung 3.6bpw: https://huggingface.co/TheDrainFlorist/GLM-5.3-Flash-VQ-3.6bpw
- Herramienta VQLab: https://github.com/noahzelezny/VQLab
- Paper (DOI): https://doi.org/10.5281/zenodo.22119017
- Knurlogic: https://github.com/noahzelezny/Knurlogic
- Fork de exo con rama MTP: https://github.com/noahzelezny/exo
- arXiv referenciado en tags: arxiv:2602.15763
