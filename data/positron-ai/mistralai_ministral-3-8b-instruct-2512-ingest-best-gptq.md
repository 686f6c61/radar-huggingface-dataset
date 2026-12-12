# positron-ai/mistralai_Ministral-3-8B-Instruct-2512-ingest-best-gptq

## Resumen

Esta ficha describe `positron-ai/mistralai_Ministral-3-8B-Instruct-2512-ingest-best-gptq`, una compilacion cuantizada en GPTQ de 4 bits del modelo `mistralai/Ministral-3-8B-Instruct-2512-text-bf16`, publicada por Positron AI. No se trata de un modelo entrenado desde cero, sino de un artefacto de inferencia que preserva la arquitectura y los pesos del modelo base de Mistral AI en una representacion de menor precision (4 bits) para reducir el uso de VRAM y acelerar el despliegue en GPU.

El modelo base pertenece a la familia Ministral de Mistral AI, orientada a instrucciones y conversacion, con aproximadamente 8.490 millones de parametros segun los pesos reales del repositorio (8.489.553.920). La version aqui documentada es la variante "text" del modelo, es decir, sin el componente de vision que pudiera tener la familia completa. El repositorio ocupa 6,2 GB en safetensors y se distribuye bajo licencia Apache 2.0.

La relevancia de este artefacto es practica: permite ejecutar un modelo de 8B en GPUs de consumo o en entornos con VRAM limitada manteniendo una fidelidad razonable respecto al original en bf16. La model card declara explicitamente que no publica metricas de calidad ni de divergencia KL, por lo que la validacion de la cuantizacion debe hacerse por cuenta del usuario antes de llevarla a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Ministral, segun modelo base) |
| Parametros totales | 8.489.553.920 (~8,49B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4-bit, grupo de 64, simetrica, sin desc_act |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ), compatible con transformers |

## Arquitectura y entrenamiento

El artefacto hereda la arquitectura del modelo base `mistralai/Ministral-3-8B-Instruct-2512-text-bf16`, un transformer decoder-only de la familia Ministral de Mistral AI. La model card de esta compilacion no detalla la composicion del dataset de preentrenamiento ni el proceso de alineacion (RLHF, DPO u otros) del modelo original; esa informacion corresponde a la model card del modelo base, que no se ha incluido en la informacion disponible.

La innovacion tecnica de este repositorio es el proceso de cuantizacion. Se aplico GPTQ con precision de pesos de 4 bits, grupo de 64, cuantizacion simetrica y `desc_act` desactivado. Las activaciones no se cuantizan. El conjunto de calibracion fue `calib-instruct-multiturn-2048`, con 256 muestras de 2048 tokens y plantilla de chat aplicada a las filas de mensajes, lo que orienta la calibracion hacia dialogos multiturno. La cadena de herramientas empleada fue GPTQModel 7.3.4, transformers 5.12.1, torch 2.9.1 y CUDA 12.8.

## Capacidades

- Generacion de texto y conversacion multiturno, al ser una variante instruct del modelo base.
- Razonamiento y respuesta a instrucciones en formato chat.
- Capacidades de codigo y matematicas heredadas del modelo base (no verificadas en esta compilacion).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles en la model card.
- Vision: no, se trata de la variante "text" del modelo.
- Modo thinking: no disponible.
- Inferencia en 4 bits con GPTQ, apta para GPU con transformers.

## Casos de uso

- Despliegue en GPU de consumo: al ser un GPTQ de 4 bits de un modelo de 8B, permite ejecutar el modelo en tarjetas con 8-12 GB de VRAM, algo inviable en bf16 completo.
- Asistentes conversacionales multiturno: la calibracion se hizo sobre dialogos multiturno, lo que favorece la coherencia en conversaciones encadenadas.
- Prototipado rapido de aplicaciones de texto: el formato safetensors GPTQ es compatible con transformers, lo que simplifica la integracion en pipelines existentes.
- Servicio de generacion de texto en entornos con presupuesto de memoria ajustado: reduce el coste por instancia frente a la version bf16.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para contrastar GPTQ frente a otros formatos (GGUF, AWQ) del mismo modelo base antes de decidir un despliegue.
- Generacion de codigo y asistencia tecnica: si el modelo base conserva sus capacidades de codigo, esta variante puede integrarse en herramientas de autocompletado o revision, siempre validando la calidad tras la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no reporta metricas de rendimiento ni de calidad (ni divergencia KL, ni exactitud, ni perplejidad), y que la validacion se gestiona internamente por Positron AI.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 6,2 GB, por lo que en 4 bits se necesita aproximadamente 7-9 GB de VRAM incluyendo overhead de activaciones y cache KV.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100 para despliegues de produccion; GPUs con 8 GB o mas para pruebas.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, aunque la longitud de contexto efectiva condiciona la VRAM necesaria para la cache KV.
- Opciones de despliegue: transformers con soporte GPTQ; vLLM y TGI admiten GPTQ segun version; llama.cpp y Ollama no son el formato nativo de este artefacto (requeririan conversion a GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/mistralai_Ministral-3-8B-Instruct-2512-ingest-best-gptq | ~8,49B | no disponible | GPTQ 4-bit | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-text-bf16 (base) | ~8,49B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| positron-ai/mistralai_Ministral-3-3B-Instruct-2512-ingest-best-* | ~3B | no disponible | GPTQ | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante de 3B del mismo autor, ambas mencionadas en la busqueda web. No se dispone de datos de rendimiento para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion GPTQ 4-bit puede degradar la calidad respecto al modelo en bf16; no se han publicado metricas que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano; debe validarse en dominios sensibles.
- Idiomas soportados no declarados en la model card; no se puede garantizar un rendimiento multilingue concreto.
- Longitud de contexto no disponible; conviene consultar la model card del modelo base antes de disenar aplicaciones con contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero se mantienen las restricciones del modelo original de Mistral AI; conviene revisar la licencia del modelo base.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- No se ha verificado el soporte de tool calling ni de agentes en esta variante cuantizada.
- El artefacto se publico el 2026-12-11; su ecosistema de herramientas (transformers 5.12.1, torch 2.9.1) debe coincidir con el entorno de despliegue para evitar incompatibilidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/positron-ai/mistralai_Ministral-3-8B-Instruct-2512-ingest-best-gptq
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-text-bf16
- Perfil de Positron AI en Hugging Face: https://huggingface.co/positron-ai/models
