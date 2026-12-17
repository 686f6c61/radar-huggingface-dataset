# pandakingpunc/megazeka-dikte-tr-GGUF

## Resumen

Megazeka-Dikte v1.6 es un modelo de generacion de texto afinado para una tarea muy concreta: limpiar y normalizar transcripciones de dictado en turco producidas por sistemas de reconocimiento automatico del habla (ASR). El modelo parte de `unsloth/Qwen3.5-4B` y se ha adaptado mediante un LoRA de 1.500 pasos (`v16-q35-4b-best`), fusionado y cuantizado en un unico archivo GGUF de 2,82 GB en formato Q4_K_M. Lo publica el usuario `pandakingpunc` bajo licencia CC BY-NC-SA 4.0.

El problema que resuelve es el de la post-edicion de ASR: eliminar muletillas y repeticiones, aplicar autocorrecciones del hablante ("lo que he dicho antes, mejor X"), restaurar puntuacion y ortografia, y respetar notas del usuario (por ejemplo, corregir nombres propios mal transcritos) sin anadir ni alterar informacion. Es relevante porque permite encadenar Whisper u otro ASR con un modelo local pequeno que devuelve texto limpio en espanol de consumo, sin depender de APIs en la nube.

El modelo esta orientado a inferencia local en llama.cpp mediante servidor compatible con la API de OpenAI, e incluye una aplicacion de escritorio para Windows (Megazeka-Dikte App) que integra Whisper y este GGUF en un flujo de dictado completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B, con LoRA fusionado) |
| Parametros totales | No disponible (el recuento del repo no es verificable; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (archivo principal); se conserva tambien v1.4 en Q4_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | CC BY-NC-SA 4.0 (el modelo base Qwen3.5-4B mantiene Apache-2.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre `unsloth/Qwen3.5-4B`, un transformer denso de 4.000 millones de parametros de la familia Qwen3.5. El adaptador `v16-q35-4b-best` se entreno durante 1.500 pasos y posteriormente se fusiono con el modelo base para producir el archivo GGUF `megazeka-dikte-v1.6-q4_k_m.gguf` (2.815.884.800 bytes, SHA-256 `c9449525778f59c44f86c27d5e577e88c2f70fdc0c9ad6904a028d1094006823`).

El conjunto de entrenamiento es el dataset `pandakingpunc/megazeka-dikte-tr-pairs`, compuesto por pares de transcripcion ASR cruda y texto limpio en turco. No se detalla el numero de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO. La model card menciona que el modelo admite un modo de pensamiento controlable mediante `enable_thinking` en `chat_template_kwargs`, que se desactiva para la tarea de limpieza de dictado. El prompt de sistema define explicitamente las reglas de edicion (quitar muletillas, conservar la ultima correccion del hablante, corregir puntuacion y ortografia, no anadir informacion) y admite notas del usuario al final del mensaje de sistema.

## Capacidades

- Limpieza de transcripciones ASR en turco: eliminacion de muletillas, repeticiones y falsos arranques.
- Resolucion de autocorrecciones del hablante (conservar la ultima version de lo dicho).
- Restauracion de puntuacion, mayusculas y ortografia en turco.
- Aplicacion de notas del usuario para corregir terminos especificos (por ejemplo, nombres propios o marcas mal transcritos).
- Generacion de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Compatible con endpoints de la API de OpenAI via llama.cpp (`/v1/chat/completions`).
- Modo de pensamiento desactivable mediante `enable_thinking` en `chat_template_kwargs`.
- No dispone de vision, audio ni tool calling documentados.

## Casos de uso

- Dictado en escritorio para Windows: la Megazeka-Dikte App transcribe la voz con Whisper y pasa el texto por este GGUF para devolver texto limpio y puntuado, todo en local.
- Post-procesado de reuniones transcritas: encadenar un ASR con el modelo para eliminar muletillas y repetir frases, obteniendo actas legibles sin edicion manual.
- Normalizacion de notas de voz: convertir transcripciones crudas de mensajes de voz en texto publicable en correo o chat.
- Correccion de nombres propios y jerga: inyectar notas en el mensaje de sistema (por ejemplo, "si digo Klod Kod, escribe Claude Code") para fijar terminologia en dominios tecnicos.
- Integracion en pipelines de accesibilidad: subtitulado o transcripcion de audio con limpieza automatica antes de mostrarlo al usuario.
- Prototipado de asistentes de voz locales: usar el modelo como capa de saneamiento entre el ASR y un LLM posterior, reduciendo ruido y errores de transcripcion en la entrada.
- Evaluacion de calidad de ASR: comparar transcripciones crudas con la salida limpia para detectar patrones de error sistematicos del motor de reconocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3-4 GB con la cuantizacion Q4_K_M (archivo de 2,82 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100, entre otras.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server --jinja -m megazeka-dikte-v1.6-q4_k_m.gguf --alias megazeka-dikte-v1.6`), y en general cualquier runtime compatible con GGUF (Ollama, LM Studio, entre otros).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Megazeka-Dikte v1.6 (GGUF) | Base 4B (LoRA fusionado) | No disponible | Limpieza de dictado ASR en turco | CC BY-NC-SA 4.0 | Hugging Face, llama.cpp |
| Qwen3.5-4B (base) | 4B | No disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| Megazeka-Dikte v1.4 (GGUF) | Base 4B (LoRA fusionado) | No disponible | Limpieza de dictado ASR en turco | MIT | Hugging Face (retenido por compatibilidad) |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion; ademas obliga a compartir bajo la misma licencia las obras derivadas.
- El modelo esta especializado exclusivamente en turco; no se garantiza calidad en otros idiomas.
- El modelo base Qwen3.5-4B mantiene Apache-2.0, pero el ajuste fino y los pesos derivados quedan bajo CC BY-NC-SA 4.0.
- Riesgo de alucinacion: aunque el prompt de sistema prohibe anadir informacion, el modelo puede introducir cambios no solicitados en el texto.
- El modo de pensamiento debe desactivarse explicitamente (`enable_thinking: false`) para la tarea de limpieza; en caso contrario, la salida puede incluir razonamiento no deseado.
- No se documentan limites de contexto ni comportamiento con entradas muy largas.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo sin cuantizar; no se han publicado evaluaciones comparativas.
- Los recuentos de parametros del repo no son verificables; no se debe inferir tamano de pesos ni VRAM a partir de ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-dikte-tr-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- LoRA (modelo intermedio): https://huggingface.co/pandakingpunc/megazeka-dikte-tr
- Dataset de entrenamiento: https://huggingface.co/datasets/pandakingpunc/megazeka-dikte-tr-pairs
- Repositorio GitHub del proyecto: https://github.com/pandakingpunc/megazeka-dikte
- Aplicacion de escritorio para Windows: https://github.com/pandakingpunc/megazeka-dikte-app
- Documentacion del servidor llama.cpp: https://github.com/ggml-org/llama.cpp/tree/master/tools/server
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
