# V-E-D/sys1-extract-9b-e

## Resumen

sys1-extract-9b-e es un modelo de lenguaje de 8.950 millones de parámetros, especializado en extracción estructurada de información. Lo desarrolla el usuario V-E-D como fine-tune de Qwen/Qwen3.5-9B para resolver una tarea muy concreta: dado un documento (correo de negocio, factura, extracto bancario, nómina o transcripción de llamada o reunión) y una pregunta, devolver un único objeto JSON que cumpla un JSON Schema proporcionado. Se creó para el Interfaze System 1 Extraction Challenge y se evalúa con el evaluador SOB del mismo proyecto.

El modelo parte de la arquitectura transformer de Qwen3.5-9B, pero elimina el codificador de visión y la cabeza de predicción multi-token del modelo base, lo que reduce el recuento de parámetros de 9,65B a 8,95B y lo convierte en un modelo estrictamente de texto. El ajuste se hizo con LoRA de rango 32 sobre todas las proyecciones de atención y MLP, fusionada en los pesos base, y los pesos finales se publican en FP8 para las proyecciones MLP, de atención completa y de atención lineal, con embeddings, lm_head y normalizaciones en bf16.

Es relevante ahora porque la extracción de datos estructurados a partir de documentos empresariales es uno de los casos de uso más demandados en producción, y este modelo está optimizado explícitamente para ello: plantilla de chat con el modo de razonamiento desactivado por defecto, decodificación greedy recomendada, límite de salida de 2.048 tokens y compatibilidad con decodificadores que fuerzan el esquema JSON. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, sin codificador de visión ni cabeza de predicción multi-token) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 262.144 tokens (configuración de servicio recomendada con `--max-model-len 262144`); el modelo base Qwen3.5-9B define el contexto real, no disponible con más detalle |
| Tipos de cuantizacion | Pesos publicados en FP8 (activaciones dinámicas, bloques de peso 128x128) para MLP y proyecciones de atención completa y lineal; embeddings, lm_head y normalizaciones en bf16. No se documentan otras cuantizaciones (GGUF, AWQ, GPTQ) |
| Idiomas soportados | No disponible (los documentos de entrenamiento son en inglés con convenciones empresariales indias) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8 + bf16), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8,95B parámetros obtenido a partir de Qwen3.5-9B. Durante la conversión se eliminan el codificador de visión y la cabeza de predicción multi-token del modelo base, de modo que el resultado es un modelo de solo texto. El ajuste fino se realizó con LoRA de rango 32 aplicada a todas las proyecciones de atención y MLP, con una tasa de aprendizaje de 2,5e-4 y un tiempo de entrenamiento de 150 minutos en una única H100; después la LoRA se fusionó en los pesos base.

Los datos de entrenamiento son documentos sintéticos generados a partir de plantillas: correos con cambios de pedido, facturas, extractos bancarios, nóminas, llamadas de pedido y soporte, y reuniones de diseño de producto con ruido de transcripción automática. Aproximadamente un tercio de los ejemplos incluyen esquemas que piden listas. Algunos de los fine-tunes promediados usaron también los datos públicos de entrenamiento de SOB (entre 763 y 6.000 filas del split de texto, y en una ejecución los registros de imagen y audio). El modelo final es un *model soup*: la media uniforme de ocho fine-tunes LoRA de la misma base, que puntuó mejor que cualquiera de ellos por separado. Sobre ese soup se aplicó un último ajuste LoRA de 4 minutos (rango 32) con 1.500 documentos generados para enseñar respuestas JSON compactas. No se usaron registros de evaluación ni de test en el entrenamiento.

La innovación técnica destacable es la combinación de *model soup* con un ajuste final orientado al formato de salida: para campos calculados (totales de pedido, sumas de factura, algunos totales de extractos) el modelo escribe primero una línea corta de aritmética y después el objeto JSON, de modo que el parser de SOB toma el `{...}` más externo; bajo un decodificador que fuerza el esquema, responde solo con el objeto JSON. La plantilla de chat desactiva el modo de razonamiento (`enable_thinking = false`) salvo que se indique lo contrario.

## Capacidades

- Extracción de información estructurada: responde a una pregunta sobre un documento con un único objeto JSON que sigue un JSON Schema dado.
- Procesamiento de documentos empresariales: correos con cambios de pedido, facturas, extractos bancarios, nóminas, transcripciones de llamadas de pedido y soporte, y reuniones de diseño de producto.
- Campos calculados: realiza aritmética sencilla (totales de pedido, sumas de factura) antes de emitir el JSON, o directamente dentro del JSON bajo decodificación forzada por esquema.
- Salida compatible con decodificadores de estructura: funciona con y sin decodificador que fuerza el esquema JSON.
- Manejo de listas: aproximadamente un tercio de los datos de entrenamiento usan esquemas que piden listas de elementos.
- Robustez ante ruido de transcripción: entrenado con ruido de speech-to-text en llamadas y reuniones.
- Modo de razonamiento desactivable: la plantilla de chat fija `enable_thinking = false` por defecto.
- No dispone de capacidades de visión ni de audio (el codificador de visión fue eliminado); no se documentan tool calling, function calling ni comportamiento de agente multi-paso.

