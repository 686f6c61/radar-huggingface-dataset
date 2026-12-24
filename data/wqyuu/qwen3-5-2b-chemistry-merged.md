# WqYuu/Qwen3.5-2B-Chemistry-Merged

## Resumen

Qwen3.5-2B-Chemistry-Merged es un modelo de lenguaje de 2.000 millones de parametros orientado al dominio de la quimica, publicado por el usuario WqYuu en Hugging Face. Se ha construido mediante una fusion (model merge) propia entre el modelo base Qwen/Qwen3.5-2B y el modelo akshaymemane/Qwen3.5-2B-Concise-Reasoning-SFT, ambos de la familia Qwen3.5. El objetivo declarado por el autor es el de responder preguntas y generar texto sobre quimica.

El modelo se presenta en pesos BF16 con la arquitectura Qwen3_5ForCausalLM, ocupa 3,8 GB en el repositorio y cuenta con 1.881.825.088 parametros segun los metadatos del Hub. Se publica bajo licencia Apache 2.0 y es compatible con endpoints de Hugging Face y con la libreria transformers (el autor indica PyTorch 2.12.0 y Transformers 5.20.2 como entorno de referencia).

Su relevancia radica en ser un ejemplo de especializacion de dominio de bajo coste: parte de un modelo de 2B que cabe en GPU de consumo y aplica una fusion de pesos para incorporar comportamiento de razonamiento conciso y conocimiento quimico, sin necesidad de un entrenamiento completo desde cero. Es un modelo recien creado, sin descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only de la familia Qwen3.5) |
| Parametros totales | 1.881.825.088 (aproximadamente 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos nativos en BF16; no se documentan cuantizaciones publicadas (GGUF, AWQ, GPTQ no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForCausalLM, la clase de transformers asociada a la familia Qwen3.5, que corresponde a un transformer decoder-only con atencion causal. El author indica que los pesos se sirven en BF16 y que la plantilla de chat admite el parametro `enable_thinking=False` para desactivar el modo de razonamiento explicito (etiquetas think) en la generacion.

No se ha llevado a cabo un entrenamiento desde cero: el autor describe el proceso como una fusion de modelos ("model-merge") realizada con un metodo propio de fusion sobre dos modelos padre, Qwen/Qwen3.5-2B y akshaymemane/Qwen3.5-2B-Concise-Reasoning-SFT. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO, ni los hiperparametros de la fusion. Tampoco se documenta ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, SSM hibrido, etc.).

## Capacidades

- Generacion de texto conversacional en el dominio de quimica, segun la descripcion del autor ("texto问答" para quimica).
- Razonamiento conciso heredado del modelo padre akshaymemane/Qwen3.5-2B-Concise-Reasoning-SFT.
- Modo de razonamiento explicito desactivable mediante `enable_thinking=False` en la plantilla de chat.
- Soporte de conversaciones multi-turno mediante la plantilla de chat de Qwen3.5.
- Compatibilidad con la API de transformers y con endpoints de Hugging Face.
- Capacidades de tool calling, agentes, vision, audio, matemáticas avanzadas o multilingüismo: no documentadas en la informacion disponible.

## Casos de uso

- Asistencia en consultas de quimica basica: el modelo puede responder preguntas de formulacion, estequiometria o propiedades de compuestos en formato conversacional, aprovechando el ajuste de dominio declarado por el autor.
- Apoyo educativo en asignaturas de quimica: generacion de explicaciones paso a paso con razonamiento conciso, utili para tutoria automatizada en entornos academicos.
- Prototipado de chatbots especializados: al ser un modelo de 2B en BF16 (3,8 GB), puede desplegarse en una unica GPU de consumo para validar productos conversacionales de nicho antes de escalar a modelos mayores.
- Extraccion y resumen de informacion tecnica: resumir fichas de seguridad, procedimientos de laboratorio o articulos de quimica en texto estructurado.
- Generacion de borradores de documentacion tecnica: redaccion de descripciones de reacciones, protocolos o notas de laboratorio a partir de indicaciones breves.
- Evaluacion de tecnicas de model merging: al ser un ejemplo documentado de fusion de dos modelos Qwen3.5-2B, sirve como referencia para experimentos reproducibles de fusion de pesos en un entorno de recursos limitados.
- Integracion en pipelines de transformers: carga directa con `Qwen3_5ForCausalLM.from_pretrained` y `device_map="auto"` para pruebas de inferencia en notebooks o scripts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,8 GB solo para los pesos, mas activaciones y cache KV; en la practica, entre 5 y 8 GB segun la longitud de contexto y el batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; A100, H100 o L40S para despliegues de mayor throughput.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; en GPUs de 8 GB puede requerir cuantizacion o batch reducido.
- Opciones de despliegue: transformers (entorno de referencia del autor: PyTorch 2.12.0 y Transformers 5.20.2), endpoints de Hugging Face (el modelo esta marcado como endpoints_compatible); vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WqYuu/Qwen3.5-2B-Chemistry-Merged | ~2B (1.881.825.088) | no disponible | Quimica (fusion) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B | ~2B | no disponible | Generalista | Apache 2.0 (segun modelo base) | Hugging Face |
| akshaymemane/Qwen3.5-2B-Concise-Reasoning-SFT | ~2B | no disponible | Razonamiento conciso | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 valoraciones en el momento de redactar la ficha: no existe validacion comunitaria de su calidad ni de su comportamiento en produccion.
- La model card no documenta el dataset de entrenamiento ni el metodo de fusion, por lo que no es posible evaluar sesgos, cobertura del dominio quimico ni riesgo de olvido catastrofico de las capacidades generales del modelo base.
- Al ser una fusion de pesos, el riesgo de alucinacion en datos quimicos concretos (constantes, nombres IUPAC, reacciones) es relevante y no se ha medido con benchmarks.
- No se documentan los idiomas soportados; la model card esta redactada en chino e ingles, pero no se garantiza un rendimiento uniforme en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a las licencias y avisos de los modelos padre (LICENSE y NOTICE del repositorio y paginas de los modelos upstream), que deben revisarse antes de un despliegue comercial.
- La longitud de contexto no esta publicada, lo que impide planificar casos de uso con documentos largos.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), por lo que el despliegue en hardware muy limitado requeriria convertir los pesos.
- La compatibilidad con endpoints de Hugging Face es declarada por los metadatos, pero no se ha verificado con trafico real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WqYuu/Qwen3.5-2B-Chemistry-Merged
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo padre akshaymemane/Qwen3.5-2B-Concise-Reasoning-SFT: https://huggingface.co/akshaymemane/Qwen3.5-2B-Concise-Reasoning-SFT
