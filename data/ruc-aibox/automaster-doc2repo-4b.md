# RUC-AIBOX/AutoMaster-doc2repo-4b

## Resumen

AutoMaster-doc2repo-4b es un ajuste fino de Qwen3.5-4B desarrollado por RUC-AIBOX (grupo de investigacion de la Renmin University of China) especializado en una tarea concreta de ingenieria del software: construir repositorios de codigo completos a partir de su documentacion tecnica. El modelo se entrena con Skill-Guided Fine-Tuning (Skill-FT), una metodologia descrita en el paper AutoMaster (arXiv:2611.26510) en la que un agente profesor analiza trayectorias de resolucion, sintetiza "habilidades" en lenguaje natural y selecciona demostraciones de mayor calidad para entrenar al estudiante.

El checkpoint es el resultado de un SFT de parametros completos sobre 512 trayectorias de entrenamiento durante tres epocas, partiendo del modelo base Qwen3.5-4B. Con 4.539 millones de parametros totales, se posiciona como una alternativa ligera frente a modelos generalistas mas grandes para tareas de generacion de codigo guiada por documentacion, con un rendimiento en el benchmark Doc2Repo de 33,72 % de tasa de exito medio, frente al 21,39 % del modelo base y al 32,30 % de un SFT convencional.

La relevancia actual del modelo radica en su enfoque de post-entrenamiento autonomo: demuestra que un modelo de 4B puede mejorar sustancialmente en una tarea de agente compleja (uso de herramientas, edicion de ficheros, verificación) sin necesidad de un profesor externo mas capaz, usando el mismo modelo como profesor y como estudiante. El checkpoint se distribuye con pesos completos en safetensors y esta pensado para ejecutarse con el framework de inferencia AweAgent del propio proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), con soporte de entrada image-text-to-text |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos completos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (segun el campo `language: en` de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Framework de inferencia | AweAgent (repositorio del proyecto) |
| Tamano del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer denso de aproximadamente 4.500 millones de parametros con capacidad multimodal de entrada (image-text-to-text segun los tags del repositorio). El ajuste se realiza mediante SFT de parametros completos sobre 512 trayectorias generadas por un profesor guiado por habilidades, con tres epocas de entrenamiento por ejecucion. Las instrucciones de habilidad permanecen en el contexto de entrenamiento, pero no se incluyen en la evaluacion del estudiante.

La innovacion principal es el bucle doble de Skill-FT: un bucle interno en el que un agente LLM analiza trayectorias, disena y prueba habilidades en lenguaje natural y cura las demostraciones del profesor; y un bucle externo en el que se ajusta al estudiante y se usa la retroalimentacion de evaluacion para guiar la siguiente ronda. El paper compara contra un SFT convencional que usa el mismo profesor, pool de tareas, tamano de conjunto de entrenamiento y receta de SFT, pero con trayectorias exitosas no guiadas, lo que aísla el efecto de la seleccion y sintesis de habilidades. No se detalla en la informacion disponible la composicion exacta del dataset, el numero total de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO posteriores.

## Capacidades

- Generacion de codigo orientada a la construccion de repositorios completos a partir de documentacion tecnica (tarea Doc2Repo).
- Uso de herramientas (tool calling) y ejecucion de comandos en un entorno de agente, segun el framework AweAgent.
- Razonamiento multi-paso y planificacion de tareas de ingenieria del software que requieren multiples iteraciones de edicion y verificacion.
- Edicion de ficheros y creacion de estructura de proyecto (no solo generacion de fragmentos aislados).
- Capacidad de entrada multimodal image-text-to-text heredada del modelo base Qwen3.5-4B (no se detalla su uso especifico en la tarea Doc2Repo).
- Soporte de conversacion multi-turno (tag `conversational`).
- Idiomas: ingles (unico idioma declarado en la model card).

## Casos de uso

- Generacion automatica de repositorios a partir de documentacion: el modelo recibe especificaciones tecnicas y produce la estructura de ficheros, codigo y configuracion necesarios para materializar el proyecto, que es exactamente la tarea para la que fue entrenado en el benchmark Doc2Repo.
- Integracion en pipelines de CI/CD como agente de scaffolding: dado un README o una especificacion, el modelo puede generar el esqueleto inicial de un repositorio que luego pasa por revision humana y tests automatizados.
- Migracion de documentacion a codigo en proyectos legacy: convertir guias de usuario o manuales de API en ejemplos funcionales y suites de prueba ejecutables.
- Agente de mantenimiento de repositorios: con soporte de tool calling, puede inspeccionar ficheros, ejecutar comandos y verificar resultados dentro de un sandbox, lo que permite tareas de correccion y actualizacion guiadas por la documentacion del proyecto.
- Prototipado rapido de librerias y SDKs: a partir de la documentacion de una API, el modelo genera el codigo cliente y los ejemplos de uso, reduciendo el tiempo de arranque de nuevos proyectos.
- Evaluacion comparativa de metodologias de post-entrenamiento: como checkpoint publico con receta documentada (512 trayectorias, 3 epocas, Skill-FT frente a Vanilla SFT), sirve como referencia reproducible para investigadores que estudian fine-tuning de agentes.
- Generacion de tests a partir de documentacion: el modelo puede derivar casos de prueba a partir de los ejemplos y contratos descritos en la documentacion, integrándose en flujos de verificacion automatizada.

## Benchmarks y rendimiento

Resultados en el benchmark Doc2Repo (media de tres ejecuciones por checkpoint, sin prompts de habilidad generados):

| Modelo | Tasa de exito media en test (%) |
|---|---:|
| Qwen3.5-4B (base) | 21,39 ± 2,61 |
| Qwen3.5-4B + Vanilla SFT | 32,30 ± 4,00 |
| AutoMaster-doc2repo-4b | 33,72 ± 3,58 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 16-24 GB de VRAM.
- Cuantizacion a 8 bits: alrededor de 5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, aunque el repositorio no distribuye variantes cuantizadas oficiales.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue con concurrencia y contexto largo; RTX 4090 (24 GB) o L40S para inferencia en bf16 de una sola instancia.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16 (RTX 4080/4090, RTX 3090); en 8 GB solo mediante cuantizacion no oficial.
- Opciones de despliegue: el proyecto proporciona `serve_qwen35.sh` para servir con un backend compatible con Qwen3.5 (segun la model card) y el cliente AweAgent para ejecutar el benchmark. No se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Doc2Repo (test pass rate) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| AutoMaster-doc2repo-4b | 4,54 B | no disponible | 33,72 % | no disponible | Hugging Face (RUC-AIBOX) |
| Qwen3.5-4B (base) | ~4 B | no disponible | 21,39 % | no disponible | Hugging Face (Qwen) |
| Qwen3.5-4B + Vanilla SFT | ~4 B | no disponible | 32,30 % | no disponible | no distribuido publicamente |
| AutoMaster-doc2repo-9b | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face (RUC-AIBOX) |

La variante de 9B del mismo proyecto (AutoMaster-doc2repo-9b) es la alternativa natural dentro de la familia, pero no se han proporcionado sus resultados numericos. No se dispone de datos de benchmarks de otros modelos comparables en la informacion suministrada.

## Limitaciones y advertencias

- El modelo esta especializado en la tarea Doc2Repo; su rendimiento en tareas generales de codigo o conversacion no se ha evaluado y puede degradarse respecto al modelo base.
- Solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: al generar repositorios a partir de documentacion, puede inventar APIs, dependencias o comportamientos no especificados, especialmente si la documentacion es ambigua o incompleta.
- El entrenamiento se basa en 512 trayectorias, un volumen reducido que puede limitar la generalizacion a dominios o lenguajes de programacion no representados.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base Qwen3.5-4B y la del checkpoint antes de desplegarlo en produccion.
- Requiere un backend compatible con Qwen3.5 y el framework AweAgent para reproducir la evaluacion; no se documentan integraciones con stacks de inferencia estandar.
- Los resultados del benchmark tienen una desviacion estandar de ±3,58 puntos porcentuales sobre tres ejecuciones, por lo que la ventaja frente al SFT convencional (1,42 puntos) es modesta y debe interpretarse con cautela.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RUC-AIBOX/AutoMaster-doc2repo-4b
- Paper (arXiv): https://arxiv.org/abs/2611.26510
- Version HTML del paper: https://arxiv.org/html/2611.26510v1
- Pagina del proyecto: https://aweai-team.github.io/AutoMaster/
- Repositorio de codigo: https://github.com/RUCAIBox/AutoMaster
- Guia de inferencia: https://github.com/RUCAIBox/AutoMaster/tree/main/recipes/inference
- README de inferencia: https://github.com/RUCAIBox/AutoMaster/blob/main/recipes/inference/README.md
- Coleccion AutoMaster en Hugging Face: https://huggingface.co/collections/RUC-AIBOX/automaster
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variantes relacionadas: https://huggingface.co/RUC-AIBOX/AutoMaster-bc-4b, https://huggingface.co/RUC-AIBOX/AutoMaster-bc-9b, https://huggingface.co/RUC-AIBOX/AutoMaster-doc2repo-9b, https://huggingface.co/RUC-AIBOX/AutoMaster-tb21-4b, https://huggingface.co/RUC-AIBOX/AutoMaster-tb21-9b
