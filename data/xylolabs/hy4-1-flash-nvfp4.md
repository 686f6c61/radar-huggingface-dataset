# Xylolabs/Hy4.1-flash-NVFP4

## Resumen

Hy4.1-flash-NVFP4 es una cuantizacion en NVFP4 del modelo multimodal Hy4.1-flash de Tencent, publicada por Xylolabs. El modelo base es un transformer de mezcla de expertos (MoE) con 220.000 millones de parametros totales —de los cuales 64.000 millones corresponden a las tablas Engram— y solo 12.000 millones de parametros activos por token. Acepta de forma nativa entradas de texto e imagen y genera texto, lo que lo situa en la categoria image-text-to-text.

La version cuantizada reduce el peso descargable a 164,9 GB, unos 62 GB menos que la alternativa NVFP4 de RadixArk, y declara una divergencia KL entre el 26 % y el 45 % inferior a la del siguiente archivo mas cercano en cuatro textos de prueba. Esta orientada a despliegue en vLLM con backend de atencion FLASHMLA_SPARSE y soporte de decodificacion especulativa mediante un modelo borrador.

Su relevancia radica en que permite servir un MoE multimodal de 220B con un unico acelerador NVIDIA H200, manteniendo el 97,3 % de coincidencia top-1 con el modelo BF16 de referencia. La licencia es la Tencent Hy License, version 1.0, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con tablas Engram |
| Parametros totales | 220B (155.914.313.789 en metadatos del Hub; incluye 64B de parametros Engram) |
| Parametros activos | 12B por token |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 (pesos), con tablas Engram en el mismo formato; el autor ofrece tambien GGUF, INT4, MLX, EXL3, Sushi, Basalt y Strata |
| Idiomas soportados | Ingles y chino |
| Licencia | Tencent Hy License, version 1.0 (licencia "other") |
| Formato de pesos | safetensors (repo de 165,0 GB; descarga de 164,9 GB) |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash es un transformer de mezcla de expertos con 220B parametros totales, 12B activos por token y 64B de parametros dedicados a tablas Engram, un mecanismo de memoria que el despliegue en vLLM carga parcialmente en memoria principal (64,7 GB). La atencion se sirve con el backend FLASHMLA_SPARSE, lo que indica atencion multi-cabeza latente (MLA) con variante dispersa. El modelo acepta texto e imagen de forma nativa.

La cuantizacion NVFP4 se ha realizado con NVIDIA ModelOpt. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Si documenta el uso de decodificacion especulativa con el metodo dfly y 7 tokens especulativos, que eleva una peticion individual de 102 a 141 tokens por segundo, y el soporte de decodificacion con modo de razonamiento configurable (razonamiento activado o "no_think").

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y texto y devuelve texto.
- Modo de razonamiento configurable: permite activar o desactivar el razonamiento por peticion mediante el parametro de esfuerzo de razonamiento.
- Tool calling y function calling: el despliegue incluye parser de tool calls y seleccion automatica de herramientas (`--enable-auto-tool-choice`, parser `hy_v4`).
- Soporte de agentes y uso de ordenador: la model card del modelo base destaca mejoras en trabajo de conocimiento cotidiano, desarrollo frontend y computer use.
- Multilingue limitado a ingles y chino.
- Compatibilidad con decodificacion especulativa (DFly, 7 tokens) para aumentar el rendimiento en peticiones individuales.
- Salida conversacional compatible con la API OpenAI de vLLM.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto, suficiente para historiales largos y documentacion adjunta, con tool calling para consultar sistemas internos.
- Analisis de documentos con imagenes: al aceptar entradas image-text-to-text, puede extraer informacion de capturas, formularios o graficos junto con texto y responder preguntas sobre ellos.
- Agentes de uso de ordenador: las mejoras declaradas en computer use y el soporte de function calling permiten encadenar pasos de navegacion y accion sobre interfaces.
- Asistencia en desarrollo frontend: la model card del modelo base destaca mejoras especificas en desarrollo frontend, aplicable a generacion y revision de codigo de interfaz dentro de un pipeline con tool calls.
- Despliegue en produccion con vLLM: al ser un MoE de 12B activos cuantizado a NVFP4, cabe en una sola H200 con 94,1 GiB de VRAM y 64,7 GB de RAM principal, lo que reduce el coste por instancia frente al modelo BF16.
- Razonamiento con presupuesto de latencia ajustable: el modo "no_think" permite respuestas rapidas para tareas simples y activar el razonamiento solo cuando la tarea lo requiere.
- Evaluacion e investigacion de cuantizacion: el autor publica divergencias KL frente al BF16 en cuatro textos, lo que lo convierte en una referencia util para estudiar el impacto de NVFP4 en modelos MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente al modelo BF16 en una H200:

