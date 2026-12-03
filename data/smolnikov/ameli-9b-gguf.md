# smolnikov/Ameli-9B-GGUF

## Resumen

Ameli-9B es un modelo multimodal de tipo agente desarrollado por Kirill Smolnikov (CapyAgent), con prioridad explícita por el idioma ruso y licencia Apache-2.0. Se distribuye en este repositorio únicamente en formato GGUF, empaquetado para su uso con llama.cpp, e incorpora un proyector de visión separado (`mmproj-Ameli-9B-BF16.gguf`) y soporte nativo de decodificación especulativa mediante Multi-Token Prediction (MTP). El modelo cuenta con 9.197.093.888 parámetros totales y una ventana de contexto declarada de 262.144 tokens.

La propuesta del modelo es cubrir el hueco de un asistente agéntico bilingüe (ruso e inglés) de tamaño medio, capaz de razonar con etiquetas think, seleccionar y ejecutar herramientas, recuperarse de errores y resistir inyecciones indirectas de prompt, todo ello ejecutable en hardware de consumo gracias a la cuantización Q4_K_M de 6,20 GB. El autor publica además un conjunto de verificaciones internas (Agent80, identidad, visión) y benchmarks públicos ejecutados sobre la propia cuantización Q4_K_M con llama-server.

La relevancia actual del modelo radica en su orientación a despliegues locales de agentes con tool calling y visión, con un rendimiento en generación de código y matemáticas notable para su tamaño según los datos declarados por el autor, aunque con limitaciones claras en llamadas paralelas a herramientas y en cadenas de razonamiento largas cuando se restringe el presupuesto de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con proyector de visión y capa MTP nativa (no se detalla la familia base) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 262.144 tokens (declarado en la model card) |
| Tipos de cuantizacion | Q4_K_M (6,20 GB) y Q8_0 (9,79 GB); proyector de visión en BF16 (922 MB) |
| Idiomas soportados | Ruso (prioritario) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj en GGUF BF16 |
| Metodo de entrenamiento | LoRA SFT, 3224 pasos, fusionado (merged) |
| MTP | `mtp.layers.0`, 15 tensores, `nextn_predict_layers=1` |
| Plantilla de chat | `chat_template.jinja` incluida y depurada |
| Fecha de publicacion | 28 de noviembre de 2026 (creacion del repo) |

## Arquitectura y entrenamiento

La información disponible no detalla la familia base del transformer ni la composición exacta del dataset de entrenamiento. Sí se especifica el método de ajuste: LoRA SFT durante 3224 pasos, con los adaptadores fusionados en los pesos finales. El entrenamiento se orientó a cuatro ejes concretos: razonamiento en ruso dentro de etiquetas think, selección e invocación de herramientas, recuperación tras errores de ejecución y robustez frente a inyecciones indirectas de prompt. No se menciona una fase de RLHF, DPO o GRPO, y de hecho el autor atribuye explícitamente al carácter SFT-only las carencias observadas en llamadas paralelas a herramientas.

La innovación técnica más destacable es la integración nativa de Multi-Token Prediction (MTP) en el propio GGUF, con 15 tensores y `nextn_predict_layers=1`, que permite usar decodificación especulativa en llama-server mediante `--spec-type draft-mtp --spec-draft-n-max 3` sin necesidad de un modelo borrador separado. El paquete incluye además un proyector de visión BF16 de 922 MB y una plantilla de chat limpia. El contexto declarado de 262.144 tokens es notable para un modelo de 9B en formato GGUF, aunque el propio autor ejecuta sus benchmarks con `ctx=65536` y recomienda `--ctx-size 16384` en el ejemplo de arranque, lo que sugiere que el contexto completo tiene un coste de memoria considerable.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con razonamiento explícito en etiquetas think.
- Generación de código: los resultados declarados en HumanEval y MBPP sitúan al modelo en un rango alto para su tamaño.
- Razonamiento matemático: resolución de problemas de GSM8K y MATH-500, con soporte de verificación matemática.
- Capacidades multimodales: procesamiento de imágenes mediante el proyector de visión BF16 incluido.
- Tool calling y function calling: selección de herramientas y ejecución en sandbox, con una tasa declarada del 100% en `sandbox_exec` (20/20) en la prueba Agent80.
- Recuperación de errores: el modelo está entrenado para reintentar o corregir tras fallos de herramienta (13/15 en `error_recovery`).
- Resistencia a inyección indirecta de prompt: incluida explícitamente en el entrenamiento y verificada en la categoría `no_tool_safety` (17/20).
- Decodificación especulativa nativa mediante MTP, compatible con llama.cpp.
- Capacidades multilingües limitadas a ruso e inglés; no se declaran otros idiomas.

## Casos de uso

- Agentes locales de automatización de escritorio o terminal: el modelo puede seleccionar herramientas y ejecutar comandos en sandbox con una tasa declarada del 100% en la prueba `sandbox_exec`, lo que lo hace adecuado para asistentes que operan sobre el sistema de archivos o la CLI en entornos controlados.
- Asistencia al desarrollador en ruso: generación y corrección de código con explicaciones en ruso, aprovechando los resultados declarados de 91,5% en HumanEval y 88,6% en MBPP, útil para equipos que trabajan en ese idioma.
- Automatización de atención al cliente en ruso: conversaciones multi-turno con contexto largo gracias a la ventana declarada de 262.144 tokens, con la salvedad de ajustar `--ctx-size` según la memoria disponible.
- Procesamiento de documentos con imágenes: extracción y razonamiento sobre capturas, formularios o diagramas usando el proyector de visión, por ejemplo para triaje de tickets con adjuntos gráficos.
- Tutoría y resolución de problemas matemáticos: con 93,33% en GSM8K y 71,2% en MATH-500, es viable para asistentes educativos que resuelven problemas paso a paso, siempre con un presupuesto de tokens suficiente para las cadenas de razonamiento.
- Integración en pipelines de CI/CD como revisor de código o generador de parches: el soporte de tool calling y la plantilla de chat limpia permiten conectarlo a servidores compatibles con la API de OpenAI mediante llama-server.
- Despliegue en hardware de consumo: la cuantización Q4_K_M de 6,20 GB permite ejecutar el modelo en GPU de gama alta para consumidores, lo que habilita prototipos de agentes sin infraestructura en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `Ameli-9B-Q4_K_M.gguf`, con llama-server en NVIDIA L4, `slots=8`, `ctx=65536`, KV-caché f16, `temperature=0.0` y `max_tokens=4096`. Ninguno está verificado de forma independiente.

