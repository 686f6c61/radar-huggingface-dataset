# PolyAI/Dialog-DCN-1-30B-A3B

## Resumen

Dialog-DCN-1-30B-A3B es un modelo de decision sobre audio de la familia Dialog-DCN-1, desarrollada por PolyAI. No es un modelo generativo de texto al uso: es un modelo de decision de opcion multiple que, dado un audio (por ejemplo, una llamada telefonica), responde a preguntas sobre ese audio eligiendo la opcion con mayor probabilidad. Puede operar sobre grabaciones ya existentes o sobre llamadas en directo en streaming.

Se trata de un fine-tune de Qwen/Qwen3-Omni-30B-A3B-Instruct, con arquitectura MoE (qwen3_omni_moe) y 31.719.205.488 parametros totales segun los metadatos del Hub. El modelo esta pensado para agentes de voz y sistemas de decision en tiempo real sobre audio conversacional, un nicho donde la mayoria de los modelos omni se usan para transcripcion o generacion, no para clasificar decisiones directamente desde la senal de audio.

Su relevancia actual radica en que PolyAI publica pesos abiertos bajo licencia Apache 2.0, junto con un servidor de streaming y un benchmark propio (EARS-bench), lo que permite desplegar modelos de decision sobre audio en infraestructura propia sin depender de APIs cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_omni_moe (MoE, fine-tune de Qwen3-Omni-30B-A3B-Instruct) |
| Parametros totales | 31.719.205.488 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 y GPTQ W4A16 (grupo 32) para la variante 30B-A3B |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Omni-30B-A3B-Instruct, un modelo omni de Qwen con arquitectura MoE (etiqueta `qwen3_omni_moe` en el Hub). Dialog-DCN-1-30B-A3B es un fine-tune de ese modelo base orientado a una tarea concreta: responder preguntas de opcion multiple sobre audio, seleccionando la opcion con mayor probabilidad. El pipeline declarado en el Hub es `audio-classification`, lo que confirma que el uso previsto es la clasificacion/decision, no la generacion libre de texto.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas del fine-tune mas alla del propio modelo base. La model card si indica que la familia se diseno para funcionar en streaming, con un servidor dedicado en el repositorio de GitHub, y que la variante 30B-A3B se recomienda en cuantizacion 4-bit (GPTQ W4A16) sobre vLLM.

## Capacidades

- Decision de opcion multiple sobre audio: dado un audio y una pregunta, el modelo devuelve la opcion mas probable.
- Procesamiento de audio en streaming: puede responder preguntas mientras una llamada en directo esta entrando.
- Analisis de grabaciones de llamadas telefonicas y audio conversacional.
- Modelo omni heredado de Qwen3-Omni, con soporte de entrada de audio (el pipeline es audio-classification).
- Integracion con vLLM para despliegue de alto rendimiento, segun la model card.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documenta soporte de tool calling, agentes multi-paso ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Enrutamiento de llamadas en atencion al cliente: el modelo escucha el audio de la llamada y responde a preguntas como "¿el cliente quiere cancelar o modificar su pedido?", permitiendo dirigir la llamada al departamento adecuado sin transcripcion intermedia.
- Control de calidad de agentes de voz: sobre grabaciones de llamadas, se formulan preguntas de opcion multiple (por ejemplo, "¿el agente verifico la identidad del cliente?") y el modelo clasifica cada llamada para auditoria automatica.
- Deteccion de intencion en tiempo real en voice agents: integrado en el servidor de streaming de PolyAI, el modelo puede responder mientras la conversacion avanza, habilitando decisiones de dialogo sin esperar a que termine la llamada.
- Analisis de sentimiento y satisfaccion en audio: preguntas del tipo "¿el cliente suena satisfecho, neutro o molesto?" sobre el audio original, capturando tono y prosodia que se pierden en una transcripcion.
- Moderacion y cumplimiento en centros de llamadas: clasificar llamadas segun criterios regulatorios (por ejemplo, si se ofrecio la informacion obligatoria) mediante preguntas de opcion multiple sobre el audio.
- Investigacion en modelos de decision sobre audio: el modelo sirve como referencia abierta para comparar con otros enfoques en benchmarks como EARS-bench, AudioDecisionBench, MMAU, MMSU y MMAR.
- Extraccion de informacion estructurada de llamadas: combinar varias preguntas de opcion multiple para construir un registro estructurado de cada llamada sin pipeline de ASR mas LLM de texto.

