# YuujiLab/Magnum-V4-12B-GGUF

## Resumen

Magnum-V4-12B-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo anthracite-org/magnum-v4-12b, un fine-tune conversacional de Mistral-Nemo-Instruct-2407 (12.247.782.400 parametros) orientado a chat y roleplay en ingles. Lo publica YuujiLab y su aportacion principal no es el entrenamiento, sino un parche del tokenizador y de los pesos de embedding y output para que los tokens de control ChatML (`<|im_start|>` y `<|im_end|>`) funcionen como tokens especiales nativos de un solo ID. El objetivo es corregir un problema conocido de los fine-tunes ChatML sobre Mistral-Nemo: el `eos_token_id` apuntaba a `</s>` (ID 2) y los delimitadores ChatML se tokenizaban como texto multi-token, lo que provocaba turnos que no terminaban y etiquetas filtradas en clientes como LM Studio.

El modelo hereda la arquitectura transformer densa de Mistral-Nemo, con 12.247 millones de parametros, ventana de contexto de 128.000 tokens (segun las especificaciones de Mistral-Nemo-Instruct-2407, no confirmado en la model card de este repo), licencia Apache 2.0 y soporte principal de ingles. Se distribuye en dos cuantizaciones: Q4_K_M (7,48 GB) y Q8_0 (13,0 GB), dentro de un repositorio de 20,5 GB.

