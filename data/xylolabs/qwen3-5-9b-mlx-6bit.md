# Xylolabs/Qwen3.5-9B-MLX-6bit

## Resumen

Qwen3.5-9B-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen3.5-9B de Alibaba Qwen, publicada por Xylolabs. El modelo base es un transformer causal con encoder de vision, arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion completa con compuertas, y un total de 8.953.801.728 parametros. Esta version cuantizada ocupa 7,276 GB (6,50 bits por peso) y esta pensada para ejecucion eficiente en Apple Silicon mediante la libreria mlx-lm.

La relevancia de esta publicacion es doble: por un lado, permite ejecutar un modelo de 9B con contexto nativo de 262.144 tokens en hardware de Apple con un consumo de memoria moderado; por otro, emplea una tecnica de cuantizacion (Full-Hessian 2-pass OBS con reconstruccion por bloques) que reduce la divergencia KL respecto al modelo BF16 a 0,003068 en WikiText-2, con un 97,27% de acuerdo top-1. Es una alternativa practica para desarrollo local en Mac con requisitos de fidelidad superiores a una cuantizacion RTN convencional.

El modelo base hereda las capacidades multimodales (vision-lenguaje), el soporte de 201 idiomas y las mejoras en razonamiento, codigo y agentes de la familia Qwen3.5. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con encoder de vision |
| Parametros totales | 8.953.801.728 (9B) |
| Parametros activos | no disponible (no se indica que sea MoE en esta variante de 9B) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | MLX affine 6 bits (grupo 64) en proyecciones; 8 bits en embeddings y LM head; BF16 en RMSNorms |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards: model-00001-of-00002.safetensors, model-00002-of-00002.safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida con 32 capas organizadas en 8 bloques de la forma 3 x (Gated DeltaNet -> FFN) seguido de 1 x (Gated Attention -> FFN). La dimension oculta es 4096, el FFN tiene dimension intermedia 12288 y el embedding de tokens es de 248.320 entradas (con padding). Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; Gated Attention usa 16 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de dimension 64. Incluye prediccion multi-token (MTP) entrenada con multiples pasos.

El entrenamiento del modelo base combina preentrenamiento y postentrenamiento con fusion temprana de tokens multimodales, RL escalado en entornos multiagente y cobertura de 201 idiomas. Esta version de Xylolabs no reentrena el modelo: aplica cuantizacion postentrenamiento con Full-Hessian 2-pass OBS (Optimal Brain Surgeon) y reconstruccion por bloques sobre las proyecciones de atencion, recurrencia y MLP, manteniendo embeddings y LM head en 8 bits y las RMSNorm en BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (262.144 tokens nativos).
- Razonamiento, codigo y matematicas, con paridad cross-generacional frente a Qwen3 y mejora sobre Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual (segun el modelo base).
- Comprension de imagenes mediante encoder de vision con fusion temprana.
- Soporte multilingue amplio: 201 idiomas y dialectos.
- Capacidades de agente y razonamiento multi-paso derivadas del RL escalado del modelo base.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible para esta variante.
- Modo thinking: no confirmado en la informacion disponible.
- Prediccion multi-token (MTP) en el modelo base, orientada a decodificacion especulativa.

## Casos de uso

- Asistente de codigo en local sobre Mac: con 7,276 GB de pesos en 6 bits, el modelo cabe en un Mac con 16 GB de memoria unificada y permite autocompletado, refactorizacion y explicacion de codigo sin conexion.
- Analisis de repositorios completos: la ventana de 262.144 tokens permite cargar ficheros y documentacion extensos en una sola pasada para revision de arquitectura o generacion de tests.
- Procesamiento de documentos largos con vision: al heredar el encoder visual del modelo base, puede extraer informacion de capturas, diagramas y PDFs renderizados combinados con texto extenso.
- Atencion al cliente multilingue: los 201 idiomas soportados y el contexto largo permiten mantener historiales de conversacion completos y responder en el idioma del usuario.
- Desarrollo de agentes locales: la arquitectura hibrida reduce el coste de inferencia en contextos largos, lo que lo hace adecuado para bucles de agente con muchas llamadas y estado acumulado.
- Prototipado en Apple Silicon: integracion directa con mlx-lm para experimentar con cuantizaciones de 3, 4, 6 y 8 bits y medir el compromiso entre memoria y fidelidad antes de desplegar en produccion.
- Investigacion sobre cuantizacion: util como referencia para comparar tecnicas OBS frente a RTN en modelos hibridos con atencion lineal.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion frente a Qwen3.5-9B en BF16 (step=1024), publicados por Xylolabs:

| Cuantizacion | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 (%) | KL held-out | Top-1 held-out (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 9,515 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| MLX 6-bit | 7,276 | 0,003068 | 97,27 | 0,002201 | 97,57 | 6/7 |
| MLX 4-bit | 5,700 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| MLX 3-bit | 5,205 | 0,085221 | 87,28 | 0,090619 | 86,36 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 7,3 GB solo para los pesos en 6 bits; con cache KV para contexto largo, prever 10-14 GB segun la longitud de secuencia.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores). Cabe en equipos con 16 GB de memoria unificada; 24 GB o mas recomendable para contextos extensos.
- GPU NVIDIA: esta variante es especifica de MLX y no esta pensada para CUDA; para NVIDIA habria que usar los pesos originales de Qwen3.5-9B con vLLM, SGLang o KTransformers.
- Despliegue: mlx-lm (`mlx_lm.generate`), con instalacion via `pip install -U mlx-lm`. Otras variantes del mismo autor (8, 6, 4 y 3 bits) permiten ajustar el consumo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-MLX-6bit | 9B | 262.144 (ext. 1.010.000) | Apache 2.0 | safetensors MLX 6-bit | 7,276 GB, KL 0,003068 |
| Xylolabs Qwen3.5-9B-MLX-8bit | 9B | 262.144 (ext. 1.010.000) | Apache 2.0 | safetensors MLX 8-bit | 9,515 GB, KL 0,000573, mayor fidelidad |
| Xylolabs Qwen3.5-9B-MLX-4bit | 9B | 262.144 (ext. 1.010.000) | Apache 2.0 | safetensors MLX 4-bit | 5,700 GB, KL 0,024386, menor huella |
| Qwen3.5-9B (BF16) | 9B | 262.144 (ext. 1.010.000) | Apache 2.0 | safetensors Transformers | Referencia sin cuantizar; compatible con vLLM, SGLang, KTransformers |

## Limitaciones y advertencias

- Es una cuantizacion de 6 bits: introduce una divergencia measurable respecto al BF16 (KL 0,003068, top-1 97,27%), lo que puede afectar a tareas sensibles a la precision como matematicas complejas o generacion de codigo estricta.
- El answer check de 6/7 en la evaluacion del autor indica que una de las siete preguntas de control no se responde correctamente; conviene validar en el dominio de uso.
- Especifica de Apple Silicon: no es desplegable directamente en CUDA ni en GPUs NVIDIA con mlx-lm.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo especificas para esta variante.
- La model card no detalla la composicion del dataset de entrenamiento ni los datos de RLHF/DPO del modelo base.
- El soporte de tool calling y modo thinking no esta confirmado en la informacion disponible para esta variante; verificar contra la documentacion de Qwen3.5.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen3.5-9B por si imponen condiciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad sobre esta cuantizacion concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
