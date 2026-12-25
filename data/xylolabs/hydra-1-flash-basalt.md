# Xylolabs/hydra-1-flash-Basalt

## Resumen

Xylolabs/hydra-1-flash-Basalt es un checkpoint cuantizado y empaquetado en formato "Basalt v8" del modelo perplexity-ai/hydra-1-flash, un modelo MoE de 321.000 millones de parámetros (8 de 288 expertos activos por token) orientado a razonamiento multimodal (image-text-to-text), investigación web en agente único y multi-agente.

El modelo base fue entrenado por Perplexity a partir de zai-org/GLM-5.3-Flash mediante RL puro a gran escala (LoRA de rango 32, CISPO, ~212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPUs NVIDIA GB300). Xylolabs distribuye este empaquetado para GPUs Blackwell (sm_120/sm_121), incluyendo el drafter MTP de capa 45 (IQ4_XS) y el codificador visual BF16 (mmproj-BF16.gguf) en cada archivo.

La relevancia de esta versión reside en que reduce el peso del modelo base (originalmente glorias FP8-GPTQ) a 186,35 GB (NVFP4) o hasta 107,66 GB (IQ2_XXS), permitiendo servir el modelo en estaciones de trabajo Blackwell mediante el runtime `basalt`. El empaquetado conserva las métricas de KL del checkpoint NVFP4/GGUF fuente y activa decodificación especulativa con el drafter MTP incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base GLM-5.3-Flash): 288 expertos por capa, 8 activos por token; componente MTP (drafter de capa 45) y codificador visual BF16 |
| Parametros totales | 321.000 millones (modelo base) |
| Parametros activos | 8 de 288 expertos por token (el número absoluto de parámetros activos no está disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4), IQ3_XXS (~3,4 bits por peso), IQ2_XXS (~2,7 bits por peso); el drafter MTP se empaqueta en IQ4_XS y el encoder visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (con atribución en NOTICE), heredada de perplexity-ai/hydra-1-flash |
| Formato de pesos | Basalt v8 (.basalt), archivo único; formatos alternativos del mismo autor: GGUF, NVFP4, MLX (8/6/4/3 bits), Strata |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE post-entrenado a partir de GLM-5.3-Flash (321B totales, 288 expertos por capa, 8 activos por token) mediante RL puro: LoRA de rango 32 sobre la política, algoritmo CISPO con centrado top-k de scores, entrenamiento de esfuerzo mixto y shaping de latencia de camino crítico y coste de herramientas. No se usó supervisión sobre los mensajes entre agentes. El entrenamiento consumió aproximadamente 212.000 millones de tokens repartidos en 12.000 sandboxes sobre 1.000 GPUs NVIDIA GB300 (unos 5 días).

El empaquetado Basalt v8 de Xylolabs añade tres componentes técnicos: (1) cuantización de los expertos enrutados a NVFP4/IQ3_XXS/IQ2_XXS medidos contra los checkpoints FP8 fuente; (2) un drafter MTP de la capa 45 en IQ4_XS para decodificación especulativa (`--spec 2`); y (3) el codificador visual BF16 (`mmproj-BF16.gguf`) para entrada de imagen. Los tensores de pooling BF16 se ensanchan a FP32 de forma sin pérdida durante el empaquetado.

## Capacidades

