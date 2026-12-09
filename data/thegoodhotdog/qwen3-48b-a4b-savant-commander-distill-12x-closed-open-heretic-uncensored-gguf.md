# Thegoodhotdog/Qwen3-48B-A4B-Savant-Commander-Distill-12X-Closed-Open-Heretic-Uncensored-GGUF

## Resumen

Qwen3-48B-A4B-Savant-Commander-Distill-12X-Closed-Open-Heretic-Uncensored-GGUF es una cuantizacion GGUF de un modelo derivado de Qwen3, publicado por el usuario Thegoodhotdog sobre el trabajo original de DavidAU. Se trata de un ensemble por mezcla de expertos (MoE) que combina 12 destilaciones de modelos cerrados y abiertos de razonamiento (GPT-5.1, Gemini 3, Claude 4.5 Opus, Kimi K2, GLM, Open-R1, Command-A, entre otros) en una sola red con 33.609 millones de parametros totales y dos expertos activos por token.

El modelo resuelve un problema muy concreto: permitir al usuario seleccionar por nombre, dentro del propio prompt, que submodelo ("experto") procesa la peticion, en lugar de dejar que el enrutador lo decida de forma opaca. La variante aqui descrita es "heretic", es decir, abliterada: se han eliminado las direcciones de rechazo de cada experto mediante la herramienta Heretic, de modo que el modelo no presenta filtros de seguridad en la generacion.

