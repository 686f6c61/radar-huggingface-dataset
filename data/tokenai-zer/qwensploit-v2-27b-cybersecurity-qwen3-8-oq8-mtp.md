# TokenAI-zer/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-oQ8-mtp

## Resumen

Qwensploit-V2-27B-CyberSecurity-Qwen3.8-oQ8-mtp es una cuantizacion uniforme de 8 bits en formato MLX del modelo Qwensploit V2 27B, un ajuste fino QLoRA orientado a ciberseguridad desarrollado por xtools-at sobre la base Qwen3.8-27B. Esta variante concreta la publica el usuario TokenAI-zer y esta pensada exclusivamente para Apple Silicon, conservando la cabeza MTP (multi-token prediction) del modelo original para acelerar la decodificacion mediante decodificacion especulativa. El repositorio ocupa 30,00 GB repartidos en 6 shards de safetensors y no es compatible con GGUF ni con PyTorch estandar.

El modelo resuelve tareas de seguridad ofensiva y defensiva autorizada: pentesting, ejercicios red-team, investigacion de vulnerabilidades, codificacion segura, retos CTF y analisis defensivo. La arquitectura subyacente es Qwen3_5ForConditionalGeneration, un transformer multimodal con 64 capas de texto, tamano oculto de 5120 y una torre de vision de 333 tensores en BF16, lo que le permite procesar entradas de imagen y texto. El limite de contexto declarado en la configuracion es de 262.144 tokens, aunque el contexto realmente util depende de la memoria disponible en el equipo.

