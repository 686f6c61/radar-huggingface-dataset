# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4-GGUF es la version en formato GGUF, cuantizada a NVFP4 y lista para llama.cpp, del modelo Dory2.0-4B desarrollado por NVIDIA. Se trata de un modelo de lenguaje de 4.116.203.024 parametros construido sobre una arquitectura hibrida de Gated Delta Product (GDP) y atencion, con una innovacion central: un bloque de capas compartido que se ejecuta en bucle entre 1 y 4 veces por peticion. Esto permite escalar el computo de inferencia sin aumentar el numero de parametros, ajustando el numero de bucles (K) segun el presupuesto de computo disponible.

El modelo esta pensado para razonamiento general con una huella de memoria reducida y soporta contextos de hasta 256K tokens, con un unico idioma soportado (ingles). Su relevancia actual radica en que un checkpoint de 4B, mediante el bucle de inferencia, alcanza puntuaciones competitivas frente a modelos sustancialmente mayores en tareas de razonamiento y agentes, y ademas reduce el numero de tokens generados porque el computo extra se invierte en razonamiento en espacio latente. NVIDIA lo distribuye con la licencia OpenMDW 1.1, lo que permite uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de Gated Delta Product (GDP) y atencion, con bloque recurrente compartido (looped) |
| Parametros totales | 4.116.203.024 (4B) |
| Parametros activos | no disponible (no es MoE; el computo se escala por numero de bucles K de 1 a 4) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | NVFP4 (formato GGUF); el modelo base tambien se ofrece en BF16 y NVFP4 |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW License Agreement 1.1 (etiqueta Hub: license:other) |
| Formato de pesos | GGUF (para llama.cpp); repuesto de 9,3 GB |
| Fecha de publicacion | 28 de diciembre de 2026 |
| Numero de descargas | 2.069 |
| Likes | 12 |

## Arquitectura y entrenamiento

Dory2.0-4B utiliza una arquitectura hibrida de Gated Delta Product (GDP) y atencion con un diseno looped: un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta K veces (K entre 1 y 4, elegido por peticion) y un bloque de salida de 14 capas, seguido de la cabeza de LM. En cada bucle, la salida del bloque de entrada se reinyecta y el bloque recibe una condicion de bucle que codifica su posicion y el presupuesto de bucles. El entrenamiento emplea Elastic Latent Recurrence, lo que permite que un mismo checkpoint funcione con distintos presupuestos de computo sin reentrenar.

La model card indica que el modelo fue entrenado con los datasets nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3, aunque no se proporcionan el numero de tokens ni la composicion detallada del dataset, ni si hubo RLHF o DPO. Entre las innovaciones destacadas: el soporte de cache KV de ultimo bucle (una unica cache por capa de atencion recurrente, manteniendo la memoria de atencion constante independientemente de K), decodificacion autoespeculativa (el mismo checkpoint propone tokens con 1 bucle y los verifica con un numero mayor de bucles) y un ajuste de K por peticion para equilibrar precision y coste.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Razonamiento matematico y de competicion (evaluado en AIME25, AIME26, IMO-AnswerBench).
- Ingenieria de software: evaluado en SWE-bench Verified.
- Tareas de agentes y uso de herramientas: evaluado en tau3-Banking (conversacional y con multiples pasos).
- Razonamiento de contexto largo: evaluado en AA-LCR con hasta 256K tokens de ventana.
- Escalado de computo por peticion mediante el numero de bucles (K de 1 a 4).
- Razonamiento en espacio latente, que reduce el numero de tokens generados para resolver una tarea.
- Decodificacion autoespeculativa sin modelo borrador separado.
- Multilingue: no disponible (solo ingles).
- Vision y audio: no disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas tipo AIME o IMO elevando K a 3 o 4 para invertir mas computo por token, con puntuaciones que suben de 74,8 a 94,6 en AIME25 segun la model card.
- Agentes de banca y atencion al cliente: evaluado en tau3-Banking, el modelo puede gestionar conversaciones multi-turno con llamadas a herramientas y seguimiento de estado, aprovechando la ventana de 256K tokens para historicos largos.
- Automatizacion de tareas de desarrollo: evaluado en SWE-bench Verified (de 47,1 a 65,5 segun K), puede integrarse en pipelines de resolucion de issues o asistencia de codigo con tool calling.
- Procesamiento de documentos largos: con 256K tokens de contexto, sirve para analisis y resumen de documentos extensos en ingles, como contratos o informes tecnicos.
- Inferencia en hardware de consumo: al estar cuantizado a NVFP4 en GGUF, permite ejecutar el modelo en GPU consumer y CPU mediante llama.cpp, ideal para prototipado local.
- Despliegue con presupuesto de computo variable: en produccion, se puede fijar K=1 para cargas de baja latencia y subir a K=2-4 para peticiones que requieran mayor precision, sin cambiar de modelo.
- Servicios de razonamiento con coste por tarea optimizado: la model card indica que con K=2 se reduce el coste por tarea resuelta en la mayoria de benchmarks frente a K=1, gracias a salidas mas cortas y mayor tasa de exito.

