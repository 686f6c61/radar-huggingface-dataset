# shima-ai/Tamaki-3B

## Resumen

Tamaki-3B v1.0 (`10G_loopshare_8KV`) es un modelo de razonamiento de pesos abiertos de 3B parámetros desarrollado por Shima AI (Alfi Willianz y Faiz Kautsar), derivado mediante fine-tuning de `Nanbeige/Nanbeige4.3-3B`. Su propuesta principal no es tanto la capacidad bruta como la eficiencia de memoria: comprime la caché KV de las 44 capas lógicas del modelo base en un factor de 4,4× (de 24,75 GiB a 5,68 GiB en `q4_0` con contexto de 512K) mediante atención de ventana deslizante híbrida, compartición de KV entre bucles (loop-KV sharing) y un recetario de destilación on-policy anti-colapso.

El modelo se entrenó íntegramente en una única GPU de consumo RTX 5060 Ti de 16 GB (LoRA-GRPO en BF16, 144 pasos), lo que lo convierte en un caso relevante de pipeline de razonamiento completo entrenable con hardware doméstico. Incluye modo de razonamiento con etiquetas think, soporta contexto extenso (RULER de 128K en BF16 dentro de 16 GB) y se distribuye bajo licencia Apache-2.0 en cuatro variantes: BF16, FP8, INT4 y NVFP4.

