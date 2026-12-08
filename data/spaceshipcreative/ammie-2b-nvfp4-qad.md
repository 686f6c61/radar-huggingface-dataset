# SpaceshipCreative/AMMiE-2B-NVFP4-QAD

## Resumen

AMMiE-2B-NVFP4-QAD es la variante cuantizada en NVFP4 (W4A4) con destilación consciente de cuantización (QAD) del modelo AMMiE-2B, un modelo de decisión especializado de 1.880 millones de parámetros desarrollado por SpaceshipCreative. No es un modelo generativo de propósito general: es un "System One" que puntúa opciones, rankings, compuertas binarias de relevancia y escalas ordinales de suficiencia en un único pase forward con probabilidades calibradas, orientado a sistemas de memoria de agentes como Hindsight y Honcho.

El modelo parte de fastino/GLiDE-2B, un backbone híbrido Qwen3.5-2B con Gated DeltaNet y atención bidireccional, y se ha afinado específicamente para tareas de discernimiento de memoria: decidir qué recordar, detectar cuándo algo cambia genuinamente y asignar información al peer o historia correcta. Esta variante NVFP4 reduce el checkpoint a 1,89 GiB y está pensada para GPUs Blackwell (sm_120) con el motor de inferencia propietario del autor, que reporta hasta 147,1K tok/s en lote y decisiones en 3,62 ms.

La relevancia de esta ficha concreta es la cuantización: permite ejecutar un modelo de decisión de memoria de agente en una sola GPU de consumo con licencia Fastino Community, aunque con dependencia fuerte del runtime propietario (Triton/CUDA) y del ecosistema del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5-2B: Gated DeltaNet + atencion bidireccional (backbone GLiDE-2B) |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) con QAD; existen variantes BF16 y FP8 (W8A8) del mismo modelo base |
| Idiomas soportados | en, zh, es, fr, de, pt, ja, ko |
| Licencia | Fastino Community (license_name: fastino-community; license: other) |
| Formato de pesos | safetensors (model-00001-of-00001.safetensors + readout.safetensors congelado, decision_config.json, carpeta glide/) |

## Arquitectura y entrenamiento

El backbone es GLiDE-2B de Fastino, construido sobre Qwen3.5-2B con una arquitectura híbrida que combina capas Gated DeltaNet (atención lineal con estado recurrente) y atención bidireccional. Sobre ese backbone, AMMiE-2B añade una cabeza de decisión ("readout") congelada que produce puntuaciones calibradas para tareas de elección, ranking, compuerta binaria (noul) y escala ordinal de suficiencia (score) en un único pase forward, sin generación autoregresiva.

El entrenamiento parte de GLiDE-2B mediante fine-tuning supervisado (LoRA, según los tags) sobre datos de sistemas de memoria de agentes (Hindsight, Honcho, multi-peer). Esta variante concreta aplica además destilación consciente de cuantización (QAD) para NVFP4 W4A4 usando ModelOpt, de modo que los pesos cuantizados aprenden a compensar el error de cuantización. La model card reporta una degradación de p=0,107 frente a BF16 en las métricas de decisión. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Decisión y puntuación: elección entre opciones, ranking de candidatos, compuerta binaria de relevancia (noul) y escala ordinal de suficiencia (score) en un solo pase forward.
- Probabilidades calibradas: salida con calibración explícita (Brier 0,0475 en el suite Honcho multi-peer).
- Memoria de agentes: gestión de memoria a largo plazo, refresco de páginas, asignación de información a peers e historias.
- Clasificación conversacional: etiquetado y discriminación de turnos y contenido conversacional.
- Multilingüe: soporte declarado para en, zh, es, fr, de, pt, ja, ko.
- Entrada imagen-texto: el pipeline declarado es image-text-to-text, aunque la model card no detalla capacidades de visión más allá del pipeline.
- Integración como servidor: compatible con endpoints (`endpoints_compatible`) y con el servidor `/v1/systemone` del autor.
- No es un modelo de chat generativo: no produce texto libre ni razonamiento multi-paso; su función es puntuar y decidir.

## Casos de uso

- Memoria de agentes a largo plazo: integrar el modelo como motor de decisión en Hindsight u Honcho para decidir qué recuerdos retener, actualizar o descartar en cada turno; su calibración y su latencia de milisegundos lo hacen adecuado para ejecutarse en cada paso del agente.
- Refresco de páginas de memoria (page refresh): evaluar si una página de memoria sigue siendo válida o debe regenerarse, con la compuerta binaria noul; el modelo reporta 94,5% en 2WikiMultihopQA out-of-distribution para esta tarea.
- Asignación multi-peer: en sistemas con varios interlocutores, decidir a qué peer o historia pertenece una información nueva; el suite Honcho held-out reporta 96,9% de acierto.
- Filtrado de relevancia en pipelines RAG: usar la compuerta binaria para descartar fragmentos irrelevantes antes de pasarlos al modelo generativo, reduciendo coste y ruido en el contexto.
- Ranking de candidatos en recuperación: puntuar y ordenar documentos o recuerdos recuperados antes de la generación, como paso previo al reranker Vetti-Rerank del mismo stack.
- Clasificación de conversaciones en producción: etiquetar turnos, detectar cambios de tema o de estado en atención al cliente, aprovechando el throughput en lote (147,1K tok/s) para procesar históricos completos.
- Despliegue local con privacidad: ejecutar el motor de memoria en una única GPU de consumo (1,89 GiB de pesos) en entornos donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

