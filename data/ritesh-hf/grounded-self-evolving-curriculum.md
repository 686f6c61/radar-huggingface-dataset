# Ritesh-hf/Grounded-Self-Evolving-Curriculum

## Resumen

Grounded-Self-Evolving-Curriculum es un adaptador LoRA de tipo PEFT publicado por Ritesh Thawkar (Ritesh-hf) que implementa el método descrito en el artículo "What to Trust, What to Learn: A Grounded Learning Curriculum for Self-Evolving Large Multimodal Models" (arXiv:2612.29446), firmado por investigadores de la MBZUAI, la Universidad de Linköping y la Universidad de Aalto. El repositorio contiene el adaptador entrenado sobre Qwen/Qwen3-VL-8B-Instruct, un modelo de visión-lenguaje de 8 000 millones de parámetros, y también declara Qwen/Qwen3.5-9B como modelo base en la documentación y los experimentos del artículo.

El problema que aborda es el de los bucles de auto-evolución multimodal sin etiquetas humanas: un Proposer genera preguntas sobre imágenes no etiquetadas y un Solver aprende a responderlas. Los métodos previos derivan ambas señales del propio Solver (voto mayoritario como etiqueta y desacuerdo como recompensa), lo que introduce sesgos de Proposer y de Solver. Este trabajo separa ambas decisiones: "qué confiar" se determina con conjuntos de respuestas respaldados por un detector de objetos congelado, y "qué aprender" se mide por el progreso real del Solver en imágenes de sondeo independientes.

