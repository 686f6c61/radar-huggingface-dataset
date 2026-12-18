# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una cuantizacion GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario Xylolabs (modificado originalmente por hletrd) para su uso con llama.cpp. El modelo base, desarrollado por DeepSeek AI, es una version mejorada de la familia DeepSeek-V4.1-Flash que segun la model card alcanza un rendimiento global comparable al de modelos open source varias veces mayores, aunque por detras de los principales modelos propietarios. La variante aqui distribuida aplica una tecnica de "abliteration" (ortogonalizacion direccional) para eliminar los mecanismos de rechazo del modelo original.

El modelo tiene 748.494.643.824 parametros (unos 748,5 mil millones) segun los metadatos del Hub, un repositorio de 1998,2 GB y soporte multimodal image-text-to-text. Se distribuye bajo licencia MIT y esta pensado para despliegue local con llama.cpp, incluyendo cuantizaciones de baja precision (IQ2_XXS, IQ2_S, IQ3_M) y MXFP4_MOE, junto con un mmproj para vision y un draft DSpark para decodificacion especulativa. La relevancia actual reside en que permite ejecutar un modelo de escala muy grande en entornos con memoria limitada, a costa de una perdida de precision medible en KL divergence.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); detalles completos no disponibles en la informacion proporcionada |
| Parametros totales | 748.494.643.824 (748,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_S, IQ3_M, MXFP4_MOE; mmproj en BF16/Q8_0; draft DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card del modelo base indica que DeepSeek-V4.1-Flash-1214 es una version mejorada de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, que corrige limitaciones de versiones anteriores. Los metadatos y la propia tarjeta confirman que se trata de una arquitectura MoE: la cuantizacion MXFP4_MOE y la mencion a "shared expert down-projection" y "routed expert down-projections" en el proceso de abliteration asi lo indican. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La modificacion "Uncensored" aplica ortogonalizacion direccional sobre las capas L8 a L39 (rango 10, 12352 tensores en la proyeccion de salida de atencion, down-projection del experto compartido y down-projections de expertos enrutados), dejando intactos los embeddings, el codificador de vision, las capas MTP y las tablas Engram. Segun la tabla de la model card, esto reduce HarmBench del 85,5% al 0,5% y el porcentaje de "think" del 100% al 0%, con un Mean KL de 0,0384 y una puntuacion de sanity de 5/5. La cuantizacion incluye un draft DSpark Q8_0 para decodificacion especulativa (`--spec-type draft-dspark`) y matrices de importancia (`imatrix`).

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (pipeline declarado en el Hub).
- Razonamiento de largo horizonte y tareas de agente, segun los benchmarks de la model card (Terminal-Bench, OSWorld, SWE-sweep).
- Generacion y resolucion de codigo en entornos de agente (evaluado con el harness de Claude Code).
- Matematicas de nivel investigacion (THU-ResearchMath, benchmark privado de la Universidad de Tsinghua).
- Llamada paralela a herramientas: la model card indica que el uso de parallel tool calling reduce las rondas de llamadas y el tiempo de espera en tareas de agente.
- Modo de razonamiento con etiquetas think (la model card reporta porcentajes de "Think" en la evaluacion de abliteration).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: soportada mediante el archivo mmproj BF16/Q8_0 incluido en el repositorio.

## Casos de uso

- Agentes de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y entornos de agente (Terminal-Bench 4.1: 61,1; SWE-sweep: 13,1) para resolver tareas de edicion y ejecucion de comandos, con llamada paralela a herramientas que reduce el tiempo total de tarea.
- Automatizacion de escritorio y navegacion: con OSWorld V2.1 de 83,3, es adecuado para agentes que operan interfaces graficas y flujos multi-paso.
- Analisis de documentos e imagenes: el soporte image-text-to-text permite procesar capturas, diagramas o documentos escaneados junto con texto en un mismo contexto.
- Razonamiento matematico asistido: THU-ResearchMath de 65,7 lo hace util para asistencia en problemas de nivel avanzado, siempre que se valide la salida.
- Despliegue local en entornos con memoria limitada: las cuantizaciones IQ2_XXS (213,51 GB) e IQ2_S (234,06 GB) permiten ejecutar el modelo en configuraciones donde no cabe la version completa, aceptando un Mean KL mayor (0,242896 y 0,195297 respectivamente).
- Generacion de texto sin filtros de rechazo: la abliteration reduce el rechazo a 0/20 en las pruebas de la model card, util para investigacion sobre seguridad, red teaming y evaluacion de sesgos, no para atencion al cliente regulada.
- Servidor de inferencia compatible con endpoints: el tag `endpoints_compatible` y el uso de llama-server facilitan su exposicion como API interna.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 segun la model card (evaluacion con harness de Claude Code para los benchmarks de codigo):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Abliteration (model card del autor de la cuantizacion):

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

Precision de cuantizaciones frente a BF16/MXFP4 (WikiText-2 80x512, chat 40x512, held-out 40x512):

| Cuantizacion | Tamano | BPW | Mean KL | Wiki / Chat / Held KL | Answers | Refusal |
|---|---:|---:|---:|---|---:|---:|
| IQ2_XXS | 213,51 GB | 2,28 | 0,242896 | 0,3830 / 0,1509 / 0,1948 | 6/7 | 0/20 |
| IQ2_S | 234,06 GB | 2,50 | 0,195297 | 0,3214 / 0,1166 / 0,1479 | 6/7 | 0/20 |
| IQ3_M | 369,33 GB | 3,94 | 0,034610 | 0,0530 / 0,0234 / 0,0275 | 7/7 | 0/20 |
| MXFP4_MOE | 432,94 GB | 4,62 | 0,007306 | 0,0104 / 0,0049 / 0,0066 | 7/7 | 0/20 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano de cada cuantizacion da una cota inferior. IQ2_XXS ocupa 213,51 GB, IQ2_S 234,06 GB, IQ3_M 369,33 GB y MXFP4_MOE 432,94 GB, a los que hay que sumar el mmproj y el draft DSpark.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, ninguna cuantizacion cabe en una GPU de consumo individual; se requiere un nodo multi-GPU de clase servidor.
- No cabe en GPU de consumo (RTX 4090, etc.) en ninguna de las cuantizaciones publicadas.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con `--mmproj`, `-md` para el draft DSpark, `--spec-type draft-dspark`, `-ngl 99`, `-fa on`, `--load-mode mmap`, `--lazy-mode on`, `--jinja` y `-c 16384` segun el ejemplo de la model card.
- Latencia y throughput: no disponibles; la model card menciona mejoras en la frontera Pareto de rendimiento frente a tiempo de reloj en DeepSWE v1.1 y Terminal-Bench 4.1, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (esta ficha) | 748,5 mil millones | no disponible | Terminal-Bench 4.1: 61,1; OSWorld V2.1: 83,3 | MIT | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Terminal-Bench 4.1: 39,2; OSWorld V2.1: 74,9 | no disponible | Hugging Face (deepseek-ai) |
| Minimax M4 | no disponible | no disponible | Terminal-Bench 4.1: 56,6; OSWorld V2.1: 80,0 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | Terminal-Bench 4.1: 68,2; OSWorld V2.1: 79,6 | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteration elimina practicamente el rechazo (HarmBench 0,5%, XSTest safe 0,0%, Alpaca safe 0,5%), lo que implica que el modelo no aplicara salvaguardas en produccion; no es apto para aplicaciones orientadas al publico sin filtros externos.
- La cuantizacion introduce degradacion medible: Mean KL de 0,242896 en IQ2_XXS y 0,195297 en IQ2_S frente a 0,007306 en MXFP4_MOE. Las variantes por debajo de 4,5 bpw estan destinadas a entornos con memoria limitada y pierden precision.
- Riesgo de alucinacion: no se han publicado metricas especificas de fidelidad factual en la informacion disponible.
- Sesgos conocidos: no disponibles; la eliminacion de rechazo puede aumentar la probabilidad de respuestas daninas o sesgadas.
- Idiomas soportados: no disponible, lo que impide garantizar calidad multilingue.
- Longitud de contexto: no disponible; el ejemplo de ejecucion usa 16384 tokens, pero no se confirma cual es el maximo del modelo.
- Restricciones de licencia: MIT permite uso comercial, pero la model card no detalla obligaciones adicionales del modelo base; conviene revisar el archivo NOTICE del repositorio.
- Requisitos de hardware muy elevados: incluso la cuantizacion mas pequena ocupa 213,51 GB, lo que exige infraestructura multi-GPU.
- El repositorio ocupa 1998,2 GB, lo que complica la descarga y el almacenamiento.
- El archivo `encoding/README.md` referenciado en la model card no esta incluido en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
- Archivo LICENSE del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/LICENSE
