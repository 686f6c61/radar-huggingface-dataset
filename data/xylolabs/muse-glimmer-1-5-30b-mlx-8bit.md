# Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-8bit es una cuantización de 8 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por Xylolabs el 19 de diciembre de 2026. El objetivo de esta variante es permitir la ejecución local del modelo base en Apple Silicon mediante la librería MLX, reduciendo el peso en memoria a unos 33,4 GB manteniendo el codificador de visión en BF16.

El modelo original es un transformer causal denso de 29,6B parámetros con un codificador de percepción (ViT-G/14 de 1,8B), orientado a flujos de trabajo agénticos y generación de código. Soporta entradas de texto, imagen y vídeo con salida de texto, tiene una longitud de contexto superior a 1M de tokens y utiliza una atención híbrida con ventana deslizante de 2048 tokens (patrón local, local, local, global).

La cuantización emplea MLX con group size de 64 y escalas en FP16, y según los datos medidos por el autor consigue un KL medio de 0,001223 y un 98,26% de acuerdo top-1 respecto al modelo en BF16, lo que la convierte en la opción de mayor fidelidad de la familia de cuantizaciones publicadas por Xylolabs (3, 4, 6 y 8 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluyendo el codificador de visión) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 8 bits, group size 64, escalas FP16 (codificador de visión, adaptador y proyección en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), tamaño de repo 33,5 GB |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 es un transformer causal denso de 52 capas con dimensión oculta de 6656, FFN SwiGLU de dimensión intermedia 19.968 y 32 cabezas de consulta frente a 2 de clave/valor (ratio GQA 16:1, dimensión de cabeza 128). La atención sigue un patrón repetido de tres capas locales y una global, con ventana deslizante de 2048 tokens, atención con compuerta (gated attention) y RoPE con theta = 500.000 aplicado solo en las capas locales. El vocabulario tiene 202.048 entradas (200.000 tokens BPE más 2.048 tokens especiales) y el codificador de percepción es un ViT-G/14 de 50 capas, anchura 1536 y patch size 14, con un máximo de 4.096 tokens visuales por imagen.

El entrenamiento se realizó con contenido multimodal procedente de datos públicos y de terceros (la descripción del dataset queda truncada en la información disponible). El modelo base se distribuye en BF16 y el autor de la cuantización documenta un ajuste de destilación con conciencia de cuantización y decodificación especulativa para acelerar la inferencia local. Esta variante concreta solo aplica cuantización MLX de 8 bits a los pesos del modelo de lenguaje, manteniendo los 809 pesos del codificador de visión, adaptador y proyección en BF16.

## Capacidades

- Generación de texto y razonamiento, con trazas de razonamiento más concisas que en la versión 1.0 según la model card.
- Generación y finalización de código en tareas de programación complejas y de varios pasos.
- Comprensión multimodal: entrada de imagen y vídeo, salida de texto.
- Flujos agénticos multi-paso y uso de herramientas, con secuencias de llamadas a herramientas más cortas y eficientes.
- Contexto largo (1M+ tokens) para sesiones prolongadas de código y agentes.
- Decodificación especulativa para acelerar la generación en hardware compatible.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local en Mac: desplegar el modelo con mlx-vlm sobre Apple Silicon de 48 GB o más de memoria unificada permite autocompletar y revisar código sin depender de la nube, aprovechando el contexto de 1M+ tokens para analizar repositorios completos.
- Agentes autónomos de varios pasos: el modelo está diseñado para tareas agénticas con uso de herramientas y trazas de razonamiento reducidas, lo que abarata el coste computacional de cada ciclo del agente.
- Análisis de documentación técnica con imágenes: gracias al codificador ViT-G/14 y a los 4.096 tokens visuales por imagen, puede interpretar diagramas de arquitectura, capturas de pantalla de errores o esquemas de circuitos junto con texto de referencia.
- Atención al cliente con contexto largo: gestionar conversaciones multi-turno extensas donde el historial supera decenas de miles de tokens aprovechando la ventana de 1M+ tokens.
- Revisión de código en pipelines de CI/CD: integrar el modelo como paso de revisión que ingiere diffs, archivos completos y documentación adjunta para señalar problemas antes del merge.
- Procesamiento de vídeo para soporte técnico: extraer descripciones y diagnósticos a partir de grabaciones de pantalla o vídeos de demostración combinados con el texto de incidencias.
- Prototipado de investigación multimodal en local: validar experimentos con modelos de imagen-texto cuantizados en 8 bits con una fidelidad muy alta respecto al BF16 (98,26% de acuerdo top-1).

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible corresponden a la fidelidad de la cuantización frente al modelo BF16, medidos por el autor en NVIDIA GB10 sobre WikiText-2, chat y texto reservado (fragmentos de 512 tokens; el 8-bit se evaluó en FP16 para igualar sus escalas FP16):