Su relevancia practica es acotada pero concreta: para desarrolladores que despliegan fine-tunes de roleplay sobre Mistral-Nemo en entornos locales (llama.cpp, Ollama, LM Studio), este build elimina la necesidad de sobrescribir plantillas Jinja o de anadir stop-strings manuales, algo que reduce fragilidad en produccion. No aporta mejoras de calidad de modelo frente al upstream; es un parche de ergonomia de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (base Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (Mistral-Nemo base: 128.000 tokens) |
| Tipos de cuantizacion | Q4_K_M (7,48 GB), Q8_0 (13,0 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 20,5 GB |
| Modelo base | anthracite-org/magnum-v4-12b, mistralai/Mistral-Nemo-Instruct-2407 |
| Plantilla de chat | ChatML (Jinja embebida con roles system, developer, user, assistant) |

## Arquitectura y entrenamiento

La arquitectura es la de Mistral-Nemo-Instruct-2407: un transformer denso de 12.247 millones de parametros. Sobre esa base, anthracite-org realizo el fine-tune que da lugar a magnum-v4-12b, orientado a conversacion y roleplay. La model card de este repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos corresponden al repositorio upstream de anthracite-org, que aqui solo se referencia.

La innovacion tecnica de este build concreto es el parcheo del tokenizador y de los pesos. Se sustituyen dos slots Tekken sin uso, `<SPECIAL_10>` (ID 10) y `<SPECIAL_11>` (ID 11), por `<|im_start|>` y `<|im_end|>` con `token_type = 3` (CONTROL). Las filas 10 y 11 de `token_embd.weight` se inicializan con la media de los vectores subword que componian cada etiqueta ChatML, y se alinean los logits de `output.weight` para que `<|im_end|>` dispare de forma fiable al finalizar el turno. Ademas, se fijan `tokenizer.ggml.eos_token_id` y `tokenizer.ggml.eot_token_id` a 11 y se incrusta una plantilla Jinja ChatML multi-turno. El resultado es que `<|im_end|>` actua como token EOS real de un solo ID sin overrides de plantilla ni stop-strings manuales.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con plantilla ChatML nativa.
- Roleplay y personificacion, que es el caso de uso principal del fine-tune upstream.
- Razonamiento y generacion de codigo heredados de Mistral-Nemo-Instruct-2407 (no verificados con benchmarks en este repositorio).
- Terminacion de turno fiable mediante token EOS nativo (`<|im_end|>`, ID 11), lo que evita turnos desbocados.
- Compatibilidad con endpoints y clientes que consumen GGUF y plantillas Jinja embebidas (LM Studio, llama.cpp, Ollama).
- Soporte de roles system, developer, user y assistant en la plantilla incrustada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking o razonamiento explicito: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Roleplay y compania conversacional en local: el modelo esta afinado para mantener personajes y conversaciones largas en ingles; el parche ChatML garantiza que cada turno cierre correctamente, algo critico cuando el usuario encadena decenas de mensajes en un cliente como LM Studio.
- Despliegue en estaciones de trabajo con GPU de 8 GB: la cuantizacion Q4_K_M (7,48 GB) permite cargar el modelo completo en tarjetas consumer como RTX 3060 Ti, RTX 4060 Ti o RTX 3070, con margen para contexto moderado.
- Servidores de chat autoalojados para comunidades: con Q8_0 (13,0 GB) en una RTX 4080 o 4090 se obtiene una calidad cercana al original y terminacion de turno fiable, util para bots de Discord o interfaces web de chat.
- Evaluacion de fine-tunes de roleplay: investigadores que comparan variantes de magnum-v4 pueden usar este build para eliminar el ruido introducido por stop-strings manuales y medir el comportamiento real del modelo.
- Integracion en pipelines de agentes conversacionales en ingles: la plantilla ChatML embebida con roles system y developer facilita inyectar instrucciones de sistema sin reescribir el prompt en cada peticion.
- Prototipado de asistentes con contexto largo: si se confirma la ventana de 128.000 tokens heredada de Mistral-Nemo, el modelo sirve para resumir documentos extensos o mantener hilos largos, aunque la model card no lo verifica.
- Base para fine-tuning posterior en formato GGUF: el parche de tokens especiales simplifica el trabajo de quien quiera continuar el ajuste con ChatML nativo sin lidiar con tokenizaciones multi-token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio remite al upstream de anthracite-org para detalles de entrenamiento y benchmarks, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM estimada para Q4_K_M (7,48 GB): entre 8 y 9 GB en inferencia con contexto moderado; encaja en GPU consumer de 8 GB con cuantizacion y contexto ajustados.
- VRAM estimada para Q8_0 (13,0 GB): entre 14 y 16 GB; requiere GPU de 16 GB o mas, o descarga parcial a CPU.
- GPU recomendadas: RTX 3060 Ti, RTX 4060 Ti, RTX 3070 para Q4_K_M; RTX 4080, RTX 4090, A100 o H100 para Q8_0 con contexto amplio.
- Cabe en GPU consumer: si, en Q4_K_M en tarjetas de 8 GB; en Q8_0 en tarjetas de 16 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF y plantillas Jinja embebidas. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan los pesos originales en safetensors del upstream.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato disponible |
|---|---|---|---|---|---|
| YuujiLab/Magnum-V4-12B-GGUF | 12,25 B | no disponible (base: 128.000) | Chat/roleplay en ingles, ChatML nativo | Apache 2.0 | GGUF (Q4_K_M, Q8_0) |
| anthracite-org/magnum-v4-12b | 12,25 B | no disponible (base: 128.000) | Chat/roleplay en ingles, sin parche de tokens | Apache 2.0 | safetensors y GGUF upstream |
| mistralai/Mistral-Nemo-Instruct-2407 | 12,25 B | 128.000 | Instruct generalista multilingue | Apache 2.0 | safetensors |
| Modelos de roleplay de ~12 B en GGUF | variable | variable | Roleplay | variable | GGUF |

La diferencia clave frente al upstream magnum-v4-12b es exclusivamente el parcheo de tokens especiales ChatML y la plantilla embebida; el rendimiento de generacion deberia ser equivalente. Frente a Mistral-Nemo-Instruct-2407, este modelo esta mas especializado en conversacion y roleplay, pero pierde el soporte multilingue amplio del original (aqui solo se declara ingles).

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el multilingue de Mistral-Nemo no esta garantizado tras el fine-tune.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad; el riesgo de alucinacion es el habitual en modelos de 12 B sin datos de evaluacion publicados.
- El parche de tokens reemplaza slots Tekken sin uso (IDs 10 y 11); cualquier herramienta que asuma la tokenizacion original de Mistral-Nemo puede comportarse de forma inesperada con esos IDs.
- Los embeddings de los tokens ChatML se inicializan como media de los subwords originales; aunque la model card indica que el EOS dispara de forma fiable, no hay evaluacion publicada de posibles efectos secundarios en la coherencia de esos tokens.
- La licencia Apache 2.0 permite uso comercial, pero el fine-tune upstream y el modelo base deben verificarse por separado para confirmar compatibilidad.
- No hay benchmarks publicados en este repositorio; no se debe asumir rendimiento superior al upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un build reciente y sin validacion comunitaria.
- No se declara soporte de tool calling, vision ni modo thinking; no debe asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/YuujiLab/Magnum-V4-12B-GGUF
- Modelo upstream: https://huggingface.co/anthracite-org/magnum-v4-12b
- GGUF upstream: https://huggingface.co/anthracite-org/magnum-v4-12b-gguf
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
