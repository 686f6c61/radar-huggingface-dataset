# SicariusSicariiStuff/Tenebra_30B_Alpha01

## Resumen

Tenebra_30B_Alpha01 es un modelo de lenguaje de tipo transformer decoder-only, ajustado finamente (fine-tune) por el desarrollador independiente SicariusSicariiStuff a partir de un modelo base de la familia Llama (la model card enlaza la licencia de Llama 2 de Meta). Con 32.528.943.616 parámetros reales (etiquetado comercialmente como "30B"), está orientado a generación creativa de texto, escritura de ficción, roleplay y personajes con persona embebida, y se distribuye explícitamente como "uncensored".

El modelo se posiciona en el nicho de los fine-tunes experimentales para escritura creativa sin filtros, con un tono declaradamente filosófico y "oscuro" según su autor. Se publicó en enero de 2024 y acumuló más de 80.000 descargas en un solo mes en julio de 2024, lo que lo convirtió en un referente dentro de la comunidad de roleplay. La model card indica que el autor trabaja en una nueva versión, aunque sin fecha confirmada.

La relevancia actual es limitada desde el punto de vista de producción: es un modelo de 2024, solo en inglés, sin licencia comercial clara y sin soporte de tool calling ni contexto largo documentado. Su interés es principalmente para experimentación en escritura creativa y roleplay local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, según licencia enlazada) |
| Parametros totales | 32.528.943.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, GGUF (múltiples cuantizaciones), iMatrix GGUF, GPTQ 4-bit y 3-bit, EXL2 (2.5, 2.8, 3, 5, 5.5, 6, 6.5 y 8 bpw), Q4_0 para ARM |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible en la model card; se enlaza la licencia de Llama 2 de Meta |
| Formato de pesos | safetensors (bfloat16), GGUF, GPTQ, EXL2 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un transformer decoder-only de la familia Llama, con pesos en bfloat16 y 32.528.943.616 parámetros. El autor describe el modelo como un fine-tune experimental construido sobre "datasets no convencionales", pero no especifica el modelo base exacto, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o SFT supervisado.

Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas. La model card se centra en el posicionamiento del modelo (roleplay, ficción, persona embebida, contenido sin censura) más que en detalles técnicos de entrenamiento. El autor menciona que en julio de 2025 realizó una limpieza de metadatos de las cuantizaciones, sin cambios en los pesos.

## Capacidades

- Generación de texto creativo en inglés: ficción, relatos, diálogos y narrativa.
- Roleplay y personajes con persona embebida (embedded persona), incluyendo conversaciones multi-turno en contexto de rol.
- Escritura de ficción y story generation con tono filosófico y "oscuro" según el autor.
- Modelo declarado como "uncensored", sin los filtros habituales de los modelos alineados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Roleplay conversacional local: el modelo está afinado específicamente para mantener personajes con persona embebida en conversaciones multi-turno, lo que lo hace adecuado para motores de rol en aplicaciones de escritura interactiva.
- Escritura de ficción asistida: generación de relatos, diálogos y descripciones con un registro literario alejado de los modelos alineados, útil para autores que buscan tono oscuro o filosófico.
- Generación de narrativa para videojuegos: diálogos de PNJ y ramificaciones narrativas en proyectos indie que requieran contenido sin filtros y control total del autor.
- Experimentación en investigación sobre alineación y censura: al ser un modelo explícitamente "uncensored", sirve como referencia para estudiar el comportamiento de modelos sin RLHF restrictivo.
- Despliegue local en consumer GPU: gracias a las cuantizaciones GGUF, GPTQ y EXL2 publicadas, se puede ejecutar en equipos de gama alta con 24 GB de VRAM usando cuantizaciones de 3-4 bits.
- Prototipado de personajes virtuales: creación rápida de asistentes con personalidad definida para demos y pruebas de concepto, sin depender de APIs externas.
- Generación de contenido para comunidades de escritura: borradores y continuaciones de historias en foros y plataformas de ficción colaborativa en inglés.

## Benchmarks y rendimiento

Resultados publicados en la model card (Open LLM Leaderboard, versión antigua):

| Metrica | Valor |
|---|---|
| Avg. | 60,18 |
| AI2 Reasoning Challenge (25-shot) | 64,51 |
| HellaSwag (10-shot) | 84,79 |
| MMLU (5-shot) | 54,29 |
| TruthfulQA (0-shot) | 54,22 |
| Winogrande (5-shot) | 78,61 |
| GSM8k (5-shot) | 24,64 |