| Variante | Pesos (GB) | KL medio | Top-1 medio | Check de 7 prompts |
|---|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11% | 7/7 |
| Xylolabs MLX 4-bit | 19,514 | 0,036091 | 93,13% | 7/7 |
| Xylolabs MLX 6-bit | 26,478 | 0,004168 | 97,79% | 7/7 |
| Xylolabs MLX 8-bit (este repo) | 33,441 | 0,001223 | 98,26% | 7/7 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) para este modelo.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos del repositorio ocupan 33,5 GB; el autor recomienda Apple Silicon con 48 GB o más de memoria unificada para dejar margen al KV cache y a las entradas multimodales.
- GPU recomendadas: Apple Silicon (series M con 48 GB+ de memoria unificada) por el uso de MLX; la medición de precisión se realizó en NVIDIA GB10, pero la ejecución documentada es en Apple Silicon.
- Compatibilidad con GPU de consumo: depende de la memoria disponible; queda holgada en configuraciones Apple Silicon de 48 GB o superior; en GPU NVIDIA sin MLX no es la ruta de despliegue documentada.
- Opciones de despliegue: mlx-vlm y mlx-lm como librerías principales (comando `mlx_vlm.generate`); no hay soporte nativo confirmado en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible. El autor indica que la destilación con conciencia de cuantización y la decodificación especulativa aceleran la inferencia, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Muse-Glimmer-1.5-30B-MLX-8bit | ~29,6B | 1M+ | KL 0,001223 / top-1 98,26% | Apache-2.0 | HF (este repo) |
| Xylolabs Muse-Glimmer-1.5-30B-MLX-6bit | ~29,6B | 1M+ | KL 0,004168 / top-1 97,79% | Apache-2.0 | HF |
| Xylolabs Muse-Glimmer-1.5-30B-MLX-4bit | ~29,6B | 1M+ | KL 0,036091 / top-1 93,13% | Apache-2.0 | HF |
| Xylolabs Muse-Glimmer-1.5-30B-MLX-3bit | ~29,6B | 1M+ | KL 0,124522 / top-1 87,11% | Apache-2.0 | HF |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | Referencia | Apache-2.0 | HF |

No se dispone en la información proporcionada de comparativas frente a modelos de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado explícitamente; como todo LLM generativo, requiere supervisión en producción, especialmente en tareas agénticas con llamadas a herramientas.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe sin verificación previa.
- Licencia: Apache-2.0 en los pesos originales; el autor hace constar una política de uso adicional en USAGE_POLICY.md que conviene revisar antes del uso comercial. La autoría de la cuantización corresponde a Jiyong Youn (hletrd) y Xylolabs Inc.
- Fecha de creación del repositorio (diciembre de 2026) y aviso de soporte: la model card indica que su uso mediante el prompt rápido depende de mlx-vlm y de la guía "Slowstart for humans"; el guion de inicio está documentado para Apple Silicon, no para otras plataformas.
- Al estar cuantizado a 8 bits, existe una degradación mínima pero medible frente a BF16 (KL medio 0,001223); en tareas muy sensibles conviene validar con el modelo base.
- El tamaño del repo (33,5 GB) exige almacenamiento considerable y memoria suficiente en el dispositivo de destino.
- No se documentan los idiomas ni los sesgos; antes de un despliegue productivo, se recomienda evaluar en los casos reales propios.

## Enlaces

- [Hugging Face: Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Guía de ejecución en Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mlx-8bit/)
- [Neywa-Labs/mlx-vlm (repositorio)](https://github.com/Neywa-Labs/mlx-vlm)
- [Guía de inicio de Muse Glimmer 1.5](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md)
- [Colección Muse Glimmer 1.5](https://huggingface.co/collections/meta-models/muse-glimmer-15)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Paper referenciado: arxiv:2504.13181](https://arxiv.org/abs/2504.13181)
- [Paper referenciado: arxiv:2609.19969](https://arxiv.org/abs/2609.19969)
- [Repositorio tensix-bfp-gptq (landing de Xylolabs)](https://github.com/XylolabsInc/tensix-bfp-gptq)