La relevancia es doble: el artículo reporta una mejora media de +3,03 puntos en 11 benchmarks con Qwen3.5-9B (75,58 → 78,61) y mejoras consistentes en seis modelos distintos, y además no introduce coste alguno en inferencia, ya que en producción solo se ejecuta el VLM base junto con el adaptador LoRA del Solver, sin detector externo ni herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer multimodal (adaptador LoRA sobre Qwen/Qwen3-VL-8B-Instruct; también entrenado sobre Qwen/Qwen3.5-9B) |
| Parametros totales | No disponible de forma explícita; el modelo base tiene 8 000 millones de parámetros (Qwen3-VL-8B-Instruct) y 9 000 millones (Qwen3.5-9B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamaño del repositorio: 2,0 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo PEFT entrenado sobre modelos de visión-lenguaje de la familia Qwen. El método de entrenamiento es un bucle auto-evolutivo con dos roles: un Proposer que formula preguntas sobre imágenes no etiquetadas y un Solver que aprende a responderlas. La innovación clave es el "grounded learning curriculum", que separa dos decisiones que antes se derivaban conjuntamente del Solver: los objetivos de entrenamiento del Solver se restringen a conjuntos de respuestas respaldados por un detector de objetos congelado, y el crédito del Proposer se asigna según el progreso medido del Solver sobre imágenes de sondeo separadas.

El proceso no utiliza etiquetas específicas de tarea, modelo profesor ni juez de respuestas. La evaluación del artículo se realizó tras 8 000 actualizaciones del Solver, promediando tres semillas, con parsers deterministas y sin juez de modelo. El artículo indica que las ejecuciones con Qwen3.5-9B se llevaron a cabo con el modo de razonamiento (thinking) desactivado. En tiempo de inferencia solo se ejecutan el VLM base y el adaptador LoRA del Solver.

## Capacidades

- Comprensión de imagen y texto (pipeline image-text-to-text): el modelo recibe imágenes y preguntas, y genera respuestas textuales.
- Razonamiento visual en dominios diversos: el artículo evalúa MMMU, MMStar, MMBench, AI2D, ChartQA, MathVista, POPE, HallusionBench, CV-Bench y A-OKVQA.
- Respuestas a preguntas abiertas sobre escenas, gráficos, diagramas y matemáticas visuales.
- Recuento y localización guiada por objetos detectados durante el entrenamiento (el detector solo se usa in-training; en inferencia no hay detector).
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct para instrucciones multimodales en inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés según la metadata.
- Modo de razonamiento (thinking): no disponible para este adaptador; el artículo reporta Qwen3.5-9B con thinking desactivado en sus experimentos.

## Casos de uso

- Evaluación de modelos de visión-lenguaje en investigación: el adaptador sirve como referencia reproducible para comparar métodos de self-evolving multimodal al estilo EvoLMM, VisPlay, MM-Zero, CVPD o VISE sobre los 11 benchmarks del artículo.
- Análisis documental y de gráficos: la mejora en ChartQA (86,52 con Qwen3.5-9B) permite usar el modelo para extracción de datos de gráficos y tablas en flujos de auditoría o business intelligence.
- Respuestas a preguntas abiertas sobre imágenes generales: el modelo mantiene rendimiento alto en A-OKVQA y MMStar, adecuado para sistemas de atención al usuario que describen o interpretan imágenes en inglés.
- Tareas de conteo y georreferenciación visual: el artículo reporta +4,85 puntos en CV-Bench con Qwen3.5-9B, útil para pipelines de inspección visual y control de calidad en fabricación.
- Evaluación de capacidades STEM: con MathVista y AI2D como benchmarks, el modelo es apto para prototipos de tutores que razonan sobre diagramas científicos y expresiones matemáticas.
- Reducción de alucinaciones en producción: POPE y HallusionBench muestran mejoras; útil para sistemas de verificación de contenidos visuales donde la precisión importa más que la creatividad.
- Investigación en aprendizaje auto-supervisado: el método de "qué confiar / qué aprender" puede trasladarse a dominios con imágenes no etiquetadas y presupuesto de anotación nulo.

## Benchmarks y rendimiento

Los datos provienen del artículo, no de un run reproducible en la ficha. Las celdas con "–" indican que el artículo no reporta ese benchmark para el método citado.

| Modelo | Método | MMMU | A-OKVQA | MMStar | MMBench | RWQA | AI2D | ChartQA | MathVista | POPE | HallB | CV-Bench |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-VL-8B | Base | 60,56 | 65,64 | 65,33 | 85,14 | 70,59 | 83,74 | 84,92 | 60,60 | 88,63 | 71,82 | 86,72 |
| Qwen3-VL-8B | MM-Zero | 61,22 | 65,61 | 64,93 | 84,97 | 69,67 | 83,74 | 84,24 | 62,30 | 88,32 | 70,98 | 86,63 |
| Qwen3-VL-8B | CVPD | – | – | – | 86,10 | 71,07 | 84,63 | – | – | – | – | 88,27 |
| Qwen3-VL-8B | VISE | 52,69 | – | – | 85,46 | 70,03 | 84,10 | 85,41 | – | 90,32 | – | – |
| Qwen3-VL-8B | Ours | 63,81 | 67,49 | 68,33 | 89,29 | 72,98 | 86,32 | 85,24 | 62,93 | 90,21 | 74,52 | 91,22 |
| Qwen3.5-9B | Base | 64,11 | 64,50 | 70,87 | 83,51 | 75,56 | 85,36 | 86,12 | 53,80 | 89,28 | 72,13 | 86,16 |
| Qwen3.5-9B | Ours | 67,52 | 66,69 | 74,07 | 88,31 | 78,47 | 88,01 | 86,52 | 57,93 | 90,88 | 75,29 | 91,01 |
| Qwen2.5-VL-7B | Base | 51,78 | 66,57 | 62,33 | 83,08 | 70,07 | 82,90 | 86,40 | 69,00 | 88,16 | 69,51 | 80,17 |
| Qwen2.5-VL-7B | Ours | 54,85 | 68,95 | 65,38 | 87,54 | 73,16 | 85,40 | 86,84 | 72,27 | 89,57 | 72,84 | 84,87 |

Otras cifras reportadas en el artículo: +3,03 puntos de media sobre 11 benchmarks con Qwen3.5-9B (75,58 → 78,61); +2,88 de media con Qwen2.5-VL-7B; +2,60 con Qwen3-VL-8B; los objetivos respaldados por detector superan a los de voto mayoritario en 2,43 puntos; el Proposer con crédito por progreso añade 1,30 puntos sobre uno congelado.

## Requisitos de hardware

- El repositorio pesa 2,0 GB y contiene únicamente el adaptador LoRA; se necesita además el modelo base Qwen3-VL-8B-Instruct (o Qwen3.5-9B) cargado en memoria.
- VRAM estimada (no publicada): como referencia, un VLM de 8-9 mil millones de parámetros en precisión completa ronda 16-18 GB; cuantizado en 8 bits, ~9-10 GB; en 4 bits, ~5-6 GB. Estos valores no están confirmados en la información disponible.
- GPU recomendadas: no disponible de forma explícita. Por tamaño del modelo base, encajan GPUs de 24 GB o superiores (RTX 4090, A100 40/80 GB, H100).
- Consumer GPU: el modelo base cuantizado en 4 bits podría caber en GPUs de 8-12 GB, pero el autor no reporta estas cifras.
- Despliegue: el adaptador se carga con PEFT sobre el modelo base; se recomienda vLLM o TGI para servir el modelo base con adaptadores LoRA; llama.cpp/Ollama requieren cuantización del adaptador como GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MMMU, MMBench, CV-Bench) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen3-VL-8B-Instruct + Ours | 8 B | no disponible | 63,81 / 89,29 / 91,22 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3-VL-8B-Instruct base | 8 B | no disponible | 60,56 / 85,14 / 86,72 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B + Ours | 9 B | no disponible | 67,52 / 88,31 / 91,01 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen2.5-VL-7B + Ours | 7 B | no disponible | 54,85 / 87,54 / 84,87 | Apache 2.0 | Hugging Face (PEFT) |
| MM-Zero sobre Qwen3-VL-8B | 8 B | no disponible | 61,22 / 84,97 / 86,63 | no disponible | artículo |
| CVPD sobre Qwen3-VL-8B | 8 B | no disponible | – / 86,10 / 88,27 | no disponible | artículo |
| VISE sobre Qwen3-VL-8B | 8 B | no disponible | 52,69 / 85,46 / – | no disponible | artículo |

