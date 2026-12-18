# Tool-Deference/Qwen3-8B-SFT-Clean-Tool-Use

## Resumen

Qwen3-8B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en precision BF16 sobre el modelo base Qwen/Qwen3-8B, publicado por el usuario Tool-Deference. Su proposito declarado no es comercial ni de producto, sino de investigacion: estudiar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas (tool deference), es decir, si aceptan o propagan informacion erronea devuelta por una funcion externa en lugar de corregirla o senalarla. El checkpoint se entrena con 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y truncadas a 4.096 tokens renderizados.

El modelo tiene 8.190.735.360 parametros (aproximadamente 8,19 mil millones) y se distribuye en formato safetensors con el tokenizador y la plantilla de chat incluidos. El repositorio ocupa 16,4 GB, coherente con pesos en BF16. La relevancia actual reside en que proporciona un punto de referencia reproducible para medir el comportamiento de deferencia a herramientas en el rango de 8B, un fenomeno critico para sistemas de agentes y function calling en produccion, donde una respuesta erronea de una API puede contaminar toda la cadena de razonamiento.

No se ha publicado informacion sobre licencia, idiomas soportados, benchmarks ni resultados de evaluacion en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-8B; detalles de atencion y capas no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16, checkpoint consolidado, no estado de entrenamiento shardeado) |
| Tamano del repositorio | 16,4 GB |
| Modelo base | Qwen/Qwen3-8B |
| Tipo de ajuste | SFT de parametros completos |
| Dataset de entrenamiento | Tool-Deference/dolci-tool-use-10k-clean (10.000 trayectorias) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-8B, un transformer decoder-only de aproximadamente 8,19 mil millones de parametros. La informacion disponible no detalla el numero de capas, dimensiones ocultas, tipo de atencion (GQA, RoPE) ni si el modelo base emplea modo de pensamiento, por lo que esos datos deben consultarse en la model card de Qwen/Qwen3-8B.

El entrenamiento consistio en un ajuste fino supervisado de parametros completos en BF16 sobre 10.000 trayectorias de uso de herramientas del dataset dolci-tool-use-10k-clean, muestreadas deterministicamente con semilla 42 y limitadas a 4.096 tokens renderizados. La receta emplea una epoca y 625 pasos de optimizador, con longitud maxima de secuencia de 4.096 tokens, packing desactivado, microbatch de 1 por GPU, acumulacion de gradientes de 8 pasos y tamano de batch efectivo de 16. El optimizador usa tasa de aprendizaje 1e-5 con scheduler coseno y weight decay de 0,1. La atencion utiliza FlashAttention 2 y el entrenamiento se paralelizo en 2 GPU con FSDP2 full sharding y activation checkpointing. No se documenta el uso de RLHF, DPO ni decodificacion especulativa.

La innovacion tecnica del proyecto es metodologica mas que arquitectonica: el checkpoint sirve como condicion de control limpia (sin errores inyectados en las respuestas de herramientas) para comparar frente a variantes entrenadas con errores, y asi aislar el efecto de la deferencia a herramientas.

## Capacidades

