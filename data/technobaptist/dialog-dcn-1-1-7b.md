# TechnoBaptist/Dialog-DCN-1-1.7B

## Resumen

Dialog-DCN-1-1.7B es un modelo de decisión sobre audio desarrollado por PolyAI (TechnoBaptist en el Hub), la variante más pequena de la familia Dialog-DCN-1. A diferencia de un modelo de reconocimiento de voz al uso, responde preguntas de opción múltiple sobre el contenido de un audio (por ejemplo, una llamada telefónica): se le presenta una pregunta con varias respuestas posibles y devuelve la opción con mayor probabilidad. Esto lo convierte en una pieza pensada para agentes de voz en producción, donde hay que decidir en tiempo real si el interlocutor ha terminado de hablar, si ha mostrado intención de compra o si la llamada debe escalarse.

El modelo se obtiene mediante fine-tuning de Qwen3-ASR-1.7B y conserva la arquitectura multimodal de audio del modelo base, con 2.038.052.480 parámetros totales segun los metadatos del Hub. Con 1.7B de parámetros, es la opción más ligera de la familia, que también incluye variantes de 7B, 30B-A3B (MoE) y E4B; esta última versión solo se distribuye en bf16 porque, segun el autor, la cuantización a 4 bits no aporta velocidad a un modelo tan pequeno.

Su relevancia actual radica en que ofrece un modelo abierto (Apache 2.0) especializado en toma de decisiones sobre audio en streaming, un nicho tradicionalmente cubierto por soluciones propietarias. La familia incluye un servidor de streaming y un benchmark propio (EARS-bench), lo que facilita su evaluación e integración en pipelines de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de audio (fine-tune de Qwen3-ASR-1.7B) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (no hay pesos de 4 bits para esta talla) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B, un modelo de reconocimiento automatico del habla de la familia Qwen3, y se ajusta mediante fine-tuning supervisado para una tarea de clasificacion sobre opciones: dada una entrada de audio y una pregunta con un conjunto de respuestas candidatas, el modelo puntua cada opcion y devuelve la de mayor probabilidad. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no esta en la arquitectura interna sino en el planteamiento de uso: el modelo esta disenado para operar sobre audio en streaming, de modo que se le pueden ir formulando preguntas mientras una llamada esta en curso, no solo sobre grabaciones ya cerradas. La familia incluye pesos en bf16 y, para las tallas mayores, pesos cuantizados GPTQ W4A16 (group size 32) recomendados sobre vLLM; para la talla 1.7B solo existe bf16.

## Capacidades

