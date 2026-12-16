# racermithu/Dialog-DCN-1-30B-A3B-W4A16

## Resumen

Dialog-DCN-1-30B-A3B-W4A16 es una cuantizacion de 4 bits (GPTQ W4A16, group size 32) del modelo PolyAI/Dialog-DCN-1-30B-A3B, un modelo de decision sobre audio desarrollado por PolyAI. No es un modelo generativo de texto al uso: responde preguntas de opcion multiple sobre audio (por ejemplo, una llamada telefonica) a partir del propio audio, tanto sobre grabaciones completas como de forma continua mientras una llamada en directo se esta transmitiendo.

El modelo base deriva de Qwen3-Omni-30B-A3B-Instruct, por lo que hereda una arquitectura Mixture-of-Experts con aproximadamente 30.000 millones de parametros totales y unos 3.000 millones activos por token, junto con capacidades de comprension de audio y habla. La cuantizacion W4A16 reduce el peso en disco y la memoria de inferencia, y el autor recomienda desplegar la version de 4 bits en vLLM.

Su relevancia actual radica en que cubre un nicho poco servido: modelos abiertos disenados especificamente para tomar decisiones estructuradas sobre audio en tiempo real, orientados a agentes de voz. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen3_omni_moe, derivada de Qwen3-Omni-30B-A3B-Instruct) |
| Parametros totales | No disponible de forma verificada; el nombre indica 30B-A3B (30.000 millones totales, 3.000 millones activos) |
| Parametros activos | No disponible de forma verificada; el nombre indica A3B (aproximadamente 3.000 millones activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ W4A16, 4 bits, group size 32 (compressed-tensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3-Omni-30B-A3B-Instruct, un modelo multimodal de arquitectura Mixture-of-Experts con aproximadamente 30.000 millones de parametros totales y unos 3.000 millones activos por token. La variante publicada aqui aplica cuantizacion GPTQ de 4 bits con activaciones en 16 bits (W4A16) y tamano de grupo 32, empaquetada con compressed-tensors para su carga en transformers y vLLM.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas mas alla de la propia cuantizacion. El modelo esta orientado a una tarea de clasificacion de audio: dada una pregunta de opcion multiple sobre un audio, el modelo selecciona la opcion con mayor probabilidad. El repo ocupa 20,5 GB.

## Capacidades

- Respuesta a preguntas de opcion multiple sobre audio, tanto sobre grabaciones completas como en streaming durante llamadas en directo.
- Comprension de audio y habla (pipeline audio-classification, tags text-to-audio, audio, speech).
- Toma de decisiones estructuradas orientada a agentes de voz.
- Capacidad de procesar audio en tiempo real mediante un servidor de streaming (documentado en el repositorio de GitHub).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enrutamiento de llamadas en centros de contacto: el modelo puede clasificar el motivo de una llamada a partir del audio y dirigirla al departamento adecuado, gracias a su capacidad de responder preguntas de opcion multiple sobre audio en streaming.
- Deteccion de intencion en agentes de voz: durante una llamada en directo, el modelo puede evaluar continuamente el estado de la conversacion y decidir la siguiente accion del agente.
- Control de calidad de grabaciones: analisis automatico de llamadas grabadas para verificar cumplimiento de guiones o identificar patrones de riesgo mediante preguntas estructuradas.
- Moderacion de contenido en audio: clasificacion de grabaciones segun categorias predefinidas de opcion multiple.
- Analisis de encuestas telefonicas: extraccion de respuestas categorizadas a partir de audio sin necesidad de transcripcion intermedia.
- Sistemas de atencion al cliente automatizada: integracion en pipelines de voz para evaluar el audio entrante y seleccionar respuestas o rutas de escalado.
- Investigacion en comprension de audio: uso como modelo de referencia para evaluar decisiones sobre audio en dominios como EARS-bench o AudioDecisionBench.

## Benchmarks y rendimiento

Resultados de exactitud (mayor es mejor) publicados en la model card para el modelo base Dialog-DCN-1-30B-A3B:

| Modelo | Overall | EARS-bench | AudioDecisionBench | MMAU | MMSU | MMAR |
|---|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B | 0.786 | 0.911 | 0.817 | 0.727 | 0.814 | 0.662 |
| Dialog-DCN-1-7B | 0.754 | 0.890 | 0.813 | 0.695 | 0.760 | 0.614 |
| Dialog-DCN-1-1.7B | 0.711 | 0.881 | 0.784 | 0.642 | 0.693 | 0.556 |
| Dialog-DCN-1-E4B | 0.669 | 0.877 | 0.769 | 0.569 | 0.671 | 0.457 |

Notas: Overall es la media de los cinco benchmarks. AudioDecisionBench se evalua sobre sus 1.989 preguntas publicas y MMAU sobre su conjunto test-mini de 1.000 preguntas. La respuesta del modelo es la opcion a la que asigna mayor probabilidad. No se han publicado resultados de benchmarks especificos para la version cuantizada W4A16 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 20,5 GB en disco, lo que da una referencia del peso de los pesos cuantizados, pero no se ha verificado el consumo real en memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor recomienda desplegar la version de 4 bits en vLLM.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (recomendado por el autor para los pesos de 4 bits), transformers con compressed-tensors. El servidor de streaming se documenta en el repositorio de GitHub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B (este, W4A16) | 30B-A3B (MoE) | No disponible | 0.786 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-7B | 7B | No disponible | 0.754 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-1.7B | 1.7B | No disponible | 0.711 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-E4B | E4B | No disponible | 0.669 | Apache 2.0 | Hugging Face |

La comparativa mas directa son las otras tallas de la misma familia Dialog-DCN-1, todas con licencia Apache 2.0. No se dispone de datos de modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el modelo responde seleccionando la opcion con mayor probabilidad entre opciones predefinidas, por lo que el riesgo se manifiesta como clasificacion erronea mas que como texto inventado; no se documentan tasas de error especificas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0, con NOTICE que nombra el modelo base (tambien Apache 2.0); no se documentan restricciones adicionales para uso comercial.
- Caveats para produccion: la version cuantizada W4A16 puede degradar ligeramente la precision respecto al modelo bf16, aunque no se han publicado datos comparativos. La model card advierte que al cargar el E4B en bf16 en transformers aparece un aviso de 54 pesos no usados (k_proj, v_proj y k_norm de las capas 24 a 41 con KV compartida), que vLLM necesita y transformers no usa; el aviso es seguro de ignorar. El modelo esta disenado para tareas de decision sobre audio y no como generador de texto general.

## Enlaces

- Hugging Face: https://huggingface.co/racermithu/Dialog-DCN-1-30B-A3B-W4A16
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B
- Version 4-bit oficial: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B-W4A16
- Codigo en GitHub: https://github.com/PolyAI-LDN/dialog-dcn-1
- Pagina del modelo: https://poly.ai/dialog-dcn-1
- Coleccion Dialog-DCN-1: https://huggingface.co/collections/PolyAI/dialog-dcn-1-6b17202d7673b011a1c72912
- Benchmark EARS-bench: https://huggingface.co/datasets/PolyAI/EARS-bench
- Modelo base original (Qwen3-Omni): https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
