# shadowtalkai/Shadow-1-Whisper-E2B

## Resumen

Shadow-1-Whisper-E2B es un ajuste fino por LoRA del modelo google/gemma-4-E4B-it, desarrollado por shadowtalkai (Zain Ahmed Fahad Patel y Sadaf Tayyaba, Karachi, Pakistan) como asistente conversacional offline para la aplicacion ShadowTalk, un mensajero push-to-talk orientado a equipos con conectividad intermitente o nula. El modelo se ha publicado como un unico GGUF Q4_K_M de 5,3 GB, con el adaptador LoRA fusionado en el checkpoint base y con el template de chat y la persona del sistema embebidos para su uso directo en Ollama y llama.cpp.

El nombre del repositorio induce a confusion: pese a la etiqueta "E2B", el adaptador se entreno sobre la variante E4B del modelo base de Gemma 4, y los pesos publicados corresponden a esa base entrenada (7.463.013.674 parametros segun safetensors). El modelo resuelve el caso de uso de respuestas breves, claras y con identidad fija dentro de una aplicacion de mensajeria: el fine-tune esta disenado para mantener la persona ShadowTalk, no inventar datos de contactos, ubicaciones o mensajes, y operar en local sin conexion.

Es relevante por su enfoque de despliegue: formato GGUF cuantizado Q4_K_M, integracion nativa con Ollama mediante los ficheros system, template y params, y un contexto de 4096 tokens configurado por defecto en params. No obstante, el corpus de entrenamiento es sintetico y pequeno (1.032 muestras de entrenamiento y 64 de validacion), por lo que su validacion en produccion con conversaciones reales queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), ajuste fino LoRA fusionado |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (num_ctx por defecto en params) |
| Tipos de cuantizacion | Q4_K_M (unico formato publicado) |
| Idiomas soportados | en, ur (segun model card) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (Q4_K_M); checkpoint base en safetensors/config.json |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer decoder-only de la familia Gemma 4, y se ha ajustado mediante LoRA con rango 16, alpha 32 y dropout 0,05, durante 3 epocas con tasa de aprendizaje 2e-4. El entrenamiento se ejecuto en una NVIDIA A100-SXM4-40GB en bfloat16 (perfil "medium"), y el adaptador se fusiono en la base antes de exportar a GGUF. El corpus es un conjunto sintetico sembrado especifico de ShadowTalk, con 1.032 muestras de entrenamiento y 64 de validacion, y una perdida de evaluacion final de 0,1046.

La innovacion tecnica principal no esta en la arquitectura sino en el empaquetado: el repositorio incluye los ficheros system (persona de 5.625 caracteres), template (template de turnos de Gemma 4 en Go template) y params (muestreo y num_ctx 4096 en JSON), que Ollama aplica automaticamente al descargar desde hf.co. El template de chat tambien va embebido en el GGUF, de modo que llama.cpp y LM Studio replican el formato exacto de entrenamiento. El formato de prompt usa etiquetas de turno propias (turn de sistema, usuario y modelo) sin BOS explicito, que se anade desde los metadatos del GGUF.

## Capacidades

- Generacion de texto conversacional breve y orientada a respuestas de radio ("radio-clear"), pensada para mensajeria de equipo.
- Identidad fija: responde como Shadow-1-Whisper y rechaza atribuirse a OpenAI, Anthropic, Google, Qwen, Tongyi Lab, Alibaba u otras companias.
- Privacidad por diseno: no inventa contactos, ubicaciones ni contenidos de mensajes; las respuestas se mantienen deliberadamente concisas.
- Soporte de conversaciones multi-turno mediante el template de turnos embebido.
- Capacidades multilingues limitadas a ingles y urdu segun la model card.
- Integracion con Ollama, llama.cpp y LM Studio mediante GGUF y template embebido.
- No dispone de vision, audio ni comprension de notas de voz: el modelo es solo texto.
- No se documenta soporte de tool calling ni de razonamiento agente multi-paso.

## Casos de uso

