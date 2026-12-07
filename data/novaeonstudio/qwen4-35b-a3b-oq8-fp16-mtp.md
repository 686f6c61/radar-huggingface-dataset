# NovaeonStudio/Qwen4-35B-A3B-oQ8-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ8-fp16-mtp es una cuantización comunitaria de 8 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Novaeon.Studio para su uso en Apple Silicon mediante la librería MLX. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, al que se añaden una tabla de embeddings n-gram de 20.000 millones de parámetros y una cabeza MTP (multi-token prediction) de 2.000 millones, lo que eleva el recuento real de parámetros del repositorio a 56.823.261.843.

La aportación de esta build es triple: mantiene la cabeza MTP nativa (lo que acelera la generación de código en torno a un 23 % según el autor), conserva el codificador de visión para entrada de imágenes y aplica una cuantización afín de 8 bits con tamaños de grupo de 32 y 128 según la capa, en float16. El resultado ocupa 62,95 GB en disco repartidos en 13 shards de safetensors y se carga en unos 37,55 GB de memoria unificada cuando oMLX mapea la tabla n-gram desde el SSD.

Es relevante porque demuestra que un MoE de esta escala, con contexto nativo de 1.048.576 tokens y capacidades de tool calling y visión, puede servirse en hardware de consumo de Apple con un rendimiento medido y documentado. El autor publica además los resultados de su propia puerta de calidad para agentes, incluyendo los puntos débiles, lo que facilita la evaluación previa a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + atención dispersa), 40 capas, con cabeza MTP y codificador de visión |
| Parametros totales | 56.823.261.843 (incluye tabla n-gram de 20B y cabeza MTP de 2B); base Qwen4-35B-A3B: 35B |
| Parametros activos | ~3B por token (modelo base) |
| Longitud de contexto | 1.048.576 nativo (modelo base); servido a 262.144 |
| Tipos de cuantizacion | oQ8 (afín, 8 bits, grupo 64 por defecto, grupos 32/128 por capa), float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, 62,95 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que combina Gated DeltaNet (una forma de atención lineal con estado recurrente) y atención dispersa, según la model card del modelo base citada por el autor. La variante cuantizada conserva la cabeza MTP nativa, que permite decodificación especulativa multi-token, y el codificador de visión, de modo que la pipeline sigue siendo image-text-to-text. La cuantización es afín de 8 bits con tamaños de grupo por capa (32 o 128) y pesos en float16.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. El autor documenta que la build fue validada con su propia puerta de calidad para agentes (40/43) y con un test de tool calling de 51 casos, y que las configuraciones de servicio recomendadas (temperatura 1.0, top_p 0.95, top_k 20, esfuerzo de razonamiento bajo para tareas de herramientas) se midieron sobre estos pesos concretos. La innovación técnica destacable es la preservación de MTP junto con la cuantización, que según las mediciones del autor eleva la generación de código de 101 a 124 tok/s.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) configurable mediante `reasoning_effort` (low, medium, high, off).
- Generación de código con decodificación especulativa vía cabeza MTP.
- Entrada de imágenes (image-text-to-text) con el codificador de visión preservado.
- Tool calling y function calling, incluida la emisión de llamadas paralelas y anidadas; el autor reporta 247/255 episodios correctos en su test de 51 casos.
- Razonamiento multi-paso orientado a agentes, con soporte de bucles de herramientas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Contexto largo de hasta 262.144 tokens en la configuración servida (nativo 1.048.576 en el modelo base).

## Casos de uso

- Agentes de automatización de tareas de desarrollo: el modelo puede encadenar llamadas a herramientas de ficheros, shell y web en entornos de CI/CD, con emisión fiable de llamadas paralelas (120/120 en las pruebas del autor con esfuerzo bajo), lo que reduce la latencia total del agente.
- Asistentes de código en local sobre Mac: con MTP activo genera código a unos 124 tok/s en un M5 Max de 128 GB, suficiente para autocompletado interactivo y refactorizaciones sin depender de la nube.
- Análisis de documentos con imágenes: al conservar el codificador de visión, puede procesar capturas, diagramas o PDFs renderizados junto con texto en una misma conversación de contexto largo.
- Atención al cliente con contexto extenso: la ventana servida de 262.144 tokens permite mantener historiales de conversación multi-turno muy largos o adjuntar manuales completos sin truncar.
- Automatización de back-office con CRM y calendario: el autor valida herramientas realistas de CRM, mensajes y calendario, lo que encaja con flujos de gestión de leads o programación de reuniones.
- Procesamiento por lotes de código y documentación en estaciones de trabajo Apple Silicon: con MTP desactivado el modelo rinde mejor en concurrencia (251 frente a 215 tok/s totales con 8 peticiones paralelas), adecuado para pipelines de revisión o generación masiva.
- Investigación y prototipado de agentes: la licencia Apache 2.0 y la disponibilidad de pesos cuantizados permiten experimentar con esfuerzo de razonamiento y configuraciones de servicio sin coste de licencia.