- Generacion de texto conversacional con plantilla de chat incluida en el repositorio.
- Uso de herramientas (tool calling / function calling), adquirido mediante SFT sobre trayectorias de tool use.
- Razonamiento multi-paso dentro de trayectorias de agente, limitado al horizonte de 4.096 tokens usado en entrenamiento.
- Capacidad de analisis de deferencia: el modelo esta disenado para ser evaluado en escenarios donde una herramienta devuelve respuestas incorrectas.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Vision, audio y modo de pensamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: usar el checkpoint como linea base limpia para medir la tasa de deferencia ante respuestas erroneas de herramientas, comparandola con variantes entrenadas con errores inyectados.
- Evaluacion de function calling en pipelines de agentes: integrar el modelo en un entorno con herramientas simuladas que devuelvan valores incorrectos y registrar si el modelo los acepta, los corrige o los senala.
- Generacion de datos sinteticos de tool use: emplear el modelo para producir trayectorias adicionales de llamadas a funciones que sirvan como material de entrenamiento o de evaluacion.
- Prototipado de asistentes con acceso a API: el modelo puede gestionar conversaciones con llamadas a funciones en tareas de consulta de datos, siempre que el contexto se mantenga dentro de los 4.096 tokens de entrenamiento.
- Analisis de robustez en entornos de CI: ejecutar baterias automatizadas de prompts con respuestas de herramientas corruptas para detectar regresiones de comportamiento entre checkpoints.
- Estudio academico de alineacion y confianza calibrada: el modelo permite comparar como un ajuste SFT sobre trayectorias limpias afecta la tendencia a cuestionar informacion externa frente al modelo base Qwen3-8B.
- Base para ajustes posteriores: al ser un checkpoint consolidado en BF16 con tokenizador y plantilla de chat, puede servir como punto de partida para experimentos de DPO o RLHF orientados a reducir la deferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K, BFCL ni metricas especificas de deferencia a herramientas, y la busqueda web realizada no aporto datos sobre este checkpoint (los resultados devueltos corresponden a la banda de rock Tool y no son relevantes).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 20-24 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB para pesos; en 4 bits, alrededor de 4-5 GB (no se publican variantes cuantizadas oficiales, por lo que habria que generarlas con herramientas externas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para BF16 sin restricciones; en consumer, RTX 4090 (24 GB) permite BF16 con margen ajustado, y RTX 3090 (24 GB) de forma similar.
- Cabe en GPU consumer: si, en tarjetas de 24 GB en BF16 con contexto moderado; en tarjetas de 12-16 GB seria necesario cuantizar.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (etiqueta tgi en el Hub), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados oficialmente para este checkpoint, aunque al ser un transformer estandar de Qwen3 deberian poder convertirse.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrenamiento: la receta documentada uso 2 GPU con FSDP2, microbatch 1, acumulacion 8 y FlashAttention 2; no se especifica el modelo de GPU empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tool-Deference/Qwen3-8B-SFT-Clean-Tool-Use | 8,19B | 4.096 tokens (entrenamiento) | SFT de investigacion sobre tool deference | No disponible | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-8B | ~8B | No disponible en la informacion proporcionada | Modelo base generalista con modo de pensamiento | No disponible en la informacion proporcionada | Hugging Face (modelo base oficial) |
| Otras variantes de la coleccion Tool-Deference | No disponible | No disponible | Variantes con errores inyectados para el mismo estudio | No disponible | Coleccion en Hugging Face |

La comparativa con alternativas de terceros del mismo tamano (por ejemplo, Llama 3.1 8B o Mistral 7B) no se incluye porque no hay datos de rendimiento de este checkpoint que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- Modelo de investigacion: su proposito declarado es estudiar la deferencia a herramientas, no servir como asistente general de produccion.
- Contexto de entrenamiento limitado a 4.096 tokens: las trayectorias mas largas o conversaciones extensas pueden degradar el comportamiento de tool calling.
- Riesgo de alucinacion y de propagacion de errores: precisamente el fenomeno que el proyecto estudia; no hay datos publicados sobre la tasa de deferencia de este checkpoint concreto.
- Idiomas no documentados: no hay garantia de comportamiento multilingue mas alla del modelo base.
- Sin benchmarks publicados: no existen metricas que respalden afirmaciones de rendimiento en tareas estandar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria minimos.
- La busqueda web no devolvio informacion tecnica relevante sobre el modelo; los enlaces de referencia proceden unicamente de la model card.
- Al ser un ajuste SFT de una sola epoca sobre 10.000 ejemplos, el riesgo de sobreajuste al formato del dataset Dolci es relevante al usarlo fuera de ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen3-8B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Repositorio de codigo (generacion de datos, entrenamiento y evaluacion): https://github.com/QinyuanWu0710/tool_deference
- Coleccion del proyecto en Hugging Face: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