## Limitaciones y advertencias

- El adaptador está entrenado solo en inglés (idioma declarado: en); no se han evaluado capacidades multilingües.
- El entrenamiento usa un detector de objetos congelado como ancla; el sesgo del detector puede filtrarse en las etiquetas del Solver durante el entrenamiento.
- El artículo reporta mejoras medias, pero algunas celdas individuales no superan al base (por ejemplo, ChartQA pasa de 84,92 a 85,24 en Qwen3-VL-8B, margen estrecho).
- Los resultados son promedios de tres semillas tras 8 000 actualizaciones; no se publican intervalos de confianza completos por benchmark.
- Riesgo de alucinación: no evaluado específicamente en la información disponible, aunque POPE y HallusionBench muestran mejoras sobre el base.
- La licencia Apache 2.0 permite uso comercial, pero se hereda la licencia y las restricciones del modelo base Qwen3-VL-8B-Instruct, que conviene revisar.
- El pipeline es image-text-to-text; no se documentan capacidades de audio, vídeo ni tool calling.
- El modo de razonamiento (thinking) se reporta desactivado en los experimentos con Qwen3.5-9B; su efecto con thinking activado no está documentado.
- No es un modelo autónomo: requiere cargar el modelo base, lo que implica ~16 GB o más en precisión completa.

## Enlaces

- Hugging Face: https://huggingface.co/Ritesh-hf/Grounded-Self-Evolving-Curriculum
- arXiv: https://arxiv.org/abs/2612.29446
- Project page: https://mbzuai-oryx.github.io/Grounded-Self-Evolving-Curriculum/
- Repositorio de código: https://github.com/mbzuai-oryx/Grounded-Self-Evolving-Curriculum
- Vídeo explicativo: https://mbzuai-oryx.github.io/Grounded-Self-Evolving-Curriculum/#video
- Licencia (repositorio): https://github.com/mbzuai-oryx/Grounded-Self-Evolving-Curriculum/blob/main/LICENSE
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
