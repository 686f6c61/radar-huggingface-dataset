# paulccg/Loyal-Puli-30B-GGUF

## Resumen

Loyal Puli 30B GGUF es una conversión cuantizada en formato GGUF del modelo Loyal Puli 30B de LoyalAI, orientada a su ejecución en CPU con llama.cpp. La conversión, realizada por el usuario paulccg en el proyecto "Which GGUF?", restaura la base de entrada de cada proyección empaquetada del modelo base y recuantiza los pesos a una mezcla Q4_K_M, de modo que el modelo de texto de 52 capas pueda ejecutarse en una build sin modificar de llama.cpp.

El modelo base, `LoyalAI/Loyal-Puli-30B`, fue construido por Loyal (loyal.ai) a partir de Muse Glimmer 30B, y cuenta con 27 854 794 240 parámetros según los metadatos del Hub. Esta conversión ocupa 19,25 GB y está pensada para máquinas con 24 GiB de RAM, donde se midieron 18,16 GiB de memoria pico en ocho prompts cortos en CPU con contexto de 2K. Existe una versión posterior del modelo base, Loyal Puli 1.5 30B, construida sobre Muse Glimmer 1.5 30B, que no es la que cubre esta ficha.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~27,9 mil millones de parámetros en hardware sin GPU, usando pesos cuantizados y la infraestructura estándar de llama.cpp, con un servidor local compatible con la API de Chat Completions documentado por el autor de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto de 52 capas (modelo base derivado de Muse Glimmer 30B) |
| Parametros totales | 27.854.794.240 (27,85 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en metadatos; los planes de memoria de la conversión cubren de 2K a 128K, con pruebas reales a 2K |
| Tipos de cuantizacion | Q4_K_M (mezcla) |
| Idiomas soportados | no disponible |
| Licencia | no-anthropic-license-v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (un único archivo `Loyal-Puli-30B-Q4_K_M.gguf` de 19,25 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de texto de 52 capas, según la model card de la conversión, construido sobre Muse Glimmer 30B. Los pesos empaquetados del checkpoint original conservan la base de entrada de sus proyecciones; la conversión de paulccg restaura esa base y recuantiza a una mezcla Q4_K_M para que llama.cpp pueda ejecutar el grafo sin repacking (`--no-repack`). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

La model card menciona un parámetro de plantilla de chat (`reasoning_strength`, con valor "low" en los ejemplos) y un modo de respuesta directa en el que el asistente se coloca explícitamente en modo respuesta. No se especifican innovaciones técnicas adicionales del modelo base en la información disponible. Tampoco se documentan la arquitectura de atención ni detalles de la ventana de contexto más allá de los planes de memoria que cubren de 2K a 128K.

## Capacidades

- Generación de texto conversacional de un solo turno con plantilla de chat integrada, verificada en llama-cli con razonamiento de baja intensidad.
- Modo de respuesta directa: la conversación puede configurarse para que el asistente responda sin razonamiento extendido; en las pruebas, los ocho prompts alcanzaron el token de fin en 16 tokens.
- Razonamiento configurable mediante `reasoning_strength` en las kwargs de la plantilla de chat.
- Servicio local con API de Chat Completions mediante `llama-server`, con respuestas directas, respuestas en streaming y preguntas de seguimiento con historial.
- Ejecución en CPU sin GPU mediante llama.cpp, con soporte de hilos y ajuste de memoria (`-c`, `-fa`, `-t`, `-tb`, `-b`, `-ub`).
- Capacidad de seguir instrucciones sencillas, aunque con fallos documentados: en las pruebas, las tres variantes (GGUF y los dos layouts de CPU) acertaron siete objetivos e incumplieron la instrucción de copiar código.
- Capacidades multilingües: no disponible.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en CPU sin GPU: el modelo puede ejecutarse en un equipo Linux x86-64 con AVX2 y FMA usando llama.cpp b13638, cuatro hilos y un contexto de 2K, con un pico medido de 18,16 GiB de memoria en proceso. Es adecuado para estaciones de trabajo con 24 GiB de RAM que no dispongan de GPU.
- Servicio de API local de chat: mediante `llama-server` se expone una API compatible con Chat Completions en localhost, lo que permite integrar el modelo en aplicaciones Python que envían peticiones con historial de conversación.
- Prototipado de asistentes conversacionales: la plantilla de chat integrada y el ajuste de `reasoning_strength` permiten probar respuestas directas o con razonamiento extendido en un flujo de chat de un solo turno.
- Evaluación de cuantización y de layouts de memoria: el repositorio documenta planes de memoria de 2K a 128K con cachés F16, Q8_0 y Q4_0 y comparativas con los layouts de CPU alternativos, lo que lo hace útil para quienes necesitan elegir entre distintas opciones de despliegue en memoria.
- Entornos con espacio en disco limitado: el archivo GGUF de 19,25 GB y los layouts alternativos de 8,51 GB o 7,00 GB permiten seleccionar el compromiso entre huella de memoria y formato de ejecución (por ejemplo, pesos mapeados en memoria para máquinas de 16 GiB).
- Despliegue en pipelines de texto sin aceleración por hardware: para tareas de generación de texto sensible a coste donde no se requiere baja latencia y se acepta el rendimiento de la ejecución en CPU descrito (una comprobación de chat simple tardó unos 100 segundos incluyendo el arranque).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son pruebas cualitativas del autor de la conversión: una suma simple respondida correctamente en unos 100 segundos incluyendo el arranque en CPU, y ocho prompts cortos en los que todas las variantes acertaron siete objetivos y fallaron uno (copiar código). El autor indica expresamente que ocho prompts no permiten establecer calidad general ni equivalencia.

## Requisitos de hardware

- VRAM: no disponible; la conversión está orientada a ejecución en CPU. En caso de ejecutarse en GPU, el tamaño del archivo es de 19,25 GB y habría que sumar la caché KV del contexto elegido.
- GPU recomendadas: no disponible en la información proporcionada. El despliegue documentado usa explícitamente `-ngl 0` (sin capas en GPU) sobre CPU Linux x86-64 con AVX2 y FMA y cuatro hilos.
- Memoria RAM: 18,16 GiB de pico medido en proceso con llama.cpp a 2K de contexto, con un punto de partida razonable de 24 GiB. Para máquinas de 16 GiB existen el layout mapeado en memoria de 8,51 GB y el checkpoint original de 7,00 GB, ambos por debajo de 8 GiB en tareas cortas.
- Opciones de despliegue: llama.cpp b13638 (`llama-cli` y `llama-server`), Hugging Face CLI para la descarga; los layouts alternativos se ejecutan con los runners de CPU publicados en el repositorio `which-gguf`.
- Latencia y throughput: no disponibles como medidas sistemáticas; la referencia documentada es de unos 100 segundos para una suma simple incluyendo el arranque, y una longitud de respuesta limitada a 16 tokens en modo respuesta directa en las pruebas de ocho prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal-Puli-30B-GGUF (esta ficha) | 27,85 mil millones | no disponible (planes de 2K a 128K) | GGUF Q4_K_M, 19,25 GB | no-anthropic-license-v1.0 | Hugging Face (paulccg) |
| Loyal-Puli-30B (checkpoint original) | no disponible | no disponible | Checkpoint empaquetado compacto, 7,00 GB | misma licencia del modelo base | Hugging Face (LoyalAI) |
| Loyal-Puli-30B-AVX2 | no disponible | no disponible | Layout mapeado en memoria, 8,51 GB | no disponible | Hugging Face (paulccg) |
| Loyal-Puli-1.5-30B-GGUF | no disponible | no disponible | GGUF Q4_K_M, 19,25 GB | no disponible | Hugging Face (paulccg) |

La primera opción de la tabla es la conversión que se documenta aquí; la segunda es el checkpoint original del modelo base; la tercera es el layout alternativo de paulccg para máquinas de 16 GiB; la cuarta es la conversión GGUF de la versión posterior del modelo. No se describe la existencia de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- La conversión es independiente del autor original del modelo; la model card acredita la fuente ("Based on Loyal Puli 30B by Loyal") y exige imprimir una línea de crédito al ejecutar.
- La licencia no-anthropic-license-v1.0 no es una licencia permisiva estándar y está etiquetada como "other"; debe leerse `LICENSE-NAL.txt` y `USAGE_POLICY.md` antes de cualquier uso, y no se confirmó si permite uso comercial.
- La evaluación de calidad es muy limitada: ocho prompts no permiten concluir nada sobre calidad general ni equivalencia con el modelo base; el autor lo indica explícitamente.
- Las pruebas documentadas se realizaron en CPU Linux x86-64 con AVX2 y FMA, cuatro hilos y contexto de 2K; no se documentan pruebas en GPU, Windows, macOS ni con contextos largos reales (los planes de memoria de hasta 128K son solo estimaciones de buffers).
- No se dispone de información sobre idiomas soportados, sesgos, riesgo de alucinación ni rendimiento en tareas multilingües.
- Debe cumplirse la versión de llama.cpp indicada (b13638) y los parámetros de ejecución documentados, incluido `--offline --no-repack --fit off -ngl 0`, para reproducir los resultados.
- El repositorio ocupa 19,2 GB y la descarga requiere al menos 20 GiB de espacio libre en disco.
- El modelo base corresponde a Puli 1.0, aunque exista una versión 1.5 sobre Muse Glimmer 1.5 30B; no son intercambiables, aunque comparten nombre de archivo en su versión GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paulccg/Loyal-Puli-30B-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Licencia: https://huggingface.co/paulccg/Loyal-Puli-30B-GGUF/blob/main/LICENSE-NAL.txt
- Puli 1.5 (versión posterior): https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- Conversión GGUF de Puli 1.5: https://huggingface.co/paulccg/Loyal-Puli-1.5-30B-GGUF
- Muse Glimmer 30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Layout AVX2 para 16 GiB de RAM: https://huggingface.co/paulccg/Loyal-Puli-30B-AVX2
- Proyecto "Which GGUF?": https://paul-cch.github.io/which-gguf/loyal-puli-30b/
- Fuente de la conversión: https://github.com/paul-cch/which-gguf/tree/puli-cpu-v0.3.1/tools/puli
- Runner de CPU: https://github.com/paul-cch/which-gguf/tree/puli-cpu-v0.3.1/puli-cpu
- Servidor y cliente Linux: https://github.com/paul-cch/which-gguf/tree/puli-api-v0.2.0/tools/puli/server
- Build de llama.cpp: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Protocolo de pruebas: https://github.com/paul-cch/which-gguf/blob/main/tools/puli/probes.md
- Colección de paulccg: https://huggingface.co/collections/paulccg/loyal-puli-30b-on-a-cpu-6b2b78a10ef3b914a535b43a
