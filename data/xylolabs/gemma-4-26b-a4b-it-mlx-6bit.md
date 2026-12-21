# Xylolabs/gemma-4-26B-A4B-it-MLX-6bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-MLX-6bit` es una cuantizacion a 6 bits en formato MLX del modelo `google/gemma-4-26B-A4B-it`, publicado por Xylolabs para su ejecucion con `mlx-lm` en hardware de Apple. Se trata de una conversion cuantizada del checkpoint instruction-tuned de la familia Gemma 4 de Google DeepMind, que combina arquitectura Mixture-of-Experts (MoE) con capacidad multimodal de entrada (texto e imagen) y salida de texto.

El modelo base pertenece a la gama de tamano 26B A4B, con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 4B. Gemma 4 incorpora ventana de contexto de hasta 256K tokens en los modelos medianos, soporte multilingue en mas de 140 idiomas, modos de razonamiento configurables y llamada nativa a funciones.

La relevancia de esta ficha concreta reside en la cuantizacion: Xylolabs aplica cuantizacion de 6 bits con un mapa de precision diferenciado (router en 8 bits, pesos de atencion y expertos en 6 bits, vision tower y normalizaciones en BF16/FP32), logrando un checkpoint de 21,647 GB que reduce el peso respecto al BF16 manteniendo una fidelidad alta frente al modelo original segun sus mediciones de divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal (Gemma 4); 30 capas, 128 expertos por capa |
| Parametros totales | 26B (segun denominacion del modelo base) |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | Hasta 256K tokens (modelos medianos de Gemma 4) |
| Tipos de cuantizacion | 6 bits con mapa de precision mixto: router 8-bit affine (group_size=64), embeddings, atencion, MLP denso y expertos 6-bit affine (group_size=64), vision tower y normas en BF16/FP32 |
| Idiomas soportados | Mas de 140 idiomas (segun model card del modelo base); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, repo de 21,7 GB) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` emplea una arquitectura Mixture-of-Experts con 30 capas y 128 expertos por capa (`switch_glu` con proyecciones gate, up y down), combinada con modulos de atencion y MLP denso. La rama de vision (`vision_tower` y `embed_vision.embedding_projection`) procesa imagenes con soporte de relacion de aspecto y resolucion variable. El modelo es instruction-tuned (`-it`) y admite un modo de razonamiento configurable mediante etiquetas think, ademas de soporte nativo del rol `system`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada. La cuantizacion de Xylolabs se ha realizado con el metodo OBS (segun la model card) a partir del checkpoint `4d7ae4984b7d` del modelo base. El mapa de precision protege las capas mas sensibles: los routers de las 30 capas se mantienen en 8 bits, y el vision tower junto con todas las normalizaciones y parametros de escala permanecen en BF16/FP32, mientras que el resto de pesos del language model se cuantiza a 6 bits con `group_size=64`.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Entrada multimodal de texto e imagen con resolucion y relacion de aspecto variables; salida exclusivamente de texto.
- Soporte de video en la familia Gemma 4; audio nativo solo en los modelos E2B, E4B y 12B, no en el 26B A4B.
- Generacion de codigo y capacidades agenticas mejoradas segun la documentacion de Gemma 4.
- Llamada nativa a funciones (function calling) y soporte de flujos agente multi-paso.
- Multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidad de ejecucion local en `mlx-lm` sobre hardware Apple.

## Casos de uso

- Asistente multimodal en local para macOS: el modelo procesa capturas de pantalla o imagenes junto con texto en una ventana de hasta 256K tokens, adecuado para analisis de documentos extensos con figuras en equipos Apple con memoria unificada.
- Generacion de codigo asistida en el portatil: con 4B parametros activos y soporte de function calling, puede integrarse en flujos de edicion de codigo y ejecucion de herramientas sin depender de la nube.
- Agentes autonomos multi-paso: la combinacion de modo de razonamiento y llamada a funciones permite construir agentes que planifican, invocan herramientas y verifican resultados en entornos de desarrollo locales.
- Atencion al cliente multilingue: el soporte de mas de 140 idiomas y el rol `system` nativo facilitan conversaciones multi-turno con instrucciones persistentes y contexto largo.
- Analisis de imagenes tecnicas: el vision tower en BF16 preserva calidad en tareas de lectura de diagramas, capturas de interfaz o documentacion escaneada, con salida de texto estructurado.
- Prototipado de investigacion en Apple Silicon: al ser un checkpoint MLX de 21,6 GB, permite experimentar con un MoE de 26B en un Mac con memoria unificada suficiente, sin GPU dedicada.
- Resumen y extraccion de informacion de documentos largos: la ventana de 256K tokens permite procesar informes completos en una sola pasada con coste de inferencia de un modelo de 4B activos.

## Benchmarks y rendimiento

La model card de Xylolabs publica mediciones de fidelidad frente al modelo BF16, realizadas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto reservado (held-out):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 21,647 | 0,997255 | 71,93% | 0,692054 | 78,81% | 0,879581 | 75,31% | 7/7 |
| Xylolabs MLX 8-bit | 26,811 | 0,743817 | 76,27% | 0,501671 | 82,75% | 0,634294 | 79,60% | 7/7 |
| Xylolabs MLX 4-bit | 14,468 | 1,860242 | 59,86% | 1,487521 | 66,80% | 1,699165 | 63,73% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base ni de esta cuantizacion.

## Requisitos de hardware

- Tamano del repo: 21,7 GB, por lo que la inferencia requiere al menos ~22 GB de memoria disponible para los pesos, mas overhead de contexto KV.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (Mac Studio o MacBook Pro de gama alta con 32 GB o mas); la model card indica que las mediciones se hicieron en NVIDIA H200 con `mlx-lm`, aunque el formato MLX esta orientado a Apple.
- No cabe en GPUs consumer de 24 GB en configuracion completa sin cuantizacion adicional; la variante 4-bit de 14,468 GB es la opcion para equipos con menos memoria.
- Despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/gemma-4-26B-A4B-it-MLX-6bit --prompt "Hello"`); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI por el formato MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-it-MLX-6bit | 26B totales / ~4B activos | 256K | 6-bit (mapa mixto) | Apache 2.0 | MLX safetensors |
| Xylolabs gemma-4-26B-A4B-it-MLX-8bit | 26B totales / ~4B activos | 256K | 8-bit | Apache 2.0 | MLX safetensors |
| Xylolabs gemma-4-26B-A4B-it-MLX-4bit | 26B totales / ~4B activos | 256K | 4-bit | Apache 2.0 | MLX safetensors |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | 256K | BF16 | Apache 2.0 | safetensors |

La comparativa directa con alternativas de otros fabricantes (por ejemplo, modelos MoE de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto; el modo de razonamiento no elimina este riesgo.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; los modelos Gemma heredan sesgos de sus datos de entrenamiento.
- Idiomas: se declaran mas de 140 idiomas, pero no hay lista ni evaluaciones por idioma en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia de Gemma 4 enlazada por Google para confirmar terminos y atribuciones del modelo base.
- Compatibilidad: el formato MLX limita el despliegue a entornos Apple y `mlx-lm`; no es un checkpoint portable a vLLM, llama.cpp o TGI sin reconversion.
- Cuantizacion: la perdida de fidelidad frente a BF16 es medible (KL de 0,997 en WikiText-2 y top-1 del 71,93% en 6 bits), por lo que tareas sensibles a precision pueden requerir la variante 8-bit.
- Multimodalidad: la entrada de audio no esta soportada en el tamano 26B A4B; solo en E2B, E4B y 12B.
- El recuento de parametros de la ficha de Hugging Face aparece sin verificar; los datos de tamano se basan en la denominacion del modelo base y en el tamano del repo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
