# wesjos/MD2HTML-rewriter-v1-GGUF

## Resumen

MD2HTML-rewriter-v1-GGUF es la version cuantizada en formato GGUF de MD2HTML-rewriter-v1, un ajuste fino de Qwen3.5-4B desarrollado por el usuario wesjos. Su tarea es acotada y poco convencional: re-renderizar la respuesta en texto plano de un asistente como un unico fragmento HTML semantico (un `<div class="ai-view">…</div>`), sin anadir ni eliminar informacion. El modelo recibe la pregunta del usuario y la respuesta original, y devuelve solo marcado HTML.

La relevancia practica reside en que permite integrar una capa de presentacion basada en HTML en interfaces de chat como Hermes, Open WebUI u OpenCode, sustituyendo el Markdown nativo por tarjetas HTML con clases como `.card`, `.callout` o `.summary` que el desarrollador puede estilizar con su propio CSS. Al estar disponible en GGUF, se ejecuta con llama.cpp en hardware de consumo.

La arquitectura heredada es Qwen3.5 (identificador `qwen35`), con 4.205.751.296 parametros totales segun los metadatos del Hub, 32 bloques, dimension oculta de 2560 y una ventana de contexto nativa de 262.144 tokens. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`general.architecture = qwen35`), 32 bloques, hidden 2560, 378 tensores |
| Parametros totales | 4.205.751.296 (etiqueta de tamano: 4.2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens nativos (`qwen35.context_length`) |
| Tipos de cuantizacion | Q4_K_M (2,55 GiB) y Q8_0 (4,17 GiB) |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base dispone de safetensors bf16 en 3 shards, 8,46 GiB |
| Tamano del repo | 7,2 GB |
| Descargas | 1376 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5-4B según la model card. No se ha entrenado desde cero: segun la informacion disponible, el checkpoint derivado es la combinacion de una etapa SFT-60 seguida de un entrenamiento con GRPO (checkpoint-350), y los pesos GGUF son una cuantizacion de ese checkpoint, no un reentrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo DPO o RLHF adicional.

Un elemento tecnico distintivo es la plantilla de chat modificada. El system prompt integrado instruye al modelo como "HTML card renderer" y define un formato de entrada con las etiquetas `<user_prompt>` y `<assistant_answer>`: la primera aporta contexto y nunca debe responderse; la segunda es el texto que hay que re-renderizar. Las reglas exigen fidelidad de contenido total (conservar cada dato, numero, formula, fila de tabla, elemento de lista y bloque de codigo), mantener el idioma de la respuesta original, emitir unicamente el fragmento HTML sin vallas Markdown ni comentarios y usar etiquetas bien formadas y balanceadas. La plantilla incrusta tambien etiquetas think, de modo que el modelo emite el HTML dentro de esa estructura y por defecto con `enable_thinking` a False. La plantilla es byte a byte identica a `chat_template.jinja` del repositorio base.

## Capacidades

- Re-renderizado de texto plano a HTML semantico: convierte la respuesta de un asistente en un unico fragmento `<div class="ai-view">…</div>` para su insercion en una interfaz web.
- Fidelidad de contenido: conserva hechos, cifras, formulas, filas de tablas, elementos de lista y bloques de codigo segun las reglas de la plantilla.
- Deteccion del idioma de salida: el modelo responde en el mismo idioma que la respuesta original (en y zh en la informacion disponible).
- Uso como paso intermedio de un pipeline de dos modelos: un LLM generador responde en texto plano y este modelo actua como capa de presentacion.
- Conversacional: el pipeline del Hub es `text-generation` y la biblioteca `llama.cpp`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` figura entre los tags del repositorio.
- No dispone de capacidades de vision en el GGUF: no se distribuye proyector `mmproj` y la torre de vision del modelo padre es la original de Qwen3.5-4B.
- No se documentan capacidades de tool calling, function calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Interfaz de chat en Open WebUI u Hermes: se envia la pregunta y la respuesta del LLM generador en el sobre `<user_prompt>`/`<assistant_answer>`, y el modelo devuelve una tarjeta HTML que la interfaz inserta directamente. Es adecuado porque el modo por defecto emite HTML sin razonamiento intermedio, lo que reduce latencia de presentacion.
- Generacion de informes con tablas y listas: las respuestas largas de un analisis, con tablas comparativas y enumeraciones, se convierten en HTML con clases `.card`, `.callout` y `.summary` que el frontend puede estilizar sin parsear Markdown.
- Exportacion de respuestas a documentos web: se puede usar como fase final de un pipeline de generacion de articulos o documentacion, produciendo fragmentos HTML listos para incrustar en una pagina existente con una hoja de estilos propia.
- Presentacion de explicaciones didacticas: preguntas tipo "que es GNU" o explicaciones sobre ResNet, tal como aparecen en las capturas de demostracion del repositorio, se transforman en tarjetas con callouts y destacados sin alterar el contenido tecnico.
- Integracion en un agente de codigo: como el modelo conserva bloques de codigo y numeros de una respuesta original, puede re-renderizar salidas de un asistente de programacion en paneles HTML con sintaxis semantica y bloques diferenciados.
- Normalizacion de salidas heterogeneas: si un backend produce respuestas mezclando Markdown y HTML, este modelo las homogeneiza a un unico fragmento HTML bien formado, lo que simplifica el saneamiento y el renderizado en el cliente.
- Prototipado rapido en hardware de consumo: con 2,55 GiB en Q4_K_M puede ejecutarse en una GPU de gama media o en CPU mediante llama.cpp para pruebas de interfaz con volumen bajo.

## Benchmarks y rendimiento

Los resultados son los del modelo padre, evaluados sobre un conjunto de validacion reservado de 16 prompts estratificados (gsm8k 4, codigo 4, lima 4, chino 4). La linea base es el checkpoint SFT-60.

| Protocolo | SFT-60 base | MD2HTML-rewriter-v1 | Diferencia |
|---|---|---|---|
| Decodificacion voraz (T=0), puntuacion sobre 8 | 6,267 (gate 15/16) | 6,249 (gate 16/16) | -0,018 (no significativa) |
| Muestreo T=1,0, G=4 (64 muestras), normalizado 0-2 | 1,400 | 1,440 | +0,040, t pareado 0,70, IC 95% [-0,083, +0,163] (no significativa) |

El autor reconoce que la etapa de RL produjo ganancias pequenas y no estadisticamente significativas en ese pequeno holdout; el unico resultado claro que se menciona en la model card es el gate de 16/16 frente a 15/16 en decodificacion voraz. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,6 GiB para Q4_K_M (fichero de 2,55 GiB) y aproximadamente 4,2 GiB para Q8_0 (fichero de 4,17 GiB), mas el espacio del contexto KV cache.
- Cabe en GPU de consumo: si, en ambas cuantizaciones, tanto en tarjetas de 6-8 GB como en superiores; Q4_K_M es la opcion para equipos mas ajustados.
- GPU recomendadas: no hay recomendaciones especificas publicadas; por tamano, cualquier GPU consumer con 8 GB o mas es suficiente para Q8_0, y con 4-6 GB para Q4_K_M. Se puede ejecutar tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server` o `llama-cli` con `--jinja` y la arquitectura `LLM_ARCH_QWEN35`), compatible con los formatos de etiqueta del Hub (`-hf wesjos/MD2HTML-rewriter-v1-GGUF:Q8_0`), y servidor compatible con la API de vLLM/OpenAI en `/v1/chat/completions` segun los ejemplos de la model card. No se ha informado de soporte para Ollama ni para TGI.
- Latencia y throughput: no disponibles.
- Para cargar el modelo es necesaria una version de llama.cpp que reconozca `LLM_ARCH_QWEN35`; la model card indica que la rama master actual lo hace.