| Cuantizacion | Tamano | KL, respuestas propias | KL, WikiText-2 | KL, held-out | KL, thinking | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Preyazz NVFP4, tablas FP8 | 164,7 GB | 0,0399 | 0,0640 | 0,0680 | 0,0387 | 95,6 % |
| Xylolabs NVFP4 | 164,9 GB | 0,0179 | 0,0342 | 0,0346 | 0,0174 | 97,3 % |
| atakans NVFP4, tablas FP8 | 164,9 GB | 0,0326 | 0,0529 | 0,0493 | 0,0303 | 96,3 % |
| Intel MXFP4 | 217,9 GB | 0,0519 | 0,0769 | 0,0699 | 0,0522 | 95,0 % |
| RadixArk NVFP4 | 227,0 GB | 0,0322 | 0,0527 | 0,0468 | 0,0305 | 96,3 % |

Datos de rendimiento declarados por el autor: 102 tokens por segundo en una peticion individual sin decodificacion especulativa y 141 tokens por segundo con DFly y 7 tokens especulativos.

## Requisitos de hardware

- VRAM estimada: 94,1 GiB en GPU en la configuracion documentada, mas 64,7 GB de memoria principal para las tablas Engram.
- GPU recomendada: una NVIDIA H200 es suficiente segun el autor; no se documentan otras GPU soportadas.
- GPU de consumo: no disponible; el peso de 164,9 GB y los 94,1 GiB de VRAM documentados descartan GPU de consumo.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:hy41-flash` o `vllm serve` con un build que incluya el commit `a8a0566`; la version 0.35.0 no carga el modelo). El modelo base soporta tambien SGLang y Transformers, segun su model card.
- Parametros de despliegue sugeridos: `--max-model-len 131072`, `--max-num-seqs 16`, `--gpu-memory-utilization 0.92`, `--attention-backend FLASHMLA_SPARSE`, parser de tool calls y de razonamiento `hy_v4`.
- Latencia y throughput: 102 tokens por segundo en una peticion individual; 141 tokens por segundo con decodificacion especulativa DFly y 7 tokens especulativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de cuantizacion (KL held-out / Top-1) | Licencia | Tamano |
|---|---|---|---|---|---|
| Xylolabs Hy4.1-flash-NVFP4 | 220B totales, 12B activos | 131.072 | 0,0346 / 97,3 % | Tencent Hy License 1.0 | 164,9 GB |
| Preyazz Hy4.1-flash-NVFP4-EngramFP8 | 220B totales, 12B activos | no disponible | 0,0680 / 95,6 % | Tencent Hy License 1.0 | 164,7 GB |
| atakans Hy4.1-flash-NVFP4-Engram-FP8 | 220B totales, 12B activos | no disponible | 0,0493 / 96,3 % | Tencent Hy License 1.0 | 164,9 GB |
| RadixArk Hy4.1-flash-NVFP4 | 220B totales, 12B activos | no disponible | 0,0468 / 96,3 % | Tencent Hy License 1.0 | 227,0 GB |
| Intel Hy4.1-flash-MXFP4-AutoRound | 220B totales, 12B activos | no disponible | 0,0699 / 95,0 % | Tencent Hy License 1.0 | 217,9 GB |
| Xylolabs Hy4.1-flash-INT4 | 220B totales, 12B activos | no disponible | no disponible | Tencent Hy License 1.0 | no disponible |

Todas las alternativas comparadas derivan del mismo modelo base y comparten licencia; la comparativa se centra en tamano de descarga y fidelidad de la cuantizacion.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como modelo cuantizado a 4 bits, la fidelidad frente al BF16 es del 97,3 % en coincidencia top-1, lo que implica un 2,7 % de divergencia en la siguiente prediccion.
- Licencia: Tencent Hy License, version 1.0, con condiciones adicionales y un fichero NOTICE; hay que revisar el texto completo antes de uso comercial.
- Requisitos de version: la version 0.35.0 de vLLM no carga el modelo; se necesita un build con el commit `a8a0566` o la imagen proporcionada por el autor.
- Memoria: requiere 94,1 GiB de VRAM mas 64,7 GB de memoria principal para las tablas Engram, lo que complica el despliegue en entornos sin H200 o inferiores.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Ambiguedad de parametros: los metadatos del Hub indican 155.914.313.789 parametros de pesos completos, mientras que la model card del modelo base declara 220B totales; la diferencia no se explica en el material consultado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Model card en chino del base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Lista de formatos de Xylolabs: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- Xylolabs Hy4.1-flash-INT4: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4
- Preyazz NVFP4, tablas FP8: https://huggingface.co/Preyazz/Hy4.1-flash-NVFP4-EngramFP8
- atakans NVFP4, tablas FP8: https://huggingface.co/atakans/Hy4.1-flash-NVFP4-Engram-FP8
- Intel MXFP4: https://huggingface.co/intel-ai/Hy4.1-flash-MXFP4-AutoRound
- RadixArk NVFP4: https://huggingface.co/RadixArk/Hy4.1-flash-NVFP4
- Repositorio GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Commit de vLLM requerido: https://github.com/vllm-project/vllm/commit/a8a0566cc6225723bf522cc023754ee02259dda3
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
