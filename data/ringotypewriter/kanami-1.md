# RingoTypewriter/Kanami-1

## Resumen

Kanami-1 es un ajuste fino mediante LoRA de `unsloth/gemma-4-12b-it`, desarrollado por RingoTypewriter. Se trata de un modelo conversacional en chino (zh) orientado a un registro y una jerga muy concretos: el estilo de chat de la comunidad de jugadores de Calabiyau (Strinova), con abundantes referencias a personajes, mecánicas y situaciones cotidianas de ese juego. El modelo se distribuye como adaptador PEFT (pesos LoRA en safetensors) y como GGUF cuantizado en Q4_K_M para su uso directo en llama.cpp, Ollama o LM Studio.

El problema que resuelve es acotado pero claro: reproducir de forma consistente un personaje y un tono de conversación específicos sin necesidad de un system prompt extenso ni de few-shot. Incluye un modo de razonamiento activable (`enable_thinking` en el chat template) que el autor recomienda para preguntas sobre mecánicas del juego, donde la precisión factual importa más que el tono.

Su relevancia es limitada al ámbito de la comunidad: es un ejemplo de adaptación PEFT de bajo coste sobre un modelo base grande (12B), con un dataset propio publicado, y muestra un patrón habitual en la esfera open source de personalización de modelos por nicho. No es un modelo de propósito general ni compite en benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA (PEFT) sobre `unsloth/gemma-4-12b-it` |
| Parametros totales | 12B (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ejemplo de uso con `-c 4096`) |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 7,4 GB); pesos LoRA en safetensors sin cuantizar |
| Idiomas soportados | Chino (zh) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA del modelo instruct `unsloth/gemma-4-12b-it` de Google. La arquitectura subyacente es la del modelo base Gemma 4, de tipo transformer decoder-only con 12.000 millones de parametros; el autor no publica detalles sobre atencion, ventana efectiva ni innovaciones del base. Sobre esa base se entrena un adaptador de rango bajo (PEFT), cuyo archivo `adapter_model.safetensors` se distribuye en la raiz del repositorio junto con la configuracion del tokenizer.

El entrenamiento se realiza sobre el dataset propio `RingoTypewriter/Kanami-1-Dataset`, tambien publicado en Hugging Face. No se informa del numero de tokens, de la composicion del dataset ni de si hubo fases de RLHF o DPO. Si se documenta la existencia de un modo de razonamiento conmutable mediante `chat_template_kwargs: {"enable_thinking": true}`, que el autor recomienda activar para preguntas sobre mecánicas del juego. Tambien se ofrece una version GGUF fusionada y cuantizada a Q4_K_M (aproximadamente 7,4 GB) para inferencia sin GPU dedicada.

## Capacidades

- Generacion de texto conversacional en chino, con estilo de chat de comunidad de jugadores.
- Reproduccion de tono y personalidad de personaje (registro de "chat de jugadores" de Calabiyau/Strinova) sin system prompt adicional.
- Conocimiento de personajes, mecanicas, armas y situaciones habituales del juego, con calidad variable segun popularidad del contenido.
- Modo de razonamiento conmutable (`enable_thinking`) para preguntas de mecanica del juego.
- Reescritura de textos con el registro y la jerga del personaje.
- Conversacion multiturno dentro de la ventana del modelo base.
- No se documenta soporte de tool calling, agentes, vision, audio ni capacidades multilingues mas alla del chino.

## Casos de uso

- Chat de comunidad del juego: el modelo mantiene conversaciones en el registro de la comunidad sin necesidad de system prompt, lo que facilita integrarlo como bot de Discord o Telegram con un simple endpoint compatible.
- Asistente de dudas sobre mecanicas: con `enable_thinking` activado, puede responder preguntas sobre reglas, mapas o personajes de Calabiyau, aunque con precision limitada en elementos poco documentados.
- Reescritura de textos con estilo: util para transformar mensajes, guias o notas en un tono coherente con el personaje del modelo.
- Prototipado de personajes conversacionales: sirve como ejemplo reproducible de adaptacion LoRA de un modelo de 12B sobre un corpus pequeno y especifico, con dataset y pesos publicados.
- Generacion de contenido para fan community: respuestas, comentarios o escenas de chat con la ambientacion del juego, siempre bajo las limitaciones legales de uso de personajes oficiales.
- Evaluacion de despliegue en local: la version GGUF Q4_K_M permite probar llama.cpp, Ollama o LM Studio en equipos sin GPU de gama alta con un modelo de 12B.
- Base para nuevos ajustes: el adaptador LoRA puede servir como punto de partida para otros modelos derivados de Gemma 4 con requisitos de tono similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7-8 GB para el GGUF Q4_K_M (7,4 GB en disco), lo que encaja en GPU consumer con 8 GB o mas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para pesos sin cuantizar; el autor no publica requisitos de precision.
- Uso en CPU: viable con llama.cpp y Q4_K_M, con latencia sensiblemente mayor; no se proporcionan cifras de throughput ni de latencia.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -c 4096 --flash-attn on --jinja`), Ollama y LM Studio; el repositorio se marca como compatible con endpoints. La libreria del repo es PEFT, por lo que el adaptador LoRA tambien puede cargarse sobre el modelo base.
- El modelo incluido en el repo como adaptador LoRA requiere cargar tambien `unsloth/gemma-4-12b-it`; el GGUF es autocontenido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kanami-1 | 12B (base) + LoRA | No disponible | Gemma Terms of Use | Hugging Face (LoRA + GGUF Q4_K_M) |
| Modelo base `unsloth/gemma-4-12b-it` | 12B | No disponible | Gemma Terms of Use | Hugging Face |
| Alternativas de nicho similares | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otras alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio fuerte: el tono y el conocimiento estan sesgados hacia la comunidad de Calabiyau; fuera de ese contexto el modelo puede resultar incoherente.
- Riesgo de alucinacion: el autor advierte de que, con el modo de razonamiento desactivado, puede confundir detalles de personajes poco conocidos o responder mal ante premisas erroneas.
- Precaucion con cuantizacion: la version Q4_K_M reduce la fidelidad de nombres de armas poco frecuentes y de valores numericos respecto a los pesos originales.
- Idiomas: entrenado y orientado al chino; no se documenta rendimiento en castellano ni en otros idiomas.
- Licencia restrictiva: sujeta a Gemma Terms of Use, con condiciones de uso comercial definidas por Google.
- Propiedad intelectual: los personajes y la ambientacion de Calabiyau (Strinova) pertenecen a sus titulares; el proyecto se declara de fans y no comercial.
- Proyecto sin adopcion documentada: cero descargas y cero likes en Hugging Face, sin revision externa ni benchmarks publicos.
- No soporta documentadamente tool calling ni agentes; no debe asumirse comportamiento fiable fuera de conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RingoTypewriter/Kanami-1
- Dataset: https://huggingface.co/datasets/RingoTypewriter/Kanami-1-Dataset
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
