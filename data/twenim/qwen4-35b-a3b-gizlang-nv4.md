# twenim/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es una cuantizacion NVFP4 (4 bits de punto flotante de NVIDIA) del modelo multimodal Qwen4-35B-A3B, publicada por el usuario twenim. El paquete esta empaquetado especificamente para el motor de inferencia Gizlang, un runtime compilado propio (sin Python ni PyTorch) desarrollado por giz.ai para servir el modelo en produccion. Incluye decodificacion especulativa DFlash 2 y un formato de pesos optimizado para GPUs NVIDIA Blackwell y Ada.

La relevancia del modelo reside en su estrategia de despliegue: un unico paquete de 33,65 GB que se adapta automaticamente desde una RTX 5090 (32 GB) hasta una RTX 4060 Laptop (8 GB) mediante cache LFU de expertos en VRAM y RAM fijada, sin conversion de pesos. El modelo base es un MoE de Qwen con vision y lenguaje, y esta cuantizacion busca mantener la fidelidad numerica (el autor reporta una diferencia de logits de 0,000000 en la RTX 4070 Ti SUPER) mientras acelera la generacion.

Conviene senalar que la model card esta centrada en el rendimiento del motor Gizlang mas que en las capacidades del modelo base, y que los datos de arquitectura, entrenamiento y benchmarks del propio Qwen4-35B-A3B no se detallan en la informacion disponible. Ademas, los plugins de inferencia `@giz/llm` y `@giz/ai-media` son binarios cerrados de codigo propietario, aunque la licencia declarada del modelo es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con capacidades vision-lenguaje; cuantizacion NVFP4 |
| Parametros totales | 20.212.075.520 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | no disponible de forma oficial; el autor menciona pools KV de 204K–687K en RTX 5090 y 8K+ en RTX 4060 Laptop |
| Tipos de cuantizacion | NVFP4 (4 bits), etiquetada como 8-bit en los tags; sin otras variantes publicadas |
| Idiomas soportados | en, zh, ko, ja, multilingual (segun tags) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (paquete NVFP4 + DFlash 2 de 33,65 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad de procesamiento imagen-texto, segun los tags `qwen4_moe`, `vision-language` y el pipeline `image-text-to-text`. La cuantizacion NVFP4 reduce los pesos a 4 bits en formato de punto flotante de NVIDIA, y el paquete incorpora un borrador de decodificacion especulativa DFlash 2 que acelera la generacion sin cambiar los pesos principales. El autor afirma que la inferencia es "bit-exact" respecto al modelo sin cuantizar en varias GPUs, con una diferencia de logits de 0,000000 medida en la RTX 4070 Ti SUPER.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. Tampoco se detalla la innovacion arquitectonica interna del Qwen4-35B-A3B original. La innovacion destacable de esta publicacion es el empaquetado: un unico artefacto que el motor Gizlang adapta a distintos niveles de VRAM mediante cache LFU por experto, memoria fijada (pinned RAM) y variantes de kernel (`word_wmma` para ROCm, `pack_mma` para GPUs de 8 GB).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones del modelo base Qwen4.
- Soporte multilingue declarado: ingles, chino, coreano, japones y otros.
- Compatibilidad con APIs estilo OpenAI y Anthropic (`openai-compatible`, `anthropic-compatible`).
- Soporte de MCP (Model Context Protocol) segun tags.
- Decodificacion especulativa integrada (DFlash 2) para acelerar la generacion.
- Servido con multiples slots concurrentes (hasta 64 en RTX 5090, 32 en 16 GB).
- Monitor integrado de sesiones en tiempo real via HTTP.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (pools KV de hasta 687K en RTX 5090) y servir hasta 32 sesiones concurrentes en una sola GPU de 32 GB, lo que permite desplegar un chatbot de produccion en hardware de escritorio.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto, adecuado para extraccion de informacion y resumen multimodal.
- Asistente de codigo en local: con soporte de APIs compatibles con OpenAI y Anthropic, se integra en editores y pipelines existentes sin adaptadores adicionales, manteniendo los datos en la maquina.
- Agentes con tool calling via MCP: el soporte de Model Context Protocol permite conectar el modelo a herramientas externas y flujos multi-paso en entornos de automatizacion.
- Despliegue en estaciones de trabajo con una sola GPU: el paquete unico se sirve en RTX 4090 (24 GB) con 21,5 GiB de VRAM y 100% de residencia en GPU, util para equipos de investigacion sin acceso a clusters.
- Prototipado en portatiles con GPU de 8 GB: la RTX 4060 Laptop ejecuta el modelo con cache por niveles y prefill de 1.447 tok/s en contextos de 1K, lo que permite probar flujos multimodales sin infraestructura dedicada.
- Servicio de inferencia de alta concurrencia: con 8.569 tok/s sostenidos en RTX 5090 a batch 32, es viable para backends de generacion masiva de texto o enriquecimiento de datos.

## Benchmarks y rendimiento

Los datos publicados por el autor miden throughput del motor Gizlang, no calidad del modelo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Hardware | Decodificacion C=1 | Concurrencia alta | Pool KV | TTFT corto |
|---|---|---|---|---|
| RTX 5090 (32 GB) | 393 – 1.921 tok/s (353,6 sin draft) | 5.571 / 8.569 tok/s (pico 9.303) | 204K – 687K | 24–31 ms |
| RTX 4090 (24 GB) | 324 – 449 tok/s (212 sin draft) | no medido | 16K – 48K | 41–67 ms |
| RTX 4070 Ti SUPER (16 GB) | 340,5 – 459 tok/s | 1.006 / 1.677,3 tok/s | 73,6K – 94K+ | 40–65 ms |
| Radeon 8060S (40 GiB UMA) | 245,5 – 248,8 tok/s (75,7 sin draft) | 577,9 tok/s (C=8); 3.020,6 tok/s prefill 2K | 32K+ | 24–46 ms |
| RTX 4060 Laptop (8 GB) | 114,5 tok/s (55,1–58,6 sin draft) | 60,2 tok/s (C=4); 1.447,3 tok/s prefill 1K | 8K+ | 708 ms (prefill 1K) |

## Requisitos de hardware

- VRAM estimada: 21,5 GiB en RTX 4090 para residencia total; el paquete completo ocupa 33,65 GB, por lo que en GPUs de 16 GB o menos se usa cache LFU de expertos mas RAM fijada.
- GPUs recomendadas: RTX 5090 (32 GB), H100, B200 para maxima concurrencia; RTX 4090 (24 GB) para residencia completa; RTX 4070 Ti SUPER y RTX 5080 (16 GB) con cache por niveles.
- Cabe en GPU de consumo: si, desde una RTX 4060 Laptop de 8 GB, con menor concurrencia y contexto reducido.
- Soporte AMD: ROCm/HIP nativo en Radeon 8060S (Strix Halo, 40 GiB UMA).
- Opciones de despliegue: exclusivamente el motor Gizlang (`giz serve`, CLI via npm `@gizai/cli` o instalador nativo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 24–31 ms en RTX 5090 y 708 ms para prefill de 1K en RTX 4060 Laptop; throughput segun la tabla anterior.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria ni datos de calidad que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Los benchmarks publicados miden rendimiento del motor, no calidad del modelo; no hay evaluaciones de MMLU, HumanEval u otras tareas.
- La model card no detalla sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base.
- El despliegue esta ligado al runtime Gizlang: los plugins de inferencia `@giz/llm` y `@giz/ai-media` son binarios cerrados de codigo propietario, lo que limita la portabilidad y la auditoria.
- Aunque la licencia del modelo es Apache-2.0, las condiciones de uso de los binarios del motor pueden imponer restricciones adicionales no cubiertas por esa licencia.
- El numero de parametros en safetensors (20,2B) no coincide con el nombre comercial (35B-A3B); conviene verificar el modelo base antes de usarlo en produccion.
- La cuantizacion NVFP4 requiere GPUs NVIDIA Blackwell o Ada para rendimiento optimo; en otras arquitecturas el rendimiento puede degradarse.
- No se dispone de informacion sobre el contexto maximo oficial ni sobre el soporte real de tool calling mas alla de los tags.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twenim/Qwen4-35B-A3B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Gizlang: https://github.com/gizai/gizlang
- Demos de inferencia: https://gizstack.com/inference
- Arquitectura y benchmarks de Qwen4: https://gizstack.com/qwen4
- Instalador: https://gizstack.com/install