No se han publicado resultados de benchmarks adicionales (HumanEval, MT-Bench, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 65 GB, lo que requiere una A100 80 GB o varias GPU.
- Cuantización de 8 bits (EXL2 8bpw): en torno a 32-34 GB de VRAM; cabe en una A100 40 GB o en dos RTX 4090.
- Cuantización de 4 bits (GPTQ 4-bit, EXL2 5bpw o GGUF Q4): aproximadamente 18-20 GB; cabe en una RTX 4090 (24 GB) o RTX 3090.
- Cuantización de 3 bits (GPTQ 3-bit, EXL2 3bpw): en torno a 14-16 GB; cabe en una RTX 4080 (16 GB) o RTX 4070 Ti Super.
- Cuantización de 2.5 bits (EXL2 2.5bpw): aproximadamente 10-12 GB; cabe en una RTX 3060 de 12 GB.
- Versión ARM Q4_0 publicada para despliegue en dispositivos móviles.
- Opciones de despliegue: llama.cpp y Ollama para GGUF, ExLlamaV2 para EXL2, GPTQ-for-LLaMa o AutoGPTQ para GPTQ, y transformers con text-generation-inference para FP16.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Tenebra_30B_Alpha01 | 32,5B | no disponible | no disponible (Llama 2) | Roleplay y ficción sin censura, solo inglés |
| Llama 2 34B (base) | 34B | 4.096 tokens | Llama 2 | Modelo generalista con alineación |
| Yi 34B | 34B | 4.096-200.000 tokens | Apache 2.0 (Yi) | Modelo generalista bilingüe |
| Mistral 7B / Mixtral 8x7B | 7B / 46,7B | 32.000 tokens | Apache 2.0 | Modelos generalistas con buen rendimiento en benchmarks |

La comparación es aproximada: no se dispone de datos de benchmarks directos de Tenebra frente a estos modelos más allá del Open LLM Leaderboard antiguo. Tenebra prioriza el estilo creativo y la ausencia de censura sobre el rendimiento en tareas de razonamiento o código.

## Limitaciones y advertencias

- Modelo solo en inglés; no soporta castellano de forma fiable.
- Riesgo elevado de alucinación y de contenido inapropiado: el autor lo declara explícitamente "uncensored" y recomienda uso responsable.
- Sesgos desconocidos: no se documenta la composición del dataset de fine-tune, por lo que no se pueden evaluar sesgos de género, raza o ideología.
- Licencia ambigua: la model card enlaza la licencia de Llama 2 de Meta, que restringe el uso comercial para empresas con más de 700 millones de usuarios mensuales y exige atribución; conviene verificar antes de cualquier uso en producción.
- Sin soporte documentado de tool calling, agentes ni contexto largo, lo que lo descarta para pipelines de automatización.
- Modelo de enero de 2024: ha quedado desactualizado frente a modelos actuales de tamaño similar en razonamiento, código y matemáticas.
- GSM8k de 24,64 indica un rendimiento muy bajo en matemáticas; no apto para tareas cuantitativas.
- El autor advierte de que la nueva versión "llegará eventualmente", sin compromiso de fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Tenebra_30B_Alpha01
- Versión FP16: https://huggingface.co/SicariusSicariiStuff/Tenebra_30B_Alpha01_FP16
- GGUF: https://huggingface.co/SicariusSicariiStuff/Tenebra_30B_Alpha01_GGUF
- iMatrix GGUF (mradermacher): https://huggingface.co/mradermacher/Tenebra_30B_Alpha01_FP16-i1-GGUF
- GPTQ 4-bit: https://huggingface.co/SicariusSicariiStuff/Tenebra_30B_Alpha01_4BIT
- GPTQ 3-bit: https://huggingface.co/SicariusSicariiStuff/Tenebra_30B_Alpha01_3BIT
- EXL2 2.5 bpw: https://huggingface.co/SicariusSicariiStuff/Tenebra_30B_Alpha01_EXL2_2-50bpw
- EXL2 8 bpw: https://huggingface.co/SicariusSicariiStuff/Tenebra_30B_Alpha01_EXL2_8bpw
- Versión ARM: https://huggingface.co/SicariusSicariiStuff/Tenebra_30B_ARM
- Versión 13B (Tinybra): https://huggingface.co/SicariusSicariiStuff/Tinybra_13B
- Resultados detallados del leaderboard: https://huggingface.co/datasets/open-llm-leaderboard/details_SicariusSicariiStuff__Tenebra_30B_Alpha01_FP16
- Licencia Llama 2: https://github.com/meta-llama/llama/blob/main/LICENSE
- Extensión TTS experimental del autor: https://github.com/SicariusSicariiStuff/Diffusion_TTS
- Ko-fi del autor: https://ko-fi.com/sicarius
- Patreon del autor: https://patreon.com/TenebraAI
