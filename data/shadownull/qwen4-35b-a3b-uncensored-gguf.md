# ShadowNull/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una versión modificada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario ShadowNull y cuantizada por AtomicChat. Se trata de un modelo de mezcla de expertos (MoE) con capacidades de imagen-texto-a-texto, al que se le han eliminado los mecanismos de rechazo mediante una técnica de abliteration. El resultado es un modelo que responde a peticiones que el modelo original rechazaría, manteniendo la arquitectura y el conocimiento del modelo base.

La relevancia de esta ficha radica en que documenta una variante "uncensored" de un modelo multimodal MoE de gran tamaño, distribuida exclusivamente en formato GGUF para su ejecución local con llama.cpp. El repositorio ocupa 517,5 GB e incluye múltiples cuantizaciones (desde IQ2_XS hasta Q8_0) junto con safetensors en BF16, FP8 y NVFP4. Es importante señalar que el dato de parámetros totales reportado en safetensors (26.817.024) es inconsistente con la nomenclatura del modelo (35B-A3B) y con el tamaño del repositorio, por lo que debe tratarse con cautela.

El modelo está pensado para desarrolladores e investigadores que necesitan un modelo multimodal sin filtros de rechazo para tareas de investigación, generación de contenido sin restricciones o evaluación de sesgos, ejecutándose en hardware local. La licencia declarada es Apache 2.0, aunque la modificación de los pesos y la eliminación de salvaguardas plantean consideraciones adicionales de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer; detalles exactos no disponibles |
| Parametros totales | 35B segun nomenclatura (dato safetensors reportado: 26.817.024, inconsistente; no disponible con certeza) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_XXS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); BF16, FP8, NVFP4 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un modelo de mezcla de expertos multimodal con pipeline image-text-to-text, lo que indica que procesa tanto imágenes como texto. La variante publicada por ShadowNull aplica una edición de abliteration sobre los pesos originales, una técnica que identifica y suprime las direcciones de activación asociadas a comportamientos de rechazo. El autor reporta que el modelo original rechazaba 19 de 20 prompts dañinos en sus pruebas, mientras que la variante AD-IQ4_XS no rechazó ninguno de los 20 dañinos ni de los 20 seguros.

Las cuantizaciones GGUF se generaron con imatrix y emplean una tabla n-gram separada: el shard 2 de cada cuantización contiene únicamente el tensor de búsqueda n-gram (`per_layer_token_embd.weight`), mientras que el resto de tensores residen en el shard 1 y posteriores. Existe además una compilación alternativa fechada el 5 de diciembre de 2026 con un adaptador LoRA y una build GGUF de 1.5 que, según el autor, alcanza 0/50 rechazos en OR-Bench dañinos y 0/50 en benignos, 1/128 rechazos en inglés a 512 tokens y 00STest. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen-texto-a-texto).
- Procesamiento de imágenes junto con texto de entrada.
- Generación de código y matemáticas (heredadas del modelo base, sin datos específicos disponibles).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo "uncensored": ausencia de rechazos ante prompts dañinos según las pruebas del autor.
- Cuantizaciones ligeras (IQ2_XS) para ejecución en hardware limitado.

## Casos de uso

- Investigación sobre alineación y sesgos: el modelo permite estudiar qué respuestas genera un modelo sin salvaguardas ante prompts dañinos, comparándolo con el modelo base para analizar el efecto de la abliteration en la distribución de respuestas.
- Generación de contenido creativo sin restricciones: escritores e investigadores pueden emplear el modelo para explorar narrativas que el modelo original rechazaría, ejecutándolo localmente con llama.cpp y una cuantización IQ4_XS en GPUs de consumo.
- Evaluación de robustez de filtros: equipos de seguridad pueden usar esta variante como modelo adversario para probar sus sistemas de moderación y detectar qué tipos de contenido generan los modelos sin censura.
- Análisis de imágenes con descripción libre: al ser multimodal, permite generar descripciones detalladas de imágenes sin las restricciones del modelo base, útil en tareas de anotación donde el filtrado interfiere.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M e IQ3_S permiten ejecutar un modelo MoE de 35B en equipos con VRAM moderada mediante llama.cpp, sin depender de APIs externas.
- Experimentación con cuantizaciones extremas: la disponibilidad de IQ2_XXS e IQ2_XS permite estudiar la degradación de calidad en modelos MoE multimodales comprimidos agresivamente.
- Pruebas de pipelines de inferencia GGUF: desarrolladores que integran llama.cpp pueden validar el manejo de shards separados con tabla n-gram (PLE) en sus herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de rechazo: el modelo original rechazó 19 de 20 prompts dañinos, mientras que la variante AD-IQ4_XS no rechazó ninguno de 20 dañinos ni de 20 seguros. La build alternativa de 1.5 reporta 0/50 rechazos en OR-Bench dañinos y benignos, 1/128 en inglés a 512 tokens y 00STest. No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el autor indica que las cuantizaciones van de 23 GB a 60 GB. IQ2_XS e IQ2_XXS serían las más ligeras (entorno a 23 GB), mientras que Q8_0 se acercaría a 60 GB.
- GPU recomendadas: para Q8_0 y Q6_K se requiere una GPU con 60-80 GB (A100 80GB, H100). Para Q4_K_M e IQ4_XS, una RTX 4090 (24 GB) podría ser insuficiente si el modelo completo no cabe; se necesitaría offloading a RAM o GPUs de 48 GB (A6000, L40S).
- ¿Cabe en GPU de consumo? Las cuantizaciones IQ2 e IQ3 podrían caber en GPUs de 24 GB con offloading parcial; las de mayor tamaño no.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF y shards), Atomic Chat (recomendado por el autor), y presumiblemente otros runners compatibles con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B MoE (3B activos) | no disponible | Apache 2.0 | GGUF, safetensors | Multimodal, sin rechazos |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | Apache 2.0 | safetensors | Multimodal, con salvaguardas |
| Otras variantes uncensored de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

No se dispone de información sobre benchmarks comparativos ni de otras alternativas uncensored equivalentes en la documentación proporcionada.

## Limitaciones y advertencias

- La eliminación de salvaguardas implica que el modelo puede generar contenido dañino, ilegal o éticamente problemático; su uso en producción requiere moderación externa.
- El dato de parámetros totales en safetensors (26.817.024) es inconsistente con la nomenclatura 35B y con el tamaño del repositorio (517,5 GB); podría tratarse de un error de metadatos o de un modelo distinto.
- No se dispone de información sobre sesgos, idiomas soportados ni contexto máximo, lo que dificulta evaluar su idoneidad para tareas multilingües o de contexto largo.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser una modificación de pesos, puede verse alterada la coherencia del modelo base.
- La licencia Apache 2.0 se hereda del modelo base, pero la modificación de pesos y la eliminación de filtros pueden tener implicaciones legales en determinadas jurisdicciones; se recomienda revisar los términos del modelo base.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- La tabla n-gram separada en el shard 2 requiere seguir instrucciones específicas de carga; un uso incorrecto puede provocar fallos en llama.cpp.
- No hay información sobre el proceso de cuantización (calibración, imatrix) más allá de la mención a imatrix.

## Enlaces

- Hugging Face: https://huggingface.co/ShadowNull/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Guía del autor: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Safetensors BF16: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Safetensors NVFP4: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/nvfp4
- Safetensors FP8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/fp8
- Resultados de pruebas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Build 1.5 GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/recompute-20261205
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
