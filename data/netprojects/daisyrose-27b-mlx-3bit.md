# netprojects/DaisyRose-27B-MLX-3bit

## Resumen

DaisyRose-27B-MLX-3bit es una cuantizacion en formato MLX de 3 bits del modelo RadixArk/DaisyRose-27B, publicada por el usuario netprojects para su ejecucion en Apple Silicon. DaisyRose-27B es la variante entrenada con aprendizaje por refuerzo de Qwen3.8-27B: conserva la arquitectura, el tokenizador, la plantilla de chat, la comprension de imagenes y el contexto de 256K del modelo base, y anade un modo de razonamiento activado por defecto (etiquetas think). Esta build concreta reduce el peso a 13,8 GB mediante cuantizacion afin de grupo 64 con 3 bits en la mayoria de capas lineales y 4 bits en las capas mas sensibles (embedding, capa de salida, v_proj/down_proj de las primeras y ultimas ocho capas y cada tercera capa intermedia), con el codificador de vision en bfloat16.

El modelo resuelve el problema de ejecutar un modelo de 27B con capacidades de agente, razonamiento y vision en Macs de 24 GB o mas de memoria unificada, algo inviable con los pesos originales en BF16/FP8. Es relevante porque incluye la capa de prediccion multi-token (MTP) propia de DaisyRose, cuantizada a 8 bits, que actua como modelo borrador para decodificacion especulativa, y porque el autor publica una comparativa de fidelidad frente a bf16 con metricas de coincidencia de siguiente token y KL.

Nota importante: el propio autor indica que esta build ha sido superada por DaisyRose-27B-LayerFit-MLX-3bit (13,1 GB, mas fiel al original), aunque esta se mantiene online para configuraciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B), multimodal image-text-to-text, con capa MTP |
| Parametros totales | 27B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K (heredada del modelo base) |
| Tipos de cuantizacion | MLX 3-bit afin, grupo 64 (aprox. 3,91 bits por peso); embedding, capa de salida y v_proj/down_proj sensibles en 4-bit; codificador de vision en bfloat16; capa MTP en 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 13,8 GB; incluye model-mtp.safetensors |

## Arquitectura y entrenamiento

El modelo base DaisyRose-27B parte de Qwen3.8-27B y se entrena exclusivamente con aprendizaje por refuerzo (sin fine-tuning supervisado ni destilacion) sobre aproximadamente 1.200 tareas de agente de horizonte largo. Mantiene la arquitectura del transformer Qwen3.8-27B, su tokenizador, su plantilla de chat y su capacidad de comprension de imagenes, y razona antes de responder por defecto. La plantilla de chat acepta el parametro reasoning_effort (xhigh por defecto, medium, low) y enable_thinking=False para responder de forma directa.

Esta conversion MLX aplica cuantizacion afin de grupo 64 con 3 bits a la mayoria de capas lineales, elevando a 4 bits las capas mas sensibles para limitar la degradacion (embedding de tokens, capa de salida y proyecciones v_proj/down_proj de las primeras y ultimas ocho capas y de cada tercera capa intermedia), lo que da una media de unos 3,91 bits por peso. El codificador de vision permanece en bfloat16 y la capa MTP se cuantiza a 8 bits. Segun las mediciones del autor, esta build reproduce el mismo siguiente token que bf16 en el 92,1% de los casos, con una divergencia KL de 0,0814 y 43/50 aciertos en GSM8K (50 preguntas, modo thinking desactivado y decodificacion greedy).

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (etiquetas think), configurable mediante reasoning_effort (xhigh, medium, low) o desactivable con enable_thinking=False.
- Comprension de imagenes (pipeline image-text-to-text) mediante mlx-vlm, con el codificador de vision en bfloat16.
- Soporte de tool calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que el servidor de mlx-lm expone como tool_calls compatibles con la API de OpenAI.
- Capacidades de agente y razonamiento multi-paso, entrenado sobre tareas de agente de horizonte largo.
- Decodificacion especulativa mediante la capa MTP incluida (draft-model con --draft-kind mtp en mlx-vlm).
- Capacidades multilingues: no disponible (no se detallan idiomas en la informacion).
- Integracion con LM Studio, mlx-lm y mlx-vlm.

## Casos de uso

- Agentes de terminal y automatizacion de shell en Mac: el modelo obtiene 12,0 en Terminal Bench 4.1 y 75,5 en Terminal Bench 2.1 segun el autor, lo que lo hace adecuado para tareas de ejecucion de comandos y resolucion de problemas en entornos de terminal locales.
- Asistencia de programacion y resolucion de incidencias: con 46,2 en DeepSWE v1.1 y 94,7 en SWE Bench Pro v2, puede integrarse en flujos de trabajo de correccion de bugs y generacion de parches ejecutados localmente en Apple Silicon.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto de hasta 256K tokens, util para historiales largos o documentacion extensa adjunta.
- Analisis de capturas y documentos visuales: al aceptar imagenes, puede interpretar capturas de terminal, errores de compilacion o diagramas y responder preguntas sobre ellos mediante mlx-vlm.
- Razonamiento cientifico y matematico asistido: con 90,7 en GPQA Diamond y 43/50 en GSM8K en esta cuantizacion, sirve para resolucion de problemas tecnicos de dominio y calculos con pasos intermedios.
- Agentes con llamadas a herramientas en local: el soporte de tool calling en formato Qwen y la exposicion como tool_calls de OpenAI permiten conectar el modelo a APIs y funciones externas desde un servidor mlx-lm en una Mac.
- Prototipado y evaluacion offline en portatiles: al caber en Macs de 24 GB, permite probar flujos de agente y vision sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados por RadixArk para el modelo original (BF16/FP8), no para esta cuantizacion:

