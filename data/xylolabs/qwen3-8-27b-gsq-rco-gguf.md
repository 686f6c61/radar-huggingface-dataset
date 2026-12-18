# Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF

## Resumen

Qwen3.8-27B-GSQ-RCO-GGUF es una cuantizacion GGUF de precision mixta no uniforme del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un modelo denso de 27.000 millones de parametros, multimodal nativo (lenguaje y vision), con una arquitectura hibrida que combina capas Gated DeltaNet (atencion lineal) con capas Gated Attention clasicas, y una longitud de contexto nativa de 262.144 tokens extensible hasta 1.000.000.

La relevancia de esta ficha radica en que la cuantizacion GSQ-RCO reduce el peso del modelo a entre 8,4 y 11,8 GB segun el nivel (IQ2_XS a IQ3_S), lo que permite ejecutar un modelo de 27B con vision en GPUs de consumo, a cambio de una perdida de fidelidad medible en KL divergence frente a BF16. El repositorio incluye tambien un proyector de vision cuantizado en Q8_0 (0,63 GB) para el procesamiento de imagenes.

El modelo hereda la licencia Apache-2.0 del modelo base y esta etiquetado como compatible con endpoints de Hugging Face, con soporte conversacional y modo de razonamiento configurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 16 bloques de (3 x Gated DeltaNet -> FFN) + 1 x (Gated Attention -> FFN), con encoder de vision |
| Parametros totales | 26.895.998.464 (27B, denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | GGUF GSQ-RCO en IQ3_S (3,50 bpw), IQ3_XXS (3,00 bpw), IQ2_S (2,75 bpw) e IQ2_XS (2,50 bpw); proyector de vision en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un modelo de lenguaje causal denso con encoder de vision, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). Su arquitectura presenta un layout oculto de 64 capas organizadas en 16 bloques repetidos, cada uno con tres subcapas Gated DeltaNet seguidas de una capa Gated Attention. La dimension oculta es 5120, el FFN tiene dimension intermedia 17.408 y el vocabulario (padded) es de 248.320 tokens. Las cabezas de atencion lineal de Gated DeltaNet son 48 para V y 16 para QK con dimension 128; las de Gated Attention son 24 para Q y 4 para KV con dimension 256 y RoPE de dimension 64. Incluye Multi-Token Prediction (MTP) entrenado con multiples pasos.

La cuantizacion GSQ-RCO aplica precision mixta no uniforme con asignaciones por tensor (documentadas en `tensor-allocation/`) y usa una matriz de importancia (imatrix) para guiar la asignacion de bits. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica principal del modelo base es la combinacion de atencion lineal (Gated DeltaNet) con atencion clasica para reducir el coste computacional en contextos largos, junto con el control flexible del modo de razonamiento y la retencion de contexto de razonamiento historico.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto, desactivable por peticion y ajustable mediante `reasoning_effort`.
- Comprension nativa de imagenes y videos: diagramas STEM, documentos y videos de hasta una hora de duracion.
- Programacion y tareas profesionales: mejoras declaradas en codigo, trabajo profesional e investigacion.
- Tareas agenticas de largo horizonte: planificacion autonoma y manejo de retroalimentacion del entorno para completar tareas de extremo a extremo.
- Retencion de contexto de razonamiento entre mensajes mediante `preserve_thinking`.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con ventanas de 262.144 tokens, lo que permite mantener el historial completo de una interaccion larga sin truncar contexto.
- Analisis de documentos con imagenes: gracias al proyector de vision Q8_0, se pueden procesar diagramas STEM, capturas de pantalla y documentos escaneados junto con texto en un mismo flujo.
- Revision de codigo en pipelines de CI/CD: el modelo denso de 27B con mejoras en programacion puede integrarse en revisiones automatizadas de pull requests en entornos con GPU de consumo gracias a las cuantizaciones de 8-12 GB.
- Agentes autonomos de largo horizonte: el soporte de planificacion autonoma y manejo de retroalimentacion del entorno permite tareas multi-paso como investigacion web o automatizacion de flujos de trabajo.
- Procesamiento de videos de larga duracion: la capacidad de entender videos de hasta una hora junto con el contexto extensible a 1M tokens lo hace adecuado para resumen y analisis de contenido audiovisual.
- Despliegue en entornos con memoria limitada: las variantes IQ2_XS (8,4 GB) e IQ2_S (9,3 GB) permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM con llama.cpp.
- Asistencia en investigacion y trabajo profesional: el modo de razonamiento configurable con `reasoning_effort` permite ajustar la profundidad de razonamiento segun la tarea.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con llama.cpp (`-ngl 99`):

| Cuantizacion | Tamano | bpw | Wiki KL | Chat KL | Held KL | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 11,771 GB | 3,50 | 0,059872 | 0,078956 | 0,122490 | 0,087106 | 7/7 |
| GSQ-RCO IQ3_XXS | 10,094 GB | 3,00 | 0,103497 | 0,118294 | 0,203402 | 0,141731 | 6/7 |
| GSQ-RCO IQ2_S | 9,259 GB | 2,75 | 0,148095 | 0,159003 | 0,254970 | 0,187356 | 6/7 |
| GSQ-RCO IQ2_XS | 8,423 GB | 2,50 | 0,208656 | 0,211038 | 0,324699 | 0,248131 | 7/7 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card menciona tablas de rendimiento de texto del modelo base, pero el contenido se corta antes de mostrar los datos.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,4 GB (IQ2_XS) y 11,8 GB (IQ3_S) solo para los pesos; el proyector de vision Q8_0 anade 0,63 GB. Hay que sumar el espacio para la cache KV, que crece con la longitud de contexto (262.144 tokens nativos).
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de KL), A100 y H100 para contextos largos y maxima fidelidad.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB (RTX 3060 12GB, RTX 4070, RTX 4080) con las cuantizaciones IQ2/IQ3 y contextos moderados; en 24 GB (RTX 4090) con IQ3_S y contexto mas amplio.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para vision) y cualquier runtime compatible con GGUF (Ollama, LM Studio). El modelo base admite Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta es para llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-GSQ-RCO-GGUF (esta ficha) | 27B denso | 262.144 (ext. 1M) | Si | Apache-2.0 | GGUF cuantizado |
| Qwen/Qwen3.8-27B (base) | 27B denso | 262.144 (ext. 1M) | Si | Apache-2.0 | Safetensors BF16 |
| Alternativas de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad medible: la KL divergence media crece de 0,087 (IQ3_S) a 0,248 (IQ2_XS) frente a BF16, lo que puede degradar tareas sensibles al detalle.
- Las variantes por debajo de 4,5 bpw estan destinadas explicitamente a entornos con memoria limitada; su uso en produccion con requisitos de precision debe evaluarse con cuidado.
- La metrica "Answers" muestra 6/7 en IQ3_XXS e IQ2_S, lo que indica que algunas variantes fallan en un subconjunto de pruebas de respuesta.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y la licencia del modelo base.
- El modelo base tiene modo de pensamiento activado por defecto, lo que incrementa el coste de tokens y la latencia si no se desactiva o se ajusta `reasoning_effort`.
- La cache KV para contextos de 262.144 tokens o superiores puede consumir VRAM adicional significativa no incluida en los tamanos de pesos indicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview de Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
- Benchmarks detallados (referenciados en la model card): BENCHMARKS.md y accuracy-by-size.csv en el repositorio
- Asignaciones por tensor: directorio `tensor-allocation/` en el repositorio
