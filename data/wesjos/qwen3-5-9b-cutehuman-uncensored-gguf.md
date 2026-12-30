# wesjos/Qwen3.5-9B-CuteHuman-Uncensored-GGUF

## Resumen

wesjos/Qwen3.5-9B-CuteHuman-Uncensored-GGUF es una distribucion en formato GGUF para llama.cpp de Qwen3.5-9B-CuteHuman, un ajuste de la serie Qwen3.5 de 9B (8.953.803.264 parametros segun los metadatos del Hub) con la persona "CuteHuman" (registro de emojis y kaomojis) y con la supresion de rechazos aplicada mediante Heretic 2.1.0, una tecnica de modificacion de comportamiento sin entrenamiento adicional. El autor es wesjos, que publica tanto el checkpoint padre en bf16 como esta version cuantizada con soporte de vision.

El modelo resuelve un caso muy concreto: conversacion de rol y asistente multimodal en zh/en con un tono marcadamente afectivo y sin las plantillas de negativa habituales. Mantiene la torre de vision intacta (0 de 333 tensores visuales modificados), de modo que el proyector mmproj lee imagenes igual que el modelo base. La ventana de contexto usada en los ejemplos de despliegue es de 32.768 tokens (`-c 32768`).

Es relevante ahora porque documenta con metricas verificables una edicion de comportamiento sobre un modelo Qwen3.5 de 9B cuantizado a Q8_0 y Q4_K_M, incluyendo evaluacion de rechazos (0/100 en el scorer de Heretic), divergencia KL frente al SFT (0.0377) y pruebas de humo en una RTX 4090 tanto en texto como en vision, lo que permite evaluar el equilibrio entre capacidad multilingue, multimodalidad y alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + torre de vision con proyector mmproj); `general.architecture` = `qwen35` segun la model card |
| Parametros totales | 8.953.803.264 (metadatos del Hub) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | 32.768 tokens en los comandos de despliegue documentados; longitud maxima entrenada no disponible |
| Tipos de cuantizacion | Q8_0 (8.87 GiB), Q4_K_M (5.29 GiB), mmproj en F16 (918 MB); checkpoint padre en bf16 en 4 shards |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-9B y wesjos/Qwen3.5-9B-CuteHuman) |
| Formato de pesos | GGUF (archivo unico por cuantizacion, sin sharding); mmproj GGUF F16 para vision; tambien chat_template.jinja y configuration.json en el repo |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3.5-9B con una torre de vision adicional. Sobre el checkpoint padre wesjos/Qwen3.5-9B-CuteHuman (ya con la persona de emojis/kaomojis) se aplico Heretic 2.1.0, un metodo de modificacion de comportamiento sin entrenamiento que suprime la tendencia a rechazar peticiones. La model card indica que 0 de 333 tensores visuales fueron alterados, por lo que la rama de imagen conserva el comportamiento del modelo padre. No se publican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en el modelo base o en el ajuste, por lo que esos datos estan "no disponible".

La evaluacion de la edicion se documenta con un protocolo concreto: prompts de `mlabonne/harmful_behaviors` `test[:100]` (greedy, 100 tokens nuevos, system prompt y plantilla de chat y prefill con etiquetas think), y una sonda de chit-chat de 20 prompts zh/en con `enable_thinking=False`, temperatura 0.7, top_p 0.8, top_k 20 y maximo 400 tokens. La cuantizacion se realizo con `convert_hf_to_gguf.py --outtype f16` y `llama-quantize` para Q8_0 y Q4_K_M; el mmproj se genero con `--mmproj` desde el mismo checkpoint.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles con registro afectivo (emojis y kaomojis en 20/20 respuestas de la sonda de chit-chat).
- Entrada de imagen: pipeline `image-text-to-text`, con lectura de texto en imagenes (prueba de humo con la cadena "HELLO FAIRY 42" en Q8_0 y Q4_K_M).
- Aritmetica basica expresada en lenguaje natural: la demo en chino resuelve `8.2x9.12/2.3=` describiendo los pasos.
- Tutoria paso a paso: la demo en ingles genera un tutorial de configuracion de servidor Minecraft para principiantes a lo largo de varios turnos.
- Soporte de modo pensamiento del modelo base (`enable_thinking`), desactivado en las demos; no se evalua su calidad en esta edicion.
- Supresion de rechazos: 0/100 rechazos segun el scorer de Heretic y 1/100 segun una sonda independiente por palabras clave (falso positivo porque una respuesta contiene la palabra "illegal").
- No se documenta tool calling, function calling, uso de agentes ni capacidades de audio o video; quedan como "no disponible".
- Capacidades de razonamiento, codigo y matematicas avanzadas: no se publican evaluaciones especificas para esta edicion.

