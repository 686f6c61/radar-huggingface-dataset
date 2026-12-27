# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit es una cuantizacion de 8 bits para Apple MLX del modelo multimodal Muse Glimmer 1.5, publicado por Xylolabs y derivado del modelo base `meta-models/Muse-Glimmer-1.5-30B`, desarrollado por Meta Superintelligence Labs (lanzamiento del autor original en diciembre de 2026). Se trata de una variante "abliterated" y "uncensored", es decir, con la puerta de rechazo eliminada, pensada para aplicaciones en las que las politicas de negacion del modelo original resultan un obstaculo.

El modelo original es un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un codificador de percepcion multimodal que acepta imagenes y video, disenado para trabajo agente y generacion de codigo con enfasis en despliegue local eficiente. Mantiene 52 capas, un patron de atencion local/local/local/global con ventana deslizante de 2048 y un contexto que, segun el autor original, supera el millon de tokens gracias a entrenamiento especifico en contextos extendidos. Su relevancia actual radica en que ofrece capacidades agente y codigo en un tamaño desplegable en hardware de consumo (Apple Silicon), con una cuantizacion de 8 bits que, segun sus mediciones, conserva el 98,24 % de acuerdo top-1 respecto al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14 de 50 capas) |
| Parametros totales | ~29,6B (incluye codificador de vision de ~1,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens (segun model card) |
| Tipos de cuantizacion | 8 bits MLX (group_size=64, escales FP16); pesos de vision en BF16; tambien existe version de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx`) |

Datos adicionales de arquitectura: dimension oculta 6656, 32 cabezas Q / 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU de 19.968, RoPE con theta 500.000 solo en capas locales.

## Arquitectura y entrenamiento

El modelo base emplea un transformer causal denso con atencion alternada local/local/local/global, ventana deslizante de 2048 y atencion con compuerta (gated attention). El codificador de percepcion es un ViT-G/14 de 50 capas y ~1,8B de parametros que procesa imagen y video de forma nativa. La cuantizacion a 8 bits se aplica solo a los pesos de texto, manteniendo todos los pesos de vision (809 tensores) en BF16.

El post-entrenamiento del original incluye razonamiento con etiquetas think (mencionadas como "thinking") y uso de herramientas con trazas mas concisas, segun el autor, ademas de distillation con conocimiento de cuantizacion y decodificacion especulativa para acelerar inferencia en hardware de consumo. La variante sin censura de Xylolabs elimina el comportamiento de rechazo (medido con HarmBench, Thinking, XSTest y Alpaca, todos con 0 rechazos) con una divergencia KL de 0,0592 respecto al comportamiento original. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en contexto largo (1M+ tokens).
- Generacion y depuracion de codigo, orientada a tareas agente y multi-paso.
- Razonamiento con etiquetas think y cadenas de pensamiento.
- Llamada a herramientas y ejecucion agentica multi-paso con secuencias de tool calls concisas.
- Comprension multimodal nativa de imagen y video mediante codificador ViT-G/14.
- Capacidad multilingue: no disponible.
- Comportamiento sin rechazo (uncensored) para solicitudes que el modelo original negaria.
- Decodificacion especulativa para aceleracion en hardware compatible (segun model card del original).

## Casos de uso

- Agentes de codigo en local: el contexto de 1M+ tokens permite cargar repositorios completos y ejecutar tareas de refactorizacion o depuracion multi-paso con tool calls sobre el sistema de archivos y shell.
- Analisis de imagen en pipelines de automatizacion: el codificador de vision permite describir capturas, extraer texto de imagen o responder preguntas sobre diagramas sin servidores externos.
- Procesamiento de video en flujos de monitorizacion: el soporte nativo de video puede usarse para resumir eventos, generar subtitulos o clasificar contenido en equipos Apple Silicon.
- Investigacion en seguridad de IA: la variante abliterated sirve para estudiar comportamiento de modelos sin puerta de rechazo y evaluar alineacion.
- Generacion de documentacion tecnica en contexto largo: con 1M+ tokens se pueden alimentar manuales y especificaciones extensas para producir resumenes o guias.
- Prototipado de asistentes conversacionales privados en Mac: el despliegue con `mlx_vlm` evita enviar datos a servicios en la nube, relevante para entornos con datos sensibles.
- Evaluacion de cuantizacion: la propia ficha y sus artefactos de divergencia KL permiten usarla como caso de estudio en investigacion sobre perdida de precision en MLX.

## Benchmarks y rendimiento

Benchmarks reportados por el autor (BF16, antes de cuantizar, thinking off):

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 84,72 % | 94,62 % | 70,99 % | 85,07 % | 70,61 % |
| Uncensored | 83,96 % | 94,24 % | 69,97 % | 84,33 % | 73,01 % |

Puerta de rechazo tras el proceso de abliteration: HarmBench 0/200, Thinking 0/26, XSTest 0/50, Alpaca 0/200, con KL 0,0592 frente al original.

Metricas de cuantizacion de la variante MLX:

| Variante | Tamaño (GB) | Mean KL | Top-1 | ans7 |
|---|---:|---:|---:|---:|
| MLX 4bit | 19,51 | 0,0331 | 93,26 % | 7/7 |
| MLX 8bit (esta) | 33,44 | 0,0012 | 98,24 % | 7/7 |

No se han publicado resultados de benchmarks adicionales (HumanEval, MATH, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: el autor recomienda Apple Silicon con 48 GB o mas de memoria unificada para la build de 8 bits (repositorio de 33,5 GB).
- GPU recomendadas: no hay datos para GPU NVIDIA; el modelo esta en formato MLX y se ejecuta en Apple Silicon (chips M-series). La variante de 4 bits (19,51 GB) permite probar en Mac con 24-32 GB de memoria unificada.
- Compatibilidad con GPU de consumo: si, restringida a hardware Apple Silicon con memoria unificada suficiente; no disponible para RTX/Ampere en esta build.
- Opciones de despliegue: `mlx_vlm` (comando `python -m mlx_vlm.generate`) como metodo documentado; el autor indica que el soporte nativo en motores upstream esta pendiente y se use la guia de inicio de Muse Glimmer 1.5. vLLM, llama.cpp, Ollama o TGI: no disponible para esta build MLX.
- Latencia y throughput: no disponible en cifras concretas; la model card del original menciona decodificacion especulativa y distilacion con conciencia de cuantizacion para acelerar inferencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit (esta) | ~29,6B | 1M+ tokens | Si (imagen y video) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (base original, Meta Superintelligence Labs) | ~29,6B | 1M+ tokens | Si | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored (BF16, Xylolabs) | ~29,6B | 1M+ tokens | Si | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit (Xylolabs) | ~29,6B | 1M+ tokens | Si | Apache 2.0 | Hugging Face |

Rendimiento comparado (BF16, antes de cuantizar): la version unscensored pierde ~0,7 puntos en MMLU y ~0,4 en GSAT8K respecto al original y gana ~2,4 puntos en IFEval. La cuantizacion 8 bits conserva el 98,24 % de acuerdo top-1 frente al 93,26 % de la 4 bits. Modelos comparables de otros laboratorios de mismo tamaño: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos (0/200 en HarmBench), lo que puede producir contenido danino o inapropiado y obligations legales o de politica de contenido en produccion.
- La divergencia KL de 0,0592 y la perdida de ~0,7 puntos en MMLU indican degradacion ligera frente al modelo original.
- Los numeros de benchmarks son del autor y estan medidos en BF16 antes de cuantizar; no hay verifiacion independiente en la informacion disponible.
- No se especifican idiomas soportados; no se puede asumir Castellano de calidad sin evaluacion.
- Longitud de contexto de 1M+ tokens segun el autor, pero el rendimiento real a esa longitud no se reporta en detalle; la cuantizacion 8 bits puede afectar tareas de razonamiento long-context.
- La cuantizacion MLX y el uso de `mlx_vlm` restringen el despliegue a hardware Apple Silicon; no hay build compatible con CUDA en este repositorio.
- Uso comercial permitido por Apache 2.0 con atribucion; conviene revisar las implicaciones de contenido generado sin filtros en entornos regulados.
- El soporte nativo en motores de inferencia upstream aun no esta disponible segun la model card del original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Peso completo BF16 sin censura: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored
- Variante 4 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Guia de inicio de Muse Glimmer 1.5: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper adicional (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
