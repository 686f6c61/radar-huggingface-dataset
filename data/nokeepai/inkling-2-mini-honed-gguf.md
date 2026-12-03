# nokeepai/Inkling-2-Mini-Honed-GGUF

## Resumen

Inkling-2-Mini-Honed-GGUF es la distribucion en formato GGUF de Inkling-2-Mini-Prime v1.1, una variante afinada mediante un adaptador LoRA (el llamado "Prime add-on") sobre Inkling 2 Mini, el modelo de razonamiento multimodal de pesos abiertos desarrollado por Thinking Machines Lab. El modelo original acepta texto e imagenes y emplea un modo de "pensamiento" privado antes de emitir la respuesta final; la variante Prime reduce la longitud de ese razonamiento y lo hace mas decisivo, orientandose a agentes y conversaciones multi-turno. El repositorio lo publica nokeepai bajo licencia Apache 2.0.

Tecnicamente se trata de un modelo de mezcla de expertos (MoE) con 26.070.385.152 parametros totales segun los pesos en safetensors del modelo base. La model card no detalla el numero de parametros activos por token, la longitud maxima de contexto nativa ni la composicion del dataset de entrenamiento. El repositorio GGUF ocupa 499,1 GB e incluye multiples niveles de cuantizacion, desde BF16 (52,23 GB) hasta IQ2_M (11,16 GB), ademas de los proyectores de vision en formato `mmproj`.

