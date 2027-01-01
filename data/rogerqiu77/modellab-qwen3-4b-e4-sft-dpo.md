# rogerqiu77/modellab-qwen3-4b-e4-sft-dpo

## Resumen
E4 es un adaptador LoRA (con entrenamiento QLoRA y posterior DPO) publicado por el usuario rogerqiu77 bajo el paraguas del proyecto ModelLab, pensado para respuestas de atencion al cliente de una tienda online ficticia llamada Sahara. El adaptador se monta sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 (una revision fijada del repositorio de Qwen), por lo que hereda la arquitectura, el tamano de 4.000 millones de parametros y la ventana de contexto del modelo base, aunque el adaptador en si solo anade pesos de bajo rango y no modifica la arquitectura subyacente.

El entrenamiento consistio en una fase SFT con QLoRA de 4 bits sobre 300 ejemplos de soporte revisados, seguida de una fase de optimizacion de preferencias directas (DPO) sobre 160 pares de preferencia con beta igual a 0,1. El resultado es un adaptador especializado en redactar respuestas breves de soporte cuando se le proporcionan en el prompt los hechos del caso y la politica aplicable.

Su relevancia es limitada pero ilustrativa: es un ejemplo reproducible y bien documentado de un pipeline SFT+DPO sobre un modelo pequeno de 4B, con codigo de evaluacion publico, aunque no cuenta con descargas ni validacion de la comunidad en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B en el modelo base; adaptador LoRA de bajo rango (tamano de repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion y computo BF16 (configuracion evaluada); el adaptador se puede cargar sobre el base en BF16 o cuantizado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) con adapter_config.json, libreria PEFT |

## Arquitectura y entrenamiento
El adaptador se entrena sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros de la familia Qwen3. E4 no altera la arquitectura: es un adaptador LoRA cargado con PEFT, entrenado con QLoRA en 4 bits NF4 con doble cuantizacion y computo en BF16, sobre la revision fijada `cdbee75f17c01a7cc42f958dc650907174af0554` del modelo base.

El pipeline del proyecto ModelLab (etapa 36, checkpoint seleccionado) entrenó primero el adaptador E2 sobre 300 ejemplos de soporte revisados y despues continuo el mismo adaptador con DPO sobre 160 pares de preferencia con beta 0,1. La evaluacion se realizo con pesos base en 4 bits NF4, doble cuantizacion, BF16, plantilla de chat original de Qwen, decodificacion greedy y un maximo de 128 tokens nuevos. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo filtros de seguridad adicionales.

## Capacidades
- Generacion de texto en espanol o ingles segun el prompt (idiomas soportados no disponibles explicitamente).
- Redaccion de respuestas breves de atencion al cliente cuando se le suministran hechos del caso y politicas en el propio prompt.
- Seguimiento de instrucciones de formato corto (respuestas concisas, maximo 128 tokens en la evaluacion).
- Hereda del modelo base Qwen3-4B-Instruct-2507 sus capacidades generales de instruccion, aunque el adaptador esta especializado en el dominio de soporte de Sahara.
- No se documenta soporte explicito de tool calling, modo thinking, vision, audio ni razonamiento multi-paso mas alla de lo que ofrece el modelo base.
- No se documenta comportamiento de agente ni planificacion multi-paso.