## Benchmarks y rendimiento

La model card incluye datos parciales; los resultados completos se presentan en una imagen y en una tabla desplegable que no esta disponible en la informacion proporcionada. Los datos concretos citados en el texto de la model card son:

| Benchmark | Dory2.0-4B (K=1) | Dory2.0-4B (K=4) |
|---|---|---|
| AIME25 | 74,8 | 94,6 |
| SWE-bench Verified | 47,1 | 65,5 |

La model card afirma que, con cuatro bucles, Dory2.0-4B obtiene la puntuacion mas alta entre los modelos comparados en tau3-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, frente a Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B. Las cifras comparativas detalladas por modelo no estan disponibles en el material extraido.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repo GGUF ocupa 9,3 GB; el modelo completo tiene 4.116.203.024 parametros, lo que orienta sobre el orden de magnitud de memoria necesaria, pero no hay cifras oficiales de VRAM por cuantizacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible de forma explicita; al distribuirse en GGUF para llama.cpp y a 4B de parametros, es compatible con el ecosistema llama.cpp, pero no se especifican modelos de GPU concretos.
- Opciones de despliegue: llama.cpp (biblioteca declarada en el Hub) y cualquier runtime compatible con GGUF; el tag endpoints_compatible indica compatibilidad con endpoints de inferencia del Hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La model card compara Dory2.0-4B con los siguientes modelos en sus evaluaciones:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dory2.0-4B (K=1 a 4) | 4B | 256K tokens | OpenMDW 1.1 | BF16, NVFP4 y GGUF en Hugging Face |
| Qwen3.5 4B | 4B | no disponible | no disponible | no disponible |
| Qwen3.5 9B | 9B | no disponible | no disponible | no disponible |
| Gemma4 12B | 12B | no disponible | no disponible | no disponible |
| Gemma4 26B-A4B | 26B (MoE, A4B) | no disponible | no disponible | no disponible |
| Qwen3.6 35B-A3B | 35B (MoE, A3B) | no disponible | no disponible | no disponible |

Segun la model card, Dory2.0-4B con K=4 supera a todos ellos en tau3-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR. Los datos completos por benchmark y las especificaciones de los modelos comparados no estan disponibles en la informacion extraida.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- El contexto de 256K tokens no garantiza buen rendimiento en todas las tareas de contexto largo; la model card solo cita AA-LCR como evaluacion al respecto.
- El modelo base y sus variantes estan sujetos a OpenMDW 1.1: es necesario revisar los terminos de la licencia antes de un uso comercial, aunque la model card indica que esta listo para uso comercial o no comercial.
- El aumento de K eleva el computo por token; en produccion debe ajustarse al presupuesto y a la latencia objetivo.
- No se detallan los sesgos del modelo ni si hubo mitigaciones especificas.
- No hay informacion sobre las fechas de corte de los datos de pre-entrenamiento y post-entrenamiento (marcadas como TODO en la model card).
- Los resultados de benchmarks completos no estan disponibles en la informacion extraida; hay que consultar la model card original para el detalle.
- La variante GGUF NVFP4 puede introducir degradacion de precision frente a BF16; no se proporcionan comparativas numericas de calidad por formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4-GGUF
- Modelo base NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Informe tecnico: https://arxiv.org/abs/2612.47240
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/dory2.0/
- Pagina de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Dataset de post-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Datasets de pre-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
