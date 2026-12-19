# SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-EXL3-5.0bpw

## Resumen
Mako-Glimmer-1.5-30B-Fusion-Abliterated-EXL3-5.0bpw es una cuantización EXL3 a 5,0 bits por peso (bpw) de un modelo multimodal de 30B parámetros (29,6B densos según la model card) derivado de la familia Muse Glimmer 1.5 de Meta. SharkQuant parte de los pesos BF16 "abliterated" de OpenUncensored, aplica una fusión de dos LoRA de rango 16 sobre las capas de lenguaje 36-51 entrenadas con trazas de codigo y tool calling (Fable 5, DeepSeek V4.1 Flash, Kimi K3, GLM 5.2 y ejercicios sinteticos con esquema Hermes), y cuantiza con ExLlamaV3 1.7.4 a 5,0 bpw con codebook `mul1`.

El modelo conserva la torre de visión ViT-G/14 de 50 capas y una ventana de contexto declarada de más de 1M tokens, con 52 capas de texto y 13 capas de atención completa. El repo ocupa 20,9 GB en cinco shards y está pensado para inferencia con ExLlamaV3, con soporte opcional de decodificación especulativa DFlash-2 (2,99× de aceleración medida en las comprobaciones offline del autor).

Es relevante porque empaqueta en un solo checkpoint una receta reproducible de abliteración + fusión de trazas + cuantización de 5 bits, con una validación honesta y acotada (164 ejemplos de entrenamiento, 500 tareas emparejadas frente al BF16 abliterado sin mejora estadísticamente significativa). Es un modelo experimental (etiquetado "Experimental Pilot B") más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (52 capas de texto + torre de visión ViT-G/14 de 50 capas), atención completa en 13 capas y SWA-2048 en el resto |
| Parametros totales | 29,6B (metadatos del Hub: 10.446.330.240 parámetros en los pesos cuantizados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens declarados en la model card; caché KV de 13 KiB/token en FP16 |
| Tipos de cuantizacion | EXL3 5,0 bpw en capas de lenguaje, 6-bit en `lm_head` y visión, codebook `mul1` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 5 shards, 20,89 GB / 19,46 GiB) |

## Arquitectura y entrenamiento
El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, un transformer denso de 29,6B parámetros con 52 capas de lenguaje y una torre de visión ViT-G/14 de 50 capas. La atención usa un esquema híbrido: 13 capas de atención completa (2 cabezas KV, `head_dim=128`, 13 KiB/token en FP16) y el resto con ventana deslizante de 2048 tokens, lo que permite declarar contexto de más de 1M tokens con un coste de caché KV contenido (~1,74 GB a 128K, ~3,49 GB a 256K).

Sobre los pesos BF16 abliterated de OpenUncensored (edición direccional rank-1 sobre 104 tensores `o_proj`/`down_proj` en capas L0-L51), SharkQuant aplica una fusión "Pilot B" de dos LoRA de rango 16 que se combinan en un merge de rango 32 sobre `q_proj`, `v_proj` y `mlp.up_proj` en las capas 36-51 (48 tensores), con escalas 0,1875 para codigo y 0,125 para herramientas. El entrenamiento usa 164 ejemplos (96 continuaciones/soluciones de codigo, 36 llamadas `read_file` adaptadas, 32 ejemplos sinteticos con esquema Hermes de aclaraciones, correcciones, errores y tests) con pérdida solo en el turno del asistente y trayectorias train/val disjuntas. La cuantización final se realiza con ExLlamaV3 1.7.4, calibración 128×2.048 y `out_scales: auto`.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla nativa `chat_template.jinja`.
- Razonamiento y generación de codigo, reforzado por la fusión de trazas de Fable 5, DeepSeek V4.1 Flash, Kimi K3 y GLM 5.2.
- Tool calling / function calling con esquema Hermes (llamadas, aclaraciones, correcciones de errores y tests).
- Capacidad multimodal image-text-to-text mediante la torre de visión ViT-G/14 (aunque el autor advierte que la inferencia de visión no está validada).
- Decodificación especulativa con el drafter DFlash-2 opcional (2,99× de aceleración).
- Contexto largo de más de 1M tokens con caché KV eficiente.
- Modo "uncensored"/abliterated: reducción deliberada de rechazos mediante edición direccional rank-1.

## Casos de uso
- Asistencia de codigo en IDE: el modelo puede completar y depurar funciones aprovechando las trazas de codigo de la fusión y su contexto largo para mantener archivos completos en la ventana.
- Agentes con tool calling: el esquema Hermes y las llamadas `read_file` entrenadas permiten integrarlo en pipelines de agentes que leen ficheros, ejecutan tests y corrigen errores en varios pasos.
- Atención al cliente técnica multi-turno: el contexto de más de 1M tokens permite mantener historiales largos de incidencias sin truncar, con caché KV de solo 13 KiB/token.
- Analisis de documentacion extensa con imagenes: la torre ViT-G/14 permite procesar capturas y diagramas junto a texto largo, útil para soporte de producto o revisión de manuales.
- Generación de tests y correcciones automatizadas: los 32 ejemplos sinteticos de tests y errores del entrenamiento refuerzan la generación de casos de prueba y mensajes de error estructurados.
- Inferencia de alto rendimiento en servidor: con ExLlamaV3 y el drafter DFlash-2 se obtiene 2,99× de aceleración en las comprobaciones offline del autor, adecuado para servir a varios usuarios concurrentes con 20,9 GB de pesos.
- Experimentación en investigación sobre abliteración y fusión de modelos: al publicarse los checkpoints intermedios (stock, abliterated y asistente), sirve como base reproducible para estudiar el efecto de la edición direccional y el merge de LoRA.