## Casos de uso
- Borradores de respuestas de soporte para devoluciones: el modelo recibe en el prompt los hechos del caso (por ejemplo, un portatil sin abrir entregado hace 12 dias) y la politica aplicable (por ejemplo, RET-01, 30 dias naturales) y genera una respuesta breve y consistente con la politica.
- Clasificacion y redaccion dentro de un flujo de ticketing: se puede integrar como generador de borradores que un agente humano revisa antes de enviar, aprovechando la ventana de 128 tokens nuevos para respuestas cortas.
- Pruebas de regresion de politicas de atencion al cliente: dado que el codigo de evaluacion esta publico, se puede usar E4 como referencia para comparar cambios de politica o de plantilla de prompt en un banco de casos sinteticos.
- Ejemplo docente de pipeline SFT+DPO: sirve para ilustrar como adaptar un modelo de 4B con QLoRA y DPO en un dominio acotado, con trazabilidad de revisiones y configuracion de cuantizacion reproducible.
- Prototipado de asistentes de comercio electronico en entornos de bajo presupuesto: al ser un adaptador sobre un base de 4B cuantizable a 4 bits, cabe en una GPU consumer y permite iterar rapidamente sobre prompts y politicas.
- Evaluacion interna de tecnicas de alineacion: el proyecto expone resultados de evaluacion por etapa, lo que permite usar E4 como linea base para experimentar con beta de DPO, datasets de preferencia o regimenes de cuantizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a los resultados del proyecto ModelLab (etapa 36) y al codigo de evaluacion, pero no se proporcionan cifras numericas en la informacion suministrada.

## Requisitos de hardware
- VRAM estimada para inferencia: con el base en 4 bits NF4 y doble cuantizacion, aproximadamente 2,5-3,5 GB de pesos mas overhead de activaciones y KV cache; en BF16 el base requiere del orden de 8 GB de pesos.
- GPU recomendadas: cualquier GPU CUDA con soporte BF16, como RTX 4090, RTX 3090, A10G, L4, A100 o H100; el ejemplo de carga usa `device_map={"": 0}` con una sola GPU.
- Cabe en GPU consumer: si, en GPUs con al menos 8 GB de VRAM en 4 bits (por ejemplo RTX 3060 Ti, RTX 4070, RTX 4090); en BF16 se recomienda 12 GB o mas.
- Opciones de despliegue: el flujo documentado usa Transformers + PEFT + Accelerate + bitsandbytes + huggingface-hub; tambien es posible fusionar el adaptador en el base y servir con vLLM, TGI o llama.cpp tras convertir a GGUF, aunque esa ruta no esta documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rogerqiu77/modellab-qwen3-4b-e4-sft-dpo | 4B (base) + adaptador LoRA | no disponible | Adaptador LoRA SFT+DPO | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en la informacion | Modelo base denso | Apache 2.0 | Hugging Face |
| Adaptadores LoRA genericos sobre Qwen3-4B de la comunidad | 4B (base) | no disponible | Adaptadores LoRA | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativos entre E4 y el modelo base ni con otros adaptadores, por lo que la comparativa se limita a parametros, tipo de artefacto y licencia.

## Limitaciones y advertencias
- El adaptador esta entrenado sobre datos sinteticos de una tienda ficticia (Sahara) y un conjunto muy pequeno (300 ejemplos SFT y 160 pares de preferencia), lo que limita su generalizacion fuera de ese dominio.
- Riesgo de alucinacion de politicas o hechos no suministrados: el propio autor recomienda proporcionar siempre la politica y los hechos del caso en el prompt y verificar las decisiones antes de actuar.
- No hay datos publicados sobre sesgos, idiomas soportados, contexto maximo efectivo ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 debe cumplir su propia licencia y avisos.
- Requiere fijar `adapter_revision` a un commit completo para reproducir una release concreta; el ejemplo usa `main`, lo que puede cambiar entre ejecuciones.
- Riesgo de dependencia de la revision fijada del base (`cdbee75f17c01a7cc42f958dc650907174af0554`): usar otra revision puede degradar la calidad.
- No apto para produccion sin revision humana: la evaluacion se limita a casos sinteticos y generacion greedy con 128 tokens nuevos.
- No se documenta soporte de tool calling, vision ni funciones de agente; no asumir estas capacidades.

## Enlaces
- Hugging Face: https://huggingface.co/rogerqiu77/modellab-qwen3-4b-e4-sft-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Revision fijada del base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Resultados del proyecto ModelLab: https://github.com/rogerqiu7/ModelLab/blob/main/results.md#stage-36--selected-checkpoint-and-final-evaluation-settings
- Codigo de evaluacion ModelLab: https://github.com/rogerqiu7/ModelLab/tree/main/evaluation
