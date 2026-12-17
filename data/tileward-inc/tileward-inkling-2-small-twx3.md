# Tileward-Inc/Tileward-Inkling-2-Small-TWX3

## Resumen

Tileward-Inkling-2-Small-TWX3 es una version cuantizada y comprimida del modelo Inkling 2 Small de Thinking Machines, publicada en el repositorio de Tileward-Inc en Hugging Face. Se trata de una compresion al formato propietario TWX3 que reduce el peso en disco del modelo original en un 31 % (factor 1.4x) respecto a la publicacion NVFP4 de Thinking Machines, pasando de 390,1 GB a 270,8 GB, y de un 56 % respecto a la release MXFP8 de 619,4 GB.

La ficha declara que el modelo mantiene un rendimiento de 90,4 en MMLU (5-shot), a menos de un punto del 90,9 del original en NVFP4, y que mejora otras metricas como la tasa de hechos inventados al redactar documentos (0,8 % frente a 1,5 %) y la precision en llamadas a herramientas (600 de 600 frente a 599 en esfuerzo alto de razonamiento). El principal atractivo es la eficiencia de memoria: sobre ocho RTX PRO 6000, cada tarjeta carga 32,5 GiB en lugar de 46,3 GiB, lo que permite una cache de 1.769.094 tokens frente a 1.237.961 del original.

Es relevante ahora porque los modelos de contexto muy largo (el autor reporta recuperacion de hechos ocultos hasta 1.040.000 tokens) tienen un cuello de botella claro en memoria de KV cache, y una compresion que libera un 30 % de VRAM por tarjeta amplia de forma directa la ventana de conversacion efectiva en despliegues multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como cifra oficial; el autor reporta recuperacion de hechos hasta 1.040.000 tokens |
| Tipos de cuantizacion | TWX3 (formato propietario de Tileward); el modelo base se publica en NVFP4 y MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos no publicados en Hugging Face; disponibles bajo peticion) |

Otros datos de despliegue declarados: 270,8 GB en disco; 32,5 GiB cargados por tarjeta sobre ocho RTX PRO 6000; 46,3 GiB por tarjeta para el original NVFP4 en la misma configuracion.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Inkling 2 Small en los datos proporcionados: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de parametros, capas o cabezas de atencion. Tampoco se detalla el corpus de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF, DPO o ajuste por preferencias.

Lo que si documenta el autor es el proceso de compresion: Tileward toma la release NVFP4 de Thinking Machines (el formato en el que el modelo fue entrenado, segun la model card) y la recompone en su formato TWX3, logrando una reduccion del 31 % en peso en disco con una perdida de 0,5 puntos en MMLU 5-shot (90,9 a 90,4). La model card reporta tambien una concordancia de siguiente palabra con el original del 91,2 % para TWX3, frente al 95,1 % de la release MXFP8, lo que indica que la compresion introduce divergencias de generacion medibles aunque acotadas.

## Capacidades

- Generacion de texto autoregresiva, con modo de razonamiento de esfuerzo bajo y alto (la model card reporta resultados separados para "low / high thinking effort").
- Llamadas a herramientas (tool calling): el autor reporta 600 aciertos de 600 en esfuerzo bajo y alto, frente a 599 de 600 en esfuerzo alto del original NVFP4.
- Recuperacion de informacion en contextos muy largos: 80 de 80 hechos ocultos recuperados hasta 1.040.000 tokens.
- Redaccion de documentos con baja tasa de hechos inventados: 0,8 % declarado, frente a 1,5 % del original NVFP4 y 1,4 % de la release MXFP8.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible; la pipeline declarada es text-generation.

## Casos de uso

- Analisis de corpus extensos con recuperacion de hechos: el modelo declara recuperar 80 de 80 hechos ocultos hasta 1.040.000 tokens, por lo que encaja en tareas de preguntas y respuestas sobre documentacion legal, expedientes o repositorios completos donde el contexto supera con holgura el millon de tokens.
- Agentes con uso intensivo de herramientas: con 600 de 600 llamadas correctas en ambos niveles de esfuerzo de razonamiento, es adecuado para orquestadores que encadenan busquedas, consultas a API y ejecucion de codigo en varios pasos.
- Generacion de informes y resumenes documentales: la tasa declarada de hechos inventados del 0,8 % lo hace preferible al original NVFP4 (1,5 %) en tareas donde la fidelidad factual es critica, como actas, informes tecnicos o fichas de producto.
- Despliegue multi-GPU con ventana de contexto maxima: sobre ocho RTX PRO 6000 la cache admite 1.769.094 tokens frente a 1.237.961 del original, un 43 % mas, lo que permite servir conversaciones mas largas o mas usuarios concurrentes con el mismo hardware.
- Sustitucion directa de la release NVFP4 en infraestructura existente: al ocupar 32,5 GiB por tarjeta en lugar de 46,3 GiB, libera aproximadamente 13,8 GiB por GPU que pueden reasignarse a cache KV, a un modelo auxiliar o a mayor batch.
- Evaluacion comparativa de tecnicas de cuantizacion: util para equipos de investigacion que quieran medir el impacto de formatos de 4 bits en tareas de razonamiento y tool calling frente a las releases NVFP4 y MXFP8 del mismo modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados; fuente: Tileward research R-021):