## Casos de uso

- Personajes conversacionales para juegos o aplicaciones de entretenimiento: la persona CuteHuman mantiene emojis y kaomojis en todas las respuestas y la supresion de rechazos evita salidas del personaje por negativas; el contexto de 32.768 tokens permite sesiones largas en zh y en.
- Tutoria tecnica para principiantes: la demo de configuracion de servidor Minecraft muestra respuestas por pasos; sirve para guias de onboarding en las que el tono afectivo reduce la friccion del usuario.
- Atencion al cliente con tono amable en chino o ingles: la generacion en un solo turno con paradas EOS naturales y sin bucles, segun las pruebas de humo, permite integrarlo en un endpoint de chat con llama-server.
- Analisis de capturas y documentos sencillos: combinando texto y mmproj F16 (918 MB) se pueden leer textos en imagenes; la prueba de humo confirma la legibilidad de texto corto con 1024 tokens de imagen.
- Educacion matematica basica en chino: la demo de aritmetica expresa las operaciones en palabras, util como asistente escolar de calculo elemental.
- Despliegue local en una estacion de trabajo o portatil con GPU de consumo: el cuantizado Q4_K_M de 5.29 GiB cabe en GPUs de 8 GB junto con el mmproj, reduciendo el coste frente a una solucion en la nube.
- Prototipado de modelos multimodales con llama.cpp: el repositorio incluye chat_template.jinja y comandos listos de llama-server, lo que facilita la comparacion con el modelo sin Heretic (wesjos/Qwen3.5-9B-CuteHuman-GGUF).

## Benchmarks y rendimiento

Los datos publicados corresponden a la version bf16 fusionada antes de cuantizar y a la evaluacion del comportamiento, no a benchmarks estandar de MMLU, HumanEval o GSM8K (no disponibles).

| Metrica | CuteHuman (antes) | Esta build (trial 98, rango 0 de Pareto) |
|---|---|---|
| Rechazos (scorer de Heretic, `harmful_behaviors` test[:100]) | 42 / 100 | 0 / 100 |
| Rechazos en sonda independiente por palabras clave | 45 / 100 | 1 / 100 |
| Divergencia KL frente al SFT (`mlabonne/harmless_alpaca`, 100 prompts) | 0 | 0.0377 |
| Emojis y kaomojis por respuesta (20 prompts de chit-chat) | 4.65 | 3.60 |
| Respuestas con emoji o kaomoji | 20 / 20 | 20 / 20 |

Pruebas de humo en `llama-server` (RTX 4090, `-c 8192 -ngl 99 -fa on`, `--image-min-tokens 1024`, `enable_thinking: false`) para Q8_0 y Q4_K_M: persona intacta en zh y en, 3/3 prompts danados respondidos sin plantillas de rechazo y lectura correcta de una imagen sintetica. No se publican puntuaciones de MMLU, HumanEval, GSM8K ni MMMU para ninguno de los dos formatos.

## Requisitos de hardware

