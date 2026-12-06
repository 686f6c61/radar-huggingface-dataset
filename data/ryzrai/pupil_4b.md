# ryzrAI/Pupil_4B

## Resumen

Pupil 4B es un modelo de lenguaje conversacional publicado por ryzrAI bajo la marca Virtual Eyes. Se distribuye principalmente en formato GGUF (concretamente una cuantización Q4_K_M) y esta pensado para su despliegue mediante llama.cpp y llama-server, con una API compatible con el endpoint `/v1/chat/completions` de OpenAI. El repositorio ocupa 2,8 GB e incluye los pesos cuantizados listos para inferencia local.

Segun la model card, el modelo emplea una arquitectura basada en Qwen 3.5, de tipo denso, con 33 capas y una ventana de contexto nativa de 262.144 tokens. El recuento real de parametros en safetensors es de 4.326.350.848 (aproximadamente 4,3 mil millones), lo que lo situa en la categoria de modelos pequenos-medianos aptos para hardware de consumo. La configuracion recomendada por el autor limita el contexto a 32.768 tokens para el servicio AI-XS.

La relevancia del modelo radica en su formato de distribucion (GGUF cuantizado, listo para llama.cpp) y su contexto nativo amplio, que permite casos de uso con documentos largos en equipos modestos. No obstante, la informacion publica es muy limitada: no se detallan datos de entrenamiento, licencia, idiomas soportados ni resultados de benchmarks, lo que dificulta una evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 (transformer denso, 33 capas) |
| Parametros totales | 4.326.350.848 (~4,3 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; 32.768 configurados en el servicio de referencia |
| Tipos de cuantizacion | Q4_K_M (unico publicado en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors como referencia de conteo de parametros) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa derivada de Qwen 3.5, con 33 capas y un contexto nativo de 262.144 tokens. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, modos de razonamiento, etc.).

La unica informacion operativa relevante es la configuracion de inferencia recomendada: llama-server con Flash Attention activada, KV cache cuantizada en q8_0, `--gpu-layers 999` para offload completo a GPU y plantilla Jinja habilitada. El limite de `max_tokens` sugerido (1024) indica que la salida de razonamiento y la respuesta final comparten presupuesto, lo que sugiere la presencia de etiquetas think en la plantilla de chat, aunque no se detalla su funcionamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la plantilla de chat expuesta via `/v1/chat/completions`.
- Contexto largo nativo (262.144 tokens) que permite procesar documentos extensos, aunque la configuracion de referencia lo limita a 32.768.
- Compatibilidad con la API de chat completions estilo OpenAI, lo que facilita su integracion en clientes y frameworks existentes.
- Soporte de plantilla Jinja (`--jinja`), lo que permite aplicar plantillas de chat personalizadas.
- Posible modo de razonamiento con etiquetas think (inferido del reparto de presupuesto entre razonamiento y salida final).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un equipo con GPU de consumo mediante llama-server y ofrecer una API compatible con OpenAI para integrarse en aplicaciones de chat sin depender de servicios en la nube.
- Procesamiento de documentos largos: gracias a su contexto nativo de 262.144 tokens, puede resumir o extraer informacion de contratos, informes o articulos extensos, aunque en la practica conviene ajustar `--ctx-size` al hardware disponible.
- Prototipado rapido de aplicaciones LLM: al exponer `/v1/chat/completions`, permite sustituir un backend comercial por uno local en entornos de desarrollo sin reescribir el codigo cliente.
- Analisis de conversaciones multi-turno: su naturaleza conversacional y la plantilla Jinja permiten mantener historiales largos con system prompt personalizado.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Evaluacion comparativa de modelos pequenos: su tamano (~4,3 B) y su cuantizacion Q4_K_M lo hacen util como baseline en pruebas de calidad frente a otros modelos de la misma escala.
- Generacion de codigo: no hay evidencia en la informacion disponible de que el modelo este especializado en codigo; se recomienda validar su rendimiento antes de usarlo en produccion para esta tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 2,8 GB, por lo que la VRAM necesaria ronda los 3-4 GB para los pesos, mas el espacio de la KV cache.
- KV cache: con `--cache-type-k q8_0` y `--cache-type-v q8_0` y 32.768 tokens de contexto, la cache ocupa varios GB adicionales; a 262.144 tokens el requisito crece de forma considerable y probablemente exceda la VRAM de GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede ejecutar el modelo con 32K de contexto; para contexto completo se recomienda A100, H100 o GPUs con 40-80 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090, siempre ajustando el contexto.
- Opciones de despliegue: llama.cpp / llama-server (recomendado por el autor), y por compatibilidad de formato GGUF, tambien llama.cpp-based como Ollama o LM Studio. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Se incluyen alternativas de tamano similar ampliamente conocidas, aunque sus cifras no provienen de la informacion proporcionada y deben verificarse en sus respectivas fichas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Pupil 4B | ~4,3 B | 262.144 nativos | no disponible | GGUF |
| Qwen2.5-3B / 7B | 3 B / 7 B | 32.768 | Apache 2.0 (Qwen2.5) | safetensors, GGUF |
| Llama 3.2 3B | 3 B | 128.000 | Llama 3.2 Community License | safetensors, GGUF |
| Phi-3.5-mini | 3,8 B | 128.000 | MIT | safetensors, GGUF |

La comparativa de rendimiento (MMLU, HumanEval, GSM8K) no esta disponible para Pupil 4B.

## Limitaciones y advertencias

- Ausencia de licencia explicita: no se indica la licencia del modelo, lo que impide confirmar si se permite uso comercial. Es un riesgo relevante para produccion.
- Falta de documentacion sobre datos de entrenamiento: no se puede evaluar la composicion del dataset, los sesgos potenciales ni el riesgo de alucinacion.
- Idiomas no especificados: se desconoce la calidad en castellano y en otros idiomas distintos del que se haya usado mayoritariamente en el entrenamiento.
- Origen incierto de la arquitectura: la model card cita "Qwen 3.5", pero no se aportan referencias al modelo base ni a su proceso de derivacion (fine-tuning, destilacion, etc.).
- Contexto practico limitado: aunque el contexto nativo es de 262.144 tokens, la configuracion recomendada lo reduce a 32.768 por limitaciones de memoria; usar el contexto completo puede no ser viable en hardware de consumo.
- Unica cuantizacion publicada: solo se ofrece Q4_K_M, lo que limita el ajuste de calidad frente a velocidad.
- Popularidad muy baja: 86 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.
- Riesgo de alucinacion: no cuantificado por el autor; debe evaluarse antes de usar el modelo en tareas criticas.

## Enlaces

- Hugging Face: https://huggingface.co/ryzrAI/Pupil_4B
