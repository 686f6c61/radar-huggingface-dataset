# zils-ai/zeppelin-v1.6

## Resumen

Zeppelin v1.6 es un ensemble de decisión de tipo "System-1" publicado por zils-ai, distribuido bajo licencia Apache-2.0. No es un único modelo base, sino un sistema que ejecuta de forma co-residente tres familias de modelos fundacionales distintos (Qwen3.8-27B, Gemma-4-31B y Muse Glimmer 30B) junto con dos adaptadores revisores SVD de rango 256 ponderados por activación, lo que da un total de "3 familias / 5 lectores". La fusión de salidas se realiza mediante pooling de log-odds (geométrico) con compuertas de confianza por etapas.

El sistema está diseñado para ejecutarse íntegramente en una única GPU de 96 GB (NVIDIA RTX PRO 6000 Blackwell), con 72,06 GiB de VRAM cargada y un pico medido de 76,93 GiB. Su propósito es resolver tareas de decisión y evaluación multi-pregunta con mayor fiabilidad que un modelo único, combinando modelos de distinta procedencia para reducir el error correlacionado.

Es relevante ahora porque demuestra un patrón de despliegue realista: cascada con salida temprana, pooling probabilístico entre familias distintas y gestión de memoria en GPU para entradas largas (hasta 214.000 caracteres sin truncado), todo con licencias permisivas y pesos publicados. Las cifras de rendimiento son auto-reportadas por el autor sobre el conjunto público Decision Index 0.3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de 3 familias (Qwen3.8-27B, Gemma-4-31B, Muse Glimmer 30B) y 5 lectores; cascade con pooling de log-odds geométrico y adaptadores SVD r=256 |
| Parámetros totales | No disponible como cifra única; el sistema combina al menos dos backbones de ~27-31B y un tercero de 30B |
| Parámetros activos | No disponible (no es un MoE único; cada lector se ejecuta por etapas) |
| Longitud de contexto | No disponible como cifra oficial; el autor documenta entradas de hasta 214.000 caracteres sin truncado y umbrales operativos de >16k tokens para z3 y >12k para k78 |
| Tipos de cuantización | FP8 (z3, mobius), NVFP4 calibrado (k78), BF16 para adaptadores SVD; adaptadores en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (incluye `adapters/jeffan_on_z3_r256.safetensors` y `adapters/knowline_on_k78_r256.safetensors`) |

## Arquitectura y entrenamiento

Zeppelin v1.6 no se entrena desde cero: ensambla modelos ya existentes con revisiones fijadas (pinned upstream revisions). Los cinco lectores son: `z3` (Qwen3.8-27B en FP8, peso 0.32), `jeffan` (adaptador SVD r=256 sobre el backbone FP8 de z3, peso 0.13), `k78` (Gemma-4-31B en NVFP4 calibrado, peso 0.30, proveniente de una mezcla 1:1 de karpo-decision-31B y rustic-tundra), `knowline` (adaptador SVD r=256 sobre k78, peso 0.10) y `mobius` (Muse Glimmer 30B en FP8, text-only, peso 0.15). Los adaptadores se extrajeron con SVD aleatorizada ponderada por activación y sin etiquetas (32 prompts sintéticos, ridge 0.1, 2 iteraciones de potencia); el autor reporta 99,51 % de varianza ponderada explicada para jeffan y 85,84 % para knowline.

La inferencia sigue una cascada por etapas con salida temprana: la etapa 1 ejecuta `z3` en cada petición y sale antes si `max(p) >= 0.98`; la etapa 2 ejecuta `k78` sobre las preguntas restantes y activa los adaptadores cuando la confianza es baja (`pmax < 0.95`) y la petición es compacta (≤4 preguntas y ≤4000 caracteres); la etapa 3 ejecuta `mobius` como desempate cuando el margen del pooling `QG` es menor que 0.60 y la petición no supera 24.000 caracteres. Las salidas se combinan con pesos de pooling de log-odds: `Q` 0.32/0.13, `G` 0.30/0.10 y `QG` 0.45/0.40, añadiendo `M` con 0.15 en la etapa final. Para evitar truncados y sobrepasar VRAM en entradas largas, `mobius` se descarga a memoria RAM cuando la entrada excede los umbrales y se recarga en la siguiente llamada de etapa 3.