- Clasificacion de audio mediante preguntas de opcion multiple: el modelo devuelve la opcion con mayor probabilidad entre las candidatas.
- Analisis de conversaciones telefonicas y llamadas en curso (deteccion de intencion, turnos, escalado).
- Procesamiento de audio en streaming ademas de grabaciones completas.
- Integracion con el servidor de streaming y el codigo de PolyAI para agentes de voz.
- Compatible con endpoints del Hub (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas ni tool calling.

## Casos de uso

- Deteccion de fin de turno en agentes de voz: el modelo puede responder a preguntas del tipo "¿ha terminado de hablar el usuario?" sobre el audio en streaming, lo que permite gestionar la alternancia de turnos en un bot telefonico con baja latencia.
- Clasificacion de intencion en atencion al cliente: dada una llamada, se formulan preguntas de opcion multiple ("¿pide facturacion, soporte tecnico o baja?") y se usa la opcion mas probable para enrutar el caso al departamento adecuado.
- Enrutamiento y triaje de llamadas entrantes: sobre el audio de los primeros segundos, decidir si la llamada debe ir a un agente humano, a un bot o a una cola de espera.
- Control de calidad de conversaciones: analizar grabaciones para responder preguntas como "¿el agente ofrecio la solucion acordada?" o "¿se produjo una queja explicita?", usando las opciones como etiquetas.
- Deteccion de sentimiento o frustracion en tiempo real: preguntar al modelo si el interlocutor suena molesto, para activar escalado a supervisor.
- Verificacion de cumplimiento en llamadas: comprobar si se ha dado el aviso de grabacion o si se ha solicitado consentimiento, formulando la pregunta sobre el audio de la llamada.
- Segmentacion de llamadas para analitica: etiquetar tramos de audio segun el tipo de interaccion para alimentar paneles de analitica.

## Benchmarks y rendimiento

La model card publica resultados de precision (accuracy) de la familia Dialog-DCN-1 sobre cinco benchmarks, incluido el propio EARS-bench. Los datos de la talla 1.7B son los siguientes:

| Modelo | Overall | EARS-bench | AudioDecisionBench | MMAU | MMSU | MMAR |
|---|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B | 0.786 | 0.911 | 0.817 | 0.727 | 0.814 | 0.662 |
| Dialog-DCN-1-7B | 0.754 | 0.890 | 0.813 | 0.695 | 0.760 | 0.614 |
| Dialog-DCN-1-1.7B | 0.711 | 0.881 | 0.784 | 0.642 | 0.693 | 0.556 |
| Dialog-DCN-1-E4B | 0.669 | 0.877 | 0.769 | 0.569 | 0.671 | 0.457 |

La puntuacion Overall es la media de los cinco benchmarks; AudioDecisionBench se evalua sobre sus 1.989 preguntas publicas y MMAU sobre su conjunto test-mini de 1.000 preguntas. La respuesta del modelo se toma como la opcion de mayor probabilidad. No se han publicado en la informacion disponible resultados de benchmarks clasicos de texto (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4 GB solo para pesos (2.038 millones de parametros a 2 bytes), mas memoria para activaciones y buffer de audio; en la practica se recomienda reservar al menos 6-8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; A100 y H100 para despliegues de alta concurrencia; RTX 4090, RTX 3090, RTX 4080 y similares para desarrollo y produccion a menor escala.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, etc.).
- Opciones de despliegue: transformers (libreria nativa), vLLM (recomendado por el autor para las tallas mayores; la talla 1.7B solo tiene bf16), servidor de streaming propio de PolyAI en GitHub. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (benchmarks DCN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialog-DCN-1-1.7B | 2.038 M | no disponible | 0.711 | Apache 2.0 | Hugging Face, bf16 |
| Dialog-DCN-1-7B | 7B | no disponible | 0.754 | Apache 2.0 | Hugging Face, bf16 y W4A16 |
| Dialog-DCN-1-30B-A3B | 30B (MoE, 3B activos) | no disponible | 0.786 | Apache 2.0 | Hugging Face, bf16 y W4A16 |
| Dialog-DCN-1-E4B | no disponible | no disponible | 0.669 | Apache 2.0 | Hugging Face, bf16 y W4A16 |

La comparativa directa con modelos de otras familias no esta disponible en la informacion proporcionada; la model card remite a la pagina del modelo para ver la comparacion con otros modelos.

## Limitaciones y advertencias

- El modelo esta especializado en preguntas de opcion multiple sobre audio; no es un modelo generativo de texto libre ni un asistente conversacional general.
- Al devolver la opcion de mayor probabilidad, la calidad depende de que las opciones candidatas cubran correctamente el espacio de respuestas; preguntas mal formuladas o opciones ambiguas degradan el resultado.
- Riesgo de alucinacion: aunque el formato de salida restringe la respuesta a las opciones dadas, el modelo puede asignar alta probabilidad a una opcion incorrecta cuando el audio es ruidoso o ambiguo.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (o de los idiomas vistos en el fine-tuning) no esta garantizado.
- Longitud de contexto no disponible; no se puede asumir soporte para llamadas de duracion arbitraria sin segmentacion.
- La talla 1.7B solo se distribuye en bf16; no hay pesos cuantizados oficiales, lo que limita optimizaciones de memoria en GPUs pequenas.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar el archivo NOTICE, que nombra el modelo base y su licencia.
- El modelo base Qwen3-ASR-1.7B tiene sus propias limitaciones y sesgos, heredados por este fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/TechnoBaptist/Dialog-DCN-1-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Pagina del modelo: https://poly.ai/dialog-dcn-1
- Codigo en GitHub: https://github.com/PolyAI-LDN/dialog-dcn-1
- Coleccion de todas las tallas: https://huggingface.co/collections/PolyAI/dialog-dcn-1-6b17202d7673b011a1c72912
- Benchmark EARS-bench: https://huggingface.co/datasets/PolyAI/EARS-bench
- Dialog-DCN-1-7B: https://huggingface.co/PolyAI/Dialog-DCN-1-7B
- Dialog-DCN-1-30B-A3B: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B
- Dialog-DCN-1-E4B: https://huggingface.co/PolyAI/Dialog-DCN-1-E4B
- Qwen2.5-Omni-7B (base de la talla 7B): https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Qwen3-Omni-30B-A3B-Instruct (base de la talla 30B): https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Gemma 4 E4B (base de la talla E4B): https://huggingface.co/google/gemma-4-E4B-it
