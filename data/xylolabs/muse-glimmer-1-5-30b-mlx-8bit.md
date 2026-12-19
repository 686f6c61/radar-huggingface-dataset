# Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta Superintelligence Labs y redistribuido por Xylolabs. Se trata de un transformer causal denso de unos 29,6B parámetros que combina un codificador de percepción visual (ViT-G/14 de aproximadamente 1,8B parámetros) con un modelo de lenguaje de 52 capas y ventana de contexto superior a 1M de tokens. El checkpoint está pensado para ejecutarse en Apple Silicon mediante la librería MLX, con cuantización de grupo 64 y escalas FP16, manteniendo el codificador visual, los adaptadores y las proyecciones en BF16.

El modelo está orientado a flujos agénticos y generación de código, con énfasis en despliegue local eficiente, razonamiento más conciso, uso de herramientas y manejo de contexto largo. La relevancia de esta ficha concreta radica en que ofrece una versión de 8 bits (33,4 GB de pesos) que, según la model card, conserva un 98,26 % de coincidencia top-1 y una divergencia KL media de 0,001223 frente al modelo BF16 original, lo que permite ejecutar un modelo multimodal de 30B en equipos con memoria unificada de 48 GB o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador visual de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 8 bits MLX (group size 64, escalas FP16); el codificador visual, adaptadores y proyecciones permanecen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 33,5 GB; 33,441 GB de pesos) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con 52 capas, dimensión oculta de 6656, FFN de tipo SwiGLU con dimensión intermedia de 19.968 y un patrón de atención repetido [Local, Local, Local, Global] con ventana deslizante de 2048 tokens. La atención está condicionada (gated attention), con 32 cabezas de consulta y 2 de clave/valor (ratio GQA de 16:1) y dimensión de cabeza de 128. La codificación posicional es RoPE con theta de 500.000, aplicada únicamente en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE más 2.048 especiales) y admite hasta 4096 tokens visuales por imagen.

El entrenamiento combina contenido multimodal de datos públicos, datos de terceros e información de productos y servicios de Meta, curado y enriquecido por proveedores externos y personal de Meta, con fecha de corte de conocimiento el 28 de febrero de 2026. La versión 1.5 se apoya en la arquitectura de Muse Glimmer 1.0 y añade entrenamiento con contexto extendido, distilación con conciencia de cuantización (QAD) y decodificación especulativa para acelerar la inferencia local. La cuantización de este checkpoint concreto fue realizada por Xylolabs sobre el commit `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa` del modelo base.

## Capacidades

- Generación de texto y razonamiento en múltiples pasos, con trazas de razonamiento más cortas y concisas que en la versión 1.0.
- Generación y comprensión de código, con soporte explícito para tareas de programación complejas.
- Capacidades agénticas: uso de herramientas y secuencias de llamadas a funciones más compactas.
- Comprensión multimodal nativa de imagen y vídeo como entrada, con salida en texto.
- Manejo de contexto largo de más de 1M de tokens, reforzado mediante entrenamiento con contexto extendido.
- Soporte de flujos de trabajo prolongados de código y agentes gracias a la ventana de contexto extendida.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de programación locales: el modelo puede autocompletar, refactorizar y revisar código en un portátil Apple Silicon con 48 GB de memoria unificada, aprovechando sus capacidades agénticas y su ventana de contexto de 1M+ tokens para mantener el estado de repositorios grandes.
- Agentes de automatización de tareas multi-paso: con soporte de llamadas a herramientas y trazas de razonamiento más concisas, resulta adecuado para pipelines que encadenan búsquedas, ejecución de comandos y edición de archivos con menor coste computacional.
- Análisis de documentos técnicos con imágenes: al aceptar texto e imagen como entrada, puede procesar capturas de diagramas, gráficas o documentación escaneada junto con texto para responder preguntas sobre ellos.
- Revisión de vídeo e imagen en local: el codificador ViT-G/14 permite describir, clasificar y extraer información de hasta 4096 tokens visuales por imagen, útil en flujos de inspección o etiquetado sin enviar datos a la nube.
- Atención al cliente con contexto largo: la ventana de 1M+ tokens permite mantener conversaciones multi-turno extensas con historial completo y documentación de producto adjunta.
- Prototipado de investigación multimodal: al ser un checkpoint cuantizado de 8 bits con licencia Apache 2.0, facilita experimentos de visión-lenguaje en equipos de sobremesa sin necesidad de GPU de centro de datos.
- Generación de código en pipelines de CI/CD: puede integrarse como paso de revisión o generación de parches, con la ventaja de ejecutarse en hardware local y evitar la dependencia de APIs externas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente al modelo BF16 original, medidas en NVIDIA GB10 sobre WikiText-2, chat y texto reservado (fragmentos de 512 tokens; el 8 bits se evaluó en FP16 para igualar sus escalas FP16):

