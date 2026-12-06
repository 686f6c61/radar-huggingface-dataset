# ToPo-ToPo/Qwen4-35B-A3B-mlx-4bit

## Resumen

Qwen4-35B-A3B-mlx-4bit es una conversion cuantizada a 4 bits del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen (Alibaba). La conversion la firma el usuario ToPo-ToPo y esta pensada especificamente para Apple Silicon mediante la libreria mlx-vlm. El modelo original resuelve tareas de texto e imagen a texto: razonamiento, generacion de codigo, matematicas, tool calling y comprension visual, con un diseno de mezcla de expertos (MoE) que activa solo una fraccion de sus parametros por token.

La relevancia de esta version concreta es practica: reduce un modelo de casi 56.000 millones de parametros totales a unos 31 GB en disco mediante una receta de precision mixta (expertos y tablas de embeddings n-grama a 4 bits, resto de capas lineales a 8 bits, torre de vision en bf16), lo que permite ejecutarlo en Macs con memoria unificada alta sin renunciar a la entrada de imagen. Segun el autor, alcanza velocidades de 58 a 68 tokens por segundo con un pico de memoria de unos 34,6 GB.

El checkpoint se publico el 6 de diciembre de 2026, no tiene descargas ni likes registrados y requiere mlx-vlm 0.8.3 o superior, la primera version con soporte para la arquitectura qwen4_moe. La licencia es Apache 2.0, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con atencion, Gated DeltaNet, hiper-conexiones y torre de vision; libreria mlx-vlm |
| Parametros totales | 55.964.637.075 (~56B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (expertos enrutados y tablas de embeddings n-grama PLE), 8 bits (resto de capas lineales), bf16 (torre de vision); grupo de 64, efectivo 4,794 bits/peso |
| Idiomas soportados | no disponible (la model card menciona pruebas en japones e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 33,6 GB, ~31 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con torre de vision, atencion con proyecciones Gated DeltaNet, hiper-conexiones y un modulo PLE (probablemente "parallel lookup embedding") con tablas de embeddings n-grama de unos 20.000 millones de parametros. El checkpoint original incluye pesos de prediccion multi-token (MTP) que esta conversion no incorpora.

Esta version no reentrena nada: es una cuantizacion post-entrenamiento realizada con mlx-vlm 0.8.3 sobre mlx 0.32.5, partiendo de la revision 849378c8db0d4537b7c6731738147378729d8920 del modelo oficial. La receta aplica cuantizacion afin con grupo 64: 4 bits a los expertos enrutados (mlp.switch_mlp.{gate,up,down}_proj) y a las tablas n-grama (solo se leen unas pocas filas por token, por lo que toleran baja precision), y 8 bits a lm_head, embed_tokens, atencion, proyecciones Gated DeltaNet, hiper-conexiones, proyecciones PLE, experto compartido y routers. La torre de vision queda sin cuantizar. El tokenizer se sustituye por el estandar de Hugging Face con la misma plantilla de chat y vocabulario, eliminando la dependencia de trust_remote_code, tiktoken y xgrammar.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (thinking) activable mediante etiquetas think.
- Comprension de imagen a texto: la torre de vision se conserva y el autor valido la descripcion de una imagen sintetica.
- Tool calling y function calling, con formato valido en el 100% de las pruebas del autor.
- Razonamiento multi-paso y uso en agentes, especialmente con thinking activado.
- Generacion de codigo y matematicas (capacidades propias del modelo base, no medidas en esta conversion).
- Multilingue, con pruebas documentadas en japones e ingles; el resto de idiomas no esta detallado.
- Ejecucion local en Apple Silicon mediante mlx-vlm.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de ~56B con vision en un Mac de memoria unificada alta (pico de ~34,6 GB) sin conexion a la nube, util para prototipado y entornos con requisitos de privacidad.
- Atencion al cliente automatizada con imagenes: el modelo puede recibir capturas o fotos del usuario y responder en conversaciones multi-turno; conviene activar thinking para evitar que simule resultados de herramientas.
- Agente con tool calling en produccion interna: el 100% de formato valido en las pruebas del autor lo hace apto para pipelines donde el modelo debe invocar APIs; se recomienda thinking activado por la mayor precision (96,7% en japones, 100% en ingles).
- Procesamiento de documentos con OCR ligero: descripcion y extraccion de contenido de capturas o diagramas gracias a la torre de vision conservada.
- Prototipado de asistentes en japones e ingles: el autor documento pruebas especificas en estos idiomas, incluido un problema conocido de mezcla de caracteres chinos en respuestas japonesas.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de una receta 4/8 bits mixta frente al modelo BF16 o FP8 en tareas de razonamiento y tool calling.
- Generacion de codigo asistida en local: integracion en editores o scripts sobre MLX, aunque sin datos de benchmarks especificos de codigo para esta conversion.

## Benchmarks y rendimiento

Evaluacion interna del autor en un Mac Apple Silicon con mlx_vlm.server, 3 muestras por caso: 34 sondas cortas japones/ingles (thinking off) y 20 escenarios de tool calling en japones e ingles.

| Metrica | Thinking off | Thinking on |
|---|---|---|
| Precision en sondas | 92,8% | no medido |
| Precision tool calling japones | 91,7% | 96,7% |
| Precision tool calling ingles | 90,0% | 100% |
| Formato de tool call valido | 100% | 100% |

Velocidad de generacion: 58-68 tokens/s; pico de memoria ~34,6 GB. El autor advierte que la suite es pequena y no cubre tareas agénticas largas. No hay resultados publicados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- Memoria: ~31 GB en disco y pico de ~34,6 GB en ejecucion segun el autor; se recomienda un Mac con al menos 48-64 GB de memoria unificada para dejar margen al sistema.
- GPU: disenado exclusivamente para Apple Silicon (MLX); no es compatible con CUDA ni con GPUs NVIDIA como A100, H100 o RTX 4090.
- Consumer GPU: no aplica en el sentido habitual; el equivalente consumer son chips Apple M-series con memoria unificada suficiente.
- Despliegue: mlx-vlm >= 0.8.3 (servidor mlx_vlm.server incluido); no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX y la arquitectura qwen4_moe.
- Rendimiento: 58-68 tokens/s con thinking off en el hardware de prueba del autor; throughput con thinking on no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ToPo-ToPo/Qwen4-35B-A3B-mlx-4bit | ~56B totales (MoE) | no disponible | MLX safetensors 4/8 bits | Apache 2.0 | Solo Apple Silicon; vision incluida |
| Qwen/Qwen4-35B-A3B (original) | ~56B totales (MoE) | no disponible | safetensors BF16/FP8 | Apache 2.0 | Referencia sin cuantizar; requiere trust_remote_code |
| Otras conversiones MLX del mismo base | no disponible | no disponible | MLX | Apache 2.0 | El autor no comparo contra una conversion MLX sin cuantizar |

No se dispone de datos de benchmarks del modelo original ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Mezcla de idiomas: el modelo base intercala palabras en ingles o caracteres chinos en respuestas en otros idiomas (documentado en BF16 y FP8, no exclusivo de esta conversion). En la prueba del autor, las 8 respuestas largas en japones con decodificacion greedy contenian al menos un caso; con temperatura 0,7, 27 de 32. Las respuestas cortas se ven menos afectadas (5-7%).
- Simulacion de tool calls: con thinking desactivado el modelo a veces afirma que llamara a una herramienta y escribe un resultado inventado sin invocarla; con thinking activado no se observo.
- Riesgo de alucinacion: inherente al modelo base; no hay evaluacion especifica de esta conversion.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de trabajo de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo fuente; conviene revisar el LICENSE del repositorio original.
- Compatibilidad restringida: solo MLX en Apple Silicon; no hay soporte para CUDA, vLLM ni llama.cpp, lo que limita su uso en servidores convencionales.
- Tokenizer sustituido: se elimino el tokenizer personalizado por el estandar de Hugging Face; el autor verifico que los IDs del ejemplo coinciden, pero diferencias sutiles en plantillas no estan descartadas.
- Pesos MTP ausentes: no se incluyen los pesos de prediccion multi-token del modelo fuente, por lo que no se puede usar decodificacion especulativa basada en MTP.
- Madurez: checkpoint sin descargas ni likes, publicado en diciembre de 2026, con evaluacion interna pequena y sin validacion de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToPo-ToPo/Qwen4-35B-A3B-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Discusion sobre mezcla de idiomas: https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/45
- Issue del repositorio Qwen4: https://github.com/QwenLM/Qwen4/issues/15
