# zgcagi/ZGCM-1.5-27B-MXFP4

## Resumen

ZGCM-1.5-27B-MXFP4 es la version cuantizada oficial del modelo multimodal ZGCM-1.5-27B, desarrollado por el ZGCM Team del Zhongguancun Academy y el Zhongguancun Institute of Artificial Intelligence. Se trata de un modelo de agente multimodal que acepta texto e imagenes, con soporte para respuestas en streaming y llamadas a herramientas (tool calls). La version MXFP4 reduce el peso a 18,99 GB, lo que permite inferencia en una unica GPU H100 de 80 GB mediante el stack de inferencia propietario ZGCM-Infer.

El modelo parte de una arquitectura Qwen3.5 (segun el tag `qwen3_5`) con 26.403.179.760 parametros totales (aproximadamente 26,4 mil millones) y una ventana de contexto por defecto de 262.144 tokens, compartida entre entrada y salida. La cuantizacion combina pesos MXFP4 empaquetados con activaciones FP8 de escala dinamica por token (W4A8) en 340 proyecciones, mientras que otras 61 proyecciones emplean W8A16. El resultado se distribuye en formato safetensors mediante compressed-tensors.

La relevancia de esta release radica en que demuestra un esquema de cuantizacion mixta W4A8 orientado a despliegue en una sola GPU para un modelo de 27B con capacidades multimodales y de agente, acompanado de un tech report (arXiv:2612.09708), un repositorio de inferencia dedicado y un dataset de entrenamiento publico. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tag `qwen3_5`), transformer multimodal image-text-to-text |
| Parametros totales | 26.403.179.760 (~26,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (por defecto, compartidos entre entrada y salida) |
| Tipos de cuantizacion | MXFP4 + FP8 (W4A8) en 340 proyecciones; W8A16 en 61 proyecciones; formato compressed-tensors |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 8-bit |
| Tamano del repo | 19,0 GB (pesos cuantizados 18,99 GB) |
| Modelo base | zgcagi/ZGCM-1.5-27B |
| Dataset de entrenamiento | zgcagi/ZGCM-1.5-Data |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo se basa en la familia Qwen3.5, segun el tag de arquitectura, y se presenta como un modelo multimodal de agente que procesa entrada de texto e imagen y produce salida de texto. No se especifica en la informacion disponible si emplea mezcla de expertos (MoE), atencion lineal u otras innovaciones de arquitectura; los parametros totales (26,4B) no vienen acompanados de un dato de parametros activos, lo que sugiere una arquitectura densa, aunque no puede confirmarse.

En cuanto al entrenamiento, la model card referencia un dataset propio (zgcagi/ZGCM-1.5-Data) y un tech report (arXiv:2612.09708), pero no detalla el numero de tokens, la composicion del corpus ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica destacable de esta release concreta es el esquema de cuantizacion mixta: 340 proyecciones con pesos MXFP4 empaquetados y activaciones FP8 con escala dinamica por token, y 61 proyecciones en W8A16, servidas mediante el stack ZGCM-Infer sobre vLLM 0.31.0 con kernels Humming 0.1.16.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling, segun la model card.
- Capacidades de agente: el modelo se describe como "multimodal agent model", orientado a tareas de software engineering, uso de herramientas, investigacion y tareas de workspace.
- Respuestas en streaming.
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Ventana de contexto larga de 262.144 tokens para entradas extensas y conversaciones prolongadas.

## Casos de uso

- Agentes de software engineering: el modelo esta evaluado en tareas de ingenieria de software y puede integrarse en flujos de trabajo que requieren lectura de repositorios, generacion de parches y uso de herramientas, aprovechando su soporte de tool calling y su contexto de 256K tokens.
- Automatizacion de tareas de workspace: con 262.144 tokens de contexto puede procesar documentos extensos, multiples archivos o historiales largos de conversacion en una sola ventana, adecuado para asistentes de productividad.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Despliegue en una sola GPU: con 18,99 GB de pesos cuantizados cabe en una H100 80 GB y permite servir un endpoint OpenAI-compatible con el stack ZGCM-Infer, util para prototipos y entornos con recursos limitados.
- Asistentes conversacionales bilingues en y zh: para productos dirigidos a mercados de habla inglesa y china, con conversaciones multi-turno y streaming de respuestas.
- Pipelines de investigacion y analisis: las tareas de research y workspace mencionadas en la evaluacion encajan con flujos de busqueda, sintesis y uso de herramientas en entornos de investigacion.
- Integracion via API compatible con OpenAI: el endpoint `http://127.0.0.1:8000/v1` con nombre de modelo `zgcm-1.5` permite sustituir backends existentes en aplicaciones que ya usan el formato OpenAI.

## Benchmarks y rendimiento

La model card indica que existen resultados de evaluacion en 24 benchmarks W4A8 que cubren software engineering, uso de herramientas, research y tareas de workspace, medidos con esta release cuantizada, activaciones FP8 por token y contexto de 256K sobre ocho H100 (TP2 x DP4). Sin embargo, los valores numericos concretos no se incluyen en la informacion proporcionada; solo se enlaza al repositorio ZGCM-Infer.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB solo para pesos; el consumo real es mayor por activaciones, cache KV y overhead del runtime. Con contexto de 262.144 tokens la cache KV puede ser significativa.
- GPU recomendadas: H100 80 GB para el despliegue de referencia en una sola GPU; la evaluacion oficial se realizo en ocho H100 (TP2 x DP4).
- GPU de consumo: no hay confirmacion de que quepa en GPU consumer; 19 GB de pesos exceden la VRAM de la mayoria de tarjetas consumer (por ejemplo, 24 GB de una RTX 4090 quedaria muy justo y sin margen para cache KV a contexto largo).
- Opciones de despliegue: ZGCM-Infer (repositorio oficial) sobre vLLM 0.31.0 con kernels Humming 0.1.16; endpoint OpenAI-compatible en `http://127.0.0.1:8000/v1`, nombre de modelo `zgcm-1.5`. No se mencionan soporte para llama.cpp, Ollama ni TGI.
- Software requerido: Linux, PyTorch con CUDA, vLLM 0.31.0, Humming 0.1.16, Hugging Face CLI para descarga.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numericos de este modelo ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZGCM-1.5-27B-MXFP4 | ~26,4B | 262.144 tokens | Apache 2.0 | Hugging Face (safetensors, MXFP4/W8A16) |
| ZGCM-1.5-27B (base) | ~26,4B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de fidelidad; como modelo generativo, es susceptible a errores factuales, especialmente en tareas de agente con herramientas.
- Cuantizacion: al ser una release W4A8, puede presentar degradacion respecto al modelo base en tareas sensibles a la precision; los benchmarks reportados corresponden a esta version cuantizada, pero no se ofrecen comparaciones con el modelo sin cuantizar.
- Dependencia de software: requiere vLLM 0.31.0 y kernels Humming 0.1.16 especificos, lo que limita la portabilidad a otros stacks de inferencia.
- Contexto largo: la ventana de 262.144 tokens se comparte entre entrada y salida; el uso intensivo de contexto incrementa el consumo de memoria de cache KV.
- Licencia: Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento ni sobre el uso de las imagenes.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Madurez: el modelo tiene pocas descargas y likes (51 descargas, 1 like en el momento de la consulta), lo que sugiere una adopcion temprana y menor validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zgcagi/ZGCM-1.5-27B-MXFP4
- Modelo base: https://huggingface.co/zgcagi/ZGCM-1.5-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/zgcagi/ZGCM-1.5-Data
- Repositorio de inferencia: https://github.com/zgcagi/ZGCM-Infer
- Guia de despliegue en una H100: https://github.com/zgcagi/ZGCM-Infer#deploy-on-one-h100
- Guia de despliegue en chino: https://github.com/zgcagi/ZGCM-Infer/blob/main/docs/deploy-per-token.md
- Resultados de evaluacion W4A8: https://github.com/zgcagi/ZGCM-Infer#evaluation-results
- Tech report: https://arxiv.org/abs/2612.09708
- Pagina del proyecto: https://zgcagi.github.io/ZGCM-1.5/
- Codigo de entrenamiento: https://github.com/zgcagi/ZGCM-1.5
- Video de introduccion: https://zgcagi.github.io/ZGCM-1.5/#video
- Poster: https://zgcagi.github.io/ZGCM-1.5/poster/
- Comunidad WeChat: https://huggingface.co/zgcagi/ZGCM-1.5-27B#wechat-community
