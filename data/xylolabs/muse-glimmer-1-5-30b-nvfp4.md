# Xylolabs/Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-NVFP4 es un checkpoint cuantizado en NVFP4 (formato ModelOpt, block size 16) del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicado por Xylolabs. El modelo base es un transformer causal denso de 29,6 mil millones de parámetros con un codificador de percepción ViT-G/14 de 1,8B, diseñado para flujos de trabajo agénticos, programación y despliegue local eficiente, con soporte nativo de imagen y vídeo y una ventana de contexto superior a 1M de tokens.

La relevancia de esta versión cuantizada radica en que reduce el peso del checkpoint a 21,45 GB con una degradación medida y documentada frente a BF16: divergencia KL media de 0,03695 (W4A16) y 0,06659 (W4A4), con un 93,20% y 90,39% de acuerdo top-1 respectivamente. El autor reporta que el modelo arranca en vLLM 0.35.0rc1.dev1031 sobre una única NVIDIA DGX Spark, lo que lo hace interesante para inferencia local de un modelo de 30B multimodal.

Se distribuye bajo licencia Apache-2.0, con pesos en safetensors y pipeline `image-text-to-text`, y está pensado para servirse con `--quantization modelopt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion ViT-G/14 |
| Parametros totales | ~29,6B (incluye codificador de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens (el ejemplo de vLLM usa `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (FP4) en formato ModelOpt, block size 16; MLP de texto en W4A4, atencion y capas de salida en W4A16; embedding y codificador de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 21,5 GB) |

Datos adicionales de la arquitectura del modelo base: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y un maximo de 4.096 tokens visuales por imagen.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con un patron de atencion hibrido que alterna tres capas locales con ventana deslizante de 2048 con una capa global, lo que reduce el coste computacional de atencion en secuencias largas y es coherente con el soporte declarado de 1M+ tokens de contexto. La codificacion posicional RoPE se aplica solo en las capas locales, con theta de 500.000. El FFN es SwiGLU con dimension intermedia de 19.968 y la atencion usa GQA con ratio 16:1 (32 cabezas Q, 2 KV).

El codificador de percepcion es un ViT-G/14 de 50 capas y anchura 1536, con patch size 14, que aporta aproximadamente 1,8B de parámetros y permite entradas de imagen y vídeo. Según la model card, el entrenamiento incluyó entrenamiento extendido en contexto para reforzar el manejo de secuencias largas, y la versión 1.5 incorpora destilación con conciencia de cuantización (quantization-aware distillation) junto con decodificación especulativa para acelerar la inferencia en hardware de consumo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La cuantización de este repositorio se realizó sobre el commit `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa` del modelo base. Una actualización del 22 de diciembre de 2026 pasó el embedding y el codificador de visión a BF16 y unificó las escalas de las capas que vLLM fusiona, porque vLLM no podía cargarlos en el layout de 4 y 8 bits del archivo NVFP4 original de Meta; el archivo creció de 17,4 a 21,4 GB.

## Capacidades

- Generación de texto y razonamiento, con trazas de razonamiento más cortas y secuencias de llamadas a herramientas más concisas según el autor.
- Generación y comprensión de código, con foco explícito en tareas de programación complejas.
- Capacidades agénticas: resolución de tareas multi-paso y uso de herramientas.
- Entrada multimodal nativa de imagen y vídeo mediante el codificador de percepción, con hasta 4.096 tokens visuales por imagen.
- Manejo de contexto largo: soporte declarado de más de 1M de tokens, reforzado con entrenamiento extendido en contexto.
- Pipeline `image-text-to-text` y compatibilidad con `endpoints_compatible` en Hugging Face.
- Decodificación especulativa para acelerar la inferencia en hardware de consumo compatible.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de programación en local: el modelo puede ejecutarse en una sola DGX Spark con 21,45 GB de pesos y contexto configurable hasta 32.768 tokens en el ejemplo oficial, lo que permite autocompletado, revisión de código y refactorización sin depender de APIs externas.
- Flujos agénticos multi-paso: su entrenamiento orientado a agentes y su capacidad de tool calling lo hacen adecuado para orquestar tareas que requieren varias llamadas a herramientas con trazas de razonamiento reducidas.
- Análisis de repositorios completos: la ventana de 1M+ tokens permite cargar grandes volúmenes de código o documentación en una sola pasada para búsqueda semántica, resumen y detección de dependencias.
- Comprensión de documentos con imágenes: al aceptar imagen y texto, puede extraer información de capturas, diagramas o páginas escaneadas y combinarla con texto para responder preguntas.
- Procesamiento de vídeo para análisis de contenido: el codificador ViT-G/14 y el soporte de vídeo permiten describir escenas, extraer eventos o responder preguntas sobre clips.
- Despliegue en infraestructura propia con vLLM: el checkpoint está preparado para `vllm serve --quantization modelopt`, lo que facilita integrarlo en servicios internos con control de datos y sin salida a terceros.
- Evaluación de calidad de cuantización en pipelines de investigación: los datos de KL y acuerdo top-1 publicados permiten comparar el impacto de NVFP4 frente a BF16 antes de adoptar la versión cuantizada en producción.

