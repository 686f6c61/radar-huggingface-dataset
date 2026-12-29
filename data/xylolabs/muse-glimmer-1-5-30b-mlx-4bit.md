# Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit es la cuantización en 4 bits para MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, desarrollada por Xylolabs (junto a Neywa-Labs/mlx-vlm) y publicada en diciembre de 2026. El modelo base es un transformer causal denso de aproximadamente 29,6B parámetros con un encoder de percepción ViT-G/14 dedicado de unos 1,8B parámetros, diseñado para flujos agénticos, programación y despliegue local eficiente.

La cuantización emplea MLX con group size 64 y escalas en BF16: los 809 pesos del encoder de visión, adaptador y proyección permanecen en BF16, mientras que el resto del modelo pasa a 4 bits, resultando en un repositorio de 19,514 GB de pesos. Según la model card, la pérdida medida frente a BF16 en WikiText-2, chat y texto retenido es de KL medio 0,036091 y acuerdo top-1 del 93,13% (evaluado en NVIDIA GB10).

Su relevancia radica en que permite ejecutar un modelo multimodal de 30B con contexto de más de 1M tokens en hardware Apple Silicon con 24 GB o más de memoria unificada, algo fuera del alcance de las versiones BF16, y con alternativas de 3, 6 y 8 bits publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluyendo encoder de visión) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | MLX 4-bit (group size 64, escalas BF16); disponibles versiones 3-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repositorio de 19,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con patrón de atención repetido [Local, Local, Local, Global], ventana deslizante de 2048 tokens, atención con compuertas (gated attention) y GQA con ratio 16:1 (32 cabezas Q y 2 KV, dimensión de cabeza 128). Tiene 52 capas, dimensión oculta de 6656, FFN de tipo SwiGLU con dimensión intermedia de 19.968, y codificación posicional RoPE (θ = 500.000) solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE más 2.048 especiales) y admite hasta 4096 tokens visuales por imagen. El encoder de percepción es un ViT-G/14 de ~1,8B parámetros, 50 capas, ancho 1536 y patch size 14.

Los datos de entrenamiento proceden de contenido multimodal público, de terceros y de productos y servicios de Meta, curados y enriquecidos por el equipo (el texto de la model card se corta en ese punto). La model card cita destilación con conciencia de cuantización (quantization-aware distillation) y decodificación especulativa como técnicas para acelerar la inferencia local, y entrenamiento con contexto extendido para reforzar el manejo de secuencias de más de 1M de tokens. No se indica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La cuantización de Xylolabs transforma los pesos del transformer a 4 bits con group size 64 y mantiene en BF16 los 809 pesos de encoder, adaptador y proyección, de modo que la capacidad visual no se degrada por el proceso de cuantización. El checkpoint se corresponde con el commit `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa` del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas agénticas y de programación.
- Generación y comprensión de código, con énfasis declarado en tareas de código complejas.
- Comprensión de imagen (entrada imagen + texto, salida texto) con hasta 4096 tokens visuales por imagen.
- Comprensión de vídeo como entrada, según la documentación del modelo base.
- Llamada a herramientas (tool calling) con secuencias de llamadas más concisas y trazas de razonamiento más breves en la versión 1.5.
- Contexto largo de más de 1M tokens con entrenamiento específico para contexto extendido.
- Despliegue local acelerado mediante destilación con conciencia de cuantización y decodificación especulativa en hardware compatible.
- Idiomas soportados: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas de programación en local: el modelo puede operar como agente de código sobre repositorios completos aprovechando el contexto de más de 1M tokens, sin enviar código a servicios externos.
- Asistente de desarrollo integrado en el flujo de trabajo: con tool calling y razonamiento multi-paso, puede encadenar lectura de archivos, ejecución de pruebas y correcciones sobre una máquina con Apple Silicon de 24 GB o más.
- Análisis de documentos con imágenes: al aceptar texto e imagen con hasta 4096 tokens visuales por imagen, permite extraer información de capturas, diagramas o páginas escaneadas junto con contexto textual largo.
- Revisión de vídeo técnico: la entrada de vídeo permite resumir o responder preguntas sobre grabaciones de sesiones, demostraciones o tutoriales.
- Procesamiento por lotes de bajo coste en estaciones de trabajo: la cuantización 4-bit (19,5 GB) reduce el consumo de memoria frente a BF16 y facilita ejecutar tareas de chat o clasificación textual en paralelo con otras cargas.
- Prototipado de agentes multimodales en entornos de desarrollo Mac: sirve como banco de pruebas para pipelines agénticos que combinan visión y herramientas antes de pasar a despliegue en servidor.
- Clasificación y enriquecimiento de contenido mixto: etiquetado o resumen de entradas que combinan texto largo e imágenes en pipelines de datos.