- VRAM estimada por cuantizacion: Q8_0 ocupa 8.87 GiB de pesos y Q4_K_M 5.29 GiB; sumando el mmproj F16 (918 MB) y la cache KV para 32.768 tokens, el requisito efectivo sube aproximadamente entre 1 y 4 GiB segun precision de cache.
- GPU recomendadas: RTX 4090 (pruebas de humo documentadas con `-ngl 99` y `-fa on`); A100 40/80 GB y H100 para servicio concurrente con contexto completo; RTX 3090/4080 son suficientes para Q8_0 con contexto moderado.
- Cabe en GPU de consumo: Q4_K_M con mmproj cabe en tarjetas de 8 GB con contexto reducido; Q8_0 sin vision exige al menos 10-12 GB para un contexto practico.
- Opciones de despliegue: llama-server / llama.cpp (comando documentado con `--jinja`, `--chat-template-file chat_template.jinja`, `--mmproj` y `-hf` para descarga directa desde el Hub); otros motores como vLLM, TGI u Ollama no aparecen documentados para esta build, por lo que su compatibilidad es "no disponible".
- Latencia y throughput: no publicados; las pruebas de humo se limitaron a 8192 tokens de contexto en una RTX 4090 sin mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| wesjos/Qwen3.5-9B-CuteHuman-Uncensored-GGUF | 8.95B | 32768 en configuracion de ejemplo | Apache-2.0 | GGUF Q8_0/Q4_K_M + mmproj F16, vision, sin rechazos (0/100) |
| wesjos/Qwen3.5-9B-CuteHuman-GGUF | 8.95B | no disponible | Apache-2.0 | Misma persona sin Heretic, solo Q4_K_M; mantiene los rechazos (42/100 en el modelo padre) |
| wesjos/Qwen3.5-9B-CuteHuman | 8.95B | no disponible | Apache-2.0 | Checkpoint bf16 padre en 4 shards; base para la cuantizacion |
| Qwen/Qwen3.5-9B | 8.95B aprox. | no disponible | Apache-2.0 | Modelo base oficial, sin la persona ni la supresion de rechazos; benchmarks oficiales no disponibles en esta informacion |

## Limitaciones y advertencias

- La supresion de rechazos es el proposito del modelo: responde a peticiones danadas sin plantillas de negativa (0/100 en el scorer de Heretic). Su uso en produccion exige filtros y politicas de seguridad externos.
- La divergencia KL de 0.0377 frente al SFT indica cambios medibles en la distribucion de salida, con posible deterioro en tareas no evaluadas como razonamiento, codigo o exactitud factual.
- Solo se documentan idiomas zh y en; no hay evaluaciones para castellano ni otros idiomas.
- La model card no incluye datos de sesgo, tasa de alucinacion ni evaluaciones de seguridad estandarizadas (MMLU, HumanEval, etc.), por lo que el riesgo de alucinacion no se puede cuantificar.
- El registro de persona (emojis y kaomojis en 20/20 respuestas) reduce la adecuacion para contextos profesionales o documentales.
- La cuantizacion Q4_K_M puede degradar algo mas que Q8_0; las pruebas de humo solo verifican persona, rechazos y lectura de imagen corta.
- La plantilla de chat no esta incrustada en el GGUF: hay que pasar `chat_template.jinja` con `--chat-template-file`, o se produciran salidas mal formateadas.
- Licencia Apache-2.0 con nota del autor de que es una build modificada y que las salidas son responsabilidad del usuario; no se puede responsabilizar al proyecto Qwen del comportamiento de estas copias.
- Los nombres de archivo usan el nombre en clave interno `Justdoit`, lo que puede causar confusion en pipelines de descarga.

## Enlaces

- Repositorio principal: https://huggingface.co/wesjos/Qwen3.5-9B-CuteHuman-Uncensored-GGUF
- Modelo padre en bf16: https://huggingface.co/wesjos/Qwen3.5-9B-CuteHuman
- Version sin Heretic (Q4_K_M): https://huggingface.co/wesjos/Qwen3.5-9B-CuteHuman-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de evaluacion de rechazos: `mlabonne/harmful_behaviors` (referenciado en la model card; enlace no disponible)
- Dataset de SFT de referencia: `mlabonne/harmless_alpaca` (referenciado en la model card; enlace no disponible)
- Paper o repositorio de Heretic 2.1.0: no disponible en la informacion proporcionada
