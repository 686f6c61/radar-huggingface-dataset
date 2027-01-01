# RingoTypewriter/Kanami-1.1

## Resumen

Kanami-1.1 es un ajuste fino (LoRA) en chino conversacional sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por RingoTypewriter. Su objetivo es un asistente de chat con una voz muy concreta: el registro de "猫娘" (chica gato) del foro de jugadores de Strinova (卡拉彼丘), con conocimiento de los personajes y mecánicas del juego. No es un modelo de propósito general: es un modelo de nicho que prioriza el estilo conversacional y la exactitud sobre la ambientación del juego frente al razonamiento amplio.

Es relevante porque documenta un caso práctico de personalización de un modelo de 27B mediante PEFT/LoRA, con artefactos listos para producción en la nube y en local: adapter en safetensors y una cuantización GGUF Q4_K_M de unos 17,0 GB que conserva la capa MTP nativa para decodificación especulativa. Respecto a la versión anterior Kanami-1 (base de 12B, aproximadamente 7,4 GB), Kanami-1.1 mejora la precisión sobre las reglas del juego cuando responde con el modo de razonamiento desactivado y estabiliza el seguimiento del modo de razonamiento, a cambio de un mayor consumo de memoria y VRAM.

El repositorio ocupa 18,9 GB y tiene licencia Apache 2.0 heredada del modelo base. La información pública sobre parámetros totales, longitud de contexto y resultados de benchmarks es escasa; donde no hay datos se indica explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptacion PEFT/LoRA (biblioteca `peft`) sobre Qwen/Qwen3.8-27B; el GGUF conserva la capa MTP nativa |
| Parametros totales | No disponible de forma verificable (el recuento asociado al repositorio esta marcado como no verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de despliegue con `llama-server` usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q4_K_M (approx. 17,0 GB); adapter LoRA en safetensors sin cuantizar |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter LoRA: `adapter_model.safetensors`), GGUF (`gguf/Kanami-1.1-Q4_K_M.gguf`), configuracion de tokenizer en la raiz del repo |
| Tamano del repositorio | 18,9 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Dataset de entrenamiento | RingoTypewriter/Kanami-1-Dataset |

## Arquitectura y entrenamiento

Kanami-1.1 se construye como un adapter LoRA sobre Qwen/Qwen3.8-27B, es decir, no se reentrena el modelo base desde cero: se adaptan los pesos del modelo de 27B con el corpus propio de RingoTypewriter (RingoTypewriter/Kanami-1-Dataset) y se publica el adapter en la raiz del repositorio (safetensors + tokenizer). Para el despliegue en local, el autor merger los pesos LoRA en 16 bits sobre el modelo base y exporta una cuantizacion Q4_K_M de aproximadamente 17,0 GB que conserva las capas MTP (Multi-Token Prediction) nativas, lo que habilita la decodificacion especulativa en `llama.cpp`.

El entrenamiento reutiliza el mismo corpus que Kanami-1, orientado a conversacion en chino con la jerga y el tono de la comunidad de jugadores de Strinova (卡拉彼丘): personajes, modos de juego y expresiones de foro. El autor indica que el modelo soporta alternar entre modo de razonamiento y respuesta directa, y que respecto a la version de 12B ha mejorado la exactitud sobre las reglas del juego en modo sin razonamiento y la adherencia al modo de razonamiento. No se publican en la model card detalles sobre numero de tokens, composicion exacta del dataset, ni uso de RLHF/DPO; se indican como no disponibles.

## Capacidades

- Generacion de texto conversacional en chino, orientada a turnos de chat multi-prompt con rol asumido.
- Conocimiento de personajes y reglas habituales de Strinova (卡拉彼丘), con el estilo lingüístico de la comunidad de jugadores (猫娘).
- Modo de razonamiento conmutable: el campo `enable_thinking` en `chat_template_kwargs` controla si el modelo razona antes de responder.
- Respuesta directa sin razonamiento, con mayor exactitud sobre el lore del juego que Kanami-1 (12B) segun el autor.
- Conversacion general en chino fuera del dominio del juego, con menor especializacion.
- Compatibilidad con endpoints estilo OpenAI (`/v1/chat/completions`) mediante `llama-server`.
- Decodificacion especulativa con MTP nativo cuando se sirve con `llama.cpp` (parametros `--spec-type draft-mtp`, `--spec-draft-n-max`).
- No se documentan capacidades de vision, audio, tool calling ni razonamiento agente multi-paso.

## Casos de uso

