# Xylolabs/gemma-4-31B-it-MLX-4bit

## Resumen

`Xylolabs/gemma-4-31B-it-MLX-4bit` es una cuantizacion a 4 bits en formato MLX del modelo `google/gemma-4-31B-it`, desarrollado por Google DeepMind y convertido por Xylolabs para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y de mezcla de expertos (MoE) en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con soporte multimodal de texto e imagen y una ventana de contexto de hasta 256K tokens.

El checkpoint ocupa 17,974 GB y esta pensado para equipos con memoria unificada limitada, como un Mac Studio M5 Max de 32 GB, donde permite ventanas de contexto de unos 73K tokens. Frente al BF16 de referencia, la cuantizacion de 4 bits mantiene un 92,135 % de coincidencia top-1 y una divergencia KL de 0,061549 en la plantilla de chat, lo que la situa como una opcion de compromiso entre huella de memoria y fidelidad.

Es relevante ahora porque permite ejecutar localmente un modelo de 31B con capacidades de razonamiento, codigo y vision en hardware de consumo de Apple, sin depender de servidores externos, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4; el modelo base 31B es de tipo denso segun la model card) |
| Parametros totales | 31B (segun el nombre del modelo base); recuento no verificado |
| Parametros activos | no disponible (no consta que el 31B sea MoE) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; en esta cuantizacion depende de la memoria: 73K con 36 GB, 181K con 48 GB |
| Tipos de cuantizacion | 4-bit MLX (disponibles tambien 3-bit, 6-bit y 8-bit de Xylolabs) |
| Idiomas soportados | Mas de 140 idiomas segun la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B-it es un transformer multimodal de Google DeepMind que procesa texto e imagen (con soporte de video) y genera texto. La familia Gemma 4 incluye variantes densas y MoE; el 31B corresponde a una variante densa de gran tamano, con ventana de contexto de 256K tokens y modos de razonamiento configurables. La model card del modelo base menciona soporte nativo de prompt de sistema, function calling y capacidades agenticas mejoradas.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La cuantizacion de Xylolabs convierte los pesos a MLX y los comprime a 4 bits; segun sus mediciones en NVIDIA H200 con `mlx-lm` frente a BF16, el checkpoint de 4 bits obtiene una divergencia KL de 0,061549 y un 92,135 % de coincidencia top-1, mientras que la variante de 8 bits alcanza 0,003032 y 98,360 %.

## Capacidades

- Generacion de texto conversacional con plantilla de chat y soporte nativo de rol `system`.
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Generacion de codigo y capacidades agenticas con function calling nativo.
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variable (el modelo base es multimodal; esta cuantizacion se distribuye como pesos text-only para `mlx-lm`).
- Soporte de video en el modelo base.
- Multilingue en mas de 140 idiomas.
- Razonamiento multi-paso orientado a agentes autonomos.

## Casos de uso

- Asistente de codigo local en macOS: con `mlx-lm` y 4 bits se puede integrar en editores o terminales de un Mac Studio para autocompletado y refactorizacion sin conexion, aprovechando el soporte de function calling para invocar herramientas del entorno.
- Atencion al cliente en local: la ventana de contexto de 73K a 181K tokens permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta, sin enviar datos a la nube.
- Analisis de documentos con imagenes: el modelo base procesa imagen y texto, por lo que puede extraer informacion de capturas, diagramas o documentos escaneados en flujos internos.
- Agentes autonomos de automatizacion: el soporte nativo de function calling y razonamiento multi-paso permite construir agentes que encadenan llamadas a APIs y herramientas en entornos controlados.
- Generacion de codigo en pipelines de CI/CD: puede ejecutarse como paso de revision o generacion de tests en runners con Apple Silicon, con coste marginal nulo por inferencia.
- Traduccion y soporte multilingue: con mas de 140 idiomas, es adecuado para clasificacion, resumen y traduccion de contenido en entornos con requisitos de privacidad.
- Prototipado de investigacion en razonamiento: los modos de pensamiento configurables permiten comparar estrategias de razonamiento en local con hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica proporcionada es la fidelidad de la cuantizacion frente a BF16, medida en NVIDIA H200 con `mlx-lm`:

| Variante | Tamano | KL con plantilla de chat | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135 % |
| Xylolabs MLX 6-bit | 24,943 GB | 0,007726 | 97,676 % |
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360 % |
| Xylolabs MLX 3-bit | 14,726 GB | 0,215754 | 84,779 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,97 GB solo para pesos; con overhead de contexto y KV cache, la model card recomienda 36 GB para 73K de contexto y 48 GB para 181K.
- GPU recomendadas: Apple Silicon con memoria unificada (Mac Studio M5 Max de 32, 40 o 128 GB; Mac Studio M5 Ultra de 96, 256 o 512 GB). La medicion de fidelidad se realizo en NVIDIA H200, pero el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple con al menos 32 GB de memoria unificada; no esta pensado para GPUs NVIDIA de consumo en formato MLX.
- Opciones de despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-MLX-4bit | 31B | Hasta 256K (limitado por memoria) | MLX 4-bit | Apache 2.0 | 17,97 GB, top-1 92,135 % |
| Xylolabs/gemma-4-31B-it-MLX-8bit | 31B | Hasta 256K | MLX 8-bit | Apache 2.0 | 32,62 GB, top-1 98,360 % |
| Xylolabs/gemma-4-31B-it-MLX-3bit | 31B | Hasta 256K | MLX 3-bit | Apache 2.0 | 14,73 GB, top-1 84,779 % |
| google/gemma-4-31B-it | 31B | 256K | BF16 | Apache 2.0 | Modelo base de referencia |

## Limitaciones y advertencias

- La cuantizacion a 4 bits reduce la fidelidad frente a BF16 (KL de 0,061549 y top-1 del 92,135 %), lo que puede afectar tareas sensibles a precision como matematicas o codigo complejo.
- El checkpoint se distribuye como pesos text-only para `mlx-lm`; aunque el modelo base es multimodal, las capacidades de imagen pueden no estar operativas en esta conversion.
- El contexto efectivo depende de la memoria disponible: con 36 GB se limita a unos 73K tokens, muy por debajo de los 256K del modelo base.
- No se dispone de informacion sobre sesgos del modelo base ni sobre evaluaciones de seguridad en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE y la licencia del modelo base por si impone condiciones adicionales.
- El recuento de parametros de 31B procede del nombre del modelo y no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Repositorio Google Gemma: https://github.com/google-gemma
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
