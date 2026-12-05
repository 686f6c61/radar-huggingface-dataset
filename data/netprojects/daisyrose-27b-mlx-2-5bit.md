# netprojects/DaisyRose-27B-MLX-2.5bit

## Resumen

DaisyRose-27B-MLX-2.5bit es una cuantizacion de 2,5 bits (3,65 bits por peso de media) del modelo RadixArk/DaisyRose-27B, publicada por netprojects para su ejecucion en Apple Silicon mediante el framework MLX. El modelo base es una version de Qwen3.8-27B afinada exclusivamente con aprendizaje por refuerzo (sin SFT ni destilacion) sobre unas 1.200 tareas de agente de horizonte largo, conservando la arquitectura, el tokenizador, la plantilla de chat y la ventana de contexto de 256K del modelo original. Esta build concreta elimina el codificador de vision y es, por tanto, solo texto.

La relevancia de esta publicacion es practica: comprime un modelo de 27.745.371.136 parametros en un repositorio de 11,8 GB, lo que permite ejecutarlo en Macs de 24 GB de memoria unificada, un umbral inalcanzable para las versiones de 4, 6 u 8 bits. El precio de esa compresion es una fidelidad reducida: segun las mediciones del propio autor, solo el 87,6% de los siguientes tokens coinciden con la version bf16 y la divergencia KL frente a bf16 es de 0,2138, muy superior a la de las builds de 4 bits (0,0207) o 6 bits (0,0014).

El autor advierte de que esta build ha sido sustituida por DaisyRose-27B-LayerFit-MLX-2.5bit, que asigna los bits por capa con su metodo LayerFit, aunque mantiene esta version en linea para instalaciones existentes. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion completa y linear attention (Gated DeltaNet), derivada de Qwen3.8-27B; incluye capa MTP (multi-token prediction) |
| Parametros totales | 27.745.371.136 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens (heredada del modelo base) |
| Tipos de cuantizacion | MLX affine con grupo 64: gate y up del MLP a 2 bits, down del MLP a 3 bits, proyecciones de atencion y Gated DeltaNet a 4 bits, embedding y capa de salida a 4 bits; ~3,65 bits por peso de media; capa MTP a 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), mas model-mtp.safetensors para la capa MTP |
| Tamano del repositorio | 11,8 GB |
| Biblioteca de inferencia | mlx-lm (>= 0.32.2), mlx-vlm (para MTP) |
| Modalidad | Solo texto (codificador de vision eliminado) |

## Arquitectura y entrenamiento

El modelo base DaisyRose-27B es una variante de Qwen3.8-27B entrenada por RadixArk unicamente con aprendizaje por refuerzo, sin supervisado ni destilacion, sobre aproximadamente 1.200 tareas de agente de horizonte largo. Conserva la arquitectura del modelo Qwen subyacente, que combina capas de atencion completa con capas de linear attention del tipo Gated DeltaNet, ademas de una capa de multi-token prediction (MTP) que aqui se conserva cuantizada a 4 bits en `model-mtp.safetensors`. El modelo piensa antes de responder por defecto, con niveles de esfuerzo de razonamiento configurables (`xhigh` por defecto, `medium`, `low`) y la posibilidad de desactivar el modo pensamiento.

Esta build concreta no reentrena nada: es una conversion de los pesos originales (revision `293a7a2a`) realizada con mlx-vlm y cuantizada con esquema affine de grupo 64, con asignacion de bits no uniforme por tipo de proyeccion. La innovacion tecnica destacable es la decodificacion especulativa integrada: la capa MTP actua como modelo borrador nativo cuando se pasa el mismo repositorio como `--draft-model` con `--draft-kind mtp`, y cada token propuesto se verifica contra el modelo completo. Con decodificacion greedy el texto coincide con la decodificacion plana salvo en empates cercanos, donde la verificacion por lotes puede redondear al otro lado.

## Capacidades

