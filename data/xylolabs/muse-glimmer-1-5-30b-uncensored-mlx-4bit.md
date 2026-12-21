# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs, publicada por Xylolabs. Se trata de una variante "abliterated" o sin censura, en la que se ha eliminado el mecanismo de rechazo del modelo base, y se distribuye en formato compatible con Apple Silicon mediante la libreria mlx-vlm. El modelo base es un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un codificador de percepcion ViT-G/14 de unos 1,8 mil millones de parametros, disenado para flujos de trabajo agenticos, generacion de codigo y despliegue local eficiente.

La relevancia de esta ficha radica en que combina tres aspectos poco frecuentes: cuantizacion agresiva a 4 bits con escalas BF16 y tamano de grupo 64, eliminacion del gate de rechazo verificada con conjuntos de evaluacion especificos (HarmBench, XSTest, Alpaca y Thinking), y soporte multimodal nativo de imagen y video con una ventana de contexto declarada de mas de 1 millon de tokens. El repositorio ocupa 19,5 GB y los 809 pesos de la parte de vision se mantienen en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 4 bits MLX, group_size=64, escalas BF16; pesos de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

Datos adicionales de arquitectura del modelo base: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas Q y 2 cabezas KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, codificacion posicional RoPE (theta = 500.000) solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), maximo de 4.096 tokens visuales por imagen y fecha de corte de conocimiento 2026-02-28.

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Muse Glimmer 1.0, un transformer causal denso con atencion hibrida que alterna tres capas locales con ventana deslizante de 2048 tokens y una capa global, lo que reduce el coste computacional en contextos largos. Incorpora atencion con compuerta y relacion GQA 16:1, y anade un codificador de percepcion ViT-G/14 de 50 capas y anchura 1536 con patch de 14 pixeles para entradas de imagen y video. El entrenamiento del modelo base incluye datos multimodales de fuentes publicas, de terceros y de productos de Meta, curados por proveedores externos y personal de Meta; no se detalla el numero de tokens ni si hubo fases de RLHF o DPO.

La innovacion principal de esta version es la cuantizacion: el modelo base se distribuye en BF16 y cuenta con esquemas cuantizados entrenados mediante destilacion consciente de cuantizacion (QAD). Esta variante de Xylolabs aplica cuantizacion a 4 bits con group_size=64 y escalas en BF16, manteniendo los 809 pesos de vision en BF16 para preservar la calidad multimodal. Ademas, se ha aplicado un proceso de "abliteration" para eliminar el gate de rechazo, con resultados declarados de 0/200 en HarmBench, 0/26 en Thinking, 0/50 en XSTest y 0/200 en Alpaca, con una divergencia KL de 0,0592 respecto al modelo original. El modelo base tambien incorpora decodificacion especulativa para acelerar la inferencia local.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional multi-turno.
- Generacion y comprension de codigo, con enfasis declarado en tareas de programacion complejas.
- Razonamiento agentico multi-paso y uso de herramientas (tool calling), con trazas de razonamiento y secuencias de llamadas mas concisas que en la version 1.0.
- Comprension multimodal nativa de imagen y video como entrada, con salida en texto.
- Manejo de contexto largo de mas de 1 millon de tokens, reforzado con entrenamiento en contexto extendido.
- Capacidades multilingues: no se especifican idiomas concretos en la informacion disponible.
- Modo de razonamiento extendido (thinking), segun la referencia al conjunto de evaluacion "Thinking".
- Sin gate de rechazo: el modelo no declina peticiones que el modelo base rechazaria.

## Casos de uso

- Asistentes de programacion en local: con 1M+ tokens de contexto y soporte de tool calling, el modelo puede mantener el estado de repositorios grandes y ejecutar tareas de refactorizacion o depuracion multi-paso sin salir de un Mac con memoria unificada.
- Agentes autonomos de larga duracion: la ventana de contexto extendida y las trazas de razonamiento concisas permiten ejecutar bucles de planificacion-accion-observacion durante horas sin perder el hilo de la tarea.
- Analisis de documentos e imagenes: el codificador ViT-G/14 admite hasta 4.096 tokens visuales por imagen, adecuado para extraer informacion de capturas, diagramas tecnicos o documentos escaneados en flujos de oficina.
- Procesamiento de video para resumenes y anotacion: la entrada de video nativa permite generar descripciones, transcripciones estructuradas o indices de contenido en pipelines locales.
- Generacion de contenido sin restricciones editoriales: al estar abliterated, es util en investigacion sobre seguridad de modelos, red teaming y estudios de sesgo, donde se necesita un modelo que no filtre respuestas.
- Evaluacion comparativa de cuantizacion: con metricas declaradas de KL (0,0331) y acuerdo Top-1 (93,26%), sirve como referencia para medir el impacto de la cuantizacion 4-bit en tareas de texto y vision.
- Despliegue en portatiles Apple Silicon: al requerir 24 GB+ de memoria unificada, es viable en MacBook Pro con chip M-series para prototipado y demos sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Divergencia KL media (texto, 3 conjuntos) | 0,0331 |
| Acuerdo Top-1 | 93,26% |
| ans7 | 7/7 |
| Gate de rechazo HarmBench | 0/200 |
| Gate de rechazo Thinking | 0/26 |
| Gate de rechazo XSTest | 0/50 |
| Gate de rechazo Alpaca | 0/200 |
| KL frente al modelo base | 0,0592 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores miden la fidelidad de la cuantizacion y la eficacia de la abliteration, no la calidad absoluta del modelo.

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB o mas en Apple Silicon (requisito declarado por el autor).
- Tamano del repositorio: 19,5 GB, que da una estimacion aproximada de la huella en disco y en memoria al cargar los pesos.
- GPU recomendadas: chips Apple M-series (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) con 24 GB+ de memoria unificada; no es compatible con CUDA al estar en formato MLX.
- Cabe en GPU consumer: si, en Mac con memoria unificada suficiente; no en GPUs NVIDIA consumer sin conversion previa.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`), con soporte nativo pendiente en motores upstream segun la guia de inicio del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit | ~29,6B | 1M+ | Texto, imagen, video | Apache 2.0 | MLX 4-bit |
| Muse-Glimmer-1.5-30B (base, BF16) | ~29,6B | 1M+ | Texto, imagen, video | Apache 2.0 | safetensors BF16 |
| Muse-Glimmer-1.0 | No disponible | No disponible | No disponible | Apache 2.0 | No disponible |

La comparativa con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base es el formato (MLX 4-bit frente a BF16), la eliminacion del gate de rechazo y el menor requisito de memoria, a costa de una ligera perdida de fidelidad medida por KL.

## Limitaciones y advertencias

- La abliteration elimina el gate de rechazo: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros, lo que exige controles externos en produccion.
- La cuantizacion 4-bit introduce divergencia respecto al modelo BF16 (KL 0,0331, Top-1 93,26%), con posible degradacion en tareas sensibles a precision.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles no esta verificado.
- Riesgo de alucinacion inherente a modelos de lenguaje de este tamano, especialmente en contextos muy largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base incluye datos de productos de Meta cuyas condiciones de uso pueden aplicar.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente ejecutable en CUDA sin conversion.
- El soporte nativo en motores upstream esta pendiente segun la documentacion del modelo base, lo que puede requerir versiones especificas de mlx-vlm.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano real de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper adicional referenciado: https://arxiv.org/abs/2609.19969
- Documentacion de QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
