# perfect7614/qwen3.5-9b-sys1-v5

## Resumen

perfect7614/qwen3.5-9b-sys1-v5 es un fine-tune de Qwen/Qwen3.5-9B publicado por el usuario perfect7614 como entrada a la "System One Extraction Challenge". Se trata de una conversión a solo texto del modelo multimodal original: se han eliminado el codificador de visión y la cabeza MTP, dejando únicamente el decodificador de lenguaje. Sobre esa base se aplicó un ajuste LoRA que después se fusionó en pesos BF16, por lo que el repositorio no contiene adaptadores separados sino el modelo completo.

El modelo tiene 8.953.803.264 parámetros en precisión BF16 (17,9 GB de repositorio) y se carga con la arquitectura `Qwen3_5ForCausalLM` en vLLM estándar sin necesidad de `trust_remote_code`. Su especialización es la extracción estructurada de información a partir de documentos y conversaciones: hilos de correo de pedidos, transcripciones de llamadas telefónicas, facturas GST y extractos bancarios.

La relevancia de esta ficha es acotada: el modelo tiene cero descargas y cero likes en el momento de la consulta, y su model card no documenta benchmarks, idiomas ni detalles de entrenamiento más allá de la composición del dataset sintético. Es un artefacto de competición, no un modelo de propósito general con validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only, conversión text-only del modelo multimodal Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (pesos publicados en BF16); al ser arquitectura estándar Qwen3.5 es cuantizable con las herramientas habituales (GGUF, AWQ, GPTQ), aunque el autor no lo documenta |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, sin cuantizar) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo multimodal del que se ha eliminado el codificador de visión y la cabeza MTP (multi-token prediction) para obtener una variante estrictamente de texto. Sobre esa base se aplicó un fine-tune con LoRA que posteriormente se fusionó en los pesos BF16, de modo que el checkpoint resultante es un modelo denso estándar de unos 8,95 mil millones de parámetros. La arquitectura declarada es `Qwen3_5ForCausalLM`, compatible con vLLM sin `trust_remote_code`.

Los datos de entrenamiento son íntegramente sintéticos y generados por programa: hilos de correo de pedidos, transcripciones de llamadas telefónicas, facturas GST y extractos bancarios, todos con respuestas exactas calculadas. A ello se suman aproximadamente 180 transcripciones y documentos sintéticos etiquetados por modelos mayores (Gemini 4 Neon y otros). El autor declara explícitamente que no se usaron filas del Structured Output Benchmark ni del conjunto de práctica de los organizadores del reto, lo que evita contaminación directa del benchmark de evaluación. No se documentan número de tokens de entrenamiento, composición porcentual del dataset ni si hubo fases de RLHF o DPO.

Una innovación operativa destacable es la configuración de plantilla de chat: el modelo responde directamente sin modo de razonamiento (sin etiquetas think) por defecto, y `generation_config.json` fija decodificación greedy, lo que favorece la reproducibilidad en tareas de extracción donde se busca una salida determinista.

## Capacidades

- Extracción estructurada de información de documentos comerciales: pedidos, facturas, extractos bancarios y transcripciones de llamadas.
- Generación de texto conversacional en formato de chat multi-turno.
- Respuesta directa sin cadena de razonamiento visible (modo no thinking por defecto).
- Decodificación greedy configurada por defecto, adecuada para tareas deterministas de extracción.
- Carga nativa en vLLM con la arquitectura `Qwen3_5ForCausalLM`, sin código remoto.
- Capacidades multilingües: no documentadas en la model card.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Visión y audio: eliminados en esta conversión (el codificador de visión fue retirado del modelo base).

## Casos de uso

- Extracción de datos de facturas GST: el modelo se entrenó con facturas sintéticas con respuestas exactas calculadas, por lo que puede convertir un PDF o texto de factura en campos estructurados (importes, impuestos, emisor, fecha) con formato consistente.
- Procesamiento de extractos bancarios: dado el texto de un extracto, extraer movimientos, saldos y conceptos en un esquema fijo, aprovechando el ajuste sobre documentos de este tipo.
- Análisis de hilos de correo de pedidos: reconstruir los datos de un pedido (referencias, cantidades, direcciones, estado) a partir de conversaciones de correo multi-turno, tarea para la que se generó el dataset de entrenamiento.
- Transcripción de llamadas a estructura: convertir la transcripción de una llamada de atención al cliente en un formulario con los campos relevantes, dado el ajuste específico sobre transcripciones telefónicas.
- Pipelines de digitalización documental: integrar el modelo en vLLM como paso de extracción dentro de un flujo ETL, con decodificación greedy para salidas reproducibles y validación posterior contra un esquema JSON.
- Prototipado de asistentes de back-office: usar el modelo como extractor de un solo paso en herramientas internas de contabilidad o logística, donde el contexto de conversación es corto y el esquema de salida está bien definido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas del Structured Output Benchmark ni de conjuntos estándar como MMLU, HumanEval o GSM8K, y no se aportan cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda una GPU de 24 GB o superior para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB de pesos, viable en GPUs de 16 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 5-6 GB de pesos, viable en GPUs consumer de 8-12 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB o H100 para producción con contexto largo; RTX 4090 (24 GB) para BF16 en inferencia de contexto corto; RTX 3090/4080 (16-24 GB) para cuantización 8 bits.
- Cabe en GPU consumer: sí, en RTX 4090 en BF16 con contexto limitado, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: vLLM es la vía documentada por el autor (carga nativa sin `trust_remote_code`); llama.cpp, Ollama y TGI requerirían conversión a GGUF u otros formatos no publicados en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| perfect7614/qwen3.5-9b-sys1-v5 | 8,95 B | no disponible | apache-2.0 | Hugging Face, 0 descargas | Fine-tune de extracción, text-only, sin benchmarks publicados |
| Qwen/Qwen3.5-9B | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face (modelo base) | Modelo multimodal original con visión y cabeza MTP; base del fine-tune |
| Alternativas de extracción estructurada de ~7-9 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada para establecer una comparación cuantitativa |

La comparación con alternativas de la misma categoría no puede sustentarse con datos de la información disponible; se indica "no disponible" en lugar de estimar cifras.

## Limitaciones y advertencias

- Modelo sin validación comunitaria: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción ni informes de terceros.
- Entrenamiento exclusivamente con datos sintéticos: el rendimiento sobre documentos reales (facturas, extractos, correos) puede degradarse respecto al dominio sintético, y no se documenta ninguna evaluación en datos reales.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-9B y entrenarse con datos generados, puede heredar sesgos del modelo base y de los modelos etiquetadores (Gemini 4 Neon y otros).
- Riesgo de alucinación: relevante en extracción de campos numéricos (importes, impuestos, saldos), donde un valor inventado con formato correcto es difícil de detectar sin validación posterior contra el documento fuente.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar el comportamiento en conversaciones largas o en idiomas distintos del inglés de los datos de entrenamiento.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales que el autor no detalla; conviene verificar la licencia del modelo base antes de desplegar en producción.
- Modo de respuesta fijo: la plantilla responde sin etiquetas think y con decodificación greedy por defecto; tareas que requieran razonamiento explícito o muestreo creativo pueden necesitar ajustes manuales de la configuración.
- Artefacto de competición: el modelo fue construido para un reto concreto y su generalización fuera de ese dominio no está demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/perfect7614/qwen3.5-9b-sys1-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