La relevancia actual del modelo radica en dos factores: por un lado, ofrece capacidades de razonamiento y vision en un paquete ejecutable localmente mediante llama.cpp, LM Studio u Ollama; por otro, la version v1.1 corrige parcialmente el problema de bucles repetitivos que afectaba a la v1.0 en sesiones de agente largas, reduciendo la tasa de bucles del 1,6 % al 0,8 % en prompts held-out a temperatura 0,6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con proyector de vision separado; detalles de capas y atencion no disponibles |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 32768` (32.768 tokens) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3_M, IQ2_M; proyector de vision en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

Inkling 2 Mini es un modelo de mezcla de expertos en el que solo una parte de los parametros se activa por token, lo que permite que llama.cpp mantenga algunos expertos en RAM del sistema mediante la opcion `--n-cpu-moe N` cuando el modelo no cabe integramente en VRAM. El modelo procesa imagenes a traves de un proyector de vision independiente (`mmproj`) que transforma la imagen en una representacion legible por el modelo de lenguaje; este proyector no fue modificado por el add-on Prime y se distribuye en sus versiones originales Q8_0 y BF16.

El entrenamiento original de Inkling 2 Mini corresponde a Thinking Machines Lab y la model card no documenta el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La variante Prime anade un unico paso de entrenamiento adicional: un adaptador LoRA entrenado exclusivamente sobre tareas innocuas. La version v1.1 entrena ese adaptador 20 pasos mas con el objetivo especifico de reducir bucles, tanto de razonamiento repetido como de llamadas repetidas a la misma herramienta con los mismos argumentos en sesiones de agente prolongadas. Segun la model card, los bucles provienen del modelo y no de los ficheros GGUF, por lo que cambiar de tamano de cuantizacion no los elimina.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento privado antes de la respuesta final, ajustable mediante el parametro `reasoning_effort` (0,9 en el ejemplo de la model card).
- Entrada multimodal imagen-texto: lectura de imagenes a traves del proyector de vision `mmproj`.
- Generacion de codigo, con enfasis en depuracion multi-paso: segun la model card, en tareas de debugging multi-step escribe codigo en lugar de limitarse a describirlo.
- Soporte de tool calling y function calling, orientado a agentes; la v1.1 reduce la repeticion de llamadas identicas.
- Razonamiento multi-paso y flujos de agente multi-turno.
- Capacidades multilingues: no disponibles (la model card no especifica idiomas).
- El modelo no esta descensurado: rechaza peticiones con una frecuencia similar al modelo original, y la v1.1 es ligeramente mas cauta que la v1.0 en solicitudes sensibles.

## Casos de uso

- Depuracion de codigo en pipelines de desarrollo: el modelo puede recibir un fragmento de codigo o una captura de error y generar el parche correspondiente, gracias a su capacidad de escribir codigo durante el razonamiento multi-paso en lugar de solo describir el fallo.
- Agentes autonomos con tool calling: su soporte de function calling y la reduccion de bucles de la v1.1 (0,8 % de tasa en prompts held-out) lo hacen adecuado para sesiones largas en las que el agente invoca repetidamente herramientas con argumentos distintos.
- Asistencia tecnica sobre documentacion visual: al aceptar imagenes, puede interpretar diagramas de arquitectura, capturas de paneles de monitorizacion o esquemas de error y responder preguntas sobre ellos.
- Analisis de imagenes en flujos de trabajo locales: con el proyector `mmproj` en Q8_0 y una cuantizacion Q4_K_M (17,78 GB), es desplegable en una estacion de trabajo con 16-24 GB de VRAM para tareas de extraccion de informacion a partir de capturas o documentos escaneados.
- Razonamiento con presupuesto de computo controlado: el parametro `reasoning_effort` permite ajustar cuanto "piensa" el modelo antes de responder, util en entornos interactivos donde la latencia importa y en procesos por lotes donde se prefiere mas profundidad.
- Despliegue en hardware de consumo mediante llama.cpp, LM Studio u Ollama: las cuantizaciones IQ3_M (13,26 GB) e IQ2_M (11,16 GB) permiten ejecutar el modelo en GPUs de 12-16 GB o menos, con la opcion de descargar expertos a RAM del sistema con `--n-cpu-moe`.
- Conversaciones multi-turno con contexto de hasta 32.768 tokens: el ejemplo oficial de llama.cpp configura `-c 32768`, suficiente para sesiones de agente con historial extenso y varias imagenes.

## Benchmarks y rendimiento

La informacion disponible unicamente incluye la metrica de bucles medida sobre los pesos en precision completa, a temperatura 0,6, en prompts held-out no usados en entrenamiento:

| Metrica | Prime v1.0 | Prime v1.1 | Diferencia pareada |
|---|---|---|---|
| Tasa de bucles (temperatura 0,6) | 1,6 % [0,8; 2,9] | 0,8 % [0,3; 1,8] | -0,8 pts [-1,9; +0,2] |

Los intervalos entre corchetes son intervalos de confianza al 95 %. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (la model card indica que se necesita aproximadamente el tamano del fichero mas unos pocos GB para la conversacion):
  - BF16: 52,23 GB; pensado para crear cuantizaciones propias, demasiado grande para la mayoria de equipos.
  - Q8_0: 27,82 GB; requiere 32 GB o mas de VRAM o abundante RAM del sistema; casi sin perdida.
  - Q6_K: 23,64 GB; para 24-32 GB de VRAM.
  - Q5_K_M: 20,14 GB; para 24-32 GB de VRAM.
  - Q4_K_M: 17,78 GB; recomendado para la mayoria, 16-24 GB de VRAM.
  - IQ3_M: 13,26 GB; para 12-16 GB de VRAM, con perdida notable.
  - IQ2_M: 11,16 GB; para menos de 12 GB de VRAM, con perdida.
- Proyector de vision: `mmproj-Inkling-2-Mini-Q8_0.gguf` (recomendado) o `mmproj-Inkling-2-Mini-BF16.gguf`; solo necesario si se envian imagenes.
- GPU recomendadas: no se especifican modelos concretos en la model card; los rangos de VRAM indican que una RTX 4090 (24 GB) puede ejecutar Q4_K_M, Q5_K_M y Q6_K, y que tarjetas de 16 GB pueden ejecutar Q4_K_M. Para Q8_0 se requieren 32 GB o mas, lo que apunta a A100 40 GB, H100 o configuraciones multi-GPU.
- Si el modelo no cabe: usar `--n-cpu-moe N` en llama.cpp para mantener parte de los expertos en RAM del sistema, con penalizacion de velocidad.
- Opciones de despliegue: llama.cpp (con soporte de Inkling 2 que incluya el fix de bucles del PR #32704; el commit usado fue `19bc41dbb`; las releases etiquetadas hasta b12608 no lo incluyen), LM Studio y Ollama, segun la model card. El repositorio esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Honed-GGUF (Prime v1.1) | 26,07 mil millones (MoE) | no disponible (ejemplo a 32.768) | Apache 2.0 | GGUF en Hugging Face | Multimodal imagen-texto, tool calling, modo de razonamiento, tasa de bucles 0,8 % |
| Inkling 2 Mini (original) | no disponible | no disponible | no disponible en la informacion | Hugging Face (thinkingmachines/Inkling-2-Mini) | Modelo base de Thinking Machines Lab; Prime es un reemplazo directo con menos pensamiento y menos bucles |
| Inkling-2-Mini-Unbound | no disponible | no disponible | no disponible en la informacion | Hugging Face (nokeepai/Inkling-2-Mini-Unbound) | Variante descensurada con el mismo add-on Prime |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Bucles residuales: la v1.1 reduce la tasa de bucles al 0,8 % [0,3; 1,8], pero no los elimina; en sesiones de agente muy largas puede repetir razonamiento o llamadas a herramientas identicas.
- Cautela en solicitudes sensibles: el modelo no esta descensurado y rechaza peticiones con una frecuencia similar al original; la v1.1 es ligeramente mas cauta que la v1.0 en temas sensibles.
- Dependencia de version de llama.cpp: requiere una build con soporte de Inkling 2 que incluya el fix del PR #32704; las releases etiquetadas hasta b12608 no lo incorporan, lo que puede provocar comportamiento incorrecto si se usa una version antigua.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue ni sobre el rendimiento en castellano.
- Longitud de contexto nativa no documentada: el valor de 32.768 tokens proviene del ejemplo de ejecucion, no de una especificacion oficial del modelo.
- Perdida de calidad en cuantizaciones bajas: IQ3_M e IQ2_M se describen como notablemente lossy; para produccion se recomienda Q4_K_M o superior.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo habitual de los modelos generativos, especialmente en tareas de codigo y analisis de imagenes.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion correspondiente; verificar las condiciones del modelo base original de Thinking Machines Lab.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Honed-GGUF
- Modelo base Prime (v1.1): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo original de Thinking Machines Lab: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante descensurada: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Ficheros v1.0 (tag): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF/tree/v1.0
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor: https://nokeep.ai/?ref=huggingface