La relevancia de esta ficha radica en que es una de las pocas alternativas de 27B especializadas en ciberseguridad que se pueden ejecutar localmente en hardware de Apple, con una perdida de precision limitada al ser cuantizacion uniforme de 8 bits. No obstante, el autor no publica resultados de benchmarks posteriores a la cuantizacion, por lo que el rendimiento real en tareas de seguridad debe validarse empiricamente antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de vision) |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en config.json; contexto util limitado por memoria |
| Tipos de cuantizacion | 8 bits uniforme, affine, group size 64 (oMLX oQ8); torre de vision en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | qwensploit-upstream-terms (terminos del modelo original de xtools-at) |
| Formato de pesos | safetensors MLX (6 shards, 27,94 GiB de pesos; 27,96 GiB el directorio completo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal Qwen3.5 con 64 capas de texto, hidden size de 5120 y una torre de vision independiente compuesta por 333 tensores en BF16. Incluye una cabeza MTP de una capa oculta y 29 tensores en el indice de pesos, que habilita decodificacion especulativa cuando el runtime la activa. El pipeline declarado es image-text-to-text, por lo que acepta tanto imagenes como texto como entrada.

El modelo base es un ajuste fino QLoRA de xtools-at sobre Qwen3.8-27B, con una cadena de linaje que pasa por un merge de codigo (CodeForge-3xMerge), una variante "uncensored/heretic" y finalmente el especializado en ciberseguridad. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos detalles estan documentados en la model card del modelo original, no en la de esta cuantizacion. La innovacion tecnica destacable de esta variante es la preservacion de la cabeza MTP tras la cuantizacion, algo que no siempre se mantiene en conversiones a 8 bits.

## Capacidades

- Generacion de texto y razonamiento especializado en dominios de ciberseguridad (pentesting, red-team, investigacion de vulnerabilidades).
- Analisis y generacion de codigo, incluyendo codigo seguro y revision de superficies de ataque.
- Procesamiento multimodal: acepta imagenes ademas de texto gracias a la torre de vision.
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` con valores `xhigh` (por defecto), `medium` y `low`, y opcion de desactivar el pensamiento con `enable_thinking: false`. La plantilla usa etiquetas think.
- Decodificacion especulativa mediante cabeza MTP, que acelera la generacion cuando el runtime la habilita.
- Soporte de conversaciones multi-turno con contexto largo (hasta 262.144 tokens teoricos).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Auditoria de codigo en local: el modelo puede revisar fragmentos de codigo en busca de patrones inseguros y proponer correcciones, ejecutandose integramente en un Mac sin enviar codigo propietario a servicios externos, lo que encaja con politicas de confidencialidad estrictas.
- Ejercicios de red-team autorizados: sirve para redactar hipotesis de ataque, enumerar vectores y preparar informes de hallazgos en entornos controlados, con la ventaja de que el contexto de 262.144 tokens permite cargar documentacion extensa de un engagement.
- Preparacion de retos CTF: puede analizar capturas de pantalla o diagramas (gracias a la torre de vision) y razonar sobre binarios, trazas o configuraciones para guiar la resolucion de retos.
- Formacion y concienciacion en seguridad: genera explicaciones de vulnerabilidades conocidas y escenarios de practica para equipos defensivos, con el modo `reasoning_effort: medium` para equilibrar profundidad y latencia.
- Analisis de configuraciones e infraestructura: interpreta ficheros de configuracion, manifiestos y salidas de herramientas de escaneo, y propone endurecimientos concretos.
- Investigacion de vulnerabilidades: asiste en la redaccion de pruebas de concepto y en la correlacion de informacion tecnica de CVE, siempre con revision humana antes de cualquier ejecucion.
- Asistente de codificacion segura en el IDE: integrado via oMLX como servidor local en el puerto 8000, puede dar soporte a desarrolladores que trabajan en Apple Silicon sin conexion a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor de la cuantizacion indica explicitamente que esta variante no tiene resultados de benchmarks posteriores a la cuantizacion. El unico dato de rendimiento medido es una prueba de humo unica en un Apple M5 Max con 128 GB: 42,7 tok/s de decodificacion con MTP activado, prompt de 63 tokens y unos 600 tokens generados con `reasoning_effort: low`. No es un benchmark reproducible y la velocidad varia con la longitud de contexto y la tasa de aceptacion del MTP.

## Requisitos de hardware

- VRAM/unified memory estimada: al menos 30 GB solo para los pesos; con overhead de contexto y KV cache se recomienda un minimo de 40-48 GB de memoria unificada para contextos moderados.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M3 Max, M4 Max, M5 Max con 64 GB o mas). No es compatible con GPUs NVIDIA ni AMD por ser formato MLX.
- Cabe en GPU de consumo: si, pero solo en equipos Apple Silicon con memoria unificada suficiente; no cabe en GPUs de consumo tradicionales (RTX 4090 con 24 GB no puede cargar los 30 GB de pesos).
- Opciones de despliegue: oMLX (`omlx serve --model-dir ... --port 8000`), runtime MLX con soporte de vision Qwen3.5. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato; para esos runtimes habria que usar los GGUF publicados por xtools-at o mradermacher.
- Latencia y throughput: 42,7 tok/s medidos en un unico test con M5 Max de 128 GB y MTP activado. La variante oQ4 del mismo autor alcanza 56,2 tok/s en la misma prueba, a costa de menor fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwensploit-V2-27B-oQ8-mtp (esta ficha) | 27,78 B | 262.144 | MLX safetensors 8-bit | qwensploit-upstream-terms | Hugging Face, solo Apple Silicon |
| Qwensploit-V2-27B-oQ4-mtp | 27,78 B | 262.144 | MLX safetensors mixto 4/5/6/8-bit | qwensploit-upstream-terms | Hugging Face, solo Apple Silicon |
| Qwensploit-V2-27B-CyberSecurity-Qwen3.8 (BF16) | 27,78 B | 262.144 | safetensors transformers | qwensploit-upstream-terms | Hugging Face, requiere ~56 GB |
| Qwensploit-V2-27B-CyberSecurity-Qwen3.8-GGUF | 27,78 B | 262.144 | GGUF | qwensploit-upstream-terms | Hugging Face, compatible con llama.cpp |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es lossy y no hay benchmarks publicados que cuantifiquen la perdida de calidad respecto al BF16 original.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion relevante en un dominio donde comandos o exploits inventados pueden ser peligrosos; toda salida debe revisarse por un profesional antes de ejecutarse.
- El modelo no es un agente autonomo: la model card original insiste en que es un asistente de investigacion y analisis, no un sistema que deba operar sin supervision.
- La licencia `qwensploit-upstream-terms` es distinta de las licencias open source habituales; es imprescindible revisar el fichero LICENSE-NOTICE.md antes de cualquier uso comercial o redistribucion.
- El modelo base incluye una variante "uncensored/heretic" en su linaje, lo que puede reducir los rechazos ante peticiones sensibles; esto incrementa el riesgo de uso indebido y exige controles adicionales en produccion.
- El contexto de 262.144 tokens es un limite arquitectonico, no una garantia de memoria; en la practica el contexto util sera mucho menor en equipos con 64-128 GB.
- Solo funciona en Apple Silicon con runtime MLX; no es portable a GPUs NVIDIA ni a infraestructura cloud convencional sin reconvertir el modelo.
- La cabeza MTP debe activarse explicitamente en oMLX para obtener la aceleracion; sin ella el modelo funciona pero pierde la ventaja de velocidad.
- El repositorio tiene muy poca traccion (199 descargas, 0 likes) y la cuantizacion la publica un tercero no afiliado a xtools-at, por lo que la trazabilidad y el soporte son limitados.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/TokenAI-zer/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-oQ8-mtp
- Variante oQ4 del mismo autor: https://huggingface.co/TokenAI-zer/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-oQ4-mtp
- Modelo base BF16 (xtools-at): https://huggingface.co/xtools-at/Qwensploit-V2-27B-CyberSecurity-Qwen3.8
- GGUF del autor: https://huggingface.co/xtools-at/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-GGUF
- GGUF de mradermacher: https://huggingface.co/mradermacher/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-GGUF
- GGUF imatrix de mradermacher: https://huggingface.co/mradermacher/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-i1-GGUF
- Coleccion Qwensploit (tamanos 9B, 4B, 2B, 0.8B): https://huggingface.co/collections/xtools-at/qwensploit-cybersec-6ad62fa5c989cb6b06b36423
- Modelo Qwen3.8-27B original: https://huggingface.co/Qwen/Qwen3.8-27B
- Merge intermedio CodeForge: https://huggingface.co/xtools-at/Qwen3.8-27B-CodeForge-3xMerge
- Variante heretic intermedia: https://huggingface.co/xtools-at/Qwen3.8-27B-CodeForge-3xMerge-UNCENSORED-heretic
- Aviso de licencia: https://huggingface.co/TokenAI-zer/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-oQ8-mtp/blob/main/LICENSE-NOTICE.md
