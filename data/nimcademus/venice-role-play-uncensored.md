# Nimcademus/Venice-Role-Play-Uncensored

## Resumen

Venice Role Play Uncensored es un modelo de lenguaje de 24 000 millones de parametros derivado de dphn/Dolphin-Mistral-24B-Venice-Edition, publicado por el usuario Nimcademus en Hugging Face. Se trata de un ajuste fino orientado a roleplay y narrativa interactiva ("adventure") que conserva capacidades solidas de seguimiento de instrucciones, segun la model card del autor, y forma parte del ecosistema Dolphin de modelos steerables mediante system prompt.

El modelo se presenta como una version "sin censura" de Mistral 24B para su uso en el ecosistema de personajes de Venice.ai, donde la model card indica que esta desplegado como "Venice Uncensored". La propuesta tecnica es la de un modelo generalista de rol conversacional cuyo comportamiento se controla enteramente desde el system prompt, sin alignment impuesto por el proveedor.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card; muchos datos tecnicos (idiomas, cuantizaciones, benchmarks) no estan publicados y se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Mistral, segun el modelo base Dolphin-Mistral-24B-Venice-Edition) |
| Parametros totales | 24B (segun el nombre del modelo base: 24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131072 tokens (valor usado en el comando de despliegue de la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (libreria transformers; se mencionan vLLM, sglang, TGI, Ollama y LM Studio como opciones de despliegue) |

## Arquitectura y entrenamiento

La model card describe el modelo como construido sobre "our 24B Venice Edition" (dphn/Dolphin-Mistral-24B-Venice-Edition), sin detallar la arquitectura interna mas alla de su origen Mistral. El entrenamiento consistio, segun la model card, en dos etapas de continued pretraining seguidas de una etapa ligera de SFT. No se especifican el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

La model card indica que el modelo fue entrenado en 8x B200 proporcionados por targon.com y que se mantuvo la plantilla de chat por defecto de Mistral (formato V7-Tekken con marcadores [SYSTEM_PROMPT], [INST], [/INST]). El comportamiento y el "alignment" del modelo se delegan en el system prompt, lo que constituye la principal decision de diseno del proyecto. No se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en espanol, ingles y otros idiomas (idiomas no especificados).
- Roleplay y narrativa interactiva: personajes, aventuras y conversaciones multi-turno guiadas por system prompt.
- Seguimiento de instrucciones (el autor afirma que conserva "strong instruction-following capabilities").
- Tool calling: la model card muestra un ejemplo de vLLM con `--tool-call-parser mistral` y `--enable-auto-tool-choice`, por lo que soporta function calling en ese entorno.
- Capacidad multilingue: no documentada de forma explicita; la model card no lista idiomas.
- Modo sin censura: el autor indica que con un system prompt adecuado el modelo responde sin filtros por defecto.
- Vision: la model card incluye `--limit-mm-per-prompt '{"image": 10}` en el ejemplo de vLLM (sugiere soporte multimodal), pero no se documenta ni confirma explicitamente en el texto.
- Agentes y razonamiento multi-paso: no documentado.

## Casos de uso

- Roleplay conversacional y juegos de mesa: el modelo esta disenado para mantener personajes y tramas a lo largo de conversaciones largas gracias a su ventana de contexto de hasta 131072 tokens.
- Plataformas de chat de personajes (estilo Venice.ai): integrado como modelo por defecto de Venice, puede servir de backend para bots conversacionales con personalidad definida desde el system prompt.
- Narracion interactiva (libros-juego, aventuras): su entrenamiento como modelo de "adventure" lo hace adecuado para generar ramas narrativas y reacciones a decisiones del usuario.
- Chats de rol con system prompts muy especificos: permite a operadores definir tono, reglas y personaje sin restricciones del proveedor, lo que es util para investigacion sobre steerabilidad y alignment.
- Generacion creativa sin censura: escritura de ficcion que requiera tono adulto o contenido que los modelos comerciales suelen rechazar, siempre que el operador asuma la responsabilidad legal.
- Despliegue self-hosted en produccion: compatible con vLLM, sglang, TGI, Ollama y LM Studio; el ejemplo de vLLM usa tensor_parallel_size=8 y requiere mas de 60 GB de GPU RAM segun la propia model card.
- Agentes con tool calling (function calling) sobre conversaciones de rol o simulaciones, usando el parser `mistral` de vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica que ejecutar el modelo en GPU requiere mas de 60 GB de RAM de GPU (ejemplo con tensor_parallel_size=8). En cuantizacion Q4 con 24B el requisito aproximado seria de 14-16 GB, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: por el requisito de mas de 60 GB, se necesita un conjunto de GPUs datacenter (A100 80GB, H100, B200). La model card no propone configuraciones concretas.
- En GPU de consumo: no cabe en 24 GB (RTX 4090) en precision completa; solo trataria de caber con cuantizacion de 4 bits o inferior, no documentada por el autor.
- Opciones de despliegue: vLLM (ejemplo oficial con `--max-model-len 131072` y parser de tool calling mistral), sglang, TGI, Ollama y LM Studio (listados en la model card).
- Latencia y throughput estimados: no disponibles.
- Se recomienda `temperature=0.15` para este modelo segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Nimcademus/Venice-Role-Play-Uncensored | 24B | 131072 (segun model card) | apache-2.0 | 0 descargas, 0 likes, creado y actualizado el mismo dia |
| dphn/Dolphin-Mistral-24B-Venice-Edition (modelo base) | 24B | 131072 (valor usado en su model card) | No disponible en la informacion proporcionada | Modelo base de este ajuste |
| Otros modelos Dolphin de 24B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparados entre estos modelos; la unica relacion documentada es la de dependencia (modelo base frente a ajuste fino).

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes y fecha de creacion y actualizacion identicas en el momento de la consulta: no hay evidencia de validacion por la comunidad.
- El autor no documenta el proceso especifico de este ajuste fino respecto a su modelo base; la model card hereda el texto del proyecto Dolphin-Mistral-24B-Venice-Edition, por lo que no puede confirmarse que el modelo publicado corresponda exactamente al descrito (posible error de atribucion o repo mal etiquetado).
- Modelo explicitamente "uncensored": el autor recomienda un system prompt que solicita respuestas sin consideraciones eticas, legales o de seguridad. El operador asume la responsabilidad legal y reputacional del contenido generado.
- Riesgo de alucinacion: no se documentan tasas ni evaluaciones; cabe esperar el riesgo habitual de un modelo sin benchmark publico.
- Sesgos: no evaluados por el autor.
- Idiomas: no especificados; el comportamiento multilingue no esta garantizado.
- Licencia apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativa segun el caso de uso; no hay filtros de seguridad activados por defecto.
- Sin cuantizaciones oficiales ni requisitos de hardware detallados (solo "mas de 60 GB de GPU RAM"), lo que complica el despliegue en entornos de consumo.
- Capacidades multimodales y tool calling: inferidas de los comandos de ejemplo, no documentadas formalmente.

## Enlaces

- Hugging Face: https://huggingface.co/Nimcademus/Venice-Role-Play-Uncensored
- Modelo base: https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition
- Web: https://dphn.ai
- Chat web: https://chat.dphn.ai
- Twitter/X: https://x.com/dphnAI
- Bot de Telegram: https://t.me/DolphinAI_bot
- Venice.ai (plataforma de despliegue citada por la model card): https://venice.ai/
- vLLM: https://github.com/vllm-project/vllm
- Targon (proveedor de computo para el entrenamiento): https://targon.com/
