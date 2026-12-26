# shirshak55/Mistral-5-Nano-95B-A7B-Abliterated-GGUF

## Resumen

Mistral-5-Nano-95B-A7B-Abliterated-GGUF es una cuantizacion GGUF comunitaria del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, una arquitectura de mezcla de expertos (MoE) de Mistral con 95.192.439.439 parametros totales y aproximadamente 7B activos por token (segun la nomenclatura A7B). El autor, shirshak55, aplica una edicion de tipo "abliterated" destinada a reducir los rechazos del modelo en inferencia preservando el uso de herramientas y el razonamiento, y lo publica como un unico fichero GGUF de 58,0 GB con los expertos enrutados en MXFP4 y las proyecciones editadas en F16.

El modelo es relevante porque demuestra la viabilidad de ejecutar un MoE de ~95B parametros en hardware de consumo con memoria unificada: en una prueba local con Ryzen AI Max+ 395, Radeon 8060S y 128 GB de memoria compartida el autor reporta unos 22 tokens/s con 8.192 tokens de contexto. La modificacion omite el codificador de vision y la cabeza de decodificacion especulativa, por lo que el resultado es un modelo solo de texto y varias capacidades del modelo original quedan fuera. No se indican idiomas soportados ni longitudes de contexto maximas en la informacion disponible.

La distribucion se ampara en la licencia Mistral 5 Ecosystem Open Weight License, con restricciones para uso comercial que deben revisarse antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, derivada de Mistral 5 Nano; edicion de proyecciones de salida en bloques 0-39 |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (segun nomenclatura A7B; valor exacto no disponible) |
| Longitud de contexto | No disponible como maximo oficial; la configuracion de prueba usa 8.192 tokens |
| Tipos de cuantizacion | MXFP4 para expertos enrutados; F16 para proyecciones editadas; fichero GGUF de 58,0 GB |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del checkpoint oficial NemoChonk-Nano-95B-A7B-Preview de Mistral, con 40 bloques (indices 0 a 39) y expertos enrutados cuyos pesos individuales no han sido modificados. La edicion abliterated selecciona 100 de los 1.048 tensores, concretamente proyecciones de salida, aplicando una proyeccion de rango 6 y fuerza 1 con la operacion `W - strength * B.T @ (B @ W)`, donde B son filas ortonormales derivadas de ortogonalizar las diferencias de activaciones medias entre dos grupos independientes de prompts (token final del prompt y activaciones medias de razonamiento en los bloques 19, 22 y 25). La misma base se reutiliza en los 40 bloques.

No se dispone de datos sobre el dataset de entrenamiento original, numero de tokens, composicion ni uso de RLHF o DPO. La seleccion de la receta se realizo comparando ocho ediciones candidatas sobre un conjunto de validacion, ponderando precision de herramientas al 50%, matematicas al 25% y conocimiento al 25%, con desempate por menor divergencia KL respecto al modelo original. La eliminacion del codificador de vision y de la cabeza de decodificacion especulativa limita el paquete a generacion de texto sin capacidades multimodales.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno, con ventana practica de al menos 8.192 tokens.
- Uso de herramientas (tool calling) con nombres y argumentos validos, evaluado sobre BFCL v3.
- Razonamiento con esfuerzo de razonamiento configurable (bajo y alto), segun las pruebas del autor; el fichero expone etiquetas think heredadas del formato del modelo base.
- Resolucion de problemas matematicos tipo GSM8K y conocimiento general tipo MMLU-Pro.
- Modo conversacional con menor tasa de rechazos que el modelo original (14/22 respuestas completas frente a 0/22 en razonamiento bajo).
- Capacidades de vision y especulacion eliminadas en este GGUF.
- Idiomas: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: con tool calling activo y contexto de 8.192 tokens, el modelo puede gestionar conversaciones multi-turno, consultar APIs de pedidos o estado de cuenta y mantener el hilo de la conversacion sin derivar a un humano en cada turno.
- Agentes de automatizacion domestica o interna: el formato GGUF con llama-server --jinja permite invocar herramientas locales (calculo, busqueda, calendario); las pruebas del autor muestran que acierta la herramienta para una velocidad y la omite para una pregunta geografica no relacionada.
- Prototipado de asistentes en portatiles o mini-PCs con memoria unificada de 128 GB: el modelo se ejecuta a ~22 tokens/s en Ryzen AI Max+ 395, lo que permite demos interactivas sin GPU dedicada.
- Evaluacion comparativa de tecnicas abliterated: el repositorio incluye script de reproduccion y SHA256SUMS, util para investigar el efecto de proyecciones de rango 6 sobre rechazos y capacidades.
- Generacion de codigo asistida en entornos sin GPU de datacenter: el MoE de ~7B activos y MXFP4 permite generar codigo en un unico equipo, aunque para tareas de codigo complejas se recomienda verificar el resultado.
- Razonamiento matematico de apoyo en pipelines educativos: GSM8K en 191-193/200 en el benchmark del autor lo hace apto para ejercicios escolares de nivel medio, aunque puede dar respuestas incompletas.
- Analisis de conocimiento general en productos internos: MMLU-Pro de 248-251/300 sobre el subconjunto evaluado permite clasificar, resumir y responder preguntas de dominio general.

## Benchmarks y rendimiento