Datos reportados en la model card (evaluados con un adaptador JSON System One idéntico y `reasoning.effort=none`):

| Benchmark | Resultado |
|---|---|
| Hindsight 7-Column Mean | 95,8 |
| OOD 2WikiMultihopQA Page Refresh | 94,5% |
| Held-Out Multi-Peer Honcho | 96,9% (Brier 0,0475) |
| 5-Area General Decision Index | 74,78 (GLiDE-2B base: 75,31) |

Rendimiento de inferencia (Blackwell sm_120, motor FastGlide):

| Variante | Precision | Tamano | Throughput / latencia |
|---|---|---|---|
| BF16 | BF16 | 3,51 GiB | 73,3K tok/s (5,51 ms, B1_T256) |
| FP8 | W8A8 | 2,28 GiB | No disponible en el extracto |
| NVFP4-QAD (esta) | W4A4 | 1,89 GiB | 147,1K tok/s / 3,62 ms |

La degradación frente a BF16 se reporta como p=0,107. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: 1,89 GiB de pesos en NVFP4; con overhead de runtime, cabe holgadamente en GPUs de consumo de 8 GB o más.
- GPUs soportadas: Blackwell (sm_120) para el rendimiento máximo reportado; el checkpoint BF16 soporta Ampere sm_86+, Ada, Hopper y Blackwell; la variante FP8 requiere Ada sm_89+ o superior. La información disponible no detalla requisitos específicos de NVFP4 fuera de Blackwell.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 5090 y GPUs Blackwell de gama media con suficiente VRAM.
- Despliegue: motor propietario FastGlide (Triton/CUDA, CUDA Graphs, kernels fusionados FP8/NVFP4) y servidor `/v1/systemone`; también funciona con `Glide.from_pretrained(...)` en transformers. No se menciona soporte de vLLM, llama.cpp u Ollama para este checkpoint.
- Latencia y throughput: 3,62 ms por decisión y 147,1K tok/s en lote en una sola GPU Blackwell (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| AMMiE-2B-NVFP4-QAD | 1,88B | NVFP4 W4A4 | No disponible | Fastino Community | Motor propietario, 3,62 ms, 147,1K tok/s |
| AMMiE-2B (BF16) | 1,88B | BF16 | No disponible | Fastino Community | Referencia completa, 5,51 ms |
| AMMiE-2B-FP8 | 1,88B | FP8 W8A8 | No disponible | Fastino Community | 2,28 GiB, requiere Ada+ |
| GLiDE-2B (base) | ~2B | BF16 | No disponible | No disponible | Índice de decisión general 75,31 |

No se dispone en la información proporcionada de comparativas detalladas con modelos de decisión de otros proveedores más allá de la afirmación genérica de superar a LLMs comerciales en los suites de memoria de agentes.

## Limitaciones y advertencias

- Modelo de decisión, no generativo: no produce texto libre ni razonamiento multi-paso; usarlo como chat dará resultados deficientes.
- Dependencia del runtime: el rendimiento de 3,62 ms y 147,1K tok/s requiere el motor FastGlide propietario y kernels CUDA/Triton; fuera de él el rendimiento será sustancialmente menor.
- Cuantización NVFP4: pensada para Blackwell; en otras arquitecturas el soporte es incierto y la degradación frente a BF16 (p=0,107) puede variar.
- Licencia Fastino Community: no es una licencia open source estándar; revisar el LICENSE antes de uso comercial. El modelo base Qwen3.5-2B tiene su propia licencia incluida en el repo.
- Idiomas: aunque declara ocho idiomas, los benchmarks reportados son en inglés; el rendimiento en es, fr, de, pt, ja, ko y zh no está cuantificado.
- Sesgos y alucinación: al ser un modelo de puntuación, el riesgo se manifiesta como falsos positivos/negativos en la compuerta de relevancia y como calibración degradada fuera de distribución; no hay auditoría de sesgos publicada.
- Contexto: la longitud de contexto no está especificada, lo que impide planificar su uso con documentos largos.
- Madurez: 0 descargas y 0 likes en el momento de la ficha; ecosistema joven y altamente acoplado a las herramientas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpaceshipCreative/AMMiE-2B-NVFP4-QAD
- Modelo base: https://huggingface.co/SpaceshipCreative/AMMiE-2B
- Variante FP8: https://huggingface.co/SpaceshipCreative/AMMiE-2B-FP8
- Backbone: https://huggingface.co/fastino/GLiDE-2B
- Motor de inferencia: https://github.com/SpaceshipCreative/AMMiE-2B-Inference-Engine
- Scripts de entrenamiento y benchmarks: https://github.com/SpaceshipCreative/hindsight-models
- Hindsight: https://hindsight.ai · https://github.com/hindsightai/hindsight
- Honcho: https://honcho.dev · https://github.com/plastic-labs/honcho
- Licencia: https://huggingface.co/SpaceshipCreative/AMMiE-2B-NVFP4-QAD/blob/main/LICENSE
- Paper referenciado en tags: arXiv:2611.26509
