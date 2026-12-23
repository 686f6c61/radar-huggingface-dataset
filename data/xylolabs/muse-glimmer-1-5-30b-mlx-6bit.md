# Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B, publicado por Xylolabs. El modelo original lo desarrolla Meta Superintelligence Labs y se publicó en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer causal denso de aproximadamente 29,6 mil millones de parámetros con un codificador de percepción dedicado (ViT-G/14 de unos 1,8B), pensado para flujos de trabajo agénticos, generación de código y despliegue local eficiente.

La cuantización emplea 6 bits con tamaño de grupo 64 y escalas en BF16, manteniendo los 809 pesos del codificador de visión, adaptadores y proyección en BF16. El repositorio ocupa 26,5 GB y está orientado a Apple Silicon con memoria unificada de 36 GB o más, ejecutándose mediante la librería mlx-vlm. Su relevancia actual radica en ofrecer una ventana de contexto superior a 1M de tokens y soporte nativo de imagen y vídeo en un tamaño que cabe en equipos de consumo de gama alta.

Según la model card del cuantizador, esta variante de 6 bits alcanza una divergencia KL media de 0,004168 y un acuerdo top-1 del 97,79 % frente al modelo BF16, medido en NVIDIA GB10 sobre WikiText-2, chat y texto retenido en fragmentos de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 6 bits MLX, grupo de 64, escalas BF16 (variantes 3, 4 y 8 bits del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

Otros datos técnicos del modelo base: dimensión oculta 6656, 52 capas, patrón de atención [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atención con compuerta, 32 cabezas Q y 2 KV (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, RoPE con θ = 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y hasta 4.096 tokens visuales por imagen. Fecha de corte de conocimiento: 2026-02-28.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Muse Glimmer 1.0: un transformer causal denso con atención híbrida local/global (tres capas locales por cada capa global), ventana deslizante de 2048 tokens y atención con compuerta. El codificador de percepción es un ViT-G/14 de 50 capas y anchura 1536 con parches de 14 píxeles, que se mantiene íntegro en BF16 tras la cuantización. La codificación posicional RoPE con θ = 500.000 se aplica únicamente en las capas locales.

Los datos de entrenamiento proceden de contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curados por redes de proveedores externos y personal de Meta. La model card no detalla el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Sí se menciona entrenamiento con contexto extendido para reforzar el manejo de secuencias largas, destilación con conciencia de cuantización y decodificación especulativa para acelerar la inferencia en hardware de consumo compatible.

## Capacidades

- Generación de texto y razonamiento en tareas complejas, con trazas de razonamiento más cortas y secuencias de llamadas a herramientas más concisas que la versión 1.0.
- Generación y edición de código, orientada a tareas de programación complejas y flujos multi-paso.
- Comprensión multimodal: entrada de texto, imagen y vídeo; salida únicamente de texto.
- Soporte de tool calling y function calling, con énfasis declarado en uso eficiente de herramientas.
- Flujos agénticos y razonamiento multi-paso para tareas de larga duración.
- Manejo de contexto largo de más de 1M de tokens, reforzado con entrenamiento en contexto extendido.
- Hasta 4.096 tokens visuales por imagen.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local: con 1M+ tokens de contexto y soporte de tool calling, el modelo puede mantener sesiones largas sobre repositorios completos, ejecutar llamadas a herramientas de compilación o tests y corregir errores de forma iterativa sin salir de la máquina del desarrollador.
- Agentes autónomos multi-paso: la combinación de razonamiento conciso, secuencias de llamadas a herramientas reducidas y contexto extendido lo hace adecuado para pipelines agénticos que encadenan decenas de pasos con bajo coste computacional.
- Análisis de documentación técnica con imágenes: al aceptar imagen y vídeo como entrada, puede extraer información de diagramas de arquitectura, capturas de pantalla de errores o documentación escaneada junto con texto de referencia.
- Revisión de código en CI/CD: integrado mediante mlx-vlm en scripts locales, puede analizar diffs, señalar regresiones y generar parches en máquinas Apple Silicon sin depender de la nube.
- Prototipado de aplicaciones multimodales: equipos que desarrollan interfaces de imagen-texto pueden usar esta cuantización de 6 bits para validar prompts y flujos antes de pasar a producción con el modelo BF16.
- Investigación en contexto largo: con más de 1M de tokens, es útil para experimentos de recuperación en documentos extensos, resúmenes de libros completos o análisis de transcripciones largas en un solo paso.
- Despliegue en entornos con memoria limitada: la cuantización de 6 bits reduce el peso a 26,5 GB, lo que permite ejecutar el modelo en equipos con 36 GB de memoria unificada donde la versión BF16 no cabría.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a la fidelidad de la cuantización frente al modelo BF16, medidos en NVIDIA GB10 sobre WikiText-2, chat y texto retenido (fragmentos de 512 tokens):

| Build | Pesos (GB) | KL media | Top-1 medio | Comprobacion de 7 prompts | Notas |
|---|---:|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11 % | 7/7 | Por debajo de 4,5 bpw; para entornos con memoria limitada |
| Xylolabs MLX 4-bit | 19,514 | 0,036091 | 93,13 % | 7/7 | |
| Xylolabs MLX 6-bit | 26,478 | 0,004168 | 97,79 % | 7/7 | Este repositorio |
| Xylolabs MLX 8-bit | 33,441 | 0,001223 | 98,26 % | 7/7 | Evaluado en FP16 para igualar sus escalas FP16 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos de esta cuantización ocupan 26,478 GB; el repositorio completo ocupa 26,5 GB. Con el overhead de ejecución y la caché KV para contexto largo, se recomienda Apple Silicon con 36 GB o más de memoria unificada, según la model card.
- GPU recomendadas: Apple Silicon de gama alta (series M con memoria unificada de 36 GB o superior). El cuantizador midió la fidelidad en NVIDIA GB10, pero el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 36 GB o más de memoria unificada; no en GPUs NVIDIA de consumo con 24 GB, dado que los pesos solos superan esa cifra.
- Opciones de despliegue: mlx-vlm y mlx-lm (comando `python -m mlx_vlm.generate`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI en la información disponible. La model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream aún no está disponible y remite a la guía GETTING_STARTED del modelo base.
- Latencia y throughput: no disponibles. La model card menciona decodificación especulativa y destilación con conciencia de cuantización para acelerar la inferencia local, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-6bit (este) | ~29,6B | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 | MLX 6 bits, 26,5 GB |
| Muse-Glimmer-1.5-30B (base, BF16) | ~29,6B | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 | BF16, mayor huella de memoria |
| Muse-Glimmer-1.5-30B-MLX-4bit | ~29,6B | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 | MLX 4 bits, 19,5 GB, KL media 0,036091 |
| Muse-Glimmer-1.5-30B-MLX-8bit | ~29,6B | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 | MLX 8 bits, 33,4 GB, KL media 0,001223 |

No se dispone de datos de modelos de otros fabricantes comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Los datos de entrenamiento incluyen contenido de productos de Meta y de terceros, lo que puede introducir sesgos no documentados.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; como todo modelo generativo, puede producir contenido incorrecto con apariencia plausible.
- Limitaciones de contexto e idioma: aunque el contexto alcanza 1M+ tokens, la información disponible no detalla el rendimiento efectivo en ventanas máximas ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio incluye un archivo USAGE_POLICY.md que conviene revisar antes de desplegar en producción. Los derechos de la cuantización pertenecen a Jiyong Youn (hletrd) y Xylolabs Inc. (2026).
- La cuantización de 6 bits introduce una pérdida medible frente a BF16 (KL media 0,004168, top-1 97,79 %); para tareas sensibles a la precisión puede ser preferible la variante de 8 bits.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA sin reconversión.
- El soporte nativo de Muse Glimmer 1.5 en motores upstream aún no está disponible según la model card, lo que obliga a seguir la guía de inicio del modelo base.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Variante 3 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper adicional referenciado en los tags: https://arxiv.org/abs/2609.19969