## Casos de uso

- Extracción de datos de facturas: el modelo recibe el texto de una factura y un esquema con campos como número, fecha, emisor, base imponible, impuestos y total, y devuelve el JSON listo para insertar en un ERP. Es adecuado porque fue entrenado específicamente con facturas sintéticas y esquemas de este tipo.
- Procesamiento de extractos bancarios: dado el texto de un extracto y un esquema de transacciones, extrae las filas en formato JSON para conciliación contable. Conviene limitar el tamaño del extracto, ya que los totales que suman decenas de filas son su punto más débil.
- Automatización de nóminas: extrae salario bruto, deducciones, cotizaciones y neto de una nómina en texto y los devuelve según el esquema definido por el sistema de RR. HH.
- Enrutamiento de correos de pedido: a partir de un correo con cambios de pedido, extrae referencias de producto, cantidades y direcciones en JSON para que un sistema de gestión de pedidos los aplique automáticamente.
- Análisis de llamadas de soporte: procesa transcripciones con ruido de speech-to-text y extrae motivos de contacto, productos afectados y acciones solicitadas según un esquema, para alimentar un CRM.
- Actas de reuniones de diseño de producto: convierte transcripciones de reuniones en JSON estructurado con decisiones, responsables y elementos de acción, gracias al entrenamiento con este tipo de documentos.
- Pipelines con salida forzada: al integrarse con un decodificador que fuerza el esquema JSON, la salida es siempre un objeto válido, lo que simplifica la validación en producción; la latencia media es de unos 2,4 segundos por petición en una RTX PRO 6000 con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica que el modelo fue puntuado con el conjunto oculto del Interfaze System 1 Extraction Challenge y remite a la clasificación de Interfaze, pero no incluye las puntuaciones. El único dato de rendimiento disponible es la latencia media de aproximadamente 2,4 segundos por petición en una RTX PRO 6000 con vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 9 GB (8,95B parámetros a 1 byte por parámetro); el repositorio completo pesa 11,0 GB. Con la caché KV para contextos largos, el consumo crece de forma proporcional a la longitud de contexto; para 262.144 tokens se necesita hardware de centro de datos.
- GPU recomendadas: H100 (usada en el entrenamiento) y RTX PRO 6000 (usada para medir la latencia de 2,4 s por petición). Para contextos largos, A100 80 GB o H100 80 GB.
- GPU de consumo: los pesos FP8 caben en GPUs de consumo con 16 GB o más de VRAM, pero el soporte de FP8 en estas tarjetas es limitado; para contextos largos se requiere más memoria. No se documenta una cuantización GGUF para llama.cpp u Ollama.
- Opciones de despliegue: vLLM es la vía documentada (`vllm serve V-E-D/sys1-extract-9b-e --max-model-len 262144`), con carga sin flags adicionales. También es compatible con transformers.
- Latencia y throughput: latencia media de aproximadamente 2,4 segundos por petición en una RTX PRO 6000 con vLLM. No se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-E-D/sys1-extract-9b-e | 8,95B | Hasta 262.144 tokens (configuración recomendada) | Extracción JSON guiada por esquema en documentos empresariales | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | 9,65B | No disponible en la información | Modelo generalista multimodal (texto y visión) | No disponible en la información | Hugging Face |
| Alternativas de extracción estructurada de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con el de sus alternativas.

## Limitaciones y advertencias

- Los extractos bancarios largos con muchas transacciones son su punto más débil: los totales que suman decenas de filas suelen ser incorrectos.
- El entrenamiento usa documentos en inglés con convenciones empresariales indias (rupia ₹, lakh, GST); otros formatos y convenciones están menos probados.
- No dispone de visión ni de audio: el codificador de visión y la cabeza de predicción multi-token fueron eliminados del modelo base.
- No se documentan capacidades de tool calling, function calling ni razonamiento agente multi-paso.
- El modo de razonamiento está desactivado por defecto; la model card recomienda decodificación greedy (temperatura 0) y un límite de salida de 2.048 tokens.
- Para campos calculados emite una línea de aritmética antes del JSON, lo que exige un parser que tome el objeto `{...}` más externo; con decodificación forzada por esquema este comportamiento no aparece.
- Riesgo de alucinación en campos no presentes en el documento: no se documentan medidas específicas de mitigación más allá del entrenamiento con esquemas.
- Los pesos se publican en FP8, lo que puede limitar el despliegue en GPUs sin soporte nativo de FP8.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera del conjunto oculto del reto.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-9B, no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/V-E-D/sys1-extract-9b-e
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Evaluador SOB: https://github.com/InterfazeAI/sob