- Generacion de texto y razonamiento con modo pensamiento activado por defecto; el contenido de razonamiento se devuelve antes de la etiqueta de cierre think.
- Control del esfuerzo de razonamiento mediante `reasoning_effort` (`xhigh`, `medium`, `low`) y respuesta directa con `enable_thinking=False`.
- Tool calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que el servidor de mlx-lm expone como `tool_calls` compatibles con la API de OpenAI.
- Capacidades de agente y razonamiento multi-paso, reforzadas en el entrenamiento RL del modelo base sobre tareas de horizonte largo.
- Generacion de codigo y resolucion de problemas de ingenieria de software, con resultados publicados en Terminal Bench, DeepSWE y SWE Bench Pro.
- Matematicas y razonamiento cientifico (GPQA Diamond, GSM8K en las pruebas del cuantizador).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no disponible en esta build (codificador eliminado); si existe en el modelo base.
- En esta build de 2,5 bits, las pruebas del autor dan 2/3 en tool call y 3/3 en codificacion, frente a 3/3 en tool call de las builds de 3, 4, 6 y 8 bits.

## Casos de uso

- Agentes de terminal en local: el modelo base sube de 5,6 a 12,0 en Terminal Bench 4.1 frente a Qwen3.8-27B, por lo que esta build permite probar flujos de agente de linea de comandos en un Mac de 24 GB, aceptando la perdida de fidelidad de la cuantizacion.
- Automatizacion de tareas de ingenieria de software: con 46,2 en DeepSWE v1.1 y 94,7 en SWE Bench Pro v2 en los pesos originales, sirve para generar parches y resolver issues en pipelines locales donde no se quiere enviar codigo a la nube; conviene validar la salida porque la cuantizacion degrada el tool calling (2/3).
- Asistente de codigo en el IDE mediante servidor local: `mlx_lm.server` expone una API compatible con OpenAI en el puerto 8000, integrable en plugins de editor o en LM Studio, con temperatura 1.0, top_p 0.95 y top_k 20 como muestreo recomendado en modo pensamiento.
- Razonamiento matematico y cientifico asistido: 42/50 en GSM8K con pensamiento desactivado y decodificacion greedy en esta build, adecuado para comprobaciones rapidas y ejercicios, no para calculo critico sin verificacion.
- Procesamiento de documentos largos en local: la ventana de 256K tokens permite resumir o consultar expedientes extensos, aunque con prompts de 8K tokens el pico de memoria medido es de 13,8 GB y contextos mas largos elevan el requisito por encima de los 24 GB recomendados.
- Prototipado y evaluacion de agentes en Apple Silicon: la capa MTP como borrador nativo acelera la decodificacion y permite iterar sobre prompts y plantillas de herramientas sin coste de API.
- Despliegue en estaciones de trabajo con memoria limitada: al ocupar 11,8 GB en disco y unos 13,8 GB de pico con 8K de prompt, encaja en Macs de 24 GB alli donde las builds de 4 bits o superiores no caben.

## Benchmarks y rendimiento

Resultados publicados por RadixArk para los pesos originales BF16/FP8 (no de esta cuantizacion):

| Benchmark | DaisyRose-27B | Qwen3.8-27B |
|---|---:|---:|
| Terminal Bench 4.1 | 12,0 | 5,6 |
| Terminal Bench 2.1 | 75,5 | 73,0 |
| DeepSWE v1.1 | 46,2 | 42,2 |
| SWE Bench Pro v2 | 94,7 | 91,3 |
| HLE (solo texto) | 34,3 | 33,9 |
| IFBench | 82,4 | 79,5 |
| GPQA Diamond | 90,7 | 89,2 |

Metricas de fidelidad de las builds MLX de netprojects, medidas por el autor:

| Build | Tamano | Bits/peso | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Pico de memoria, prompt de 8K |
|---|---|---:|---:|---:|---:|---:|
| 8-bit | 29,9 GB | 8,63 | 99,5% | 0,0004 | 45/50 | 29,7 GB |
| 6-bit | 23,1 GB | 6,66 | 98,7% | 0,0014 | 44/50 | 23,4 GB |
| 4-bit | 16,3 GB | 4,70 | 95,8% | 0,0207 | 45/50 | 17,1 GB |
| 3-bit | 13,8 GB | 3,91 | 92,1% | 0,0814 | 43/50 | 14,6 GB |
| 2.5-bit (esta) | 11,8 GB | 3,65 | 87,6% | 0,2138 | 42/50 | 13,8 GB |
| bf16 | 55,6 GB | 16 | referencia | – | – | 53,4 GB |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 13,8 GB de pico con prompt de 8K tokens en mlx-lm (solo texto); contextos mas largos requieren mas memoria.
- Mac recomendado por el autor: 24 GB o superior, el minimo cuyo limite por defecto de memoria GPU (dos tercios de la RAM hasta 36 GB, tres cuartos por encima) cubre ese pico.
- En Macs de 32 GB se puede subir el limite hasta la proximidad del siguiente tamano con `sudo sysctl iogpu.wired_limit_mb=27000`, dejando varios GB para macOS y el resto de aplicaciones.
- No esta pensado para GPU NVIDIA: es una build MLX para Apple Silicon; no se dispone de requisitos para A100, H100 o RTX 4090 en la informacion proporcionada.
- Despliegue: `mlx_lm.server` (API compatible con OpenAI), `mlx_lm.generate` en Python, mlx-vlm para decodificacion especulativa con MTP y LM Studio.
- Latencia y throughput: no disponibles como cifras absolutas; el autor solo indica que la capa MTP acelera la decodificacion actuando como borrador verificado por el modelo completo.
- Mediciones realizadas en un MacBook Pro M5 Max de 128 GB con mlx 0.32.4, mlx-lm 0.32.2 y mlx-vlm 0.7.11.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Notas |
|---|---|---:|---|---|---|
| DaisyRose-27B-MLX-2.5bit (esta) | 27,7B | 256K | MLX safetensors, 11,8 GB | Apache 2.0 | Solo texto; 87,6% de coincidencia con bf16; tool call 2/3 |
| DaisyRose-27B-MLX-3bit | 27,7B | 256K | MLX safetensors, 13,8 GB | Apache 2.0 | 92,1% de coincidencia con bf16; tool call 3/3; requiere 24 GB |
| DaisyRose-27B-MLX-4bit | 27,7B | 256K | MLX safetensors, 16,3 GB | Apache 2.0 | 95,8% de coincidencia; tool call 3/3; requiere 32 GB |
| DaisyRose-27B-MLX-6bit | 27,7B | 256K | MLX safetensors, 23,1 GB | Apache 2.0 | 98,7% de coincidencia; build recomendada por el autor; requiere 36 GB |
| Qwen3.8-27B | 27B | 256K | No disponible | No disponible | Modelo base sin el RL de RadixArk; cifras inferiores en todos los benchmarks publicados |

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits degrada la fidelidad de forma notable: 87,6% de coincidencia del siguiente token con bf16 y KL de 0,2138, un orden de magnitud peor que la build de 4 bits.
- El tool calling baja a 2/3 en las pruebas del autor, frente a 3/3 en las builds de 3 bits o superiores; no es la opcion adecuada para agentes en produccion que dependan de llamadas a herramientas.
- Es una build solo texto: no procesa imagenes aunque el modelo base si tenga comprension de imagenes.
- El autor la marca como sustituida por DaisyRose-27B-LayerFit-MLX-2.5bit, con asignacion de bits por capa; las nuevas instalaciones deberian evaluar esa version.
- Solo funciona en Apple Silicon con MLX; no hay pesos GGUF ni soporte para CUDA en este repositorio.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion agresiva; el modo pensamiento por defecto consume muchos tokens y requiere dejar espacio en `max_tokens`.
- Con decodificacion especulativa MTP y decodificacion greedy, las respuestas largas pueden divergir ligeramente del texto de la decodificacion plana por redondeos en empates cercanos.
- Idiomas soportados no documentados en esta build; conviene validar el comportamiento en castellano antes de usarla en produccion.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion correspondiente.
- El pico de memoria de 13,8 GB corresponde a un prompt de 8K; contextos cercanos a los 256K tokens excederan ampliamente la memoria de un Mac de 24 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/DaisyRose-27B-MLX-2.5bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Build sustituta LayerFit 2.5-bit: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-2.5bit
- Build 3-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/DaisyRose-27B-MLX-bf16
