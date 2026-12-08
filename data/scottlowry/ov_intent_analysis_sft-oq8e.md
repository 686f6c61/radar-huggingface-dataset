# scottlowry/ov_intent_analysis_sft-oQ8e

## Resumen

ov_intent_analysis_sft-oQ8e es una version cuantizada del modelo guoxuter/ov_intent_analysis_sft, un ajuste fino (SFT) orientado al analisis de intenciones, publicado por el usuario scottlowry en Hugging Face. El modelo se distribuye en formato MLX, es decir, preparado para ejecutarse en el framework de Apple para silicio propio (M1/M2/M3/M4), y ha sido cuantizado con la herramienta oQ (oMLX v0.7.3.dev2) mediante una estrategia de precision mixta.

El checkpoint contiene 852.985.920 parametros (aproximadamente 0,85 mil millones), de los cuales el 88,1% se almacena en 8 bits afines con grupo de 64 y el 11,9% restante se mantiene en BF16. El resultado es un peso efectivo medio de 9,389 bits por parametro y un tamano de repositorio de aproximadamente 1,0 GB. La etiqueta qwen3_5 sugiere que la arquitectura subyacente deriva de la familia Qwen 3.5, aunque no se dispone de confirmacion explicita en la informacion proporcionada.

La relevancia de esta ficha es doble: por un lado, documenta un caso practico de cuantizacion mixta selectiva, donde las capas de vision se preservan en BF16 mientras el resto del modelo se comprime a 8 bits; por otro, sirve como ejemplo de publicacion de modelos pequenos optimizados para inferencia local en hardware Apple. No obstante, la informacion publica es muy limitada: no hay model card descriptiva, ni datos de entrenamiento, ni benchmarks, ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen 3.5 (segun tag qwen3_5; no confirmado en model card) |
| Parametros totales | 852.985.920 (0,853B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 8-bit group 64 (88,149% de los pesos) + BF16 (11,851%); media efectiva 9,389 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx); repo de 1,0 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna mas alla del tag qwen3_5, que apunta a un transformer de la familia Qwen 3.5. El desglose de almacenamiento revela una estructura multimodal: el componente de lenguaje concentra 0,752B de parametros (0,800 GB) y el componente de vision aporta 0,101B (0,201 GB). Esto confirma que el modelo original incluye capacidad de procesamiento de imagenes, aunque la model card no detalla el encoder visual ni la resolucion de entrada.

El proceso de cuantizacion, realizado con oMLX v0.7.3.dev2, aplica precision mixta: el modulo de vision se conserva integramente en BF16 (16 bits por peso) mientras el modelo de lenguaje se comprime a 8 bits afines con grupo de 64. Esta decision preserva la calidad de las representaciones visuales, mas sensibles a la cuantizacion agresiva, a costa de un incremento moderado del tamano total. No se dispone de informacion sobre el dataset de SFT, el numero de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas adicionales del modelo base guoxuter/ov_intent_analysis_sft.

## Capacidades

- Analisis de intenciones: el nombre del checkpoint y del modelo base indican un ajuste fino especifico para clasificar o interpretar la intencion del usuario en una consulta.
- Procesamiento multimodal: la presencia de un modulo de vision de 0,101B de parametros sugiere capacidad de entrada de imagenes junto a texto, aunque no se detalla el alcance.
- Generacion de texto: al derivar de un modelo de lenguaje de ~0,85B, conserva la capacidad generativa base, aunque el SFT puede haberla especializado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion de intenciones en asistentes conversacionales: el modelo puede recibir el turno del usuario y devolver la intencion detectada, integrandose como modulo previo al enrutado de un bot o de un sistema de atencion al cliente.
- Enrutado de consultas en sistemas RAG: dado que el SFT esta orientado a intenciones, puede usarse para decidir que base de conocimiento o herramienta consultar antes de invocar al modelo generativo principal.
- Analisis de tickets de soporte: procesar mensajes de usuarios y etiquetar la intencion subyacente (reclamacion, consulta tecnica, cancelacion) para priorizar colas de atencion.
- Procesamiento local en Mac: al estar en formato MLX y ocupar ~1 GB, puede ejecutarse en un Mac con Apple Silicon sin GPU dedicada, lo que permite prototipar pipelines de analisis de intenciones en local sin enviar datos a la nube.
- Experimentacion con cuantizacion mixta: sirve como referencia para estudiar el impacto de mantener el modulo de vision en BF16 mientras se comprime el lenguaje a 8 bits, comparando calidad frente a cuantizaciones uniformes.
- Filtrado previo en pipelines de moderacion: clasificar la intencion de un mensaje (consulta legitima, intento de manipulacion, spam) antes de derivarlo a un modelo mayor o a revision humana.
- Integracion en apps de escritorio para macOS: al ser un modelo pequeno y en MLX, puede embeberse en aplicaciones nativas que necesiten analisis de intenciones offline con baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB para los pesos en el formato oQ de 9,389 bits/peso efectivos; la memoria unificada necesaria en Apple Silicon sera algo superior por el contexto y los buffers de activacion (estimacion no confirmada por el autor).
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se proporcionan recomendaciones para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; el modelo es lo suficientemente pequeno para ejecutarse en un unico dispositivo sin reparto.
- Opciones de despliegue: MLX (libreria declarada), oMLX para carga de pesos oQ. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI, ya que el formato oQ es especifico de oMLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Las alternativas indicadas son referencias genericas de la misma categoria (modelos pequenos con capacidad multimodal), no necesariamente equivalentes en tarea.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ov_intent_analysis_sft-oQ8e | 0,853B (0,752B lenguaje + 0,101B vision) | no disponible | no disponible | MLX safetensors (oQ 8-bit mixto) | SFT para analisis de intenciones; solo Apple Silicon |
| Modelo base guoxuter/ov_intent_analysis_sft | no disponible | no disponible | no disponible | no disponible | Origen del ajuste fino; sin datos publicos en esta ficha |
| Qwen 3.5 (familia, referencia por tag) | no disponible para el checkpoint exacto | no disponible | no disponible | safetensors | Familia de la que parece derivar la arquitectura |
| Alternativas pequenas multimodales (p. ej., PaliGemma, SmolVLM) | 0,3B-3B tipicamente | variable | variable | safetensors, GGUF | No se dispone de comparacion de rendimiento con este modelo |

## Limitaciones y advertencias

- Ausencia de model card descriptiva: no se documentan datos de entrenamiento, composicion del dataset, idiomas ni evaluacion, lo que impide validar la calidad del SFT.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor o consultar el modelo base antes de usarlo en produccion.
- Especificidad de plataforma: el formato MLX y la cuantizacion oQ estan ligados a Apple Silicon y a la libreria oMLX; no es portable directamente a ecosistemas CUDA sin reconversion.
- Riesgo de alucinacion: al ser un modelo pequeno (0,85B) ajustado para clasificacion de intenciones, puede generar salidas incorrectas o inventadas fuera del dominio de entrenamiento.
- Sesgos desconocidos: sin informacion sobre el dataset de SFT no es posible evaluar sesgos demograficos, linguisticos o culturales.
- Contexto e idiomas no documentados: se desconoce la ventana de contexto real y si el modelo funciona correctamente en castellano.
- Cuantizacion mixta: aunque preserva la vision en BF16, la compresion a 8 bits del lenguaje puede degradar tareas sensibles a precision, como el razonamiento numerico o la generacion de codigo.
- Baja adopcion: 43 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scottlowry/ov_intent_analysis_sft-oQ8e
- Modelo base: https://huggingface.co/guoxuter/ov_intent_analysis_sft
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
