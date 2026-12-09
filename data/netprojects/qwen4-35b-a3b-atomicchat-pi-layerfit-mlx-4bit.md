# netprojects/Qwen4-35B-A3B-AtomicChat-Pi-LayerFit-MLX-4bit

## Resumen

Qwen4-35B-A3B-AtomicChat-Pi-LayerFit-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B con el adaptador Pi-LoRA de AtomicChat fusionado. Lo publica el usuario netprojects y deriva del checkpoint base AtomicChat/Qwen4-35B-A3B-Pi-LoRA, que a su vez se construye sobre el Qwen4-35B-A3B oficial de Qwen. El pipeline declarado es image-text-to-text, de modo que el modelo esta pensado para tareas multimodales de imagen y texto, ademas de generacion conversacional.

La relevancia de esta ficha esta en el empaquetado: el autor fusiona los dos objetivos de atencion BF16 del adaptador Pi-LoRA (que segun la model card eran identicos byte a byte entre el checkpoint fuente y el Qwen4 actualizado con MTP) antes de cuantizar, reutiliza la asignacion estandar de LayerFit e incorpora pesos MTP nativos en BF16 junto con una tabla de lookup n-gram de 4 bits con grupo 32. El resultado son 35,15 GB de pesos y 56.823.261.843 parametros totales en safetensors, con licencia Apache 2.0.

El modelo esta orientado a ejecucion local en Mac con el stack MLX y el runner oMLX 0.8.5 compatible con Qwen4. No es una validacion de rendimiento ni de calidad de codigo: la propia model card aclara que la prueba offline cubrio texto, una imagen sintetica y una llamada de herramienta estructurada con continuacion de resultado, sin validacion de decodificacion especulativa (la especulacion viene desactivada en el runner).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con atencion multimodal y pesos MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (grupo 32, lookup n-gram); pesos MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 35,2 GB de repo; 35,15 GB de pesos |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) etiquetado como `qwen4_moe`, con soporte multimodal image-text-to-text y pesos MTP (multi-token prediction) nativos en BF16. El proceso de construccion parte del checkpoint Qwen4-35B-A3B actualizado con MTP y del adaptador AtomicChat Pi step 070, fusionado a la escala externa 1 del publicador. Los dos objetivos de atencion BF16 del adaptador eran identicos byte a byte entre el checkpoint fuente fijado y el Qwen4 actualizado, por lo que la fusion se realizo antes de la cuantizacion y el export reutiliza la asignacion estandar de LayerFit.

La innovacion tecnica del paquete es doble: por un lado, la cuantizacion 4-bit con grupo 32 y una tabla de lookup n-gram con memoria mapeada en disco, que reduce el coste de memoria en Apple Silicon; por otro, la inclusion de los pesos MTP actualizados, aunque la decodificacion especulativa esta desactivada en el runner incluido. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text); la model card menciona una prueba con una imagen sintetica.
- Llamada de herramientas estructurada (tool calling) con continuacion de resultado, verificada en la prueba offline del autor.
- Razonamiento multi-paso y uso como agente, segun el tag `harness-adapter`.
- Pesos MTP incluidos para prediccion multi-token, aunque la especulacion esta desactivada en el runner.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno en un equipo Apple Silicon con el stack MLX, sin depender de la nube, gracias al formato de pesos optimizado para memoria unificada.
- Automatizacion de tareas con herramientas: la llamada de herramienta estructurada verificada permite integrar el modelo en flujos de agente que consultan APIs o ejecutan acciones y continuan con el resultado.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite enviar imagenes junto con instrucciones y obtener respuestas en lenguaje natural, util para catalogacion o extraccion de informacion visual.
- Prototipado de pipelines multimodales en investigacion: al ser una cuantizacion 4-bit con licencia Apache 2.0, sirve para experimentar con modelos MoE multimodales en hardware de consumo sin infraestructura de GPU dedicada.
- Evaluacion de adaptadores LoRA fusionados: el paquete documenta el proceso de fusion de los objetivos de atencion antes de cuantizar, lo que lo convierte en referencia para reproducir el flujo LayerFit en otros adaptadores.
- Despliegue de bajo coste en estaciones de trabajo Mac: los 35,15 GB de pesos en 4 bits permiten ejecutar un modelo de 56.800 millones de parametros totales en equipos con memoria unificada amplia, con lookup n-gram mapeado en disco para aliviar la RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la prueba offline no constituye una validacion de mejora en rendimiento de codigo ni de decodificacion especulativa.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 35,15 GB en 4 bits; se necesita memoria unificada suficiente para pesos, cache KV y overhead del runtime (orientativo: 48 GB o mas en Apple Silicon).
- GPU recomendadas: Apple Silicon con memoria unificada amplia (series M2/M3/M4 Pro, Max o Ultra). No es un formato para GPU NVIDIA; el stack es MLX.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta con memoria unificada suficiente; no en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: MLX con oMLX 0.8.5 y el runner `run_qwen4.py` incluido; llama.cpp, vLLM, Ollama y TGI no estan soportados de forma nativa para este formato MLX.
- Latencia y throughput: no disponibles; la decodificacion especulativa esta desactivada en el runner incluido.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AtomicChat-Pi-LayerFit-MLX-4bit (este) | 56.823.261.843 | no disponible | safetensors MLX 4-bit | Apache 2.0 | Hugging Face, 0 descargas |
| AtomicChat/Qwen4-35B-A3B-Pi-LoRA (base) | no disponible | no disponible | LoRA sobre Qwen4 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo original) | no disponible | no disponible | safetensors BF16 | no disponible | Hugging Face |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit (variante sin Pi) | no disponible | no disponible | safetensors MLX 4-bit | no disponible | Hugging Face |

Los datos de parametros, contexto y rendimiento de las alternativas no estan disponibles en la informacion proporcionada; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card advierte que la prueba realizada no es un test del cliente Pi, ni una prueba de mejora de rendimiento en codigo, ni una validacion de decodificacion especulativa.
- La decodificacion especulativa esta desactivada en el runner incluido, pese a incluir pesos MTP.
- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no es portable a otros runtimes sin reconversion.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion ni evaluaciones de seguridad.
- No se dispone de informacion sobre idiomas soportados ni longitud de contexto, lo que limita la planificacion de despliegues en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-09; no hay evidencia de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y del adaptador deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-AtomicChat-Pi-LayerFit-MLX-4bit
- Adaptador base Pi-LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
- Checkpoint Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante LayerFit MLX 4-bit sin Pi: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Revision fijada del adaptador Pi step 070: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA/tree/ae51b31112e4eb683e09bea57301e7ea4116f939
- Revision del checkpoint Qwen4 con MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
