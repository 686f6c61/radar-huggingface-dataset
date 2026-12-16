# sebastianjb/Qwen2.5-7B-Instruct-GGUF

## Resumen

`sebastianjb/Qwen2.5-7B-Instruct-GGUF` es una cuantización en formato GGUF del modelo Qwen2.5-7B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Se trata de un modelo de lenguaje causal de 7.610 millones de parámetros (6.530 millones sin contar los embeddings) afinado para instrucciones y conversación, pensado para su ejecución local mediante llama.cpp y otros motores compatibles con GGUF. El repositorio lo publica el usuario `sebastianjb` como redistribución cuantizada del modelo oficial `Qwen/Qwen2.5-7B-Instruct`.

La relevancia de esta variante radica en que permite desplegar un modelo de 7B con ventana de contexto de 32.768 tokens y generación de hasta 8.192 tokens en hardware de consumo, algo inviable con los pesos en bfloat16 (unos 15 GB). El modelo base destaca por sus mejoras en código, matemáticas, seguimiento de instrucciones y generación de salidas estructuradas (JSON) respecto a Qwen2, además de soporte multilingüe en más de 29 idiomas según la documentación del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm y sesgo QKV en atención |
| Parametros totales | 7.610 millones (7.615.616.512 según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens completos; generación de hasta 8.192 tokens |
| Tipos de cuantizacion | q2_K, q3_K_M, q4_0, q4_K_M, q5_0, q5_K_M, q6_K, q8_0 |
| Idiomas soportados | El modelo base soporta más de 29 idiomas (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe, etc.); la etiqueta del repositorio solo declara `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros divididos en segmentos para las cuantizaciones de mayor tamaño) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2.5: transformer causal denso de 28 capas con 28 cabezas de atención para consultas y 4 para claves/valores (GQA), RoPE para codificación posicional, SwiGLU en las capas feed-forward, RMSNorm y sesgo en las proyecciones QKV de la atención. El entrenamiento consta de dos fases, preentrenamiento y postentrenamiento (ajuste de instrucciones), según indica la model card del repositorio. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

Como innovaciones destacables del modelo base, la documentación de Qwen menciona mejoras en conocimiento, código y matemáticas gracias a modelos expertos especializados en esos dominios, mayor resiliencia frente a la diversidad de system prompts y mejor generación de texto largo y salidas estructuradas. La extrapolación de longitud mediante YARN solo está soportada en vLLM; para secuencias de hasta 131.072 tokens hay que recurrir a los modelos no GGUF.

## Capacidades

- Generación de texto conversacional multi-turno con rol de asistente.
- Razonamiento, matemáticas y generación de código, con mejoras específicas respecto a Qwen2 según la documentación del modelo base.
- Generación de texto largo (más de 8K tokens) y comprensión de datos estructurados como tablas.
- Generación de salidas estructuradas, especialmente JSON.
- Seguimiento de instrucciones y adaptación a distintos system prompts, útil para role-play y configuración de chatbots.
- Capacidades multilingües en más de 29 idiomas según el modelo base (aunque el repositorio etiqueta solo inglés).
- No se documenta soporte explícito de tool calling, function calling ni visión en la información disponible de esta variante GGUF.

## Casos de uso

- Asistente conversacional local: desplegado con llama.cpp en modo conversación (`-cnv`), el modelo gestiona diálogos multi-turno con una ventana de 32.768 tokens, adecuado para uso personal o entornos con requisitos de privacidad.
- Generación de código en estaciones de trabajo: con cuantizaciones q4_K_M o q5_K_M cabe en GPUs de consumo y sirve para autocompletado y explicación de código sin depender de la nube.
- Extracción de datos estructurados: su capacidad para generar JSON lo hace útil en pipelines de extracción de información de documentos y tablas hacia formatos consumibles por APIs.
- Atención al cliente automatizada: la resiliencia ante system prompts diversos permite configurar chatbots con roles y condiciones específicas por cliente.
- Resumen y generación de textos largos: la ventana de contexto de 32K tokens permite procesar informes o documentos extensos y producir resúmenes de hasta 8K tokens.
- Prototipado de aplicaciones de IA en local: al ser GGUF y con licencia Apache 2.0, es adecuado para pruebas de concepto en portátiles o equipos sin GPU dedicada usando cuantizaciones bajas como q4_0 o q2_K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen2.5 y a la documentación de Qwen para resultados detallados de evaluación y benchmarks de cuantización, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Aproximadamente 2,5-3 GB para q2_K, 3,5-4 GB para q4_0/q4_K_M, 5-5,5 GB para q5_K_M, 6,5-7 GB para q6_K y 8-9 GB para q8_0, más el espacio para la caché KV.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones medias; RTX 3060/4060 (8-12 GB) para q4_K_M o q5_K_M; RTX 4090 o A100/H100 para cuantizaciones altas con contextos largos y mayor throughput.
- Cabe en GPU de consumo: sí, con cuantizaciones q4_K_M o inferiores en GPUs de 6-8 GB; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (recomendado por la model card), Ollama, y servidores compatibles con endpoints (el repositorio está marcado como `endpoints_compatible`). Para YARN y contextos de 131K se requiere vLLM con modelos no GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card enlaza a benchmarks de velocidad de Qwen sin cifras concretas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-GGUF (este repo) | 7,61B | 32.768 tokens | Apache 2.0 | GGUF | Cuantizaciones q2_K a q8_0; redistribución de `sebastianjb` |
| Qwen/Qwen2.5-7B-Instruct-GGUF (oficial) | 7,61B | 32.768 tokens | Apache 2.0 | GGUF | Repositorio oficial de Qwen con las mismas cuantizaciones |
| Qwen/Qwen2.5-7B-Instruct | 7,61B | 32.768 tokens (hasta 131K con YARN en vLLM) | Apache 2.0 | safetensors | Pesos originales en bfloat16; requiere ~15 GB de VRAM |
| Qwen2-7B-Instruct | 7,61B | 32.768 tokens | Apache 2.0 | safetensors/GGUF | Generación anterior; menor rendimiento en código, matemáticas y salidas estructuradas según Qwen |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado con datos web, es esperable que herede sesgos de esos datos, pero no hay análisis publicado en el repositorio.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo de 7B, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto: la ventana completa de 32.768 tokens y la extrapolación a 131K con YARN solo están soportadas en vLLM con modelos no GGUF; en GGUF el contexto efectivo es de 32.768 tokens.
- Idioma: aunque el modelo base soporta más de 29 idiomas, el repositorio etiqueta únicamente `en`; el rendimiento en otros idiomas no está verificado para esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar el enlace de licencia del repositorio oficial.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha, por lo que no hay evidencia de uso comunitario ni validación independiente de las cuantizaciones; para producción es preferible el repositorio oficial `Qwen/Qwen2.5-7B-Instruct-GGUF`.
- Los ficheros GGUF de mayor tamaño están divididos en segmentos y requieren fusión con `llama-gguf-split` antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sebastianjb/Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio oficial GGUF: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Guía de llama.cpp para Qwen: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Benchmarks de cuantización: https://qwen.readthedocs.io/en/latest/benchmark/quantization_benchmark.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