## Benchmarks y rendimiento

| Configuracion EXL3 | Checks offline superados | Tiempo total | Velocidad relativa |
|---|---:|---:|---:|
| Mako target solo | 15/15 | 34,66 s | 1,00× |
| Mako + DFlash-2 (`k=7`) | 15/15 | 11,58 s | 2,99× |

| Comparativa emparejada | Resultado |
|---|---:|
| Mako Fusion vs. BF16 abliterated (500 tareas) | 495/500 vs. 494/500, p = 1,0 |

Los benchmarks se ejecutaron en una RTX PRO 6000 Blackwell con caché de 16.384 tokens y una pasada greedy. No hay resultados publicados de MMLU, HumanEval, GSM8K ni similares en la información disponible; el propio autor indica que la superioridad de precisión sobre la base, la tasa de rechazo tras la fusión, la ejecución Hermes en vivo y la inferencia de visión no están establecidas.

## Requisitos de hardware
- VRAM para pesos: 20,89 GB (19,46 GiB) solo para los pesos en EXL3 5,0 bpw; hay que añadir caché KV (~13 KiB/token FP16, ~1,74 GB a 128K y ~3,49 GB a 256K), activaciones y, opcionalmente, el drafter DFlash-2 (1,88 GB).
- GPU recomendadas: RTX PRO 6000 Blackwell (usada por el autor para las validaciones), A100 40GB/80GB, H100 80GB; en consumer, RTX 3090/4090 de 24 GB quedan muy justas y solo caben con contexto corto y sin drafter.
- Despliegue: ExLlamaV3 (librería nativa del repo), con soporte de decodificación especulativa DFlash-2; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles más allá del 2,99× de aceleración relativa con DFlash-2 y los tiempos de las comprobaciones offline (34,66 s vs. 11,58 s para 15 checks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Mako-Glimmer-1.5-30B-Fusion-Abliterated-EXL3-5.0bpw | 29,6B densos | 1M+ | Apache 2.0 | safetensors EXL3 5,0 bpw | Fusion de trazas + abliteración, experimental |
| Muse-Glimmer-1.5-30B-EXL3-5.0bpw (SharkQuant) | 29,6B densos | 1M+ | Apache 2.0 | safetensors EXL3 5,0 bpw | Pesos stock de Meta con la misma receta EXL3 |
| Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw (SharkQuant) | 29,6B densos | 1M+ | Apache 2.0 | safetensors EXL3 5,0 bpw | Solo la edición direccional, sin fusión |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 29,6B densos | 1M+ | No disponible | BF16 | Base abliterated en BF16 usada como punto de partida |

No se dispone de comparativas con modelos de otros autores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Modelo experimental ("Experimental Pilot B"): la fusión se entrenó con solo 164 ejemplos y no muestra mejora estadísticamente significativa frente al BF16 abliterado (p = 1,0 en 500 tareas).
- La tasa de rechazo tras la fusión, la ejecución real de Hermes y la inferencia de visión no están validadas; el pipeline está etiquetado como image-text-to-text pero el autor advierte que la visión no se ha probado.
- La abliteración reduce rechazos de forma deliberada, lo que aumenta el riesgo de contenido inapropiado y de sesgos no medidos; no se han publicado evaluaciones de sesgo.
- Riesgo de alucinación no cuantificado: no hay benchmarks de precisión factual ni de matemáticas.
- Idiomas soportados no disponibles; el entrenamiento de la fusión es exclusivamente en inglés (trazas de codigo y esquema Hermes).
- Licencia Apache 2.0 en el repo, pero conviene verificar las condiciones del modelo base de Meta y de los datasets de trazas utilizados antes de uso comercial.
- El contexto de 1M+ tokens es una declaración de la model card; el coste real de la caché KV y la calidad en contextos muy largos no están medidos.
- Requiere ExLlamaV3 1.7.4 o superior; no hay conversiones GGUF ni soporte documentado para otros motores de inferencia.

## Enlaces
- Hugging Face: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-EXL3-5.0bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
- Pesos stock EXL3: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw
- Pesos abliterated EXL3: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Dataset de trazas: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Dataset de trazas: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Dataset de trazas: https://huggingface.co/datasets/greghavens/kimi-k3-coding-and-debugging-traces
- Dataset de trazas: https://huggingface.co/datasets/greghavens/glm-5.2-coding-and-debugging-traces
