# nokeepai/Inkling-2-Mini-Prime-GGUF

## Resumen

Inkling-2-Mini-Prime-GGUF es la distribucion en formato GGUF del modelo Inkling-2-Mini-Prime v1.1, un modelo multimodal de tipo image-text-to-text desarrollado por nokeepai como reemplazo directo (drop-in replacement) de Inkling 2 Mini, el modelo de razonamiento abierto de Thinking Machines Lab. El modelo base tiene 26.070.385.152 parametros (aproximadamente 26,1 mil millones) y emplea una arquitectura de mezcla de expertos (MoE), segun se indica en la model card.

La propuesta de Prime es corregir el exceso de "pensamiento" del modelo original: piensa menos y de forma mas decisiva, y en tareas de depuracion multi-paso escribe codigo en lugar de limitarse a describirlo. El cambio respecto al modelo original consiste en un paso adicional de entrenamiento llamado Prime add-on, un adaptador LoRA entrenado unicamente con tareas inofensivas. La version v1.1 se centra en reducir los bucles de razonamiento (repeticion de fragmentos de pensamiento o de llamadas a herramientas con los mismos argumentos), que en v1.0 aparecian en el 1,6 % de los prompts y en v1.1 bajan al 0,8 %.

El repositorio ofrece cuantizaciones desde BF16 (52,23 GB) hasta IQ2_M (11,16 GB), lo que permite ejecutar el modelo en equipos de consumo con 12-24 GB de VRAM mediante llama.cpp, LM Studio u Ollama. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); detalles de capas y configuracion no disponibles |
| Parametros totales | 26.070.385.152 (aproximadamente 26,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3_M, IQ2_M; proyector de vision en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision en archivos mmproj GGUF |
| Pipeline | image-text-to-text (multimodal texto e imagen) |
| Tamano del repositorio | 499,1 GB |
| Modelo base | nokeepai/Inkling-2-Mini-Prime (cuantizado) |

## Arquitectura y entrenamiento

Inkling-2-Mini-Prime es un modelo de mezcla de expertos (MoE): solo una parte de los parametros se activa para cada token, lo que permite que llama.cpp mantenga algunos expertos en RAM del sistema mediante la opcion `--n-cpu-moe N` cuando el modelo no cabe integro en la VRAM. El modelo procesa texto e imagenes; las imagenes pasan por un proyector de vision independiente (archivos `mmproj`) que las convierte en una representacion legible por el modelo de lenguaje. El Prime add-on no modifico ese proyector, por lo que los archivos mmproj son los del modelo original.

El entrenamiento del modelo base corresponde a Thinking Machines Lab (Inkling 2 Mini), del que no se dispone en la informacion proporcionada del numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Sobre ese base, nokeepai aplico el Prime add-on: un conjunto pequeno de cambios de pesos en forma de adaptador LoRA entrenado solo con tareas inofensivas. Para v1.1 el adaptador se entreno 20 pasos adicionales especificamente sobre casos de bucles. La medicion de bucles se hizo sobre prompts retenidos no usados en entrenamiento, a temperatura recomendada de 0,6, con los pesos en precision completa: 1,6 % [0,8; 2,9] en v1.0 frente a 0,8 % [0,3; 1,8] en v1.1, con diferencia emparejada de -0,8 puntos [-1,9; +0,2]. No se detalla en la informacion disponible si el modelo base emplea decodificacion especulativa, atencion lineal u otras innovaciones.

## Capacidades

- Generacion de texto y razonamiento con modo de "pensamiento" privado antes de responder, mediante etiquetas think.
- Entrada multimodal: acepta texto e imagenes (pipeline image-text-to-text) a traves del proyector de vision mmproj.
- Razonamiento multi-paso orientado a agentes y conversaciones multi-turno.
- En depuracion multi-paso, el modelo escribe codigo en lugar de limitarse a explicarlo.
- Llamada a herramientas (tool calling) en sesiones de agente largas, con correccion especifica en v1.1 para evitar llamadas repetidas con los mismos argumentos.
- Pensamiento mas corto y decisivo que Inkling 2 Mini original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- El modelo no es "uncensored": rechaza peticiones aproximadamente con la misma frecuencia que el original, y v1.1 es ligeramente mas cauto que v1.0 en solicitudes sensibles.

## Casos de uso

- Agentes autonomos multi-turno: el modelo esta disenado para sesiones de agente largas; la reduccion de bucles de v1.1 (de 1,6 % a 0,8 % en prompts retenidos) disminuye el riesgo de que el agente repita la misma llamada a herramienta con los mismos argumentos hasta agotar el contexto.
- Depuracion de codigo asistida: en tareas de depuracion multi-paso, Prime escribe codigo correctivo en lugar de solo comentar el problema, lo que permite integrarlo en flujos donde se espera una propuesta de parche ejecutable.
- Asistente local de escritorio con vision: al ejecutarse en GGUF con llama.cpp, LM Studio u Ollama y disponer de proyector mmproj, puede analizar capturas de pantalla o imagenes junto a texto en un portatil con 16-24 GB de VRAM usando Q4_K_M (17,78 GB).
- Asistente de razonamiento con latencia reducida: al pensar menos que el modelo original, es adecuado para aplicaciones interactivas donde el tiempo de espera del modo de pensamiento resulta molesto.
- Despliegue en entornos sin GPU de gran capacidad: las cuantizaciones IQ3_M (13,26 GB) e IQ2_M (11,16 GB) permiten ejecutar el modelo en GPUs de 12-16 GB o menos, con perdida de calidad asumida.
- Servidor de inferencia compatible con OpenAI: el repositorio esta marcado como endpoints_compatible y puede servirse con `llama-server`, lo que facilita sustituir un endpoint de chat existente por el modelo local.
- Procesamiento de documentos con imagenes: la combinacion de entrada image-text-to-text permite tareas de extraccion y resumen sobre paginas escaneadas o diagramas, siempre que el modelo quepa en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo publicado es la tasa de bucles medida sobre prompts retenidos a temperatura 0,6 con pesos en precision completa:

| Metrica | Prime v1.0 | Prime v1.1 | Diferencia emparejada |
|---|---|---|---|
| Tasa de bucles (prompts retenidos, temp. 0,6) | 1,6 % [0,8; 2,9] | 0,8 % [0,3; 1,8] | -0,8 pts [-1,9; +0,2] |

Los intervalos entre corchetes son intervalos de confianza del 95 %.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamano del archivo mas unos pocos GB adicionales para la conversacion.
- Q8_0 (27,82 GB): 32 GB o mas de VRAM, o abundante RAM del sistema; calidad casi sin perdida.
- Q6_K (23,64 GB) y Q5_K_M (20,14 GB): 24-32 GB de VRAM.
- Q4_K_M (17,78 GB): opcion recomendada para la mayoria; 16-24 GB de VRAM.
- IQ3_M (13,26 GB): 12-16 GB de VRAM; notablemente con perdida.
- IQ2_M (11,16 GB): menos de 12 GB de VRAM; con perdida.
- BF16 (52,23 GB): precision completa, pensada para generar cuantizaciones propias; demasiado grande para la mayoria de equipos.
- GPUs: la model card no nombra modelos concretos; por los rangos de VRAM indicados, encajan tarjetas de 12, 16, 24 y 32 GB o superiores. La informacion no detalla rendimiento en A100, H100 ni RTX 4090 de forma especifica.
- Si el modelo no cabe: al ser MoE, llama.cpp puede mantener parte de los expertos en RAM del sistema con `--n-cpu-moe N`, con penalizacion de velocidad.
- Opciones de despliegue: llama.cpp (obligatorio un build con soporte de Inkling 2 que incluya la correccion de bucles del PR #32704; se uso el commit `19bc41dbb`, y las versiones etiquetadas hasta b12608 no la incluyen), LM Studio, Ollama y `llama-server`; el repo esta marcado como endpoints_compatible.
- Vision: requiere cargar tambien `mmproj-Inkling-2-Mini-Q8_0.gguf` (recomendado) o `mmproj-Inkling-2-Mini-BF16.gguf`; innecesario si solo se usa texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Prime-GGUF (v1.1) | 26,07 B (MoE) | no disponible | GGUF | Apache 2.0 | Cuantizaciones de 11,16 a 52,23 GB; pensamiento mas corto y menos bucles que el original |
| Inkling 2 Mini (Thinking Machines Lab) | no disponible | no disponible | no disponible | no disponible | Modelo original de razonamiento multimodal; Prime es un reemplazo directo |
| Inkling-2-Mini-Prime (pesos completos) | 26,07 B | no disponible | no disponible | Apache 2.0 | Version sin cuantizar de la que derivan estos GGUF |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | no disponible | no disponible | Variante sin censura con el mismo Prime add-on |

No se dispone en la informacion proporcionada de datos de contexto ni de rendimiento de los modelos comparados.

## Limitaciones y advertencias

- Los bucles no estan eliminados, solo reducidos: la tasa baja de 1,6 % a 0,8 % en prompts retenidos, con un intervalo de confianza de la diferencia que incluye el cero (-1,9; +0,2).
- Los bucles provienen del modelo, no de los archivos GGUF; cambiar de tamano de cuantizacion no los corrige.
- El modelo aplica rechazos ante solicitudes sensibles de forma comparable al original, y v1.1 es ligeramente mas cauto que v1.0; no es una variante sin censura.
- Las cuantizaciones IQ3_M e IQ2_M son explicitamente con perdida de calidad.
- Requiere un build de llama.cpp con soporte de Inkling 2 y la correccion de bucles del PR #32704 (commit `19bc41dbb`); las versiones etiquetadas hasta b12608 no la incluyen, por lo que versiones desactualizadas pueden mostrar mas bucles.
- Si parte de los expertos se descarga a RAM del sistema con `--n-cpu-moe`, la inferencia es mas lenta.
- Los archivos v1.0 sin version en el nombre se movieron a la etiqueta `v1.0`; las aplicaciones que ordenan por nombre deben usar los nuevos nombres `Inkling-2-Mini-Prime-v1.1-<TYPE>.gguf`.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico en la documentacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de la licencia (atribucion y aviso de cambios).
- El repositorio ocupa 499,1 GB en total; descargar todas las cuantizaciones no es necesario, basta el archivo elegido y, si se usa vision, el proyector.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF
- Modelo base (pesos completos): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Inkling 2 Mini original (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante sin censura: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Archivos v1.0 (etiqueta): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF/tree/v1.0
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web de nokeep: https://nokeep.ai/?ref=huggingface
- API de nokeep: https://nokeep.ai/api?ref=hf-prime
- Grafica de tasas de bucles v1.0 frente a v1.1: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime/resolve/main/charts/loops_prime_v31.png
- Banner del modelo: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime/resolve/main/charts/banner_prime_v31.png