## Benchmarks y rendimiento

Resultados de precision (accuracy, mayor es mejor) publicados en la model card:

| Modelo | Overall | EARS-bench | AudioDecisionBench | MMAU | MMSU | MMAR |
|---|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B | 0.786 | 0.911 | 0.817 | 0.727 | 0.814 | 0.662 |
| Dialog-DCN-1-7B | 0.754 | 0.890 | 0.813 | 0.695 | 0.760 | 0.614 |
| Dialog-DCN-1-1.7B | 0.711 | 0.881 | 0.784 | 0.642 | 0.693 | 0.556 |
| Dialog-DCN-1-E4B | 0.669 | 0.877 | 0.769 | 0.569 | 0.671 | 0.457 |

Notas de la model card: "Overall" es la media de los cinco benchmarks; AudioDecisionBench se evalua sobre sus 1.989 preguntas publicas y MMAU sobre su conjunto test-mini de 1.000 preguntas; la respuesta del modelo es la opcion a la que asigna mayor probabilidad. No se publican en la informacion disponible comparativas numericas frente a modelos externos a la familia Dialog-DCN-1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, el repositorio ocupa 63,5 GB (pesos bf16 mas otros artefactos), y la variante 4-bit GPTQ W4A16 reduce sustancialmente el requisito frente a bf16.
- La model card recomienda las versiones 4-bit (GPTQ W4A16, grupo 32) sobre vLLM para el 30B-A3B.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: vLLM (recomendado por el autor), Transformers (libreria declarada en el Hub) y el servidor de streaming del repositorio GitHub de PolyAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card incluye comparativas dentro de la propia familia Dialog-DCN-1 (ver tabla de benchmarks). No se dispone de datos comparativos frente a modelos externos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Overall (benchmarks propios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B | 31.719.205.488 | no disponible | 0.786 | Apache 2.0 | Hugging Face (PolyAI) |
| Dialog-DCN-1-7B | no disponible | no disponible | 0.754 | Apache 2.0 | Hugging Face (PolyAI) |
| Dialog-DCN-1-1.7B | no disponible | no disponible | 0.711 | Apache 2.0 | Hugging Face (PolyAI) |
| Dialog-DCN-1-E4B | no disponible | no disponible | 0.669 | Apache 2.0 | Hugging Face (PolyAI) |

Modelos externos comparables (por ejemplo, otros modelos omni de audio para decision o clasificacion): no disponible.

## Limitaciones y advertencias

- El modelo esta disenado para preguntas de opcion multiple sobre audio; no es un generador de texto libre ni un asistente conversacional general.
- No se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: al tratarse de un modelo de seleccion de opcion, el riesgo se manifiesta como eleccion incorrecta de opcion cuando el audio es ambiguo o la pregunta no es respondible; no se aportan tasas de error especificas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones habituales de atribucion y avisos; el modelo base Qwen3-Omni-30B-A3B-Instruct tambien es Apache 2.0 segun la model card.
- Advertencia tecnica de la model card: al cargar la variante bf16 E4B en Transformers aparece un aviso de 54 pesos no utilizados (k_proj, v_proj y k_norm de las capas KV-shared 24 a 41); vLLM necesita esas copias para cargar el checkpoint y Transformers no las usa, por lo que el aviso es seguro de ignorar. Esta nota se refiere a la variante E4B, no al 30B-A3B.
- Para produccion en streaming, el autor remite al servidor del repositorio GitHub y a la guia de preguntas; no se detallan garantias de latencia en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B
- Variante 4-bit: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Codigo en GitHub: https://github.com/PolyAI-LDN/dialog-dcn-1
- Coleccion Dialog-DCN-1: https://huggingface.co/collections/PolyAI/dialog-dcn-1-6b17202d7673b011a1c72912
- Benchmark EARS-bench: https://huggingface.co/datasets/PolyAI/EARS-bench
- Pagina del modelo: https://poly.ai/dialog-dcn-1