## Capacidades

- Decisión multi-pregunta y evaluación de salidas mediante consenso entre familias de modelos distintos.
- Razonamiento, conocimiento general y comprensión del lenguaje (cubiertos por los benchmarks Knowledge & Reasoning, Language Understanding y Retrieval & Classification del Decision Index).
- Herramientas y automatización: la categoría Tools & Automation obtiene 89,57 en el Decision Index 0.3, la más alta de las cinco categorías.
- Procesamiento de entradas largas sin truncado (hasta 214.000 caracteres documentados).
- Soporte multilingüe limitado al inglés (etiqueta `language: en`).
- Modo "System-1" puro: decisión directa sin razonamiento extenso por etapas; el autor no describe modo de pensamiento ni etiquetas think.
- Capacidad de desempate basada en probabilidad y margen, con umbrales explícitos por etapa.

## Casos de uso

- Moderación y clasificación de decisiones en producción: el ensemble combina tres familias para reducir el error correlacionado y aplica salida temprana en z3 cuando la confianza es alta (≥0.98), lo que abarata el coste medio en peticiones fáciles.
- Sistemas de enrutamiento o triaje con latencia acotada: con una mediana de 411,7 ms y p95 de 1.304,7 ms medidos en una RTX PRO 6000, el sistema es adecuado para pipelines de enrutamiento por lotes donde importa más la fiabilidad que la latencia sub-segundo.
- Evaluación automatizada de respuestas y QA de benchmarks: el diseño de lectores con adaptadores SVD revisores (jeffan, knowline) está orientado a revisar y refinar la salida de sus backbones en peticiones cortas.
- Procesamiento de documentos extensos sin truncado: la gestión de VRAM con descarga de mobius a RAM permite tratar entradas de hasta 214.000 caracteres en una sola GPU, útil para análisis de informes o contratos largos.
- Automatización de herramientas y agentes ligeros: la categoría Tools & Automation es la de mejor rendimiento (89,57), adecuada para selección de herramientas y decisiones de siguiente paso en flujos automatizados.
- Clasificación y recuperación en pipelines de búsqueda: la categoría Retrieval & Classification puntúa 78,36, útil para reordenar o filtrar candidatos con consenso multi-modelo.
- Despliegue on-premise con licencia permisiva: al ser Apache-2.0 en todos los componentes, encaja en organizaciones que requieren uso comercial sin restricciones de licencia.

## Benchmarks y rendimiento

Resultados auto-reportados por el autor sobre el conjunto público Decision Index 0.3 (140.620 peticiones, 0 errores), comparados con Zeppelin v1:

| Métrica | Zeppelin v1.6 | Zeppelin v1 |
|---|---:|---:|
| Decision Index 0.3 Public Score | 77,20 (+0,19) | 77,01 |
| Raw Index / Breadth Skill | 82,40 / 76,90 | 82,33 / 76,69 |
| Knowledge & Reasoning (11 benchmarks) | 68,99 (+0,56) | 68,43 |
| Language Understanding (9 benchmarks) | 79,23 (+0,03) | 79,20 |
| Retrieval & Classification (6 benchmarks) | 78,36 (+0,41) | 77,95 |
| Tools & Automation (5 benchmarks) | 89,57 (−0,09) | 89,66 |
| Arts & Human Taste (6 benchmarks) | 68,25 (−0,29) | 68,54 |
| Latencia mediana / media | 411,7 ms / 648,6 ms | 161,6 ms / 456,1 ms |
| Latencia p80 / p95 | 667,8 ms / 1.304,7 ms | no disponible |
| Paridad de cuantización + SVD vs BF16 ideal (n=1.000) | 98,70 % de acuerdo en argmax | 97,48 % |
| VRAM cargada / pico | 72,06 GiB / 76,93 GiB (0 OOM) | 63,26 GiB / 81,91 GiB |

El autor advierte explícitamente que estas cifras son mediciones propias sobre el conjunto público y no puntuaciones oficiales del leaderboard completo, que combina el 20 % público con evaluaciones privadas de Same-Skills y New-Domains.

## Requisitos de hardware

