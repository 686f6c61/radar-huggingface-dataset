# pei2333/SuperGlance-9B

## Resumen

SuperGlance-9B es un modelo de conduccion autonoma de extremo a extremo desarrollado por pei2333 (GuobaPei), construido sobre Qwen3.5-9B como modelo base. El modelo recibe la imagen de la camara frontal actual (y opcionalmente fotogramas de 1,5, 1,0 y 0,5 segundos antes), junto con la velocidad del ego, la aceleracion, las posiciones pasadas de 1,5 segundos, el comando de navegacion y cualquier instruccion en lenguaje natural. A partir de esa entrada, puntua una biblioteca fija de 5.273 trayectorias candidatas, cada una compuesta por 8 poses futuras (x, y, orientacion).

La relevancia del modelo reside en su enfoque: en lugar de generar trayectorias directamente, reformula la planificacion de movimiento como una tarea de seleccion sobre un conjunto discreto de candidatos, lo que permite un readout determinista y verificable. El modelo ha pasado por dos etapas de question-answering, un SFT de conduccion supervisada y una etapa final de reinforcement learning con LoRA fusionado. Los resultados reportados en el paper son un PDMS de 91,51 en NAVSIM v1.1 navtest y un RFS de 7,987 en WOD-E2E test.

Con 9.653.104.368 parametros totales y un tamano de repositorio de 19,7 GB en bf16, el modelo se distribuye en formato safetensors y se carga con `AutoModelForImageTextToText` de la libreria transformers. La licencia de publicacion esta pendiente y la de los datos de entrenamiento impone restricciones no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B) con Policy Head de seleccion de trayectorias |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | superglance-pending (terminos de publicacion pendientes); datos de entrenamiento con restricciones no comerciales |
| Formato de pesos | safetensors (bf16, 4 shards), choice_head.safetensors, candidates_k5273.npy, adapter/ (LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B (Apache-2.0) y anade una Policy Head que proyecta el estado oculto final de la ultima posicion del prompt sobre 5.273 candidatos: una matriz de pesos [5273, 4096] y un sesgo [5273]. La lectura (readout) consiste en calcular los logits `h·Wᵀ + b`, aplicar softmax con temperatura 0,2 sobre los 64 logits mas altos y combinar las poses de esos candidatos ponderadas por sus probabilidades. La biblioteca de candidatos (`candidates_k5273.npy`) contiene 5.273 trayectorias de 8 poses futuras con x, y (metros) y orientacion (radianes).

El entrenamiento siguio cinco fases: (1) Stage 1, QA de opcion multiple con 1.158.150 preguntas; (2) Stage 2, las mismas preguntas excepto `text_nota` y `openimages_vertical` (1.115.662) mas 124.378 preguntas de DriveLM-nuScenes, dando SuperGlance-9B-Stage2; (3) SFT de conduccion supervisada sobre NAVSIM navtrain (OpenScene/nuPlan), PhysicalAI-AV y filas de WOD-E2E, excluyendo los splits de evaluacion; (4) una fase final de continuacion sobre el mismo pool con las filas de WOD-E2E sustituidas por fotogramas 135-165 del split de entrenamiento; (5) RL sobre la biblioteca de candidatos. La cabeza se extendio de 5.121 a 5.273 candidatos antes del RL (`extend_head.json`). El LoRA del RL se fusiono en el modelo de stage 2 con la aritmetica `W′ = round_bf16(W + 2,0 · B·A)` para 200 matrices (`MERGE_INFO.json`). Los pesos fusionados y la ruta del adaptador no son identicos bit a bit: en 16 escenas de navtest la cabeza es identica, el candidato top coincide en 15 de 16 escenas y la mayor diferencia de plan es de 0,16 m en posicion y 0,009 rad en orientacion, atribuible al redondeo a bf16.

## Capacidades

- Planificacion de movimiento en conduccion autonoma: selecciona y pondera trayectorias de una biblioteca fija de 5.273 candidatos.
- Entrada multimodal imagen-texto: procesa la camara frontal actual y, si estan disponibles, los fotogramas de 1,5, 1,0 y 0,5 s anteriores.
- Integracion de estado del ego: velocidad, aceleracion y posiciones pasadas de 1,5 s.
- Seguimiento de comandos de navegacion e instrucciones en lenguaje natural.
- Razonamiento de escena mediante las etapas de QA de opcion multiple (Stage 1 y Stage 2).
- Salida estructurada de trayectoria: 8 poses futuras con x, y y orientacion.
- No se ha documentado soporte de tool calling, function calling ni modo de agentes multi-paso.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Planificacion de trayectorias en simulacion de conduccion autonoma: el modelo se integra en NAVSIM para evaluar politicas de conduccion sobre escenas navtest, usando su PDMS reportado de 91,51 como referencia de rendimiento.
- Investigacion en planificacion por seleccion de candidatos: la biblioteca fija de 5.273 trayectorias y el readout determinista permiten reproducir y auditar el proceso de decision, util para estudiar metodos de RL sobre espacios discretos de acciones.
- Evaluacion de modelos end-to-end en WOD-E2E: el modelo puede emplearse como baseline en el benchmark WOD-E2E (RFS 7,987) para comparar arquitecturas de conduccion extremo a extremo.
- Analisis de sensibilidad al contexto temporal: al aceptar opcionalmente fotogramas de 1,5, 1,0 y 0,5 s antes, permite estudiar como la informacion historica afecta a la seleccion de trayectoria.
- Generacion de datos sinteticos de conduccion: las etapas de QA (Stage 1 y Stage 2) permiten formular preguntas de opcion multiple sobre escenas de conduccion para aumentar datasets de entrenamiento.
- Prototipado de asistentes de navegacion: el modelo acepta comandos de navegacion e instrucciones en lenguaje natural junto con el estado del ego, lo que permite experimentar con interfaces de instruccion para planificacion.
- Estudio de fusion de LoRA en modelos multimodales: los artefactos `adapter/`, `MERGE_INFO.json` y `extend_head.json` documentan el proceso de fusion y extension de cabeza, utiles para investigar tecnicas de merge.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| NAVSIM v1.1 navtest | PDMS | 91,51 |
| WOD-E2E test | RFS | 7,987 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19,3 GB solo para pesos (9.653.104.368 parametros × 2 bytes), mas overhead de activaciones y del procesador de vision; en la practica se recomienda al menos 24 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S. En consumer, RTX 4090 (24 GB) puede ser ajustada en bf16; RTX 3090 (24 GB) similar.
- Cuantizacion: no se han publicado pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio; el modelo se distribuye en bf16.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText`; no se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperGlance-9B | 9.653.104.368 | no disponible | PDMS 91,51 (NAVSIM v1.1 navtest); RFS 7,987 (WOD-E2E) | superglance-pending; datos no comerciales | Hugging Face |
| SuperGlance-9B-Stage2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint previo) |
| SuperGlance-9B-Stage1 | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint previo) |

No se dispone en la informacion proporcionada de datos de otros modelos de conduccion end-to-end comparables (por ejemplo, baselines de NAVSIM o WOD-E2E) para establecer una comparativa numerica.

## Limitaciones y advertencias

- Licencia de publicacion pendiente (`superglance-pending`): los terminos de uso no estan decididos, lo que impide planificar uso comercial con certeza.
- Restricciones de datos: el modelo se creo con el Waymo Open Dataset bajo la Waymo Dataset License Agreement for Non-Commercial Use; no puede usarse en la operacion de un vehiculo, en sistemas de produccion ni con fines primordialmente comerciales.
- NAVSIM navtrain (OpenScene/nuPlan) y DriveLM-nuScenes estan bajo CC BY-NC-SA 4.0 y los terminos de nuPlan/nuScenes.
- PhysicalAI-AV esta bajo la NVIDIA Autonomous Vehicle Dataset License Agreement (uso interno de desarrollo; sin obras derivadas ni redistribucion).
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de seleccion sobre candidatos fijos, la salida esta acotada a la biblioteca, pero la eleccion puede ser suboptima en escenarios fuera de distribucion.
- Diferencias entre pesos fusionados y adaptador: no son identicos bit a bit; el candidato top difiere en 1 de 16 escenas de navtest y el plan difiere hasta 0,16 m en posicion y 0,009 rad en orientacion.
- Idiomas soportados no disponibles; no se documenta comportamiento multilingue.
- Longitud de contexto no disponible; el prompt incluye estado del ego, historial de 1,5 s, comando de navegacion e instruccion, pero se desconoce el limite maximo.
- Uso en produccion: la propia model card prohibe el uso en operacion de vehiculos y en sistemas de produccion.
- No se documentan pesos cuantizados ni soporte de motores de inferencia de alto rendimiento, lo que limita el despliegue eficiente.

## Enlaces

- Hugging Face: https://huggingface.co/pei2333/SuperGlance-9B
- Checkpoint Stage 1: https://huggingface.co/pei2333/SuperGlance-9B-Stage1
- Checkpoint Stage 2: https://huggingface.co/pei2333/SuperGlance-9B-Stage2
- Paper (arXiv): https://arxiv.org/abs/2611.19138
- Paper (PDF): https://guobapei.github.io/SuperGlance/SuperGlance.pdf
- Project page: https://guobapei.github.io/SuperGlance/
- Codigo: https://github.com/GuobaPei/SuperGlance
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Terminos Waymo Open Dataset: https://waymo.com/open/terms
