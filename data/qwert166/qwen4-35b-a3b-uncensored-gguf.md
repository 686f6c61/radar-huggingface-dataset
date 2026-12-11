# qwert166/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización no oficial del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario qwert166 y atribuida en la model card a AtomicChat. Se trata de una variante "abliterated" o "uncensored": se ha eliminado el comportamiento de rechazo del modelo original mediante técnicas de abliteración, y posteriormente se ha cuantizado a formato GGUF para su ejecución local con llama.cpp. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal.

El modelo base es un Qwen4 de 35B con arquitectura MoE (la nomenclatura A3B indica aproximadamente 3B de parámetros activos por token). Sin embargo, la ficha de Hugging Face reporta 26.817.024 parámetros reales en safetensors, un dato incoherente con el nombre del modelo y que probablemente refleja un error de metadatos o un recuento parcial. El repositorio ocupa 517,5 GB, coherente con múltiples cuantizaciones de un modelo de decenas de miles de millones de parámetros.

La relevancia de esta ficha es doble: por un lado, documenta una familia de cuantizaciones GGUF pensadas para ejecución local sin filtros de seguridad; por otro, advierte de que se trata de una publicación de terceros con escasa trazabilidad, sin descargas ni validación comunitaria en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según nomenclatura A3B del modelo base; detalles no disponibles |
| Parámetros totales | 35B según el nombre del modelo base; 26.817.024 reportados en safetensors (dato incoherente, probable error de metadatos) |
| Parámetros activos | Aproximadamente 3B por token (según nomenclatura A3B); confirmación no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF en varios niveles: AD-IQ2_XS, AD-IQ4_XS (mencionados en la model card); safetensors BF16, NVFP4 y FP8 disponibles en el repo de AtomicChat |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 35B de parámetros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La model card menciona tensores específicos como `per_layer_token_embd.weight`, descrito como tabla de búsqueda n-gram, y una actualización de "shared-expert" en la versión v6, lo que sugiere componentes de atención o embedding poco convencionales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base.

El proceso de modificación consiste en una abliteración del modelo original para eliminar los rechazos, seguida de cuantización GGUF con imatrix. La versión v6 incorpora una actualización de expertos compartidos y un adaptador LoRA opcional de rango 8 ("Repair LoRA") que se aplica en tiempo de carga con `--lora`. Según la model card, esta combinación reduce un 19,1% los tokens generados y un 17,1% el tiempo de finalización en 300 tareas emparejadas, con una precisión agregada de 259/300 frente a 256/300 de la versión anterior.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento de alta intensidad ("high reasoning effort") mencionado en la evaluación.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Razonamiento matemático: la evaluación incluye MATH-500 con subconjunto de respuestas enteras.
- Conocimiento general y tareas de BIG-Bench Hard (seis tareas evaluadas).
- Ejecución local con llama.cpp mediante `llama-server`, con soporte de adaptadores LoRA en carga.
- Comportamiento sin rechazos: según la model card, rechazó 0 de 20 prompts dañinos y 0 de 20 seguros en su test interno.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo sin filtros de rechazo en entornos controlados, comparando sus respuestas con las del modelo base original para analizar qué se pierde y qué se gana con la abliteración.
- Evaluación de cuantizaciones extremas: los formatos AD-IQ2_XS y AD-IQ4_XS permiten medir la degradación de calidad en regímenes de muy baja precisión sobre un MoE de 35B, útil para decidir qué cuantización desplegar en hardware limitado.
- Despliegue local en estaciones de trabajo: al ser GGUF ejecutable con llama.cpp, puede correr en equipos sin GPU de datacenter, con la cuantización adecuada al presupuesto de VRAM disponible.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o material editorial donde los filtros del modelo base resultan obstructivos, siempre con revisión humana posterior.
- Procesamiento de documentos con imagen y texto: el pipeline multimodal permite extraer y razonar sobre información de capturas, diagramas o páginas escaneadas en flujos locales.
- Benchmarking de eficiencia de razonamiento: el modo de razonamiento de alta intensidad y la LoRA de reparación permiten comparar la verbosidad y latencia de distintas configuraciones sobre el mismo hardware (la model card reporta pruebas en dos A100 PCIe de 40 GB).

## Benchmarks y rendimiento

Resultados de la evaluación emparejada de la model card sobre AD-IQ4_XS, 300 tareas, dos A100 PCIe 40 GB, semilla 42, límite de 2.048 tokens:

| Métrica | AD-IQ4_XS anterior | v6 + repair |
|---|---:|---:|
| Tokens generados (media) | 646,7 | 523,2 |
| Segundos hasta completar (media) | 6,45 | 5,35 |
| Respuestas que alcanzan el límite de tokens | 32/300 | 15/300 |
| MMLU-Pro correctas | 103/140 | 107/140 |
| MATH-500 correctas (subconjunto entero) | 94/100 | 94/100 |
| BIG-Bench Hard correctas (seis tareas) | 59/60 | 58/60 |
| Total correctas | 256/300 | 259/300 |

Los intervalos bootstrap del 95% indican un ahorro de 84–166 tokens y 0,71–1,52 segundos por tarea. La diferencia de precisión fue de +1,0 punto porcentual (intervalo −2,3 a +4,3). No hay benchmarks publicados para las demás cuantizaciones ni comparación con modelos externos.

## Requisitos de hardware

- VRAM estimada: la model card indica un rango de 23 GB a 60 GB según la cuantización elegida. AD-IQ2_XS se situaría en el extremo inferior y las builds de mayor precisión en el superior.
- GPU recomendadas: la evaluación se realizó en dos A100 PCIe de 40 GB; una sola A100 de 40 GB o 80 GB debería bastar para las cuantizaciones bajas y medias.
- GPU de consumo: las cuantizaciones de 23–24 GB podrían caber en una RTX 4090 (24 GB) con contexto reducido; las builds grandes no caben en GPU de consumo.
- Despliegue: llama.cpp (`llama-server`), con soporte de `--lora` para el adaptador de reparación. La model card menciona también Atomic Chat como aplicación de escritorio y una API externa (aimlapi.com).
- Latencia: aproximadamente 5,35 segundos de media por tarea en la configuración evaluada (dos A100, 2.048 tokens máximos). No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales, ~3B activos | No disponible | Apache 2.0 | Abliterado, GGUF, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Apache 2.0 | Modelo original con rechazos; referencia de calidad |
| Otras cuantizaciones GGUF del mismo base | 35B totales, ~3B activos | No disponible | Apache 2.0 | Sin abliterar; comportamiento estándar |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o sexualmente explícito sin filtro, lo que exige supervisión humana y controles adicionales en cualquier despliegue.
- Publicación de terceros con escasa trazabilidad: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni auditoría independiente.
- Incoherencia en los metadatos: 26.817.024 parámetros reportados frente a los 35B del nombre, lo que sugiere errores en la ficha y obliga a verificar los pesos antes de usarlos en producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la abliteración puede aumentar la confianza en respuestas incorrectas al eliminar matices de cautela.
- Idiomas soportados no documentados: no hay garantía de calidad multilingüe más allá del inglés.
- Contexto máximo no documentado: limita la planificación de aplicaciones con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento legal del contenido generado ni sobre los derechos de los datos de entrenamiento del modelo base.
- La LoRA de reparación solo está evaluada sobre AD-IQ4_XS; el resto de formatos carece de estimación de rendimiento.
- El tamaño del repositorio (517,5 GB) implica descargas muy pesadas y requisitos de almacenamiento considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qwert166/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de test públicos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Métricas agregadas de la evaluación v6: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/metrics/v6-repair
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API externa: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
