# pranil00/ONIX-Yi-1.5-6B-Chat-GGUF

## Resumen

ONIX-Yi-1.5-6B-Chat-GGUF es una cuantizacion en formato GGUF (concretamente Q4_K_M) del modelo 01-ai/Yi-1.5-6B-Chat, publicada por el usuario pranil00 bajo la etiqueta de comunidad "ONIX". No se trata de un modelo entrenado desde cero, sino de una conversion de pesos del Yi-1.5-6B-Chat original de la empresa china 01.AI a un formato optimizado para inferencia local con llama.cpp y Ollama. El objetivo es permitir ejecutar un modelo conversacional de 6.061.035.520 parametros en hardware de consumo, reduciendo el peso de los pesos a 3,42 GB.

El modelo base Yi-1.5-6B-Chat es un transformer denso de la familia Yi-1.5, disenado para generacion de texto y conversacion multilingue, con licencia Apache 2.0. Esta cuantizacion hereda las capacidades del modelo original, pero anade la ventaja practica de un formato de pesos comprimido y ampliamente soportado por el ecosistema de inferencia local (llama.cpp, Ollama, LM Studio, etc.).

La relevancia de esta ficha es doble: por un lado, documenta una opcion concreta para desplegar Yi-1.5-6B-Chat en entornos con recursos limitados; por otro, advierte de que se trata de una publicacion de comunidad con escasa documentacion (0 likes, 249 descargas, sin datos de benchmarks propios ni idiomas declarados), por lo que conviene verificar la integridad de los pesos antes de usarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Yi-1.5-6B-Chat) |
| Parametros totales | 6.061.035.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Yi-1.5-6B-Chat) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Esta publicacion no entrena ningun modelo: es una cuantizacion del checkpoint 01-ai/Yi-1.5-6B-Chat. Por tanto, la arquitectura corresponde integramente al modelo base: un transformer denso de 6.061.035.520 parametros de la familia Yi-1.5 de 01.AI, que en su version original fue entrenado con un corpus multilingue (con enfasis en chino e ingles) y ajustado mediante tecnicas de alineacion conversacional (SFT y preferencia) segun la documentacion del modelo base.

La unica aportacion tecnica de esta ficha es el proceso de cuantizacion: conversion de los tensores originales a formato GGUF con el esquema Q4_K_M (cuantizacion de 4 bits con mezcla de precision, manteniendo en mayor precision las capas mas sensibles), realizada, segun la model card, en Apple Silicon con Metal y verificada mediante llama.cpp. El autor afirma que la conversion de tensores es "autentica", pero no aporta hashes, logs de conversion ni comparativas de perplejidad frente al modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Yi-1.5-6B-Chat.
- Razonamiento general y respuesta a instrucciones en formato chat.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas en esta cuantizacion).
- Soporte multilingue: no declarado en esta publicacion; el modelo base Yi-1.5 cubre principalmente chino e ingles.
- Tool calling / function calling: no documentado en esta ficha; no se garantiza en la cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, vision o audio: no disponibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere uso con infraestructura de inferencia tipo Hugging Face Endpoints, aunque no se detalla.

## Casos de uso

- Prototipado local de asistentes conversacionales: gracias a sus 3,42 GB en Q4_K_M, el modelo puede cargarse en un portatil con GPU de consumo y usarse para validar flujos de chat antes de migrar a un modelo mayor o a una API.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ser GGUF, puede ejecutarse en CPU con llama.cpp, lo que permite tener un asistente de texto en equipos modestos para tareas de redaccion y resumen.
- Generacion de codigo en entornos aislados: al poder ejecutarse offline con llama.cpp u Ollama, encaja en equipos con requisitos de confidencialidad donde no se permite enviar codigo a APIs externas.
- Educacion e investigacion: sirve como banco de pruebas para experimentar con cuantizacion Q4_K_M y comparar la calidad frente al checkpoint original en FP16.
- Chatbot de soporte interno de baja concurrencia: para volumenes pequenos y respuestas no criticas, un modelo de 6B cuantizado puede cubrir consultas sobre documentacion interna.
- Pruebas de integracion con Ollama: el comando `ollama run pranil00/ONIX-Yi-1.5-6B-Chat-GGUF` permite incorporar el modelo a pipelines de evaluacion de prompts sin infraestructura adicional.
- Generacion de texto creativo y resumenes en local: adecuado para borradores, parafraseo y resumenes de documentos de extension moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparativas de perplejidad frente al modelo base en FP16, por lo que no es posible cuantificar la perdida de calidad introducida por la cuantizacion Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4,5 GB con Q4_K_M (pesos de 3,42 GB mas cache KV y overhead). Con contexto largo, la cache KV puede anadir varios cientos de MB.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 2070, etc.). Para mayor throughput, RTX 4090, A100 o H100, aunque el modelo es pequeno y no aprovechara su capacidad.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas; tambien puede ejecutarse en CPU con llama.cpp (rendimiento dependiente del numero de nucleos y del ancho de banda de memoria).
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run`), y cualquier frontend compatible con GGUF (LM Studio, text-generation-webui, etc.). vLLM y TGI no soportan GGUF de forma nativa; para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Yi-1.5-6B-Chat-GGUF (esta ficha) | 6.061.035.520 | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face, Ollama |
| 01-ai/Yi-1.5-6B-Chat (base) | 6.061.035.520 | no disponible en esta ficha | safetensors | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct (cuantizado GGUF) | ~7.240 millones | 32k (segun version) | GGUF | Apache 2.0 | Hugging Face, Ollama |
| Qwen2.5-7B-Instruct (cuantizado GGUF) | ~7.620 millones | 128k (segun version) | GGUF | Apache 2.0 | Hugging Face, Ollama |

La comparativa se limita a parametros, formato y licencia porque no hay datos de rendimiento publicados para esta cuantizacion. Frente al checkpoint original, esta version sacrifica precision numerica a cambio de un peso 4 veces menor y compatibilidad con inferencia local.

## Limitaciones y advertencias

- Publicacion de comunidad con muy poca traccion (249 descargas, 0 likes) y sin verificacion independiente de la integridad de los pesos; conviene validar el modelo con prompts de control antes de usarlo en produccion.
- No se han publicado benchmarks ni comparativas de perplejidad frente al modelo base; se desconoce la degradacion real introducida por Q4_K_M.
- Idiomas no declarados en esta publicacion; el modelo base Yi-1.5 esta orientado a chino e ingles, por lo que el rendimiento en castellano puede ser limitado.
- Riesgo de alucinacion inherente a un modelo de 6B, especialmente en tareas de conocimiento factual y matematicas complejas.
- No hay documentacion sobre tool calling, modo agente ni formato de plantilla de chat en esta ficha; habria que consultar la model card del modelo base.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la falta de garantias del publicador traslada al usuario la responsabilidad de validar el modelo.
- La fecha de creacion indicada (2026-11-26) es posterior a la fecha actual de referencia habitual, lo que sugiere un posible error en los metadatos del repo; conviene verificarlo.
- El modelo no soporta vision, audio ni modo thinking; es exclusivamente texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Yi-1.5-6B-Chat-GGUF
- Modelo base: https://huggingface.co/01-ai/Yi-1.5-6B-Chat
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs o demos adicionales en la informacion proporcionada.