- Generación de texto multimodal (image-text-to-text): acepta imágenes junto a prompts de texto.
- Razonamiento configurable por niveles de esfuerzo (`low`, `high`, `max`).
- Investigación web en agente único y multi-agente (peers con la misma política coordinan búsquedas y ejecutan código en un sandbox JavaScript mediante un tablero de mensajes compartido).
- Soporte de ejecución de código en sandbox JavaScript (parte del harness de Perplexity).
- Escalado zero-shot a equipos de K=8 y K=16 agentes (según la evaluación WANDR).
- Decodificación especulativa mediante el drafter MTP de capa 45 incluido en el paquete (aceptación de borradores del 79,9% en DGX Spark con IQ2_XXS).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación web automatizada de un solo agente: el modelo coordina búsquedas web y ejecución de código en un sandbox JavaScript; el entrenamiento RL se realizó específicamente sobre tareas de investigación web, lo que justifica el dominio.
- Búsqueda multiagente de alto rendimiento: con K=4 en esfuerzo `high`, el modelo incrementa la recompensa media WANDR de 65,5% a 80,6% y reduce la latencia modelada de 97 a 69,3 minutos; útil para pipelines de investigación compleja con presupuesto de latencia controlado.
- Revisión legal asistida: en Legal Research Bench v2 de Vals AI, el modelo igualó la frontera de Pareto coste-precisión con 55,77% a 0,09 dólares por tarea (frente a 47,60% con GLM-5.3-Flash a 0,23), adecuado para herramientas de análisis de documentos legales.
- Análisis financiero con herramientas: evaluado en Finance Agent v2.1 de Vals AI con harness y herramientas de recuperación externos; apropiado como motor de agentes financieros con coste por tarea sensible.
- Procesamiento de documentos con imagen: al incluir codificador visual BF16 y pipeline image-text-to-text, puede extraer información de páginas escaneadas, gráficos o capturas y combinarla con búsqueda web.
- Despliegue en estación de trabajo Blackwell con VRAM limitada: la variante IQ2_XXS (107,66 GB) permite servir el modelo en DGX Spark a ~14,7 tok/s sin especulación y ~19,1 tok/s con `--spec 2`, viable para prototipado local e investigación.
- Servicio de decodificación especulativa de baja latencia: con NVFP4 (186,35 GB) y `--spec 2` sobre sm_120/sm_121, orientado a cargas interactivas en los GPUs Blackwell profesionales.

## Benchmarks y rendimiento

Métricas de fidelidad del empaquetado (KL de expertos enrutados frente al checkpoint FP8 upstream en ventanas de 512 tokens; WikiText-2, chat y texto held-out):

| Archivo | Tamano | Wiki KL | Chat KL | Held KL | Media KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| `Hydra-1-Flash-NVFP4.basalt` | 186,35 GB | 0,071948 | 0,270599 | 0,055372 | 0,132640 | 6/7 (7/7 W4A4) |
| `Hydra-1-Flash-IQ3_XXS.basalt` | 126,17 GB | 0,283040 | 0,526847 | 0,175156 | 0,328347 | 7/7 |
| `Hydra-1-Flash-IQ2_XXS.basalt` | 107,66 GB | 0,447519 | 0,608439 | 0,274416 | 0,443458 | 7/7 |

Rendimiento en NVIDIA DGX Spark (GB10, sm_121) con `basalt serve` sobre IQ2_XXS: 7/7 prompts greedy acertados, 14,7 tok/s sin especulación y 19,1 tok/s con `--spec 2` (drafter MTP capa 45, aceptación 79,9%).

Evaluaciones del modelo base (Hydra 1 Flash, no del paquete Basalt):
- WANDR: Hydra K=1 supera a GLM-5.3-Flash en más de 35 puntos porcentuales a esfuerzo equivalente; K=4 a esfuerzo `high` eleva la recompensa media de 65,5% a 80,6% con latencia modelada de 69,3 minutos; generaliza zero-shot a K=8 y K=16.
- Vals AI Legal Research Bench v2: #1 modelo open-weight a fecha de 16 de diciembre de 2026; 55,77% a 0,09 USD por tarea frente a 47,60% a 0,23 USD de GLM-5.3-Flash.
- Vals AI Finance Agent v2.1: evaluado en la frontera de Pareto coste-precisión (números concretos no disponibles en el extracto).

## Requisitos de hardware