- Chat de acompanamiento en foros y comunidades de Strinova: el modelo mantiene el registro de 猫娘 y responde sobre personajes y modos de juego en turnos cortos, sin necesidad de system prompt adicional.
- Asistente de atencion en Discord o chat grupal de una comunidad de jugadores: puede gestionar preguntas frecuentes sobre reglas y personajes en chino con respuestas directas cuando el modo de razonamiento se desactiva.
- Reescritura de texto con estilo de comunidad: dado un texto plano, el modelo puede reformularlo con el tono y la jerga del foro, útil para productos de tipo "traductor de tono" o generacion de copys.
- Generacion de contenido narrativo o roleplay de tramas ambientadas en Strinova, con el conocimiento de personajes almacenado en el ajuste fino.
- Demostracion local de personalizacion con LoRA: sirve como ejemplo reproducible de merge + cuantizacion Q4_K_M + MTP para equipos que quieran medir la penalizacion de calidad de una cuantizacion frente al adapter original (el repo incluye registros en `eval/`).
- Despliegue en una estacion de trabajo de 24 GB de VRAM con `llama-server`: el flujo del README permite levantar un endpoint compatible con OpenAI en localhost con decodificacion especulativa activada.
- Evaluacion comparativa de la familia Kanami (12B frente a 27B) en calidad de respuesta directa frente a razonamiento, usando los registros de evaluacion incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el repositorio incluye registros de evaluacion (directorio `eval/`) con muestras correctas e incorrectas tanto de los pesos sin fusionar como de la version cuantizada Q4_K_M, pero no se reproducen cifras en la model card. El unico dato de rendimiento cuantitativo es el de velocidad de generacion: en una GPU L4 de 22 GB, el paso de 15 tok/s a 21-27 tok/s al activar decodificacion especulativa con MTP y `--spec-draft-n-max 2`.

## Requisitos de hardware

- VRAM estimada: la cuantizacion Q4_K_M ocupa aproximadamente 17,0 GB en disco; para servirlo con contexto de 4096 y cache KV en q8_0, el autor recomienda GPUs de 24 GB de VRAM o equipos con 32 GB o mas de memoria unificada.
- GPU recomendadas por el autor: L4 de 22 GB (medicion citada) y, en general, tarjetas de 24 GB o superiores. No se citan A100, H100 ni RTX 4090 de forma explicita.
- Cabe en GPU de consumo: el README indica que en equipos de 16 GB de memoria es preferible usar la version 12B Kanami-1 (unos 7,4 GB); para Kanami-1.1 se apunta a 24 GB de VRAM o 32 GB de memoria unificada.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama y LM Studio (importando directamente el GGUF con su plantilla de chat), y adaptadores PEFT/LoRA en frameworks compatibles con `Qwen/Qwen3.8-27B` (no se indican instrucciones para vLLM ni TGI).
- Latencia y throughput: 15 tok/s sin decodificacion especulativa y 21-27 tok/s con MTP (`--spec-draft-n-max 2`) en una L4 de 22 GB, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros / base | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kanami-1.1 | LoRA sobre Qwen/Qwen3.8-27B; repo de 18,9 GB; GGUF Q4_K_M de ~17,0 GB | zh | Apache 2.0 | Hugging Face (RingoTypewriter), 0 descargas en el momento de la consulta | Mayor exactitud en lore del juego sin razonamiento y adherencia al modo de razonamiento que Kanami-1, segun el autor |
| Kanami-1 | Base de 12B; GGUF de ~7,4 GB | zh | No disponible en la informacion proporcionada | Hugging Face (RingoTypewriter) | Version ligera para equipos de 16 GB de memoria |
| Qwen/Qwen3.8-27B | Modelo base sin ajustar de 27B | Multilingue (no se detalla en la informacion disponible) | No disponible en la informacion proporcionada | Hugging Face (Qwen) | Modelo generalista del que deriva Kanami-1.1; sin la especializacion de estilo de Strinova |

No se dispone de datos suficientes para comparar con otras alternativas del mismo nicho; no disponible.

## Limitaciones y advertencias

- Modelo de nicho: su utilidad fuera del chat en chino sobre la comunidad de Strinova es limitada; el corpus de ajuste esta orientado a ese dominio y tono.
- En modo sin razonamiento puede fallar ante preguntas compuestas con premisas fuertemente inductoras o jerga de la comunidad poco frecuente; el autor recomienda activar el razonamiento en esos casos.
- Riesgo de alucinacion y de mezclar contextos (串台) en el lore del juego y en temas ajenos al corpus, segun advierte la model card.
- Idioma: solo se declara chino (zh); no hay evaluacion publicada de calidad en otros idiomas.
- Licencia: Apache 2.0 para los pesos, pero los personajes y el lore de Strinova (卡拉彼丘) pertenecen a sus titulares; el proyecto se describe como una contribucion de fans no comercial, lo que introduce incertidumbre sobre el uso comercial de contenido tematico.
- El repositorio no registra descargas ni "likes"; no hay evidencia publica de pruebas en produccion ni de revision independiente.
- Los registros de evaluacion incluidos en `eval/` deben leerse: el autor advierte que conservan muestras exitosas y fallidas.
- El recuento de parametros no es verificable a partir de la informacion disponible; no conviene planificar hardware a partir de estimaciones no verificadas del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RingoTypewriter/Kanami-1.1
- Version anterior Kanami-1 (12B): https://huggingface.co/RingoTypewriter/Kanami-1
- Dataset: https://huggingface.co/datasets/RingoTypewriter/Kanami-1-Dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B (referenciado en los metadatos del repo)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Descarga del GGUF (documentada en el README): `huggingface-cli download RingoTypewriter/Kanami-1.1 gguf/Kanami-1.1-Q4_K_M.gguf`