Su relevancia actual radica en la combinación de tamaño reducido (3B), contexto largo con huella de VRAM acotada y licencia permisiva, aunque el propio autor advierte de que no alcanza la paridad con el modelo base en tareas de razonamiento matemático y que la truncación a presupuestos de tokens limitados sigue siendo su principal brecha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de capas lógicas (44 capas lógicas), atención de ventana deslizante híbrida (`W=4096, S=256`), 10 slots KV globales y compartición de KV entre bucles (loop-KV sharing) |
| Parámetros totales | 4.169.800.704 (metadatos del Hub; denominado comercialmente 3B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 512K tokens evaluados en arquitectura KV; evaluación RULER exacta a 32K, 64K y 128K |
| Tipos de cuantización | BF16 (principal), FP8, INT4, NVFP4; `q4_0` como referencia de tamaño de KV |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`transformers`, `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de `Nanbeige/Nanbeige4.3-3B`, que organiza el cálculo en 44 capas lógicas mediante bucles recurrentes. Tamaki-3B reduce la caché KV con tres mecanismos combinados: ventana deslizante híbrida con `W=4096` y `S=256` (23 slots deslizantes), 10 slots KV globales únicos (`[1, 2, 6, 8, 9, 10, 11, 15, 38, 39]`) y 11 slots compartidos entre el bucle 1 y el bucle 0 (`24←2, 26←4, 27←5, ... 35←13`). Con 8 cabezas KV, el resultado es una caché de 5,68 GiB a 512K en `q4_0` frente a 24,75 GiB del modelo base.

El entrenamiento consta de tres fases documentadas. Las etapas 1 y 2 realizaron autodestilación offline y online (caché de profesor Top-32 y destilación online en A100) produciendo el checkpoint `S2v2`. La etapa 3A v2 aplicó destilación on-policy anti-colapso sobre 15M de tokens, con Teacher Top-K Local Support Matching (`K=64`), combinación de rKL/fKL (`fkl_weight=0.20`), `unclosed_weight=0.25`, enmascarado de colas repetitivas y optimizador Muon con momento cero. La fase 3B ejecutó LoRA-GRPO en BF16 sobre GPU de consumo: rango 32 (`r=32, α=64`, 47,9M parámetros entrenables), `β=0.03`, `G=8`, `B=4`, longitud de secuencia 8208, 144 pasos y 6,01M de tokens de rollout, con pico de 14,1/16,3 GiB de VRAM en una RTX 5060 Ti.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat (`apply_chat_template`).
- Razonamiento con modo de pensamiento (etiquetas think) y parámetros recomendados `T=0.6`, `top_p=0.95`, `top_k=20`.
- Razonamiento matemático y de dominio científico (evaluado en AIME 2026 y GPQA-Diamond).
- Contexto largo con recuperación de aguja evaluada a 32K, 64K y 128K (RULER: 100,0 / 86,7 / 100,0, media 95,6%).
- Soporte de herramientas y agentes: el roadmap v1.1 menciona recompensas verificables de agentic coding y tool-use, lo que implica que la versión actual no incluye entrenamiento específico para ello.
- Multilingüe: limitado a inglés según la model card.
- Inferencia ligera: decodificación local en BF16 con 26,8 tok/s (B=1), 93,7 tok/s (B=4) y 163,6 tok/s (B=8) en RTX 5060 Ti.

## Casos de uso

- Razonamiento filosófico o matemático de un solo turno (demostraciones de la infinitud de los primos, problemas de olimpiada): el modelo admite modo de pensamiento y evaluaciones AIME, aunque con truncación a presupuestos de 48K.
- Preguntas de dominio científico con contexto largo: el modo thinking y su ventana de 128K permiten adjuntar artículos o documentación amplia sin salirse de 16 GB de VRAM en BF16.
- Despliegue en estaciones de trabajo de consumo: con 5,68 GiB de KV en `q4_0` a 512K y 13,26 GiB de pico en BF16 a 128K, cabe en una RTX 5060 Ti o similar, lo que abre la puerta a prototipos de agentes locales.
- Evaluación comparativa de técnicas de compresión de KV: útil como referencia reproducible para investigadores que estudian sliding-window attention, loop-KV sharing o destilación on-policy.
- Asistente conversacional en inglés de bajo coste: la licencia Apache-2.0 y el tamaño (16,7 GB en el repo, BF16) permiten integrarlo en servicios modestos.
- Fine-tuning posterior con LoRA-GRPO sobre una sola GPU de 16 GB: el recetario y los hiperparámetros están publicados, de modo que sirve como base para iteraciones locales de refuerzo con recompensas verificables.
- Investigación sobre truncación y colapso en RL: las métricas de truncación (35,4% en GPQA a 16K, 50,0% en AIME a 48K) lo convierten en un caso de estudio difundido por el autor.

## Benchmarks y rendimiento

| Modelo | Params | KV @ 512K (`q4_0`) | GPQA-Diamond | AIME 2026 | RULER (32K / 64K / 128K) |
|---|---:|---:|---:|---:|---:|
| `Nanbeige4.3-3B` (base) | 3B | 24,75 GiB (44G) | 89,40% | 95,08% | no disponible |
| `Spark X2.6-4B` | 4B | no disponible | 77,10% | 89,30% | no disponible |
| `MiniCPM5-2B` | 2B | no disponible | 70,20% | 86,50% | no disponible |
| `Qwen3-4B-Thinking-2507` | 4B | no disponible | 65,80% | 81,30% (AIME25) | no disponible |
| `LFM3-1.7B` | 1,7B | no disponible | 63,37% | 68,33% | no disponible |
| `Tamaki-3B v1.0` (crudo, con tope) | 3B | 5,68 GiB (10G) | 57,07% (113/198 @16K) | 33,33% (10/30 @48K) | 100,0% / 86,7% / 100,0% (media 95,6%) |
| `Tamaki-3B v1.0` (solo respuestas completadas) | 3B | 5,68 GiB (10G) | 69,53% (89/128; 35,4% truncadas) | 66,67% (10/15; 50,0% truncadas) | 100,0% / 86,7% / 100,0% (media 95,6%) |

Notas del autor: la evaluación RULER se hizo a longitudes tokenizadas exactas (32.768 / 65.536 / 131.072, 5 intentos por tarea; 43/45 = 95,6%), con el caso de 128K en BF16 completo dentro de una RTX 5060 Ti de 16 GB. En un seguimiento parcial de AIME a 128K, 1 de 7 ítems truncados se resolvió en 4.001 tokens (`11/30` = 36,67%) y ninguno past 48K recuperó la respuesta correcta. Las puntuaciones del modelo base y de `Qwen3-4B-Thinking-2507` provienen de sus respectivas model cards con presupuesto completo de pensamiento.

## Requisitos de hardware

- Pico de VRAM en BF16: 8,37 GiB (B=1), 10,08 GiB (B=4) y 12,39 GiB (B=8) en decodificación con 512p+256g; 13,26 GiB para B=1 con 128K en BF16.
- 16 GB de VRAM son suficientes para B=1 a 128K completo en BF16 y para entrenamiento LoRA-GRPO (pico 14,1/16,3 GiB en la fase 3B).
- GPUs sugeridas: RTX 5060 Ti de 16 GB (referencia del autor) y, por extensión, GPUs consumer de 16 GB o más (RTX 4080/4090/5080/5090, RTX A4000/A5000); no se han publicado medidas para A100, H100 ni T4.
- La caché KV en `q4_0` a 512K es de 5,68 GiB, lo que reduce la presión de memoria en escenarios de contexto muy largo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`. Variantes FP8, INT4 y NVFP4 permiten despliegue cuantizado; no se mencionan soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput medidos: 26,8 tok/s (B=1), 93,7 tok/s (B=4) y 163,6 tok/s (B=8) en RTX 5060 Ti 16 GB con BF16.

## Comparativa con modelos similares

| Modelo | Params | Contexto | GPQA-Diamond | AIME 2026 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| `Tamaki-3B v1.0` | 3B | 512K (KV), RULER hasta 128K | 57,07% crudo / 69,53% completado | 33,33% crudo / 66,67% completado | Apache-2.0 | Hugging Face (BF16, FP8, INT4, NVFP4) |
| `Nanbeige4.3-3B` | 3B | no disponible | 89,40% | 95,08% | no disponible en la búsqueda | Hugging Face |
| `Qwen3-4B-Thinking-2507` | 4B | no disponible | 65,80% | 81,30% (AIME25) | no disponible en la búsqueda | Hugging Face |
| `Spark X2.6-4B` | 4B | no disponible | 77,10% | 89,30% | no disponible en la búsqueda | Hugging Face |
| `MiniCPM5-2B` | 2B | no disponible | 70,20% | 86,50% | no disponible en la búsqueda | Hugging Face |
| `LFM3-1.7B` | 1,7B | no disponible | 63,37% | 68,33% | no disponible en la búsqueda | Hugging Face |

La ventaja diferencial de Tamaki-3B es la huella KV (4,4× menor que el base Nanbeige4.3-3B), no las puntuaciones absolutas: en razonamiento matemático y científico queda por debajo de modelos de 2B a 4B con presupuesto completo de pensamiento.

## Limitaciones y advertencias

- No se declara paridad con el modelo base de 44 capas KV: Tamaki-3B se posiciona en la frontera Pareto de 3B–4B con un KV 4,4× menor, y sus resultados brutos (57,07% GPQA, 33,33% AIME) quedan por detrás de Nanbeige4.3-3B (89,40% / 95,08%).
- Truncación como principal brecha: 35,4% de ítems truncados en GPQA a 16K y 50,0% en AIME a 48K; solo cuando se cuentan respuestas completadas suben a 69,53% y 66,67%.
- Riesgo de colapso y repetición durante RL: el propio recetario incluye técnicas anti-colapso (enmascarado de colas repetitivas, `unclosed_weight`), lo que indica que el modelo puede repetir o dejar respuestas sin cerrar.
- Idioma: la model card lista únicamente inglés; no hay garantías para otras lenguas.
- Contexto: 512K es el techo arquitectónico de caché KV, pero las evaluaciones de recuperación solo cubren hasta 128K y a longitudes exactas; más allá no hay datos.
- Tool calling y comportamiento agéntico no están entrenados en v1.0; el roadmap v1.1 menciona recompensas verificables de agentic coding y tool-use, lo que confirma que la versión actual carece de ese entrenamiento específico.
- Licencia Apache-2.0 permisiva para uso comercial, pero requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio: revisar antes de desplegar en producción.
- Sesgos: no hay análisis publicados de sesgos; la derivación de un modelo base de origen no documentado en la búsqueda limita el conocimiento sobre contaminación del dataset.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/shima-ai/Tamaki-3B
- Variante FP8: https://huggingface.co/shima-ai/Tamaki-3B-FP8
- Variante INT4: https://huggingface.co/shima-ai/Tamaki-3B-INT4
- Variante NVFP4: https://huggingface.co/shima-ai/Tamaki-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo comparable (Qwen3-4B-Thinking-2507): https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- ORCID de Alfi Willianz: https://orcid.org/0009-0006-9200-4050
- ORCID de Faiz Kautsar: https://orcid.org/0009-0006-2146-3989
- Lium (grant de cómputo): https://lium.io