## Benchmarks y rendimiento

Los datos publicados por el autor miden la fidelidad de la cuantización frente a BF16, no benchmarks de tareas estándar como MMLU o HumanEval (no disponibles en la información proporcionada). Las métricas se calcularon sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas retenidas de 512 tokens, usando las escalas de peso que aplica vLLM.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21,45 GB | 0,02527 | 0,05781 | 0,02778 | 0,03695 | 93,20% | 5/7 (BF16 5/7) |
| Xylolabs NVFP4 (W4A4) | 21,45 GB | 0,05326 | 0,09120 | 0,05533 | 0,06659 | 90,39% | 6/7 (BF16 5/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 10,4 | 12,0 |
| BF16, NVIDIA DGX Spark | - | 10,1 | 11,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 21,45 GB en disco; con KV cache y overhead de vLLM se necesita previsiblemente más de 24 GB, aunque no se publica una cifra exacta de VRAM en la información disponible.
- GPU recomendadas: NVIDIA DGX Spark es la plataforma validada por el autor con vLLM 0.35.0rc1.dev1031. No se confirman otras GPU en la información proporcionada.
- GPU de consumo: no disponible; el formato NVFP4 requiere hardware con soporte de FP4, por lo que no se puede asumir compatibilidad con GPUs consumer sin ese soporte.
- Opciones de despliegue: vLLM con `--quantization modelopt` es la ruta documentada (`vllm serve Xylolabs/Muse-Glimmer-1.5-30B-NVFP4 --quantization modelopt --max-model-len 32768`). No se mencionan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. El autor menciona decodificación especulativa y destilación con conciencia de cuantización como mecanismos de aceleración, sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas ni de especificaciones de modelos comparables en la información proporcionada. La única comparación documentada es interna, frente a la versión BF16 del mismo modelo:

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4 (W4A16) | ~29,6B | 1M+ | 10,4 | Apache-2.0 |
| Muse-Glimmer-1.5-30B BF16 | ~29,6B | 1M+ | 10,1 | Apache-2.0 |

No disponible para alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL medio de 0,03695 en W4A16 y 0,06659 en W4A4, con acuerdo top-1 del 93,20% y 90,39% respectivamente frente a BF16.
- El checkpoint requiere un motor que soporte el formato ModelOpt con block size 16; la carga en otras herramientas no está garantizada.
- El embedding y el codificador de visión se mantienen en BF16 por limitaciones de vLLM con el layout de 4 y 8 bits original, lo que explica que el archivo creciera de 17,4 a 21,4 GB.
- El ejemplo de servicio limita el contexto a 32.768 tokens aunque el modelo base declare 1M+; usar ventanas mayores exige ajustar `--max-model-len` y disponer de VRAM suficiente para la KV cache.
- Idiomas soportados no disponibles: no se puede asumir un rendimiento multilingüe concreto.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; como todo modelo generativo, requiere validación en producción.
- La licencia Apache-2.0 permite uso comercial, pero el autor remite a `USAGE_POLICY.md` para condiciones adicionales que no se detallan en la información disponible.
- El modelo base es de diciembre de 2026 y el soporte nativo en motores upstream aún no estaba disponible según la guía temporal de inicio del autor, por lo que pueden aparecer incompatibilidades con versiones de vLLM distintas de la validada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Segundo paper referenciado en los tags: https://arxiv.org/abs/2609.19969
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