| Metrica | Inkling 2 Small MXFP8 | Inkling 2 Small NVFP4 | Tileward TWX3 |
|---|---|---|---|
| MMLU (5-shot), accuracy | no reportado | 90,9 | 90,4 |
| Hechos inventados al redactar un documento (menor es mejor) | 1,4 % | 1,5 % | 0,8 % |
| Llamadas a herramientas correctas de 600 (esfuerzo bajo / alto) | 600 / 599 | 600 / 599 | 600 / 600 |
| Hechos ocultos recuperados hasta 1.040.000 tokens, de 80 | 80 | 80 | 80 |
| Concordancia de siguiente palabra con el original | 95,1 % | referencia | 91,2 % |
| Peso en disco | 619,4 GB | 390,1 GB | 270,8 GB |
| Cargado por tarjeta en 8x RTX PRO 6000 (90 % para el servidor) | no reportado | 46,3 GiB | 32,5 GiB |
| Tokens que admite la cache en 8x RTX PRO 6000 | no reportado | 1.237.961 | 1.769.094 |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware

- Peso en disco: 270,8 GB para el conjunto de pesos en formato TWX3.
- VRAM en inferencia: 32,5 GiB por tarjeta en una configuracion de ocho RTX PRO 6000 con el 90 % de cada GPU asignado al servidor; el total del modelo distribuido ronda los 260 GiB.
- GPU recomendadas: ocho RTX PRO 6000 (Blackwell, 96 GB) segun la model card; el autor menciona tambien ocho B300 para las pruebas comparativas.
- Cabe en GPU de consumo: no. Con 270,8 GB de pesos, ni siquiera un unico RTX 4090 (24 GB) ni una configuracion de dos RTX 4090 (48 GB) pueden alojar el modelo; se requiere un nodo multi-GPU de centro de datos.
- Opciones de despliegue: no disponibles. La model card no menciona vLLM, llama.cpp, Ollama, TGI ni ningun runtime concreto, y el formato TWX3 es propietario de Tileward, por lo que el soporte depende del proveedor.
- Latencia y throughput: no disponibles. Solo se publican cifras de capacidad de cache (1.769.094 tokens) y de memoria, no de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tileward-Inkling-2-Small-TWX3 | no disponible | hasta 1.040.000 tokens (recuperacion reportada) | 90,4 | Apache 2.0 | pesos no publicados; bajo peticion |
| Inkling 2 Small, NVFP4 (Thinking Machines) | no disponible | no disponible | 90,9 | Apache 2.0 | publico en Hugging Face |
| Inkling 2 Small, MXFP8 (Thinking Machines) | no disponible | no disponible | no reportado | Apache 2.0 | publico en Hugging Face |

La comparativa con modelos de otros fabricantes de tamano o tarea equivalente no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no se publican en Hugging Face: el acceso es bajo peticion mediante reserva de una llamada con un ingeniero de Tileward, lo que impide descarga directa, auditoria del checkpoint y uso en pipelines automatizados.
- El formato TWX3 es propietario y no se documenta compatibilidad con runtimes abiertos (vLLM, llama.cpp, TGI); el despliegue queda ligado al soporte del proveedor.
- La concordancia de siguiente palabra con el original baja al 91,2 % (frente al 95,1 % de la release MXFP8), lo que anticipa divergencias de generacion en tareas sensibles a la formulacion exacta.
- El resultado de MMLU (90,4) esta marcado como no verificado en el model-index y proviene de un informe del propio autor (Tileward research R-021), sin replicacion independiente.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad, por lo que no puede descartarse sesgo heredado del modelo base.
- Riesgo de alucinacion: aunque el autor reporta un 0,8 % de hechos inventados en redaccion documental, no se aportan datos sobre alucinacion en razonamiento abierto, codigo o matematicas.
- Idiomas soportados no disponibles: no puede asumirse un rendimiento multilingue equivalente al del modelo base sin evaluacion propia.
- La licencia Apache 2.0 del modelo base cubre los pesos originales, pero las condiciones de uso comercial del formato comprimido TWX3 no se detallan en la model card y conviene confirmarlas con el proveedor antes de un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Inkling-2-Small-TWX3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Investigacion (R-021): https://tileward.com/research/a-smaller-inkling-2-small/
- Biblioteca de modelos de Tileward: https://tileward.com/model-library/#model-inkling2smalltwx3
- Todas las investigaciones de Tileward: https://tileward.com/research/
- Sitio de Tileward: https://tileward.com
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Solicitud de acceso (reserva de llamada): https://calendar.app.google/hg2DzFTxKJgwFWm19
