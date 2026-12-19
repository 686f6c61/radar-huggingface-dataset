# Ttiei/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantización en formato GGUF del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario Ttiei y construida por AtomicChat. Se trata de una variante "uncensored" obtenida mediante la fusión de un adaptador de rango uno (rank-one adapter) sobre los pesos GSQ-RCO de AtomicChat, con el objetivo de eliminar la dirección de rechazo (refusal direction) del modelo original y permitir respuestas sin las restricciones de seguridad habituales.

El repositorio ofrece seis builds GGUF de distintos niveles de cuantización (desde IQ2_XXS hasta Q2_K-Fast), cada uno dividido en siete shards, con tamaños que van de 222,88 GB a 303,70 GB. El modelo está orientado a inferencia local de texto (y potencialmente imágenes, según la guía del autor) mediante llama.cpp o Atomic Chat, y se distribuye bajo licencia MIT.

La relevancia de esta ficha radica en que documenta una variante modificada de un modelo de gran tamaño con cuantizaciones extremadamente agresivas (IQ1_M, IQ2_XXS), lo que permite evaluar su viabilidad en hardware de gama alta con offload a CPU, así como los riesgos asociados a la eliminación de salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; se mencionan bloques con proyecciones `attn_output_b`, `ffn_down_shexp` y `engram_kv`) |
| Parametros totales | no disponible (el recuento del repo no está verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`, pero no se especifica el máximo del modelo) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast, IQ2_XXS-Engram-Q3_K, IQ2_XS-Engram-Q2_K (tablas Engram en Q2_K, Q3_K, IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (siete shards por build; safetensors no disponible) |

## Arquitectura y entrenamiento
No se dispone de información detallada sobre la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1214 en la documentación proporcionada. La model card menciona que el proceso de fusión del adaptador afecta a 40 bloques y a proyecciones concretas (`attn_output_b`, `ffn_down_shexp` y dos proyecciones `engram_kv`), lo que sugiere una arquitectura transformer con mecanismos de atención y capas de expertos (FFN) y algún componente denominado "engram" para memoria o contexto extendido. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable de esta publicación es el método de "abliteration" o eliminación de la dirección de rechazo: se fusionó un adaptador de rango uno (122 pares de tensores, de los cuales se aplicaron 82) con escala 2.0 en aritmética FP32, convirtiendo las filas editadas a Q5_K mientras los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1–3 son idénticos al modelo base y los shards 4–7 contienen las ediciones. Se incluye además un proyector de visión opcional y un modelo borrador DSpark, no incluidos en los tamaños indicados.

## Capacidades
- Generación de texto en formato GGUF, ejecutable con llama.cpp y Atomic Chat.
- Razonamiento y conversación multi-turno (el ejemplo de ejecución usa `--jinja` para plantillas de chat).
- Capacidad multimodal potencial: la guía del autor menciona ejecución "with text and images", aunque el proyector de visión es un componente opcional no incluido en los tamaños de los shards.
- Modo "uncensored": el modelo ha sido modificado para eliminar la dirección de rechazo, por lo que no aplica las restricciones de seguridad del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; en la única prueba de generación reportada, el modelo respondió en inglés a un prompt inicial en ruso y se repitió.
- Capacidades especiales (thinking mode, audio, etc.): no disponibles.

## Casos de uso
- Inferencia local de texto en hardware de gama alta con offload a CPU: el build IQ2_XXS-Engram-Q3_K (222,88 GB) es el más compacto y puede ejecutarse con una A100 80 GB más offload, como demuestra la prueba del autor con Atomic Engine.
- Investigación sobre alineación y seguridad: esta variante permite estudiar el efecto de la eliminación de la dirección de rechazo en un modelo de gran tamaño, comparando respuestas con el modelo base.
- Evaluación de cuantizaciones extremas: los builds IQ1_M e IQ2_XXS permiten medir la degradación de calidad frente a Q2_K-Fast en tareas de generación y razonamiento.
- Despliegue en entornos con requisitos de contenido sin filtros: para aplicaciones donde se necesita generación sin restricciones de seguridad (con las advertencias legales y éticas correspondientes).
- Generación de texto con contexto moderado: el ejemplo usa 8192 tokens de contexto, adecuado para conversaciones y documentos de tamaño medio.
- Integración en pipelines de llama.cpp: al ser GGUF con shards y checksums SHA-256, puede automatizarse la descarga y verificación en entornos de CI/CD para pruebas de inferencia.
- Experimentación con modelos borrador DSpark: el repositorio incluye un modelo borrador opcional para decodificación especulativa, útil para acelerar la inferencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única prueba reportada es cualitativa: en el build IQ2_XXS con Atomic Engine atomic-v0.1.66-r7 sobre una A100 80 GB con offload a CPU, el modelo identificó correctamente París pero respondió en inglés a un prompt inicial en ruso y se repitió. Los otros cinco builds no tienen prueba de generación en esta revisión.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma exacta; los tamaños de los builds van de 222,88 GB (IQ2_XXS-Engram-Q3_K) a 303,70 GB (Q2_K-Fast), por lo que se requiere offload a CPU o memoria unificada en la mayoría de configuraciones.
- GPU recomendadas: A100 80 GB (probada por el autor con offload a CPU y librerías de compatibilidad CUDA 13); para los builds más grandes se necesitarían múltiples GPU o sistemas con gran cantidad de RAM.
- Cabe en consumer GPU: no, ningún build cabe en una GPU de consumo (RTX 4090 con 24 GB) sin offload masivo a CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 --jinja -c 8192`), Atomic Chat, Atomic Engine (atomic-v0.1.66-r7, Linux CUDA 13, Maya DS4 1.2.16). Para los builds con tablas Engram Q2_K o Q3_K se indica usar llama.cpp; Maya DS4 en esa versión solo soporta tablas Engram IQ4_NL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | no disponible | no disponible | MIT | GGUF, 6 builds, 7 shards | Variante uncensored con abliteration |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | MIT | GGUF | Versión base sin edición uncensored |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | MIT | GGUF | Versión anterior (1017) de la variante uncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Modelo base original | Sin modificación de rechazo |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la documentación; al tratarse de una variante uncensored, es previsible que aumente la probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinación: no cuantificado; la prueba cualitativa reportada muestra repetición y cambio de idioma inesperado, lo que indica posibles problemas de coherencia en cuantizaciones muy agresivas.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de contexto; en la prueba reportada el modelo respondió en inglés a un prompt en ruso, lo que sugiere debilidades multilingües o de seguimiento de instrucciones.
- Restricciones de licencia: licencia MIT, igual que el modelo base, lo que permite uso comercial; sin embargo, la eliminación de salvaguardas puede conllevar responsabilidades legales y éticas en producción.
- Caveats para producción: los builds con tablas Engram Q2_K o Q3_K requieren llama.cpp (Maya DS4 no las soporta en la versión indicada); solo el build IQ2_XXS tiene prueba de generación en esta revisión; el proyector de visión y el modelo borrador DSpark son opcionales y no están incluidos en los tamaños; no se debe cargar el LoRA independiente de nuevo si ya está fusionado; el repositorio ocupa 902,1 GB en total.

## Enlaces
- Hugging Face: https://huggingface.co/Ttiei/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
- Versión GSQ-RCO sin edición uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Versión anterior (1017) uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- API de DeepSeek V4.1 Flash 1214 Uncensored: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Atomic Engine (release atomic-v0.1.66-r7): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