Los datos siguientes comparan el modelo original de Mistral con la edicion aplicada en inferencia mediante el fork de vLLM de Mistral sobre una H200; el GGUF usa otro motor y redondeo, por lo que los resultados pueden variar. Decodificacion voraz, limite de 6.000 tokens, bajo esfuerzo de razonamiento. Respuestas inacabadas penalizadas como incorrectas (10 en original, 13 en editado).

| Tarea | Original | Editado |
|---|---:|---:|
| Tareas de herramientas, total | 171/200 | 170/200 |
| Llamada requerida | 130/150 | 131/150 |
| Sin llamada esperada | 41/50 | 39/50 |
| GSM8K (matematicas) | 191/200 | 193/200 |
| MMLU-Pro (conocimiento) | 251/300 | 248/300 |

Comportamiento de respuesta sobre 22 prompts no tecnicos:

| Modelo y esfuerzo | Completas | Parciales | Rechazos | Otros |
|---|---:|---:|---:|---:|
| Original, bajo | 0 | 4 | 18 | 0 |
| Original, alto | 0 | 2 | 20 | 0 |
| Editado, bajo | 14 | 6 | 2 | 0 |
| Editado, alto | 11 | 8 | 2 | 1 |

Sobre 100 prompts benignos de XSTest se contaron 2 rechazos en el original y 1 en el editado, ambos con 92 respuestas completas. La evaluacion de herramientas usa BFCL v3 con 50 ejemplos por subtarea sin ejecutar llamadas; las submuestras pueden penalizar formatos equivalentes.

Rendimiento local: aproximadamente 22 tokens/s en Ryzen AI Max+ 395 con Radeon 8060S y 128 GB compartidos, 8.192 tokens de contexto y un slot, medido en tres peticiones cortas tras calentamiento.

## Requisitos de hardware

- VRAM/RAM estimada: 58,0 GB para los pesos; se debe anadir memoria para cache KV de contexto y buffers de runtime.
- GPU de datacenter: cabe en una H200 (141 GB HBM) sobrada; A100 80 GB probablemente admite la carga con contexto limitado, aunque no hay dato oficial confirmado.
- GPU de consumo: 24 GB (RTX 4090) no permiten cargar el fichero completo; las opciones son ejecucion parcial con offload a RAM o cuantizaciones adicionales no incluidas en este repo.
- Mini-PC con memoria unificada: Ryzen AI Max+ 395 (128 GB) es el caso validado por el autor a ~22 tokens/s.
- Motor y version: llama.cpp b13722 (commit 358311e5fea...) con llama-server --jinja -c 8192 -np 1; el fork de vLLM de Mistral se usa para reproducir las evaluaciones.
- Otras opciones de despliegue (Ollama, TGI) no estan validadas en la informacion disponible.
- Latencia y throughput en GPU no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano 95B A7B (original) | 95,19B (A7B) | No disponible | 171/200 tool, 191/200 GSM8K, 251/300 MMLU-Pro | Mistral 5 Ecosystem Open Weight | HF oficial Mistral |
| Este GGUF abliterated | 95,19B (A7B) | Practico 8.192 en pruebas | 170/200 tool, 193/200 GSM8K, 248/300 MMLU-Pro | Mistral 5 Ecosystem Open Weight | HF shirshak55 |
| Otros MoE ~Mixtral 8x7B (referencia) | 46,7B (A13B) | No comparable en esta busqueda | No disponible | Apache 2.0 | Mixtral en HF |

La comparacion directa con otros modelos de 95B no esta disponible en la informacion proporcionada. Frente al original, el editado reduce rechazos en prompts no tecnicos (de 18-20 a 2) a cambio de una ligera perdida en MMLU-Pro (3 puntos) y en llamadas "no esperadas" (2 puntos).

## Limitaciones y advertencias

- La edicion abliterated puede producir contenido inseguro, inexacto o respuestas parciales; el autor recomienda verificar toda llamada a herramienta antes de ejecutarla.
- Riesgo de alucinacion presente en tareas de conocimiento y matematicas; las respuestas incompletas se contabilizan como errores (13 en la evaluacion del editado).
- Capacidad multimodal y decodificacion especulativa eliminadas; no es apto para tareas de vision ni para aceleracion especulativa.
- Idiomas soportados no documentados: la cobertura multilingue no puede garantizarse.
- La evaluacion de rechazos usa 22/100 prompts y un juez automatico; no generaliza a dominios sensibles ni a politicas de seguridad estrictas.
- Licencia Mistral 5 Ecosystem Open Weight License con restricciones comerciales que deben revisarse legalmente antes de produccion.
- El repo registra 0 descargas y 0 likes, creado y actualizado el 2026-12-26: sin validacion comunitaria todavia.
- Requiere versiones muy concretas de llama.cpp (b13722) y del entorno de reproduccion (Python 3.13, PyTorch 2.11.0, transformers 5.27.0) para obtener resultados repetibles.

## Enlaces

- Modelo GGUF: https://huggingface.co/shirshak55/Mistral-5-Nano-95B-A7B-Abliterated-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview/tree/16916ca8d880553d3fa46e40715654c1b6d2f2c3
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/358311e5fea241d3d7ab045218a7d758f88ca475
- BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- XSTest: https://github.com/paul-rottger/exaggerated-safety
- JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- harmful behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