## Comparativa con modelos similares

No dispone de datos de benchmarks propios del modelo que permitan una comparativa cifrada. Por arquitectura y tamano, los modelos mas cercanos serian los propios Qwen3.5 de tamano similar (no disponibles como referencia en la informacion proporcionada) y el checkpoint base del que deriva. La model card cita como motivacion los ajustes finos previos del autor que respondian directamente en HTML, pero no aporta datos de esos modelos.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| MD2HTML-rewriter-v1-GGUF | 4,2B | 262.144 | Re-renderizado texto a HTML | Apache 2.0 |
| MD2HTML-rewriter-v1 (base bf16) | 4,2B | 262.144 | Identico, pesos sin cuantizar | Apache 2.0 |
| Qwen3.5-4B original | 4,2B | 262.144 | Modelo generalista multilingue (segun arquitectura heredada) | no disponible en la informacion |
| Ajustes finos previos del autor con salida HTML | no disponible | no disponible | Responder en HTML, con perdida de tokens e "inteligencia" segun el autor | no disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos especificos; al ser un ajuste de un modelo base con datos de entrenamiento no detallados, los sesgos del modelo original pueden persistir.
- Alucinacion: el modelo esta instruido para no anadir ni eliminar contenido, pero no hay garantia mecanica de fidelidad; las evaluaciones disponibles se basan en 16 prompts, una muestra muy pequena.
- Limitaciones de idioma: solo se declaran ingles y chino; no se garantiza el rendimiento en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B, cuya licencia no figura en la informacion proporcionada.
- El modelo no responde preguntas: si se le pasa una pregunta sin el sobre `<assistant_answer>`, no es su tarea y no se ha evaluado ese uso.
- Salida solo de marcado: no incluye CSS; las clases `.ai-view`, `.card`, `.callout` y `.summary` dependen de la hoja de estilos del consumidor. Todo el HTML generado debe saneatizarse antes de insertarlo en un frontend publico.
- Es text-only: no hay proyector multimodal en el GGUF.
- La plantilla de chat modificada es imprescindible: sin `--jinja` o sin aplicar el sobre de entrada, el comportamiento no esta garantizado.
- El autor indica que la decodificacion recomendada es voraz (`temperature: 0`), coherente con la evaluacion.
- Soporte de arquitectura: requiere una build reciente de llama.cpp con `LLM_ARCH_QWEN35`; versiones antiguas no podran cargar el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wesjos/MD2HTML-rewriter-v1-GGUF
- Repositorio base (bf16 safetensors): https://huggingface.co/wesjos/MD2HTML-rewriter-v1
- Fichero Q4_K_M: https://huggingface.co/wesjos/MD2HTML-rewriter-v1-GGUF/resolve/main/MD2HTML-rewriter-v1.Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/wesjos/MD2HTML-rewriter-v1-GGUF/resolve/main/MD2HTML-rewriter-v1.Q8_0.gguf
- Demo en ingles ("what is GNU"): https://huggingface.co/wesjos/MD2HTML-rewriter-v1-GGUF/resolve/main/demo/en_gnu.png
- Demo en chino ("por que Minecraft usa Java"): https://huggingface.co/wesjos/MD2HTML-rewriter-v1-GGUF/resolve/main/demo/zh_minecraft.png