- VRAM estimada: 72,06 GiB cargada y 76,93 GiB de pico medidos con el sistema completo en FP8/NVFP4 más adaptadores BF16.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell de 96 GB, única configuración donde el autor ha medido el ensemble completo.
- No cabe en GPU de consumo habitual: las RTX 4090 (24 GB), 5090 (32 GB) o similares quedan muy por debajo del requisito; no hay datos de despliegue en consumer GPU.
- Opciones de despliegue: el autor no documenta frameworks de servicio concretos (vLLM, llama.cpp, Ollama, TGI); el sistema se describe como ejecución co-residente en una GPU, con descarga de `mobius` a RAM en entradas largas.
- Latencia: mediana 411,7 ms, media 648,6 ms, p80 667,8 ms, p95 1.304,7 ms en 140.620 peticiones con 1× RTX PRO 6000. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento / notas |
|---|---|---|---|---|
| Zeppelin v1.6 | Ensemble 3 familias / 5 lectores (27-31B cada backbone) | Hasta 214k caracteres sin truncado | Apache-2.0 | Decision Index 0.3: 77,20; mediana 411,7 ms; 72,06 GiB VRAM |
| Zeppelin v1 | Ensemble de la generación anterior | No disponible | Apache-2.0 | Decision Index 0.3: 77,01; mediana 161,6 ms; 63,26 GiB VRAM |
| Qwen3.8-27B (z3-weekly) | ~27B | No disponible | Apache-2.0 | Componente único de la familia Q; no mide el índice de decisión en la información disponible |
| Gemma-4-31B (k78, NVFP4) | ~31B | No disponible | Apache-2.0 | Componente único de la familia G; no mide el índice de decisión en la información disponible |

No hay comparaciones oficiales con modelos de la misma categoría fuera del ecosistema Zeppelin en la información disponible.

## Limitaciones y advertencias

- Solo inglés: la etiqueta de idioma es `en`, sin evidencia de capacidades multilingües.
- Rendimiento auto-reportado: todas las cifras del Decision Index provienen del autor, no de un leaderboard oficial; las evaluaciones privadas de Same-Skills y New-Domains no se han publicado.
- Requisito de hardware muy alto: 96 GB de VRAM en una sola GPU, sin documentación de alternativas multi-GPU o cuantizaciones más agresivas (por ejemplo, GGUF o INT4) para hardware menor.
- Cuantización FP8/NVFP4: el sistema depende de formatos de baja precisión calibrados; el propio autor reporta un 98,70 % de acuerdo con el BF16 ideal, es decir, existe un ~1,3 % de discrepancia en argmax frente a la referencia.
- Licencia: Apache-2.0 en todos los componentes, sin restricciones conocidas para uso comercial, pero se recomienda revisar las licencias de los modelos base de terceros (Qwen, Gemma, Muse Glimmer) por si hay cláusulas adicionales.
- Riesgo de alucinación: el ensemble no elimina las alucinaciones; el pooling reduce la varianza pero no garantiza factualidad, especialmente en dominios fuera de los benchmarks evaluados.
- Dependencia de revisiones fijadas: los pesos de terceros están anclados a commits concretos (`1eec8d67`, `f0ce7043`, `7ac4211f`, `fd99a9ed`, `ef854a44`); cualquier cambio upstream invalidaría la reproducibilidad.
- Latencia p95 superior a 1,3 s: puede ser insuficiente para aplicaciones interactivas en tiempo real en el peor caso.
- Descargas y likes: 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica que el modelo no ha sido ampliamente validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zils-ai/zeppelin-v1.6
- Resultados del Decision Index 0.3: https://huggingface.co/datasets/zils-ai/zeppelin-v1.6-results
- Modelo base z3-weekly: https://huggingface.co/zils-ai/z3-weekly
- Modelo base Jeffan-27B-1211: https://huggingface.co/tattrongvu/Jeffan-27B-1211
- Modelo base karpo-decision-31B: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo base rustic-tundra: https://huggingface.co/perfectdev/rustic-tundra
- Modelo base KnowLine-31B-Gen2: https://huggingface.co/PelaAI/KnowLine-31B-Gen2
- Modelo base mobius-1-FP8: https://huggingface.co/vllm-sr/mobius-1-FP8
- Origen de part-k78 (REAX-1.5-Pro): https://huggingface.co/decisionmodels/REAX-1.5-Pro
- Kit de evaluación Decision Index: https://huggingface.co/apolinario/decision-index
