# netprojects/DaisyRose-27B-MLX-3bit

## Resumen

DaisyRose-27B-MLX-3bit es una cuantizacion en formato MLX de 3 bits (afin, grupo 64) del modelo RadixArk/DaisyRose-27B, publicada por el usuario netprojects para su ejecucion en Apple Silicon. DaisyRose-27B es la version entrenada con aprendizaje por refuerzo (RL) de Qwen3.8-27B desarrollada por RadixArk: parte de la arquitectura, tokenizador, plantilla de chat, comprension de imagenes y ventana de contexto de 256K del modelo base, y anade un entrenamiento exclusivamente con RL sobre unas 1.200 tareas de agente de horizonte largo, sin SFT ni destilacion.

El modelo es relevante porque ofrece un perfil orientado a agentes y razonamiento (modo thinking activado por defecto, tool calling en formato XML de Qwen, soporte multimodal imagen-texto) en un tamano de 28.489 millones de parametros que cabe en Macs de 24 GB de memoria unificada gracias a esta cuantizacion de 13,8 GB. La build conserva la capa de prediccion multi-token (MTP) del modelo original, cuantizada a 8 bits, que mlx-vlm puede usar como modelo borrador integrado para decodificacion especulativa.

Esta build concreta esta marcada por el autor como superada por DaisyRose-27B-LayerFit-MLX-3bit, que asigna los bits por capa; se mantiene en linea para configuraciones existentes. La ficha se centra en esta variante de 3 bits, cuyos datos de fidelidad frente a bf16 estan publicados en la model card (92,1% de mismo siguiente token, KL de 0,0814, 43/50 en GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia de Qwen3.8-27B) con capa MTP; pesos en MLX |
| Parametros totales | 28.489.216.752 (28,49 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens (heredada de Qwen3.8-27B) |
| Tipos de cuantizacion | 3 bits mayoritario (afin, grupo 64); embedding, capa de salida y v_proj/down_proj sensibles a 4 bits; ~3,91 bits por peso; vision encoder en bfloat16; capa MTP a 8 bits |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 13,8 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx (mlx-lm, mlx-vlm) |
| Modelo base | RadixArk/DaisyRose-27B (revision 293a7a2) |
| Descargas / likes | 166 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.8-27B, un transformer denso de unos 28,5 mil millones de parametros que DaisyRose conserva integra: mismo tokenizador, misma plantilla de chat y misma comprension de imagenes mediante un encoder de vision. Sobre esa base, RadixArk anade una capa de prediccion multi-token (MTP) propia que actua como borrador para decodificacion especulativa; en esta build MLX se mantiene en un fichero separado (model-mtp.safetensors) cuantizada a 8 bits y se activa pasando el mismo repositorio como draft-model con draft-kind mtp en mlx-vlm.

El entrenamiento de DaisyRose-27B consistio exclusivamente en aprendizaje por refuerzo sobre aproximadamente 1.200 tareas de agente de horizonte largo, sin fine-tuning supervisado ni destilacion, segun la model card. El resultado es un modelo que razona antes de responder por defecto (modo thinking) y que acepta el parametro reasoning_effort con valores xhigh (por defecto), medium y low, ademas de enable_thinking=False para respuestas directas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los algoritmos de RL empleados.

La cuantizacion de esta build es mixta: la mayoria de capas lineales usan 3 bits con cuantizacion afin y grupo de 64, mientras que el embedding de tokens, la capa de salida y las capas mas sensibles v_proj y down_proj (las ocho primeras, las ocho ultimas y cada tercera intermedia) se mantienen a 4 bits, con un promedio de 3,91 bits por peso. El encoder de vision permanece en bfloat16.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto y niveles de esfuerzo configurables (xhigh, medium, low).
- Razonamiento matematico y resolucion de problemas verificables (43/50 en GSM8K con thinking desactivado y decodificacion greedy en esta build).
- Generacion y edicion de codigo, con resultados publicados por el autor en DeepSWE v1.1, SWE Bench Pro v2 y Terminal Bench.
- Tool calling y function calling en el formato XML de Qwen, que mlx-lm expone como tool_calls compatibles con OpenAI.
- Uso como agente en tareas de multiples pasos y horizonte largo, el eje del entrenamiento RL del modelo base.
- Comprension de imagenes (pipeline image-text-to-text): lectura de capturas de terminal, pantallas y documentos visuales mediante mlx-vlm.
- Decodificacion especulativa integrada mediante la capa MTP del propio modelo.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Agente de terminal y automatizacion de shell: el modelo esta entrenado sobre tareas de agente de horizonte largo y obtiene 75,5 en Terminal Bench 2.1 frente a 73,0 del base; puede encadenar comandos, interpretar salidas y corregir errores en un bucle multi-paso.
- Reparacion de codigo en produccion: con 94,7 en SWE Bench Pro v2 y 46,2 en DeepSWE v1.1, es adecuado para pipelines que reciben un issue, localizan el fichero afectado y proponen un parche verificable.
- Asistente de desarrollo local en Mac: con 13,8 GB de pesos y un pico de 14,6 GB con prompt de 8K tokens, cabe en Macs de 24 GB y permite trabajar con el modelo en local sin enviar codigo a servicios externos.
- Analisis de capturas y documentacion tecnica: el encoder de vision en bfloat16 permite pasar una imagen de terminal o de interfaz y preguntar por el error mostrado, integrable en herramientas de soporte.
- Atencion al cliente con contexto largo: la ventana de 256K tokens permite mantener conversaciones multi-turno con historiales extensos o documentos de referencia adjuntos sin truncar.
- Automatizacion con tool calling en pipelines: el formato XML de Qwen se traduce a tool_calls de OpenAI en mlx-lm, lo que facilita conectarlo a orquestadores de agentes existentes.
- Evaluacion de razonamiento cientifico: con 90,7 en GPQA Diamond y 34,3 en HLE (solo texto), sirve como componente de razonamiento en flujos de pregunta-respuesta de dominio especializado.

## Benchmarks y rendimiento

Resultados publicados por RadixArk para los pesos originales BF16/FP8, comparando DaisyRose-27B con Qwen3.8-27B:

| Benchmark | DaisyRose-27B | Qwen3.8-27B |
|---|---:|---:|
| Terminal Bench 4.1 | 12,0 | 5,6 |
| Terminal Bench 2.1 | 75,5 | 73,0 |
| DeepSWE v1.1 | 46,2 | 42,2 |
| SWE Bench Pro v2 | 94,7 | 91,3 |
| HLE (solo texto) | 34,3 | 33,9 |
| IFBench | 82,4 | 79,5 |
| GPQA Diamond | 90,7 | 89,2 |

Fidelidad de las builds MLX del mismo autor frente a bf16:

| Build | Tamano | Bits por peso | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Pico de memoria, prompt 8K | Mac recomendado |
|---|---|---:|---:|---:|---:|---:|---|
| 6-bit | 23,1 GB | 6,66 | 98,7% | 0,0014 | 44/50 | 23,4 GB | 36 GB+ |
| 8-bit | 29,9 GB | 8,63 | 99,5% | 0,0004 | 45/50 | 29,7 GB | 48 GB+ |
| 4-bit | 16,3 GB | 4,70 | 95,8% | 0,0207 | 45/50 | 17,1 GB | 32 GB+ |
| 3-bit (esta build) | 13,8 GB | 3,91 | 92,1% | 0,0814 | 43/50 | 14,6 GB | 24 GB+ |
| 2,5-bit | 11,8 GB | 3,65 | 87,6% | 0,2138 | 42/50 | 13,8 GB | 24 GB+ |
| bf16 | 55,6 GB | 16 | referencia | – | – | 53,4 GB | 96 GB+ |

Las pruebas de tool call, codigo, thinking y vision pasan en esta build (pass / 3/3 / 2/2 / pass), mientras que la 2,5-bit solo supera tool call y thinking y queda limitada a texto en vision.

## Requisitos de hardware

- VRAM (memoria unificada) estimada: 14,6 GB de pico con prompt de 8K tokens en mlx-lm (texto); contextos mas largos requieren mas memoria.
- Mac recomendado: 24 GB o superior, el minimo cuyo limite por defecto de memoria GPU sostiene ese pico.
- En Macs de 32 GB se puede subir el limite de memoria GPU temporalmente, por ejemplo con sudo sysctl iogpu.wired_limit_mb=27000, dejando varios GB para macOS y aplicaciones.
- No esta pensado para GPU NVIDIA: el formato es MLX y la libreria de despliegue es mlx-lm / mlx-vlm.
- Opciones de despliegue: mlx_lm.server (API compatible con OpenAI, puertos y parametros de muestreo configurables), mlx-vlm para entradas con imagen, e integracion con LM Studio segun las etiquetas del repositorio.
- Aceleracion: decodificacion especulativa con la capa MTP propia pasando el mismo repositorio como draft-model con draft-kind mtp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / libreria | Licencia | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-MLX-3bit (esta build) | 28,49 mil M | 256K | MLX, 3,91 bits/peso, 13,8 GB | Apache 2.0 | 92,1% mismo token que bf16, KL 0,0814 |
| DaisyRose-27B-MLX-4bit | 28,49 mil M | 256K | MLX, 4,70 bits/peso, 16,3 GB | Apache 2.0 | 95,8% mismo token, KL 0,0207, requiere 32 GB |
| DaisyRose-27B-MLX-6bit | 28,49 mil M | 256K | MLX, 6,66 bits/peso, 23,1 GB | Apache 2.0 | 98,7% mismo token, KL 0,0014, build recomendada por el autor |
| DaisyRose-27B (original) | 28,49 mil M | 256K | BF16/FP8 | Apache 2.0 | Pesos de referencia con los benchmarks de RadixArk |
| Qwen3.8-27B | 28,49 mil M | 256K | No disponible | No disponible | Modelo base sin el entrenamiento RL de RadixArk; resultados inferiores en los benchmarks publicados |

## Limitaciones y advertencias

- Build superada: el propio autor indica que DaisyRose-27B-LayerFit-MLX-3bit es la version mas reciente a este tamano, con bits asignados por capa; esta build se mantiene solo por compatibilidad.
- Perdida de fidelidad medible: 92,1% de mismo siguiente token que bf16 y KL de 0,0814, el valor mas alto entre las builds de 4, 6 y 8 bits; la precision degrada mas que en cuantizaciones superiores.
- GSM8K cae a 43/50 con thinking desactivado y decodificacion greedy, frente a 45/50 en 4 y 8 bits.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como modelo generativo y de razonamiento, requiere verificacion en dominios facticos.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no enumerados en la model card; el comportamiento fuera de los idiomas principales del modelo base no esta garantizado.
- Contexto: aunque la ventana es de 256K tokens, la memoria crece con el contexto y el pico medido de 14,6 GB corresponde a 8K tokens; contextos largos pueden exceder la memoria de un Mac de 24 GB.
- Vision: mlx-vlm desactiva el modo thinking por defecto y hay que pasar --enable-thinking de forma explicita.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las condiciones del modelo base RadixArk/DaisyRose-27B.
- Dependencia de versiones: requiere mlx-lm >= 0.32.2 y mlx-vlm >= 0.7.11 para el uso documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/DaisyRose-27B-MLX-3bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Build sucesora recomendada: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-3bit
- Build 6-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-4bit
- Build 2,5-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/DaisyRose-27B-MLX-bf16
