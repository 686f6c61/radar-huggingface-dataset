# ryanpanda007/proton-1-506m

## Resumen

proton-1-506m es un modelo de chat denso de 506,5 millones de parametros, publicado en Hugging Face por el usuario ryanpanda007 el 29 de diciembre de 2026 bajo licencia Apache 2.0. Utiliza una arquitectura decoder-only de tipo LLaMA (`LlamaForCausalLM`) sin componentes propietarios: carga con `transformers` estandar y no requiere `trust_remote_code`. Esta especializado en generacion de texto y conversacion, e incorpora un formato de chat propio con soporte explicito para tool calling y mensajes de sistema.

El modelo es relevante fundamentalmente como experimento de formato y como referencia de lo que un transformer denso de ~0,5B de parametros puede hacer en tareas de chat y tool use. Su autor es explicito en la model card: el modelo es fluido y bien formateado, pero no es fiable a nivel factual ni en razonamiento multi-paso (1-4 % en GSM8K). Con una ventana de contexto de 4096 tokens, cabeceras de atencion por grupos (GQA) y embeddings atados, es una opcion ligera para pruebas locales, prototipado de agentes que verifican sus propias salidas y experimentos de plantilla de chat.

No es un modelo de uso general recomendado para produccion factual ni para matematicas. Su interes ahora mismo es doble: por un lado, ilustra los limites reales del escalado por debajo de 1B en tareas de razonamiento; por otro, sirve como banco de pruebas para pipelines de tool calling y evaluacion de plantillas, por su bajo coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, estilo LLaMA (`LlamaForCausalLM`, `model_type: llama`) |
| Parametros totales | 506.524.672 (506,5 M); embeddings atados (`tie_word_embeddings: true`) |
| Parametros activos | No aplica (modelo denso, todos los parametros activos por token) |
| Longitud de contexto | 4096 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | No disponible (pesos en `bfloat16`; cuantizacion GGUF/4-bit no documentada por el autor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`, bf16), repositorio de 1,0 GB |

Otros hiperparametros relevantes: `hidden_size` 1024, `num_hidden_layers` 30, 16 cabeceras de atencion y 4 cabeceras KV (GQA, `head_dim` 64), `intermediate_size` 4096 con SwiGLU (`gate_proj`/`up_proj`/`down_proj`), `vocab_size` 49.152 (tokenizer BPE byte-level v2 con 11 tokens especiales), `rope_theta` 100.000, `rms_norm_eps` 1e-6.

## Arquitectura y entrenamiento

proton-1-506m es un transformer decoder-only denso convencional. Emplea atencion con RoPE (theta 100.000), normalizacion RMS y MLP con activacion SwiGLU. Las 30 capas usan atencion multi-consulta agrupada (16 cabeceras de consulta y 4 de clave/valor), lo que reduce el coste de cache KV. La cabeza de salida comparte pesos con el embedding de entrada, de modo que `lm_head.weight` no se almacena por separado. Los pesos publicados son los maestros en fp32 convertidos a `bfloat16`.

El tokenizer es propio (`v2`, BPE byte-level sobre 49.152 tokens) con 11 tokens especiales definidos: `<pad>` 0, `<unk>` 1, `<bos>` 2, `<eos>` 3, `<sep>` 4, `< |system|>` 5, `< |user|>` 6, `< |assistant|>` 7, `< |tool|>` 8, `< |tool_call|>` 9 y `< |/tool_call|>` 10. El formato de chat es `bos` + bloque `system` (opcional) + bloque `user` + bloque `assistant`, con separadores `<sep>` y `<eos>` al final; una lista `tools` no vacia se añade al bloque de sistema como `Available tools (JSON schema):` seguido del JSON. Las llamadas a herramienta se codifican entre las etiquetas `tool_call` y `close_tool_call`. La plantilla esta disponible en `chat_template.jinja` y en `tokenizer_config.json`.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Esos datos figuran como no disponibles. Tampoco se describen innovaciones tecnicas adicionales (no hay decodificacion especulativa, atencion lineal ni recurrencia).

## Capacidades

- Generacion de texto fluida y con formato correcto para respuestas cortas en ingles.
- Chat conversacional mediante plantilla propia con roles `system`, `user`, `assistant` y `tool`.
- Tool calling / function calling: emite JSON valido en el 95 % de los 60 casos evaluados, nombre de herramienta correcto en el 88,3 % y argumentos correctos en el 46,7 %; llamada completamente correcta (nombre + argumentos) en el 45,0 %.
- Recuperacion en contexto corto: recall medio de 0,98 en needle-in-haystack a 2048 tokens (10 ensayos x 5 profundidades).
- Comprension limitada de lenguaje y conocimiento: ligeramente por encima del azar en ARC-Easy (39,3 %), ARC-Challenge (26,0 %), HellaSwag (36,7 %), PIQA (67,3 %), OpenBookQA (31,7 %) y MMLU (31,6 %).
- Razonamiento matematico muy limitado (GSM8K: 1-4 %).
- Soporte de inferencia en vLLM mediante servidor compatible con OpenAI; compatibilidad con `text-generation-inference` y `endpoints_compatible` segun los tags del Hub.
- Capacidades de vision, audio, modo de pensamiento o agentes multi-paso: no disponibles.

## Casos de uso

- Prototipado de agentes con autoverificacion: en un bucle donde un modelo mayor o un validador programatico comprueba las llamadas a herramienta, proton-1-506m puede generar el esqueleto JSON de la llamada (95 % valido) a coste casi nulo y delegar la validacion de argumentos.
- Pruebas de formato de chat y plantillas: ideal para validar `chat_template.jinja`, el manejo de token 193 (salto de linea inicial generado en `assistant`), `<sep>` y `<eos>` en pipelines propios de `transformers` o vLLM sin tener que descargar un modelo grande.
- Chat local ligero en ingles: con 506,5 M de parametros en bf16 ocupa alrededor de 1 GB, por lo que puede ejecutarse en portatiles y entornos sin GPU para respuestas cortas de baja exigencia.
- Evaluacion de tool calling en pipelines CI: sirve como modelo de juguete y bajo coste para comprobar que el parser de `<tool_call>` y el enrutador de funciones de una aplicacion procesan correctamente la salida del modelo antes de subir al modelo real de produccion.
- Recuperacion dentro de contexto medio: con recall 0,98 en 2048 tokens, es adecuado para experimentos de needle-in-haystack y para comprobar indexadores o generadores de prompt antes de cambiar a un modelo mayor.
- Banco de pruebas de cuantizacion y perfiles de velocidad: por su tamano, permite medir rapido el efecto de bf16 frente a fp16 o cuantizacion en throughput y calidad de salida sin consumir recursos de modelos 7B+.
- Experimentos academicos de escala: util para estudios comparativos sobre que tareas se aprenden y cuales no a ~500 M de parametros (por ejemplo, por que PIQA supera notablemente a HellaSwag a esta escala).

## Benchmarks y rendimiento

Evaluacion declarada por el autor, decodificacion voraz, tareas de multiple opcion puntuadas por verosimilitud y GSM8K comparando el ultimo numero generado con la respuesta correcta.

| Tarea | Resultado | n | Azar |
|---|---|---|---|
| ARC-Easy | 39,3 % (118/300) | 300 | 25 % |
| ARC-Challenge | 26,0 % (78/300) | 300 | 25 % |
| HellaSwag | 36,7 % (109/300) | 300 | 25 % |
| PIQA | 67,3 % (202/300) | 300 | 50 % |
| OpenBookQA | 31,7 % (95/300) | 300 | 25 % |
| MMLU | 31,6 % (36/114) | 114 | 25 % |
| LAMBADA (ultima palabra) | 30,7 % (92/300) | 300 | ~0 % |
| GSM8K, 4-shot plano | 1,0 % (2/200) | 200 | -- |
| GSM8K, 4-shot plano | 1,4 % (7/500) | 500 | -- |
| GSM8K, formato chat voraz | 4,0 % (8/200) | 200 | -- |
| GSM8K, formato chat voraz | 3,0 % (15/500) | 500 | -- |

| Tool calling (60 casos, voraz) | Metrica |
|---|---|
| JSON valido | 95,0 % |
| Nombre de herramienta correcto | 88,3 % |
| Argumentos correctos | 46,7 % |
| Llamada completamente correcta | 45,0 % (27/60) |

Prueba de humo conversacional: 2 de 8 prompts hechos a mano (saludo, capital, lista y cuatro problemas de GSM8K) dieron respuesta coherente y correcta; los prompts no matematicos derivan a menudo hacia continuaciones de problemas de matematicas. Needle-in-haystack a contexto 2048: recall medio 0,98 en 10 ensayos x 5 profundidades.

## Requisitos de hardware

- VRAM aproximada en bf16: en torno a 1 GB para pesos (506,5 M x 2 bytes) mas ~1 GB de repositorio; la cache KV a 4096 tokens es pequena gracias a GQA (4 cabeceras KV por capa, 30 capas, `head_dim` 64), del orden de decenas de MB.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM libre; RTX 3060, RTX 4060 Ti, RTX 4090, A10, L4, A100 o H100 sobran ampliamente. Tambien funciona en CPU con memoria RAM suficiente (>=2-4 GB).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de gama de entrada o portatil con >=2 GB.
- Opciones de despliegue: `transformers` estandar (sin `trust_remote_code`), vLLM con servidor compatible con OpenAI, `text-generation-inference` segun los tags del Hub. No hay confirmacion de pesos GGUF publicados para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| proton-1-506m | 506,5 M denso | 4096 | MMLU 31,6 %, GSAM8K 1-4 %, tool calling completo 45 % | Apache 2.0 | Hugging Face (repo, 0 descargas) |
| Alternativas de ~0,5B open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos comparativos publicados en la informacion disponible frente a modelos de la misma categoria. Como referencia cualitativa, los transformers densos de ~0,5B en ingles suelen situarse cerca del azar en MMLU y ARC-Challenge y muy por debajo de los modelos de >=7B en razonamiento aritmetico; la ficha no dispone de numeros verificables de terceros para confrontar.

## Limitaciones y advertencias

- Fiabilidad factual baja: la propia model card indica que el modelo no es fiable a nivel factual. En la prueba de humo, solo 2 de 8 prompts dieron respuesta correcta.
- Razonamiento matematico practicamente no aprendido (GSM8K 1-4 %). Las respuestas son fluidas pero a menudo erroneas.
- Deriva de tema: los prompts no matematicos tienden a convertirse en continuaciones de problemas de matematicas.
- Tool calling: los argumentos exactos fallan en mas de la mitad de los casos (46,7 % de acierto en argumentos, 45 % en llamada completa).
- Idiomas: solo ingles (`en`); otros idiomas no estan soportados ni evaluados.
- Contexto limitado a 4096 tokens; el recall de 0,98 se midio a 2048, no al maximo.
- Sesgos: no se documentan analisis de sesgo en la model card; cabe esperar los sesgos derivados de los datos de entrenamiento, que tampoco se describen (no disponible).
- Licencia Apache 2.0: permite uso comercial y modificaciones conforme a sus terminos, sin restricciones adicionales documentadas por el autor.
- En produccion conviene tratarlo como modelo experimental: repo privado o de reciente publicacion (0 descargas, 0 likes en el momento de la ficha) y evaluacion limitada (300 muestras en la mayoria de tareas, 114 en MMLU, 60 en tool calling).
- La model card no documenta procedencia de los datos de entrenamiento ni mitigaciones de alucinacion; asumir ausencia de garantias.

## Enlaces

- Hugging Face: https://huggingface.co/ryanpanda007/proton-1-506m
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) distintos del propio Hub.