## Benchmarks y rendimiento

Solo se han publicado métricas de fidelidad de la cuantización frente a BF16 (medidas en NVIDIA GB10 sobre WikiText-2, chat y texto retenido, en fragmentos de 512 tokens). No hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Variante | Peso (GB) | KL medio | Top-1 medio | Notas |
|---|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11% | Por debajo de 4,5 bpw; para entornos con memoria limitada |
| Xylolabs MLX 4-bit (esta) | 19,514 | 0,036091 | 93,13% | — |
| Xylolabs MLX 6-bit | 26,478 | 0,004168 | 97,79% | — |
| Xylolabs MLX 8-bit | 33,441 | 0,001223 | 98,26% | Evaluada en FP16 para igualar sus escalas FP16 |

## Requisitos de hardware

- Memoria recomendada: Apple Silicon con 24 GB o más de memoria unificada (indicación de la model card).
- Tamaño de pesos: 19,514 GB en esta cuantización 4-bit; 16,033 GB en 3-bit; 26,478 GB en 6-bit; 33,441 GB en 8-bit.
- GPUs compatibles: la cuantización está orientada a MLX, por lo que el despliegue previsto es en Apple Silicon; no se detallan GPUs NVIDIA o AMD para este checkpoint. Las mediciones de precisión se hicieron en NVIDIA GB10, pero ejecutando el modelo con fines de evaluación, no como plataforma de destino de MLX.
- Encaje en GPU de consumo: no disponible para GPUs discretas; en Apple Silicon cabe en equipos de 24 GB o más con la variante 4-bit.
- Opciones de despliegue: mlx-vlm y mlx-lm (`python -m mlx_vlm.generate`); el modelo base menciona una guía temporal de iniciación hasta que llegue el soporte nativo a los motores upstream.
- Latencia y throughput: no disponibles. La model card atribuye mejoras de velocidad a la destilación con conciencia de cuantización y a la decodificación especulativa, sin cifras concretas.

## Comparativa con modelos similares

No hay resultados de benchmarks de tareas que permitan comparar el rendimiento del modelo frente a alternativas. La comparación disponible se limita a variantes de cuantización del mismo modelo.

| Variante | Peso (GB) | KL medio | Top-1 | Licencia |
|---|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11% | Apache-2.0 |
| Xylolabs MLX 4-bit | 19,514 | 0,036091 | 93,13% | Apache-2.0 |
| Xylolabs MLX 6-bit | 26,478 | 0,004168 | 97,79% | Apache-2.0 |
| Xylolabs MLX 8-bit | 33,441 | 0,001223 | 98,26% | Apache-2.0 |
| Substantivos similares de otros autores | No disponible | No disponible | No disponible | No disponible |

La model card referencia comparaciones frente a otras builds públicas de MLX en BENCHMARKS.md, pero esos datos no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 4-bit introduce pérdida frente a BF16 (KL medio 0,036091, acuerdo top-1 del 93,13%); para tareas sensibles a precisión puede requerirse 6-bit o 8-bit.
- El número de parámetros del repositorio no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de las etiquetas del repositorio, sino de las cifras publicadas (19,514 GB).
- La model card del modelo base está truncada en la información disponible (datos de entrenamiento y sección de evaluación incompletas), por lo que se desconocen sesgos evaluados o limitaciones documentadas por Meta.
- Idiomas soportados no disponibles; no se puede garantizar el comportamiento multilingüe sin evaluación propia.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad en tareas abiertas; al ser un modelo de 30B cuantizado debe verificarse en aplicaciones sensibles.
- La licencia Apache-2.0 se aplica a los pesos originales; la model card añade un USAGE_POLICY.md que conviene revisar antes de un despliegue comercial. El copyright de los checkpoints cuantizados corresponde a Jiyong Youn (hletrd) y Xylolabs Inc.
- El soporte nativo en motores upstream era temporal en el momento de la publicación (guía de iniciación específica), lo que puede afectar a la integración en producción.
- El despliegue está restringido en la práctica a MLX/Apple Silicon; no se documentan alternativas de inferencia para GPUs discretas en este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de iniciación del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Variante 3-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mlx-4bit/
- Repositorio mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Paper adicional referenciado en etiquetas: https://arxiv.org/abs/2609.19969