| Build | Pesos (GB) | KL media | Top-1 medio | Verificación de 7 prompts | Notas |
|---|---:|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11 % | 7/7 | Por debajo de 4,5 bpw; para entornos con memoria limitada |
| Xylolabs MLX 4-bit | 19,514 | 0,036091 | 93,13 % | 7/7 | |
| Xylolabs MLX 6-bit | 26,478 | 0,004168 | 97,79 % | 7/7 | |
| Xylolabs MLX 8-bit | 33,441 | 0,001223 | 98,26 % | 7/7 | Este repositorio |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantización.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 33,5 GB y los pesos cuantizados 33,441 GB; la model card recomienda Apple Silicon con 48 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon (series M con memoria unificada de 48 GB o superior) para la ejecución con MLX. Las métricas de fidelidad de la cuantización se midieron en NVIDIA GB10, aunque el formato MLX está orientado a hardware de Apple.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos en esta cuantización de 8 bits; las variantes de 3 y 4 bits del mismo autor (16,033 GB y 19,514 GB) están pensadas para entornos con menos memoria.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-8bit (este) | ~29,6B | 1M+ | KL 0,001223; top-1 98,26 % frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs Muse-Glimmer-1.5-30B-MLX-6bit | ~29,6B | 1M+ | KL 0,004168; top-1 97,79 % | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs Muse-Glimmer-1.5-30B-MLX-4bit | ~29,6B | 1M+ | KL 0,036091; top-1 93,13 % | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs Muse-Glimmer-1.5-30B-MLX-3bit | ~29,6B | 1M+ | KL 0,124522; top-1 87,11 % | Apache 2.0 | Hugging Face, formato MLX |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | Referencia de precisión completa | Apache 2.0 | Hugging Face, BF16 |

No se dispone de datos en la información proporcionada para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; al entrenarse con datos públicos, de terceros y de productos de Meta, es previsible que herede sesgos de esas fuentes, pero no hay documentación específica.
- Riesgo de alucinación: no cuantificado en la model card; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de código y agentes.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el contexto es de 1M+ tokens, pero no se especifica el rendimiento efectivo en el extremo superior de esa ventana.
- Restricciones de licencia: los pesos originales son Apache 2.0, pero el repositorio incluye un archivo `USAGE_POLICY.md` adicional que conviene revisar antes de un uso comercial; los checkpoints cuantizados y las tarjetas son copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- Requisito de hardware: la cuantización de 8 bits exige 48 GB o más de memoria unificada en Apple Silicon; no es viable en GPUs de consumo convencionales.
- Soporte de motores: la model card advierte de que el soporte nativo de Muse Glimmer 1.5 aún no ha llegado a los motores upstream y remite a una guía temporal de inicio.
- Formato específico: al ser un checkpoint MLX, no es directamente utilizable en ecosistemas CUDA sin conversión.
- Fecha de corte de conocimiento: 28 de febrero de 2026; la información posterior a esa fecha no está cubierta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Variante 3-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper adicional referenciado en los tags: https://arxiv.org/abs/2609.19969
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Artículo sobre QAD de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-
