# SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw

## Resumen

Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw es un checkpoint cuantizado en formato EXL3 a 4,17 bits por peso (bpw) de un modelo Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, derivado de Qwen4-35B-A3B. Lo publica SharkQuant, un autor centrado en cuantizacion de precisión reducida y despliegue en hardware Intel Arc, y se distribuye bajo licencia Apache 2.0. El repo ocupa 21,3 GB e incluye tres ficheros safetensors indexados, tokenizer, configuracion y metadatos de cuantizacion.

La relevancia del modelo es operativa mas que de calidad bruta: su objetivo declarado es maximizar tareas resueltas por minuto y minimizar la energia consumida por respuesta en una unica GPU Intel Arc Pro B70, a costa de una ligera perdida de exactitud frente al checkpoint original. La model card reporta 1.154 aciertos estrictos sobre 1.400 tareas sinteticas (82,43 % de exactitud) frente a 1.167 (83,36 %) del Swift EXL3 original, con 81,70 respuestas correctas por minuto y 173,78 julios por acierto frente a 74,87 y 189,44 respectivamente.

Es un lanzamiento experimental y de nicho: requiere xe-serve 0.16.0 con kernels personalizados, no es compatible con la carga estandar de Transformers y depende de ficheros externos (tabla PLE INT8, vision y un modelo draft Glimpse) que suman unos 22,5 GB adicionales. No esta pensado para un despliegue generico en vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con proyecciones GatedDeltaNet (GDN) en 30 capas; detalles completos de capas y dimensiones no disponibles |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 524.288 tokens de contexto compartido en la configuracion de evaluacion (8 slots); contexto nativo de entrenamiento no disponible |
| Tipos de cuantizacion | EXL3 a 4,17 bpw (unico perfil publicado en este repo); KV cache INT8 en la configuracion de referencia |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tres ficheros indexados) con metadatos de cuantizacion EXL3; no compatible con carga estandar de Transformers |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B parametros totales con 3B activos por token, lo que explica su perfil de eficiencia: el coste de inferencia se aproxima al de un modelo denso de ~3B mientras la capacidad representacional corresponde a 35B. Sobre la arquitectura base Qwen4-35B-A3B se aplican proyecciones GatedDeltaNet (GDN), un mecanismo de atencion lineal/estado que reduce el coste cuadratico de la atencion clasica y facilita ventanas de contexto muy largas. El checkpoint EXL3 a 4,17 bpw comprime los pesos con la libreria EXL3 de ExLlama, orientada a GPUs con soporte de kernels especificos.

El origen de los pesos es ukisai/Swift-Qwen4-35B-A3B, y la model card describe un blend con contribuciones iguales de Fable, DeepSeek, GLM y Kimi, comprimido a rango 64 con fuerza global 1,50, afectando a 90 proyecciones GDN repartidas en 30 capas. Las actualizaciones de GatedDeltaNet estan horneadas en los pesos, de modo que no hace falta descargar el Swift original, reconstruir ni aplicar un LoRA en tiempo de ejecucion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El modelo base SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16 es el punto de partida en precision completa.

## Capacidades

- Generacion de texto y razonamiento en modo de bajo esfuerzo (la evaluacion se realizo con low reasoning effort, temperatura 0 y limite de 512 tokens).
- Codigo y depuracion multi-fichero: la evaluacion cubre dominios de coding y multi-file debugging.
- Matematicas y ciencia: dominios evaluados explicitamente en el conjunto sintetico de 1.400 tareas.
- Finanzas cuantitativas y planificacion: dominios incluidos en la evaluacion del autor.
- Uso exacto de herramientas (exact tool use): el modelo se evalua en tool calling estricto.
- Capacidades de vision: el launcher requiere un fichero externo qwen4_vision.safetensors, por lo que se asume soporte multimodal, aunque el alcance exacto no esta documentado.
- Decodificacion especulativa: el runtime usa Glimpse v1 como modelo draft con hasta siete tokens adaptativos.
- Contexto largo: 524.288 tokens compartidos en ocho slots en la configuracion medida.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia de bajo coste en Intel Arc: el modelo esta optimizado para una unica Arc Pro B70 con xe-serve, lo que permite desplegar un MoE de 35B en una GPU de gama profesional-consumo con consumo energetico medido por respuesta. Es adecuado cuando el objetivo es rendimiento por vatio y no exactitud maxima.
- Automatizacion de agentes con tool calling: el modelo se evalua en uso exacto de herramientas y soporta contexto de 524.288 tokens, lo que permite mantener historiales largos de llamadas a funciones y resultados intermedios en un mismo slot.
- Asistencia de codigo en pipelines internos: con 3B parametros activos y decodificacion especulativa via Glimpse, puede servir como generador de parches y completados en entornos donde no se dispone de GPUs NVIDIA; la evaluacion incluye coding y multi-file debugging.
- Procesamiento de documentos extensos: la ventana de 524.288 tokens compartida entre ocho slots permite analizar expedientes, contratos o repositorios completos sin troceado agresivo, a coste reducido por token activo.
- Analisis cuantitativo y planificacion: los dominios de finanzas cuantitativas y planificacion de la evaluacion sugieren uso en generacion de informes estructurados y descomposicion de tareas, siempre con validacion humana por la perdida de exactitud frente al original.
- Entornos de investigacion sobre cuantizacion: el repo es util como referencia reproducible de EXL3 a 4,17 bpw con verificador de hashes y 108 dependencias fijadas, para estudiar el compromiso entre bits por peso, exactitud y energia.
- Servicio local con vision: si se descarga el fichero de vision externo, el modelo puede atender consultas sobre imagenes en un servidor loopback local, util en prototipos de inspeccion visual sin salida a la nube.