Es relevante por su enfoque poco habitual (control explicito de expertos, contexto declarado de 256k tokens, licencia Apache 2.0) y por su orientacion a escritura creativa sin restricciones. No obstante, conviene tratarlo con cautela: el repositorio no tiene descargas ni likes, no incluye benchmarks y su model card es fundamentalmente promocional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 12 expertos destilados, 2 activos por token |
| Parametros totales | 33.609.145.856 (~33,6B) |
| Parametros activos | no disponible (la model card indica "4Bx12" y "2 experts", sin cifra agregada) |
| Longitud de contexto | 256k tokens (segun la model card) |
| Tipos de cuantizacion | GGUF (el repositorio es una cuantizacion; no se detallan los niveles Q4/Q5/Q8 disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en bfloat16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE construido sobre Qwen3, con 12 submodelos destilados que actuan como expertos. Segun la model card, cada experto corresponde a una destilacion de un modelo de razonamiento de alto nivel: GPT-5.1, gpt-oss-120b, Gemini 3 Pro Preview, Gemini 2.5 Flash, Gemini 2.5 Flash Lite, Claude 4.5 Opus, Claude Sonnet 4, Kimi K2 Thinking, GLM Flash 4.6, Open-R1, Command-A Reasoning y JanV1. El modelo base declarado es DavidAU/Qwen3-48B-A4B-Savant-Commander-Distill-12X-Closed-Open-Heretic-Uncensored, y este repositorio es su version cuantizada en GGUF.

La innovacion principal es el enrutamiento controlado por prompt: el usuario escribe el nombre del experto (por ejemplo "Gemini", "Claude", "GLM", "Kimi", "GPT51", "GPTOSS", "CommandA", "OPENR1", "JanV1") o de un grupo ("AllAI", "Closed-AI", "Open-AI") y el modelo asigna la peticion a ese experto. La model card menciona ademas un mecanismo de "negative gating" que aisla los expertos no invocados. La variante heretic aplica abliteracion por experto con la herramienta Heretic (github.com/p-e-w/heretic). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" (etiquetas think) segun los tags del modelo.
- Escritura creativa y ficcion: generacion de tramas, subtramas, continuacion de escenas, storytelling y prosa vivida en multiples generos.
- Razonamiento matematico y resolucion de problemas, heredado de los expertos destilados.
- Generacion de codigo (la model card lo menciona de forma generica, sin detallar lenguajes ni benchmarks).
- Control explicito de expertos por nombre en el prompt o en el rol de sistema.
- Capacidad multilingue limitada al ingles.
- Contenido sin filtros (abliterado): no rechaza peticiones de contenido adulto, violento o soez, aunque la model card advierte que en algunos casos hay que dirigir explicitamente el tono.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso.

## Casos de uso

- Escritura de ficcion y narrativa larga: el contexto de 256k tokens permite mantener coherencia en novelas o sagas, y la seleccion de experto (por ejemplo "Claude" o "Gemini") permite ajustar el estilo de prosa por capitulo.
- Generacion de tramas y subtramas: invocando un experto concreto se obtienen estructuras narrativas distintas para el mismo prompt, util para lluvia de ideas y comparacion de enfoques.
- Continuacion de escenas y dialogos: el modelo puede retomar un texto existente y extenderlo manteniendo voz y tono, gracias al contexto largo y a la prosa vivida que declara la model card.
- Contenido de ficcion para adultos o generos sensibles: al estar abliterado, no bloquea tematicas R-18, terror o lenguaje soez, lo que lo hace apto para editoriales o plataformas de ficcion sin restricciones.
- Exploracion comparativa de modelos: al poder nombrar el experto en el prompt, sirve para evaluar de forma cualitativa como responde cada destilacion (GPT-5.1, Gemini, Claude, Kimi) ante la misma tarea, sin cambiar de modelo.
- Razonamiento tecnico y divulgacion: la model card cita mecanica orbital y matematicas como dominios donde el modelo rinde bien; util para generar explicaciones tecnicas o problemas resueltos paso a paso.
- Prototipado local en CPU o GPU parcial: al estar en GGUF, puede ejecutarse con offload parcial en equipos sin GPU de gran VRAM, lo que facilita pruebas sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 33,6B parametros totales, una cuantizacion Q4 requeriria del orden de 18-20 GB, Q5 en torno a 23-25 GB y Q8 cerca de 34-36 GB; son estimaciones por tamano, no datos del autor.
- GPU recomendadas: no especificadas. Por tamano, una RTX 4090 (24 GB) podria alojar cuantizaciones Q4/Q5 completas; A100 40/80 GB y H100 para cuantizaciones mayores o contexto largo.
- Cabe en GPU de consumo: previsiblemente si, en cuantizaciones Q4 o Q5 y con contexto reducido; el contexto completo de 256k exige mucha mas memoria por la cache KV.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la model card menciona compatibilidad con endpoints. No se confirma soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles. La model card indica que puede ejecutarse en CPU o con offload parcial de GPU.
- Ajustes sugeridos por el autor: temperatura 0.7, top_k 40, top_p 0.95, min_p 0.05, repetition penalty 1.05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Savant Commander Heretic GGUF) | 33,6B totales, 2 expertos activos | 256k | MoE de 12 destilaciones con control por prompt, abliterado | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-30B-A3B (referencia de la familia) | ~30B totales, ~3B activos | 128k (tipico) | MoE estandar | Apache 2.0 | Amplia |
| DavidAU/Qwen3-48B-A4B-Savant-Commander-GATED-12x | no disponible | 256k | Version no abliterada del mismo ensemble | Apache 2.0 | Hugging Face |
| DavidAU/Qwen3-48B-A4B-Deadpan-Savant-12x | no disponible | 256k | Version no abliterada y sin gating | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado; la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo abliterado: se han eliminado los rechazos, por lo que puede generar contenido violento, sexual o ilegal sin filtro. No es apto para productos dirigidos al publico general sin moderacion externa.
- Riesgo de alucinacion elevado: es un ensemble de destilaciones sin benchmarks publicados; no hay evidencia verificada de su fiabilidad factual.
- Solo ingles: la model card declara unicamente el idioma en, sin garantias en castellano.
- El control por nombre de experto es heuristico ("scanned for" durante el procesamiento del prompt); puede fallar si el nombre aparece de forma ambigua o no se detecta.
- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo dia, lo que impide validar su calidad o estabilidad.
- El tamano del repo (184,3 GB) sugiere muchas cuantizaciones; conviene revisar los archivos antes de descargar.
- La model card es promocional y no aporta datos de entrenamiento, evaluacion ni limitaciones tecnicas.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede implicar responsabilidad legal segun la jurisdiccion.
- No se documenta soporte de tool calling ni de agentes, por lo que no es recomendable para pipelines automatizados que dependan de function calling.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Thegoodhotdog/Qwen3-48B-A4B-Savant-Commander-Distill-12X-Closed-Open-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3-48B-A4B-Savant-Commander-Distill-12X-Closed-Open-Heretic-Uncensored
- Version no abliterada con gating: https://huggingface.co/DavidAU/Qwen3-48B-A4B-Savant-Commander-GATED-12x-Closed-Open-Source-Distill-GGUF
- Version no abliterada sin gating: https://huggingface.co/DavidAU/Qwen3-48B-A4B-Deadpan-Savant-12x-Closed-Open-Source-Distill
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Perfil del autor original: https://huggingface.co/DavidAU
