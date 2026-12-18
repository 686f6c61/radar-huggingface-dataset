# yenanjing/DeSlopBench-ReaderSim

## Resumen

DeSlopBench-ReaderSim es el evaluador neural oficial (conjunto congelado de cinco miembros) del benchmark DeSlopBench, orientado a medir la naturalidad de escritura de formato largo y la eliminación de "AI slop" (texto generado con patrones superficiales y repetitivos). Lo desarrolla Wenwei Li (usuario yenanjing) y se distribuye con licencia MIT en Hugging Face.

El modelo no es un generador de texto, sino un clasificador/regresor de calidad de escritura. Se construye sobre el backbone congelado Qwen/Qwen3.5-2B-Base, del que extrae representaciones de la capa 15 y dinámicas de sorpresa por token (BPC, picos de alta sorpresa, jitter local en diente de sierra), combinadas con 14 sensores lingüísticos interpretables. La evaluación se realiza mediante visores de lectura progresivos de 210 caracteres, con un cuello de botella de memoria de trabajo de 32 dimensiones implementado con una GRU y un mecanismo de decaimiento de eco para detectar reactivación de entidades y bucles macroestructurales.

Su relevancia radica en que propone una alternativa determinista y sin API a los detectores de texto IA basados en curvatura de probabilidad, listas léxicas o rúbricas LLM-as-a-Judge. Según la model card, el evaluador alcanza un 86,8 % en el total ciego de 413 documentos únicos y un 100 % de inmunidad en el subconjunto G1 (Gobierno/Manual), superando a paradigmas comparados como Fast-DetectGPT o SlopBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer congelado (Qwen/Qwen3.5-2B-Base) con extractor de características de capa 15, GRU de memoria de trabajo de 32 dimensiones, enrutamiento FiLM de 4 registros y proyección de debiasing ortogonal |
| Parametros totales | No disponible (el backbone base tiene 2B; el conjunto de 5 miembros congelados no declara el total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera con visores progresivos de 210 caracteres por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e inglés (en); el enrutamiento de registros G0-G3 se especifica para Lang: CN |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (librería `pytorch`); el tamaño del repo es 0.0 GB, sin detalle de ficheros |

## Arquitectura y entrenamiento

ReaderSim combina un backbone Qwen/Qwen3.5-2B-Base congelado con un pipeline de evaluación en tres etapas. Primero extrae dinámicas causales de sorpresa por token (BPC, rachas de picos de alta sorpresa y jitter local en diente de sierra) junto con representaciones de la capa 15 y 14 sensores lingüísticos interpretables. Segundo, una GRU de 32 dimensiones modela la memoria de trabajo del lector entre visores, siguiendo la reactivación de entidades y penalizando ráfagas de jerga sin glosar o bucles macroestructurales repetitivos. Tercero, un enrutador endógeno de cuatro registros (G0 Ciencia/Tecnología, G1 Gobierno/Manual, G2 Comentario profundo, G3 Ensayo personal) infiere posteriores mediante modulación FiLM y proyecta ortogonalmente sesgos de perplejidad, longitud/conectores y artefactos de reordenación de párrafos.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se empleó RLHF o DPO. El modelo se describe como un conjunto congelado de cinco miembros ("5-member 2B Frozen") que se carga automáticamente junto con el backbone mediante la API de Python del repositorio. La innovación principal es el paradigma de "lectura cognitiva progresiva": evaluar el texto como lo haría un lector humano con ventana limitada, en lugar de aplicar métricas globales o juicios de LLM.

## Capacidades

- Evaluación de naturalidad de escritura de formato largo mediante puntuación DSB (`csb_score`) y legibilidad en escala 0-100 (`readability_100`).
- Detección de "AI slop" basada en dinámicas de sorpresa por token, no en listas léxicas ni en curvatura de probabilidad global.
- Inferencia de registro estilístico mediante posteriores de cuatro clases (G0-G3) con modulación FiLM.
- Modelado de memoria de trabajo del lector (GRU de 32 dimensiones) y decaimiento de eco para detectar repeticiones macroestructurales.
- Debiasing ortogonal frente a sesgos de perplejidad, longitud, conectores y reordenación de párrafos.
- Procesamiento bilingüe chino-inglés (el enrutamiento de registros se especifica para chino).
- Ejecución local determinista sin llamadas a API, con CLI y API de Python.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso como tal.

## Casos de uso

- Auditoría de contenido editorial generado por IA: puntuar artículos Markdown o TXT con `python3 -m evaluators.readersim_official --text-file` para filtrar textos con patrones de "slop" antes de publicación, aprovechando la inmunidad del 100 % frente a gaming de reglas.
- Control de calidad en pipelines de redacción asistida: integrar `OfficialDeSlopBenchEvaluator.score_batch` en un paso de CI editorial que rechace borradores con `readability_100` bajo umbral o posteriores de registro incoherentes.
- Investigación en detección de texto IA: usar el evaluador como línea base determinista y reproducible (sin API) frente a detectores de curvatura como Fast-DetectGPT o rúbricas LLM-as-a-Judge.
- Evaluación comparativa de modelos generadores: medir si el ajuste de un generador reduce la "slop" en textos largos en chino o inglés, usando los 413 documentos únicos del benchmark como referencia.
- Clasificación de registro estilístico: emplear `router_probs` para enrutar documentos hacia revisores especializados (ciencia/técnica, gobierno/manual, comentario, ensayo personal) según su posterior dominante.
- Detección de bucles y repetición en documentos extensos: la GRU de memoria de trabajo y el decaimiento de eco permiten señalar secciones con reactivación excesiva de entidades o jerga sin glosar en informes técnicos largos.
- Filtrado de datasets de entrenamiento: descartar muestras sintéticas de baja naturalidad antes de incluirlas en corpus de ajuste, con coste de inferencia local sobre un backbone de 2B.

## Benchmarks y rendimiento

Resultados de meta-evaluación declarados en la model card (413 documentos únicos, 19 paradigmas evaluadores):

| Paradigma evaluador | Total ciego (38) | Subconjunto difícil (19) | Inmunidad (Orig40 / Clean40) | Inmunidad G1 Gov | Rule gaming (120) | Adaptativo (60) |
|---|---:|---:|---:|---:|---:|---:|
| Fast-DetectGPT Curvature (ICLR'24) | 44,7 % | 42,1 % | 97,5 % / — | 90,0 % / — | 24,2 % | 61,7 % |
| SlopBench 4-Metric Composite ('26) | 55,3 % | 63,2 % | 75,0 % / — | 70,0 % / — | 40,0 % | 61,7 % |
| Tree-of-Writing (HoWToBench ACL'26, DS / GLM) | 39,5 % / 44,7 % | 26,3 % / 31,6 % | 97,5 % / 95,0 % | 100 % / — | 91,7 % / 95,0 % | 38,3 % / 26,7 % |
| Frontier Pairwise (GPT-6.1-Sol / Claude-Sonnet-5.5) | 68,4 % / 47,4 % | 63,2 % / 31,6 % | — | — | — | 75,0 % / 80,0 % |
| Frontier Expert Cue (GPT-6.1-Sol / Claude-Sonnet-5.5, ACL'25) | 65,8 % / 55,3 % | 57,9 % / 57,9 % | 92,5-97,5 % / 100 % | 100 % / 100 % | 82,5 % / 58,3 % | 96,7 % / 86,7 % |
| ReaderSim oficial (5 miembros 2B congelado, sin API) | 86,8 % | 78,9 % | 95,0 % / 90,0 % | 100 % / 100 % | 100,0 % | 91,7 % |

No se han publicado en la información disponible resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) para este modelo, dado que su tarea es la evaluación de calidad de escritura y no la generación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al cargar un backbone Qwen3.5-2B-Base congelado más el conjunto de 5 miembros, se espera un consumo en el rango de 4-8 GB en precisión completa y menor con cuantización, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas. Un backbone de 2B es ejecutable en GPU de consumo (por ejemplo, RTX 3090/4090) y en GPUs de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del backbone (2B), aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: ejecución local vía PyTorch con el repositorio `yenanjing/deslopbench` (CLI `evaluators.readersim_official` y API `OfficialDeSlopBenchEvaluator`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / paradigma | Tipo | Base | Contexto | Rendimiento (total ciego) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeSlopBench-ReaderSim | Evaluador neural congelado (5 miembros) | Qwen3.5-2B-Base | Visores de 210 caracteres | 86,8 % | MIT | Hugging Face + GitHub |
| Fast-DetectGPT Curvature | Detector por curvatura de probabilidad | LLM de referencia | No disponible | 44,7 % | No disponible | Paper ICLR'24 |
| SlopBench 4-Metric Composite | Compuesto de 4 métricas | No disponible | No disponible | 55,3 % | No disponible | No disponible |
| Tree-of-Writing (HoWToBench) | Evaluador jerárquico | DS / GLM | No disponible | 39,5 % / 44,7 % | No disponible | ACL'26 |
| GPT-6.1-Sol / Claude-Sonnet-5.5 (pairwise y expert cue) | LLM-as-a-Judge vía API | Modelos frontera | No disponible | 68,4 % / 47,4 % (pairwise); 65,8 % / 55,3 % (cue) | Propietaria | API |

ReaderSim destaca por combinar ejecución local sin API con el mejor resultado en total ciego y en rule gaming (100 %), además de inmunidad del 100 % en el subconjunto G1.

## Limitaciones y advertencias

- El enrutamiento de registros G0-G3 está especificado para chino (`Lang: CN`); el comportamiento en inglés puede ser menos fiable aunque el modelo declare soporte bilingüe.
- El repositorio tiene un tamaño de 0,0 GB y 0 descargas en el momento de la consulta; la disponibilidad de pesos puede requerir verificación.
- No se documentan sesgos conocidos, tasas de alucinación ni curvas de calibración del evaluador.
- El modelo no genera texto: no debe emplearse para tareas generativas, tool calling ni razonamiento multi-paso.
- La evaluación se basa en visores de 210 caracteres; textos muy cortos o con estructura no estándar pueden quedar fuera de la distribución prevista.
- El mecanismo de debiasing ortogonal frente a perplejidad y longitud podría enmascarar diferencias legítimas de estilo en dominios muy específicos.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del backbone Qwen3.5-2B-Base subyacente.
- Los resultados de meta-evaluación provienen de la propia model card del autor y no se han verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/yenanjing/DeSlopBench-ReaderSim
- Dataset del benchmark: https://huggingface.co/datasets/yenanjing/DeSlopBench
- Página del proyecto y leaderboard: https://yenanjing.github.io/deslopbench/
- Repositorio GitHub: https://github.com/yenanjing/deslopbench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
