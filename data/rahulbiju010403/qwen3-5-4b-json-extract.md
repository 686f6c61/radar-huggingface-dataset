# RahulBiju010403/qwen3.5-4b-json-extract

## Resumen

Qwen3.5-4B-json-extract es un ajuste fino mediante LoRA (fusionado, en bf16) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario RahulBiju010403. El modelo está especializado en una única tarea: recibir un documento largo (correos, facturas, extractos bancarios, transcripciones de llamadas o de reuniones) junto con un esquema JSON, y devolver un único objeto JSON que rellene ese esquema, incluyendo cifras calculadas como sumas, recuentos o diferencias de días.

El ajuste se desarrolló para el System One Extraction Challenge de Interfaze (Bengaluru, diciembre de 2026), que evalúa modelos sobre una variante privada del Structured Output Benchmark (SOB). La propuesta es relevante porque demuestra que un modelo de 4B parámetros, entrenado con LoRA sobre unos 11.400 registros, puede competir en extracción estructurada de documentos largos sin necesidad de modelos mucho mayores, con latencias de alrededor de 0,46 s por petición en una H100.

El modelo conserva la ventana de contexto del base (entrenado con secuencias de hasta 250K tokens y servido con `--max-model-len 262144`), desactiva el modo de razonamiento por defecto para evitar latencia y roturas de parsers JSON, y se distribuye con licencia Apache-2.0. El repositorio ocupa 9,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (hereda la de Qwen3.5; el ajuste LoRA cubre proyecciones `q/k/v/o`, `gate/up/down`, `in_proj_qkv`, `in_proj_z`, `out_proj`) |
| Parametros totales | no disponible (el recuento del repo no está verificado; el adaptador LoRA tiene 122M parámetros entrenables sobre el base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | entrenado con secuencias de hasta 250K tokens; servido con `--max-model-len 262144` |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, según la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal (etiqueta `image-text-to-text`) con atención lineal en parte de sus proyecciones. El ajuste es un LoRA con r=64, alpha=64 y dropout 0 aplicado a 200 módulos (atención, MLP y proyecciones de atención lineal), lo que supone 122M parámetros entrenables; la torre de visión queda intacta. El adaptador se fusiona en los pesos finales en bf16. El entrenamiento se hizo con Unsloth y TRL sobre Modal, con la pérdida calculada solo sobre la respuesta JSON y no sobre el prompt.

Los datos de entrenamiento combinan unos 9.900 documentos sintéticos generados por el propio autor (correos, facturas con varios formatos, extractos bancarios con varios formatos, transcripciones de llamadas de pedido y soporte con ruido tipo speech-to-text, y alrededor de 400 documentos rellenados hasta 16K-250K tokens con texto no relacionado para entrenar contexto largo), 1.400 registros de texto de SOB y 89 registros de reuniones de SOB (AMI). La ejecución principal usó 11.389 registros (75M tokens), 1 época, batch efectivo 16, LR 1e-4 constante con 5% de warmup, y tardó unas 2 horas en una H200. Hubo una ejecución de continuación con 1.397 registros a LR 5e-5, repitiendo las transcripciones de reuniones 3 veces, que corrigió un problema de bucles en respuestas de reuniones. El barrido de learning rate probó 5e-5, 1e-4 y 2e-4, con 2e-4 claramente peor. El blending de pesos con WiSE-FT (60% y 80%) no aportó mejoras significativas.

## Capacidades

- Extracción de JSON estructurado a partir de documentos largos y un esquema proporcionado, devolviendo solo el objeto JSON.
- Procesamiento de correos, facturas, extractos bancarios, transcripciones de llamadas y transcripciones de reuniones.
- Cálculo de cifras derivadas dentro del JSON: sumas, recuentos y diferencias de días.
- Manejo de contexto largo, con entrenamiento en secuencias de hasta 250K tokens.
- Modo sin razonamiento por defecto (el chat template abre un bloque de etiquetas think vacío salvo que se pase `enable_thinking=True`); el modelo solo fue entrenado en modo sin razonamiento.
- Decodificación greedy por defecto (`generation_config.json` fija temperatura 0).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y despliegue en vLLM.
- No se documentan capacidades de tool calling, agentes, visión en producción ni audio, aunque el modelo base sea multimodal.

## Casos de uso

- Extracción de datos de facturas: el modelo recibe el PDF convertido a texto y un esquema con campos como número de factura, fecha, importe y desglose de líneas; devuelve el JSON relleno, incluyendo sumas de líneas, gracias a su entrenamiento específico en facturas con varios formatos.
- Procesamiento de extractos bancarios: se le pasa el texto del extracto y un esquema con movimientos, saldos y totales; es adecuado para pipelines de conciliación contable, aunque conviene validar las sumas sobre extractos muy largos (80-150 transacciones), donde la model card reconoce errores frecuentes.
- Análisis de transcripciones de llamadas de soporte: extrae campos como motivo de la llamada, resolución y sentimiento a partir de transcripciones con ruido de speech-to-text, un escenario para el que fue entrenado explícitamente.
- Procesamiento de correos entrantes: clasifica y extrae entidades (remitente, asunto, fechas, importes) de correos largos con contexto añadido, aprovechando la ventana de 250K tokens.
- Resumen estructurado de reuniones: genera JSON con acuerdos, asistentes y acciones a partir de transcripciones de reuniones; la model card advierte que las respuestas largas de texto libre rara vez coinciden exactamente, por lo que es más adecuado para campos cerrados que para resúmenes abiertos.
- Automatización de ingesta documental en back office: integrado vía vLLM con decodificación greedy y latencia mediana de 0,46 s por petición en H100, encaja en pipelines de alta concurrencia donde se necesita salida JSON parseable de forma fiable.
- Enriquecimiento de datos para RAG o bases de datos: convierte documentos no estructurados en registros JSON normalizados antes de indexarlos, con la ventaja de que el modelo devuelve solo el objeto JSON y no texto conversacional.

## Benchmarks y rendimiento

Todos los números son autoevaluados con el scorer de SOB, con decodificación greedy, sin razonamiento y en vLLM; no son resultados oficiales del conjunto oculto.

| Conjunto de evaluación | Modelo | Overall | Value accuracy | Perfect response |
|---|---|---|---|---|
| SOB text test (5.000) | este modelo | 0.878 | 0.828 | 0.513 |
| Challenge practice set (130) | Qwen3.5-4B base | 0.695 | 0.517 | 0.011 |
| Challenge practice set (130) | este modelo | 0.749 | 0.695 | 0.068 |
| Validación propia (650) | Qwen3.5-4B base | 0.750 | 0.633 | 0.100 |
| Validación propia (650) | este modelo | 0.830 | 0.829 | 0.231 |

Precisión de valores por tipo en el practice set:

| Tipo | Base | Este modelo |
|---|---|---|
| Email | 0.708 | 0.872 |
| Invoice | 0.636 | 0.838 |
| Bank statement | 0.383 | 0.628 |
| Call | 0.569 | 0.774 |
| Meeting | 0.173 | 0.149 |

Rendimiento medido: latencia mediana de aproximadamente 0,46 s por petición (una petición a la vez, H100, vLLM); respuestas de 60-150 tokens de salida según el conjunto; ningún bucle hasta el límite de longitud en los conjuntos evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 9,3 GB en bf16, por lo que la inferencia en bf16 requiere al menos esa cantidad más overhead de KV cache para contexto largo.
- GPU recomendadas: H100 y H200 aparecen en la model card (H100 para las mediciones de latencia, H200 para el entrenamiento). Para contexto completo de 262.144 tokens la KV cache exige GPUs de gran memoria.
- Cabe en GPU de consumo: no confirmado; en bf16 un modelo de esta categoría no cabe en GPUs de 8-12 GB, y no se publican cuantizaciones GGUF.
- Opciones de despliegue: vLLM (comando documentado: `vllm serve RahulBiju010403/qwen3.5-4b-json-extract --max-model-len 262144`); compatible con endpoints. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 0,46 s por petición en H100 con una petición concurrente; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en SOB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | no disponible (base 4B) | 250K entrenado / 262.144 servido | 0.878 overall en SOB text test (autoevaluado) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B base | 4B (según nombre) | el del base | 0.695 overall en practice set; 0.750 en validación propia | Apache-2.0 | Hugging Face |
| Otros participantes del challenge | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la única comparación documentada es contra el modelo base.

## Limitaciones y advertencias

- Las respuestas de texto libre largas en reuniones rara vez coinciden exactamente con la referencia; la precisión de valores en reuniones incluso baja respecto al base (0.149 frente a 0.173).
- Las sumas calculadas sobre extractos bancarios largos (80-150 transacciones) suelen ser incorrectas: un modelo de 4B respondiendo en JSON puro no tiene margen para calcularlas.
- El modelo solo fue entrenado en modo sin razonamiento; activar `enable_thinking=True` puede degradar la calidad y romper parsers JSON que buscan la primera llave.
- Los resultados son autoevaluados con el scorer de SOB y no corresponden al conjunto oculto oficial; los modelos que entrenaron con el split completo de texto de SOB (unas 17,7K filas) reportan puntuaciones superiores.
- El modelo está especializado en extracción JSON; no es adecuado como modelo conversacional general ni para generación de texto abierto.
- No se documentan sesgos conocidos, cobertura de idiomas ni comportamiento fuera del dominio de documentos de negocio.
- Licencia Apache-2.0, que permite uso comercial, pero los datos de entrenamiento incluyen material de SOB (MIT), HotpotQA (CC BY-SA 4.0) y AMI (CC BY 4.0); conviene revisar las obligaciones de atribución de esas fuentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RahulBiju010403/qwen3.5-4b-json-extract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Repositorio del Structured Output Benchmark: https://github.com/InterfazeAI/sob
- HotpotQA: https://hotpotqa.github.io/
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- Unsloth: https://github.com/unslothai/unsloth