## Benchmarks y rendimiento

Los datos disponibles son mediciones propias del autor, no benchmarks académicos estándar.

| Prueba | Este build (thinking low) | Este build (thinking off) | mlx-community oQ8e (thinking low) |
|---|---|---|---|
| Test de tool calling (255 episodios) | 96,9 % (247/255) | 95,3 % (243/255) | 96,1 % (245/255) |
| Llamadas paralelas (70) | 69/70 | 66/70 | 68/70 |
| Llamadas anidadas (60) | 60/60 | 58/60 | 60/60 |
| Bucles de herramientas (40) | 40/40 | 40/40 | 38/40 |
| Sin herramienta necesaria (30) | 28/30 | 29/30 | 29/30 |
| Llamadas paralelas en casos límite (120) | 120/120 | 98–102/120 | 112/120 (thinking off) |

| Métrica de velocidad | Valor |
|---|---|
| Generación de código con MTP | 124 tok/s |
| Generación de código sin MTP | 101 tok/s |
| Total con 8 peticiones paralelas, MTP on | 215 tok/s |
| Total con 8 peticiones paralelas, MTP off | 251 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 37,55 GB cargados por oMLX con la tabla n-gram mapeada desde SSD; si la tabla se mantiene en RAM, unos 22,5 GB adicionales (60 GB aproximadamente).
- Espacio en disco: 62,95 GB para los 13 shards de safetensors.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor ha validado en Apple M5 Max de 128 GB. No hay datos de funcionamiento en GPU NVIDIA o AMD.
- Cabe en hardware de consumo Apple de gama alta (M5 Max 128 GB validado); no se dispone de datos para configuraciones de 64 GB o inferiores.
- Opciones de despliegue: oMLX 0.8.5 (única versión probada), con `trust_remote_code` obligatorio. No se ha validado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 124 tok/s en generación de código con MTP y 101 tok/s sin MTP; 215 tok/s totales con 8 peticiones paralelas (MTP on) y 251 tok/s (MTP off). La prefill mejora un 9–12 % si la tabla n-gram reside en RAM en lugar de SSD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8-fp16-mtp (este) | 35B MoE (3B activos) + 20B n-gram + 2B MTP | 262.144 servido (1.048.576 nativo) | 96,9 % en test propio del autor | Apache 2.0 | Hugging Face, MLX |
| mlx-community oQ8e de Qwen4-35B-A3B | 35B MoE (3B activos) | no disponible | 96,1 % (thinking low) en el mismo test | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B (modelo base) | 35B MoE (3B activos) | 1.048.576 | no disponible | Apache 2.0 | Hugging Face |

El autor señala que la build de mlx-community fue más rápida en su prueba de velocidad y que las diferencias en tool calling están dentro de la variación entre ejecuciones, salvo en el conjunto de llamadas paralelas con pensamiento desactivado, donde oQ8e obtuvo 112/120 frente a 98–102/120 de este build.

## Limitaciones y advertencias

- Es una cuantización comunitaria: no es una release oficial de Qwen y Qwen no la ha revisado.
- Solo se ha probado con oMLX 0.8.5 en un Apple M5 Max de 128 GB; el comportamiento en otras versiones o hardware es desconocido.
- Requiere `trust_remote_code` activado, lo que implica ejecutar código del repositorio; conviene auditar los ficheros antes de usarlo en producción.
- El autor no ha probado longitudes cercanas a la ventana servida de 262.144 tokens, por lo que el rendimiento en contexto muy largo no está validado.
- La cuantización de 8 bits puede degradar la precisión respecto al modelo base; no se aportan comparaciones con el base en benchmarks estándar.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; la ficha no confirma cobertura multilingüe.
- Las cifras de rendimiento y calidad provienen de pruebas internas del autor, no de evaluaciones independientes.
- Licencia Apache 2.0 permite uso comercial, pero al ser una obra derivada conviene conservar los avisos de licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaeonStudio/Qwen4-35B-A3B-oQ8-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
- Blog del autor sobre la puerta de calidad: https://novaeon.studio/blog/qwen4-release-gate/
