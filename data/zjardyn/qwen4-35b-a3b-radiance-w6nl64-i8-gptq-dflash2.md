# zjardyn/Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ-DFlash2

## Resumen

Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ-DFlash2 es un contenedor cuantizado del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Este artefacto concreto lo publica el usuario zjardyn y empaqueta el modelo base en el formato propietario Radiance (`.rad`), un unico fichero de 46,8 GiB que integra tanto el tronco del modelo como la torre de vision, ademas de un drafter de difusion por bloques para decodificacion especulativa.

El modelo resuelve el problema de servir un MoE de 35.000 millones de parametros con calidad cercana al BF16 en hardware de inferencia limitado. La cuantizacion W6NL64-I8-GPTQ reduce el peso de los expertos manteniendo la torre de vision en bf16 sin cuantizar, y la incorporacion del drafter DFlash2 permite acelerar la generacion en tareas de salida estructurada o greedy sin degradar la fidelidad del tronco.

Es relevante ahora porque demuestra un flujo de cuantizacion y despliegue especifico del ecosistema Radiance, con metricas de fidelidad medidas frente a la referencia BF16 (KL medio de 0,0205, top-1 del 94,5 %) y cifras de rendimiento en decodificacion (hasta 572 tok/s con dos tarjetas y 8 streams). No obstante, su utilidad practica queda condicionada al uso del runtime Radiance, ya que el formato `.rad` no es portable a vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4_moe` / `qwen4exp`), con capas de atencion QSA (gqa8, head_dim 256, pagina de 4 tokens) |
| Parametros totales | 35B (segun nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | A3B, aproximadamente 3B activos (segun nombre del modelo base) |
| Longitud de contexto | 65.536 tokens (segun `max-model-len` de la configuracion de servicio) |
| Tipos de cuantizacion | W6NL64-I8-GPTQ (pesos de expertos y tronco); torre de vision en bf16; drafter en int8 rotado |
| Idiomas soportados | no disponible |
| Licencia | qwen-license (licencia `other` en Hugging Face) |
| Formato de pesos | Contenedor Radiance `.rad` (46,8 GiB, un unico fichero) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, identificado en el nombre como A3B. La arquitectura interna se denomina `qwen4_moe` y el plugin de servicio `qwen4exp_fp8`, descrito como la arquitectura de Qwen3.8-Flash-Next. Las capas de atencion QSA requieren kernels especificos (gqa8, head_dim 256, pagina de 4 tokens) que aporta la libreria `libr4d`.

El contenedor se genero con `radiance 2.4.1` y la herramienta `rad-convert` a partir de `Qwen/Qwen4-35B-A3B` en bf16. Los pesos del tronco y de los expertos se copian byte a byte desde la build GPTQ W6, de modo que la fidelidad respecto a la referencia no cambia. Sobre esa base se fusiona un drafter de difusion por bloques (DFlash2, de RadixArk/Qwen4-35B-A3B-Dflash2) mediante `--draft-model` y `--reuse`: es un drafter sin datos, con lineales int8 rotados de 0,4 GiB y profundidad 7. El contenedor no incluye cabecera de draft propia; la generacion especulativa la ejecuta DFlash2. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: el contenedor expone `/v1/chat/completions` con soporte de `reasoning_effort`, lo que permite ajustar el esfuerzo de razonamiento en la peticion.
- Vision: la torre de vision esta incluida en bf16 (333 tensores sin cuantizar), por lo que el modelo conserva capacidades multimodales de entrada de imagen.
- Tool calling: la configuracion de servicio menciona soporte de herramientas (tools) en el endpoint de chat.
- Decodificacion especulativa: el drafter DFlash2 acelera la generacion, con mayor beneficio en salidas greedy o estructuradas (acepta 4-5 tokens de bloques de 8 en tareas tipo GSM8K).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explicita; el soporte de tools y `reasoning_effort` sugiere uso en pipelines agenticos, pero no se documenta.

## Casos de uso

- Servicio de chat con razonamiento ajustable: el endpoint `/v1/chat/completions` admite `reasoning_effort`, lo que permite desplegar un asistente que module el coste de razonamiento segun la consulta, con contexto de hasta 65.536 tokens.
- Analisis de documentos con imagenes: al conservar la torre de vision en bf16, el contenedor puede procesar entradas multimodales (capturas, diagramas, documentos escaneados) sin la perdida de calidad que supondria cuantizar la torre.
- Generacion de codigo y salidas estructuradas: el drafter DFlash2 rinde mejor en decodificacion greedy o estructurada, por lo que es adecuado para generar JSON, SQL o codigo con esquemas fijos, donde la aceptacion de tokens del drafter es mayor.
- Procesamiento por lotes de textos largos: con 65.536 tokens de contexto y un prefill medido de 28.382 tok/s en dos tarjetas, encaja en tareas de resumen o extraccion sobre documentos extensos en modo batch.
- Despliegue en infraestructura de dos GPU: la configuracion `tp: 2` con `tp-wire: wht6` y cache KV en int8 permite servir el modelo en un nodo de dos aceleradores con throughput de 572 tok/s a 8 streams.
- Evaluacion y benchmarking interno: las metricas de fidelidad (KL, top-1, PPL) frente a la referencia BF16 permiten usar el contenedor como sustituto del modelo completo en pruebas de regresion de calidad sin cargar los pesos en bf16.

## Benchmarks y rendimiento

Fidelidad medida frente a la referencia BF16 (721.329 posiciones puntuadas sobre el split publico completo, 462 documentos, diez categorias de texto):

| Metrica | Valor |
|---|---|
| KL media | 0,0205 |
| KL mediana | 0,0054 |
| KL p99 | 0,236 |
| Top-1 | 94,5 % |
| PPL candidato / referencia | 5,770 / 5,768 = 1,000 |

Rendimiento de decodificacion (prompt de 2.048 tokens, generacion de 512 tokens de prosa, temperatura 0,7, DFlash2 profundidad 7):

| Configuracion | 1 stream | 4 streams | 8 streams | Prefill (tok/s) |
|---|---|---|---|---|
| Dos tarjetas (tp: 2) | 235 tok/s | 492 tok/s | 572 tok/s | 28.382 |
| Una tarjeta (tp: 1) | 154 tok/s | 308 tok/s | 374 tok/s | 20.295 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 46,8 GiB en disco; en inferencia necesita al menos esa huella mas cache KV en int8 y margen de activaciones. Con `tp: 2` se reparte entre dos aceleradores.
- GPU recomendadas: dos aceleradores con al menos 24-48 GiB cada uno para la configuracion `tp: 2`; una sola tarjeta de gran capacidad (por ejemplo, A100 80 GB o H100) para `tp: 1`.
- Cabe en GPU de consumo: no disponible con certeza; 46,8 GiB de pesos exceden los 24 GiB de una RTX 4090, por lo que no cabe en una unica GPU de consumo.
- Opciones de despliegue: exclusivamente el runtime `radiance --config` con el plugin `qwen4exp_fp8` y la libreria `libr4d`; no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato `.rad`.
- Latencia y throughput: decodificacion de 235 tok/s (1 stream, tp: 2) y 572 tok/s (8 streams, tp: 2); prefill de 28.382 tok/s en tp: 2 y 20.295 tok/s en tp: 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ-DFlash2 | 35B totales / ~3B activos | 65.536 | Radiance `.rad` | qwen-license | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | bf16 (safetensors presumiblemente) | qwen-license | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Dependencia total del runtime Radiance: el formato `.rad` y el plugin `qwen4exp_fp8` no son estandar, lo que impide migrar el modelo a otros motores de inferencia sin reconvertirlo.
- Licencia qwen-license: es necesario revisar sus terminos antes de cualquier uso comercial; la model card la marca como `other`, no como licencia permisiva.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento multilingue sin evaluacion propia.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas en el contenedor.
- Sesgos: no disponibles en la informacion proporcionada.
- Beneficio del drafter limitado a ciertos modos: en prosa con muestreo intenso la ganancia es modesta; el mayor rendimiento se obtiene en salidas greedy o estructuradas.
- Metricas de fidelidad comparables solo dentro de la familia de contenedores Radiance, segun advierte el propio autor.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: sin validacion de la comunidad, conviene verificar la integridad del contenedor antes de usarlo en produccion.
- Configuracion de servicio limitada a `max-num-seqs: 4`, lo que restringe la concurrencia maxima por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zjardyn/Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Paper, blog, repositorio o demo del runtime Radiance: no disponible en la informacion proporcionada.