## Benchmarks y rendimiento

Evaluacion del autor en una unica Intel Arc Pro B70, 1.400 tareas sinteticas (200 por dominio en siete dominios), temperatura 0, semilla 472, limite de 512 tokens, KV INT8, prefills de 4.096, Glimpse adaptativo hasta siete tokens, ocho slots y 524.288 tokens de contexto compartido:

| Checkpoint | Aciertos estrictos / 1.400 | Exactitud | Aciertos por minuto | Julios por acierto |
|---|---:|---:|---:|---:|
| Original Swift EXL3 | 1.167 | 83,36 % | 74,87 | 189,44 |
| Fusion v1.0 (este modelo) | 1.154 | 82,43 % | 81,70 | 173,78 |
| Fusion v1.1-rc1 | 1.165 | 83,21 % | 80,23 | 177,10 |

La diferencia de exactitud de v1.0 frente al Swift original tiene un limite inferior del intervalo de confianza al 95 % de −2,50 puntos porcentuales; la paridad de calidad no esta demostrada. Frente a v1.1-rc1, la diferencia es de +0,79 puntos (−0,64 a +2,29) y de −0,14 frente a Swift (−1,64 a +1,43). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint EXL3 ocupa 20,28 GB; con KV cache INT8 y contexto compartido de 524.288 tokens la huella crece de forma apreciable, por lo que se recomienda una GPU con al menos 24-32 GB.
- GPU recomendadas: Intel Arc Pro B70 es la unica plataforma validada por el autor. No hay soporte documentado para NVIDIA (A100, H100, RTX 4090) ni AMD.
- Cabe en GPU de consumo: si, en el sentido de que Arc Pro B70 es una tarjeta de gama profesional; no hay confirmacion para Arc de consumo ni para RTX 4090.
- Opciones de despliegue: exclusivamente xe-serve 0.16.0 con kernels personalizados, parche de motor y commit fijado del upstream; la carga con Transformers no esta soportada. vLLM, llama.cpp, Ollama y TGI no son compatibles.
- Almacenamiento: al menos 21 GB para el checkpoint mas unos 22,5 GB de ficheros externos (PLE INT8, vision y draft Glimpse), con el directorio de assets en NVMe.
- Dependencias: Python 3.11+, Bash, CPUs 0-11 y 108 dependencias de runtime verificadas por hash.
- Latencia y throughput: 81,70 respuestas correctas por minuto y 173,78 julios por acierto en la configuracion de evaluacion; no se publican latencias por peticion ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fusion v1.0 (este modelo) | 35B totales / 3B activos | 524.288 (8 slots) | 82,43 % | Apache 2.0 | Hugging Face, experimental |
| Original Swift EXL3 | 35B totales / 3B activos | 524.288 (8 slots) | 83,36 % | Apache 2.0 | Hugging Face |
| Fusion v1.1-rc1 | 35B totales / 3B activos | 524.288 (8 slots) | 83,21 % | Apache 2.0 | Hugging Face, release candidata |
| Mako-Speed-Qwen4-35B-A3B-BF16 | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face, modelo base |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de exactitud verificada: 13 respuestas correctas menos que el Swift original sobre 1.400 tareas, con limite inferior del intervalo al 95 % de −2,50 puntos; la paridad de calidad no esta demostrada.
- Estado experimental: el autor etiqueta el release como experimental y v1.1-rc1 no cumplio los criterios prespecificados de mejora de eficiencia o calidad.
- Compatibilidad muy restringida: solo funciona con xe-serve 0.16.0, kernels personalizados y hashes exactos; compilaciones independientes pueden diferir y la carga estandar de Transformers falla.
- Dependencia de ficheros externos: la tabla PLE INT8 es obligatoria y vision y Glimpse son necesarios para el launcher incluido; sin ellos el perfil no arranca.
- Resultados ligados a una plataforma concreta: las cifras de energia y throughput se midieron en una unica Arc Pro B70 con prefijos de host deshabilitados; pueden variar en otros workloads o hardware.
- Riesgo de alucinacion: no se han publicado evaluaciones de calibracion ni de tasas de alucinacion; el modo de bajo esfuerzo de razonamiento y el limite de 512 tokens de la evaluacion sugieren menor profundidad en tareas complejas.
- Idiomas: no hay informacion sobre cobertura multilingue, por lo que no debe asumirse un rendimiento solido fuera del ingles.
- Sesgos: no se documentan analisis de sesgo ni de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero las licencias de los ficheros externos (PLE, vision, Glimpse) se rigen por sus propios terminos y deben revisarse por separado.
- Sin soporte de la comunidad: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw
- Modelo base BF16: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16
- Checkpoint v1.1-rc1: https://huggingface.co/SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.1-rc1
- Checkpoint v1.0 experimental (referenciado en la model card): https://huggingface.co/SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.0-Experimental
- Revision delta anterior: https://huggingface.co/SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.0-Experimental/tree/dea1093ee00da7a27438239c5c55c4dfe8e9cc47
- Modelo de origen Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Tabla PLE INT8: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE/tree/7bccf9854a0c670cd7e57d70567c0c19d7538c52
- Vision Swift: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-XeBit4.9/tree/8718441be0bdf303c1a4483ae7f6de93db93c7a1
- Glimpse v1 (draft): https://huggingface.co/SergiioB/Glimpse-Qwen4-35B-A3B/tree/8b259dd604d7c5141ac29b0c4c860921f85565d6
- Motor xe-serve (commit fijado): https://github.com/SergiioB/xe-serve/tree/18ebd6bddff8d14ebc0518e3a2fffd5a452e03f4