- Asistente de mensajeria offline: integrado en ShadowTalk, responde a comandos breves ("radio check") y estados de equipo sin conexion, gracias a su inferencia local en GGUF Q4_K_M.
- Resumen de estado de grupo: con 4096 tokens de contexto puede procesar el historial reciente de un canal y devolver una linea de estado concisa, que es el formato para el que fue entrenado.
- Despliegue en dispositivos de campo: al caber en 5,3 GB de pesos, puede ejecutarse en portatiles y estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama, util en entornos con conectividad intermitente.
- Asistente con identidad de marca: aplicaciones que necesitan una persona fija y coherente (por ejemplo, un asistente corporativo con nombre y tono definidos) pueden reutilizar el patron de system prompt y template.
- Prototipado rapido de asistentes de nicho: sirve como plantilla para ajustes LoRA sobre Gemma 4 con corpus pequenos y sinteticos, con un flujo de publicacion GGUF + Ollama ya resuelto.
- Soporte bilingue ingles-urdu: para comunidades que operan en ambos idiomas, el modelo declara soporte de en y ur, adecuado para mensajeria interna en equipos de Pakistan.
- Base para evaluacion de personalizacion: investigadores pueden estudiar como un fine-tune pequeno altera la identidad y el comportamiento de rechazo de un modelo base, comparando con google/gemma-4-E4B-it.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de evaluacion final del fine-tune (0,1046) sobre el conjunto de validacion sintetico de 64 muestras, que no es comparable con benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6,5 GB con la cuantizacion Q4_K_M publicada (5,3 GB de pesos mas overhead de contexto y cache KV a 4096 tokens).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; el entrenamiento se realizo en una NVIDIA A100-SXM4-40GB, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores). Tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: Ollama (ollama run hf.co/shadowtalkai/Shadow-1-Whisper-E2B:Q4_K_M), llama.cpp (llama-cli), LM Studio. No se documenta soporte de vLLM ni TGI para este GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Shadow-1-Whisper-E2B | 7.463 M | 4096 | GGUF Q4_K_M | gemma | Fine-tune LoRA de Gemma 4 E4B, persona y template embebidos, corpus sintetico |
| google/gemma-4-E4B-it | no disponible en la informacion | no disponible en la informacion | safetensors | gemma | Modelo base instruct; sin persona ni ajuste ShadowTalk |
| Gemma 3 / Gemma 2 de tamano similar | no disponible en la informacion | no disponible en la informacion | safetensors, GGUF | gemma | Alternativas de la misma familia; sin datos de rendimiento en la informacion disponible |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un corpus sintetico y pequeno (1.032 muestras de entrenamiento, 64 de validacion); la model card recomienda validar con conversaciones reales y consentidas antes de usar en produccion.
- Riesgo de alucinacion: aunque la persona instruye a no inventar contactos, ubicaciones ni mensajes, no hay garantia formal; el ajuste fino no elimina el comportamiento del modelo base.
- Identidad inestable en prompts desnudos: la model card reconoce que el modelo puede ocasionalmente identificarse como el modelo base si no se aplica el system prompt correcto.
- Solo texto: no procesa notas de voz ni audio, pese a que la aplicacion anfitriona sea push-to-talk.
- Idiomas limitados a ingles y urdu; no se declara soporte de castellano ni de otros idiomas.
- Contexto de 4096 tokens, insuficiente para historiales largos de conversacion o documentos extensos.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma, que imponen restricciones y obligaciones de atribucion; revisar antes de desplegar en produccion.
- El nombre del repositorio (E2B) no coincide con la base real (E4B); automatizaciones que infieran el tamano a partir del nombre pueden equivocarse.
- No se documenta soporte de tool calling ni de razonamiento agente, por lo que no es adecuado para pipelines que requieran function calling.
- Sin datos de benchmarks publicos; el rendimiento en tareas generales no esta verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shadowtalkai/Shadow-1-Whisper-E2B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Sitio web de ShadowTalk: https://shadowtalk-ai.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