- VRAM estimada: ~186 GB (NVFP4), ~126 GB (IQ3_XXS), ~108 GB (IQ2_XXS), más overhead del runtime, del drafter y del codificador visual BF16.
- GPUs objetivo: NVIDIA Blackwell (sm_120/sm_121) para el runtime `basalt`; las métricas publicadas se tomaron en DGX Spark (GB10).
- GPU consumidora: no cabe en RTX 4090 (24 GB) ni en GPUs consumer típicas; solo unidades Blackwell profesionales o sistemas con memoria unificada como DGX Spark.
- Despliegue: `basalt serve` sobre archivos `.basalt` (`--spec 2` para MTP, `--vision` para imagen); formatos alternativos GGUF, NVFP4, MLX y Strata para otros runtimes.
- Rendimiento medido: 14,7 tok/s (sin especulación) y 19,1 tok/s (con MTP) en DGX Spark sobre IQ2_XXS; no se han publicado cifras para NVFP4 ni IQ3_XXS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento de referencia |
|---|---|---|---|---|---|
| hydra-1-flash-Basalt | 321B MoE (8/288) | no disponible | MIT | Hugging Face (empaquetado Basalt) | Media KL 0,13–0,44; 19,1 tok/s en DGX Spark |
| perplexity-ai/hydra-1-flash (base) | 321B MoE (8/288) | no disponible | MIT | Hugging Face (FP8-GPTQ) | Puntuaciones WANDR y Vals AI del modelo base |
| zai-org/GLM-5.3-Flash | 321B MoE | no disponible | no disponible | Hugging Face | Inferior a Hydra en WANDR (>35 pp) y en Legal Research v2 (47,60% vs 55,77%) |
| Claude Sonnet 5.5 / Opus 5.5 (referencia cerrada) | no disponible | no disponible | propietaria (API) | no disponible | Hydra K=1 supera a Sonnet 5.5 y empata con Opus 5.5 en WANDR a menor coste |

## Limitaciones y advertencias

- Es un empaquetado cuantizado: las variantes IQ3_XXS e IQ2_XXS presentan degradación medible de KL (media 0,33 y 0,44 frente a 0,13 en NVFP4); usar IQ2_XXS solo en entornos con memoria limitada.
- Las cuantizaciones de menos de 4,5 bits por peso (IQ3_XXS, IQ2_XXS) están pensadas para configuraciones con restricciones de memoria, no como opción por defecto.
- El runtime `basalt` está dirigido a NVIDIA Blackwell (sm_120/sm_121); no hay soporte indicado para Ampere, Hopper ni GPUs consumer.
- El modelo base emplea RL puro sin supervisión de mensajes entre agentes; pueden aparecer comportamientos no verificados en interacciones multiagente fuera del harness de Perplexity.
- Riesgo de alucinación no caracterizado en la información disponible; el modelo está orientado a investigación web con búsqueda y sandbox, lo que sugiere dependencia del harness para verificación.
- Idiomas y contexto no documentados en la información proporcionada; verificar antes de desplegar en entornos no ingleses o con ventanas largas.
- Licencia MIT con atribución obligatoria (NOTICE); el uso comercial está permitido siempre que se mantenga la atribución.
- Los resultados WANDR y Vals AI corresponden al modelo base FP8, no al paquete Basalt cuantizado; el rendimiento real del paquete depende de la variante.
- Tamaño de repo de 420,2 GB: se requiere almacenamiento significativo y el archivo único debe descargarse completo antes de servir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-Basalt
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Formatos alternativos del mismo autor:
  - https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
  - https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
  - https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
  - https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
  - https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
  - https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
  - https://huggingface.co/Xylolabs/hydra-1-flash-Strata-tt-model
- Repositorio del runtime Basalt: https://github.com/jesdga95/basalt
- Harness y CLI de Perplexity Hydra: https://github.com/perplexityai/hydra
- Informe técnico de Hydra: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Repositorio de tensix-bfp-gptq (assets de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark Legal Research Bench v2 de Vals AI: https://www.vals.ai/benchmarks/legal_research
```