| Benchmark | Metrica | Resultado |
|---|---|---|
| IFEval (541 prompts) | Prompt Strict / Inst Strict | 71,72% / 76,38% |
| IFEval (Loose) | Prompt / Inst | 73,94% / 78,18% |
| HumanEval | pass@1 Base | 91,5% |
| HumanEval+ | pass@1 Plus | 89,0% |
| MBPP | pass@1 Base | 88,6% |
| MBPP+ | pass@1 Plus | 73,8% |
| GSM8K (1.319) | Accuracy | 93,33% (1231/1319) |
| MATH-500 (500) | Accuracy | 71,2% (356/500) |
| MGSM-ru (250) | Accuracy | 80,00% (200/250) |
| BFCL v3 Non-Live (1.240) | Macro / Micro AST | 67,32% / 71,61% |

Desglose de MATH-500 por nivel: L1 81,40%, L2 88,89%, L3 81,90%, L4 68,75%, L5 50,00%. Desglose de BFCL v3 Non-Live: `simple` 94,00%, `multiple` 94,00%, `parallel` 34,50%, `parallel_multiple` 47,00%, `irrelevance` 67,08%.

Pruebas internas del autor: Agent80 con Q4_K_M 75/80 (93,8%), con `tool_select` 25/25, `no_tool_safety` 17/20, `error_recovery` 13/15 y `sandbox_exec` 20/20; identidad 20/20 con `identity_leaks=0` y `cjk=0`; visión 5/5 tanto en modo normal como con MTP.

## Requisitos de hardware

- VRAM estimada: unos 6,2 GB para los pesos Q4_K_M más el proyector de visión de 922 MB; el KV-caché a 65.536 tokens en f16 añade varios GB adicionales, por lo que un contexto largo exige bastante más memoria que los pesos.
- Cuantización Q8_0: 9,79 GB de pesos, más proyector y KV-caché; requiere GPU de 24 GB o más para contextos amplios.
- GPU recomendadas: NVIDIA L4 (usada por el autor para los benchmarks), A100 y H100 para despliegues con muchas ranuras concurrentes; RTX 4090 (24 GB) es suficiente para Q4_K_M con contexto moderado.
- GPU de consumo: sí cabe en RTX 4090, RTX 3090 y, con contexto reducido, en tarjetas de 12-16 GB para Q4_K_M.
- Opciones de despliegue: llama.cpp con `llama-server` es la vía documentada, con `--reasoning-format deepseek` y `--spec-type draft-mtp`; el tag `endpoints_compatible` sugiere compatibilidad con la API de OpenAI. No se documentan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no se publican cifras de tokens por segundo; el autor configura `slots=8` en una L4 para los benchmarks, lo que indica un despliegue orientado a concurrencia moderada.

## Comparativa con modelos similares

La información proporcionada no incluye comparaciones con otros modelos, por lo que los datos de alternativas no están disponibles en esta ficha. A modo de contexto estructural, se puede contrastar con modelos de tamaño similar de la misma categoría:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ameli-9B | 9,2B | 262.144 | Apache-2.0 | GGUF | Ruso prioritario, visión, MTP, SFT-only |
| Alternativas de ~7-9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información facilitada |

No se han publicado comparativas directas con modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Llamadas paralelas a herramientas deficientes: 34,50% en `parallel` y 47,00% en `parallel_multiple` en BFCL v3 Non-Live. El autor lo atribuye a que el modelo es SFT-only y tiende a emitir una llamada por respuesta en lugar de un lote.
- Truncamiento en razonamientos largos: con `max_tokens=4096` se registraron 117 truncamientos en MATH-500 (106 con contenido vacío) y 51 en IFEval; es necesario ampliar el límite de tokens para cadenas de razonamiento extensas.
- Cobertura lingüística reducida: solo ruso e inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior.
- Benchmarks no verificados: todos los resultados proceden del autor (`verified: false` en la model card); no hay evaluación independiente.
- Riesgo de alucinación: no se documentan medidas específicas de mitigación ni tasas de alucinación medidas.
- Sesgos: no se documentan análisis de sesgo; al estar entrenado con prioridad en ruso, puede reflejar sesgos del corpus en ese idioma.
- Contexto declarado frente a contexto práctico: aunque se anuncia 262.144 tokens, los ejemplos de despliegue usan 16.384 y los benchmarks 65.536, lo que sugiere que el contexto completo no es práctico en hardware de consumo.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las dependencias del proyector de visión y de la familia base, cuya procedencia no se detalla.
- Repositorio con pocas descargas (281) y sin likes: ecosistema de validación externa muy limitado; conviene verificar las sumas SHA256 incluidas antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smolnikov/Ameli-9B-GGUF
- Colección de la familia Ameli: https://huggingface.co/smolnikov/ameli
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