| Benchmark | DaisyRose-27B | Qwen3.8-27B |
|---|---:|---:|
| Terminal Bench 4.1 | 12,0 | 5,6 |
| Terminal Bench 2.1 | 75,5 | 73,0 |
| DeepSWE v1.1 | 46,2 | 42,2 |
| SWE Bench Pro v2 | 94,7 | 91,3 |
| HLE (solo texto) | 34,3 | 33,9 |
| IFBench | 82,4 | 79,5 |
| GPQA Diamond | 90,7 | 89,2 |

Metricas de fidelidad de esta build frente a bf16 (medidas por el autor):

| Metrica | Valor |
|---|---|
| Mismo siguiente token que bf16 | 92,1% |
| KL frente a bf16 | 0,0814 |
| GSM8K (50 preguntas, thinking off, greedy) | 43/50 |
| Memoria pico con prompt de 8K tokens | 14,6 GB |
| Tool call / coding / thinking / vision | pass / 3/3 / 2/2 / pass |

## Requisitos de hardware

- Memoria pico estimada: 14,6 GB con prompt de 8K tokens (mlx-lm, texto); contextos mas largos requieren mas memoria.
- Mac recomendado: 24 GB o mas de memoria unificada (el limite por defecto de GPU es aproximadamente dos tercios de la RAM hasta 36 GB y tres cuartos por encima).
- En Macs de 32 GB puede usarse la build de 6 bits elevando el limite de memoria GPU (por ejemplo, `sudo sysctl iogpu.wired_limit_mb=27000`); en 24 GB, la de 4 bits con contextos cortos.
- Opciones de despliegue: mlx-lm (servidor compatible con OpenAI via `mlx_lm.server`), mlx-vlm (vision y decodificacion especulativa con MTP), LM Studio.
- Muestreo recomendado en modo thinking: temperature 1.0, top_p 0.95, top_k 20, min_p 0.
- Latencia y throughput: no disponibles; el autor indica que la capa MTP permite decodificacion especulativa mas rapida, pero no publica cifras.

## Comparativa con modelos similares

Builds de la misma familia publicadas por el mismo autor:

| Build | Tamano | Bits por peso | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50) | Memoria pico 8K | Mac recomendado |
|---|---:|---:|---:|---:|---:|---:|---|
| 6-bit (recomendada) | 23,1 GB | 6,66 | 98,7% | 0,0014 | 44/50 | 23,4 GB | 36 GB+ |
| 8-bit | 29,9 GB | 8,63 | 99,5% | 0,0004 | 45/50 | 29,7 GB | 48 GB+ |
| 4-bit | 16,3 GB | 4,70 | 95,8% | 0,0207 | 45/50 | 17,1 GB | 32 GB+ |
| 3-bit (esta) | 13,8 GB | 3,91 | 92,1% | 0,0814 | 43/50 | 14,6 GB | 24 GB+ |
| 2,5-bit | 11,8 GB | 3,65 | 87,6% | 0,2138 | 42/50 | 13,8 GB | 24 GB+ |
| bf16 | 55,6 GB | 16 | referencia | – | – | 53,4 GB | 96 GB+ |

Alternativa directa: DaisyRose-27B-LayerFit-MLX-3bit (13,1 GB), que el autor recomienda por ser mas pequena y mas fiel al original. Modelos comparables de otros desarrolladores: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Build superada segun el propio autor: DaisyRose-27B-LayerFit-MLX-3bit es mas pequena y fiel; esta se mantiene solo por compatibilidad con configuraciones existentes.
- Perdida de fidelidad apreciable: 92,1% de coincidencia de siguiente token y KL de 0,0814 frente a bf16, con 43/50 en GSM8K; para tareas sensibles a la precision conviene usar 4-bit o superior.
- La cuantizacion de 3 bits puede degradar el razonamiento largo y el tool calling en casos limite, aunque las pruebas del autor (3/3 coding, 2/2 thinking, tool call y vision) pasan.
- La build de 2,5 bits de la misma familia pierde vision (text-only) y baja a 2/3 en coding; esta build de 3 bits conserva vision, pero la memoria pico de 14,6 GB deja poco margen en Macs de 24 GB con contextos largos.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para esta cuantizacion.
- Idiomas soportados no detallados; no se puede asumir cobertura multilingue concreta.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base RadixArk/DaisyRose-27B y de Qwen3.8-27B.
- Los benchmarks publicados corresponden al modelo original en BF16/FP8, no a esta cuantizacion de 3 bits.
- Requiere software MLX reciente (mlx-lm >= 0.32.2, mlx-vlm >= 0.7.11) y es exclusivo de Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/DaisyRose-27B-MLX-3bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Build recomendada (LayerFit 3-bit): https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-3bit
- Build 6-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-4bit
- Build 2.5-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/DaisyRose-27B-MLX-bf16
