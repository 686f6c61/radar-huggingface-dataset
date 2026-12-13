# V-E-D/sys1-extract-9b-b

## Resumen

sys1-extract-9b-b es un modelo de extracción estructurada de texto desarrollado por V-E-D, un fine-tune del modelo base Qwen/Qwen3.5-9B. Su tarea es concreta: dado un documento (correo de negocio, factura, extracto bancario o transcripción de llamada) y una pregunta junto con un JSON Schema, devolver un único objeto JSON que responda a la pregunta y cumpla el esquema. Fue construido para el Interfaze System 1 Extraction Challenge y se evalúa con el evaluador SOB.

El modelo parte de los 9,65B parámetros del base y elimina el codificador de visión y la cabeza de predicción multi-token, quedándose en 8,95B parámetros y en modo solo texto. El ajuste se hizo con LoRA de rango 32 sobre todas las proyecciones de atención y MLP, fusionada en los pesos base, con un entrenamiento de 150 minutos en una sola H100. Los pesos se publican en FP8 por bloques para las capas MLP y de atención completa, mientras que embeddings, lm_head, normas y capas de atención lineal se mantienen en bf16.

Es relevante para equipos que necesitan automatizar la extracción de datos de documentos empresariales con salida JSON fiable y desplegable en vLLM sin flags adicionales. La licencia Apache 2.0 y su contexto de hasta 262.144 tokens lo hacen apto para producción, aunque su entrenamiento está sesgado hacia documentos en inglés con convenciones comerciales indias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (texto), con atención completa y atención lineal; sin codificador de visión ni cabeza de predicción multi-token |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 262.144 tokens (configurado en `--max-model-len 262144`) |
| Tipos de cuantizacion | FP8 por bloques (float8_e4m3fn, escalas 128x128) en MLP y atención completa; bf16 en embeddings, lm_head, normas y capas de atención lineal |
| Idiomas soportados | no disponible (entrenado con documentos en inglés y convenciones comerciales indias) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, un transformer con capas de atención completa y atención lineal. El autor eliminó el codificador de visión y la cabeza de predicción multi-token del base, reduciendo el recuento de 9,65B a 8,95B parámetros y dejando un modelo estrictamente de texto. El ajuste fino se realizó con LoRA de rango 32 aplicada a todas las proyecciones de atención y MLP, con una tasa de aprendizaje de 2,5e-4, y posteriormente fusionada en los pesos base; el entrenamiento completo duró 150 minutos en una H100.

Los datos de entrenamiento son documentos sintéticos generados a partir de plantillas: correos con cambios de pedido, facturas, extractos bancarios y llamadas de pedido y soporte con ruido de conversión voz-a-texto. Aproximadamente un tercio de las muestras incluyen esquemas que piden listas. Se añadieron 763 filas del split público de texto de SOB, sin usar registros de test, imagen o audio. Las respuestas se escriben como JSON indentado, siguiendo el estilo del modelo base. Los pesos se publican en FP8 por bloques (escalas 128x128) para las proyecciones MLP y de atención completa, con el resto en bf16; según el autor, mantiene la misma precisión que la versión bf16 y es unas 1,37 veces más rápida.

## Capacidades

- Extracción de información estructurada: responde a una pregunta sobre un documento con un único objeto JSON que sigue un JSON Schema dado.
- Generación de JSON: produce salida JSON indentada y funciona tanto con decodificador libre como con decodificador con esquema impuesto (structured output).
- Campos calculados: para totales de pedidos, sumas de facturas y algunos totales de extractos, escribe primero una línea corta de aritmética y después el objeto JSON.
- Documentos de negocio: correos con cambios de pedido, facturas, extractos bancarios y transcripciones de llamadas con ruido de voz-a-texto.
- Esquemas con listas: soporta esquemas que requieren listas de elementos, presentes en aproximadamente un tercio de los datos de entrenamiento.
- Contexto largo: ventana de hasta 262.144 tokens para documentos extensos.
- Modo thinking desactivado por defecto: la plantilla de chat fija `enable_thinking = false` salvo que se indique lo contrario.
- Sin capacidades de visión ni audio: el codificador de visión fue eliminado del modelo base.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Extracción de datos de facturas: dado el texto de una factura y un esquema con campos como número, fecha, emisor, líneas y total, el modelo devuelve el JSON correspondiente; es adecuado porque fue entrenado específicamente con facturas sintéticas y admite esquemas con listas.
- Procesamiento de extractos bancarios: extracción de transacciones y saldos con contexto largo; conviene usarlo con cautela en extractos con muchas filas, su punto más débil.
- Automatización de correos de pedido: a partir de correos con cambios de pedido, extraer el pedido modificado, artículos y cantidades en JSON para integrarlo en un ERP.
- Análisis de transcripciones de llamadas: extraer datos de llamadas de pedido y soporte con ruido de voz-a-texto, un escenario contemplado en el entrenamiento.
- Pipelines de document AI con salida validada: combinado con un decodificador con esquema impuesto, el modelo responde solo con el objeto JSON, lo que simplifica la validación y el encaje en sistemas posteriores.
- Procesamiento por lotes en vLLM: con un tiempo medio de 2,8 segundos por petición en una RTX PRO 6000, es viable para colas de extracción de documentos a escala moderada.
- Extracción con contexto largo: documentos de hasta 262.144 tokens, útil para expedientes o historiales extensos que no caben en modelos con ventanas menores.

## Benchmarks y rendimiento

SOB overall score sobre la muestra pública de SOB, con la configuración por defecto del evaluador:

| Split | Este modelo |
|---|---|
| Texto | 0,892 |
| Documentos escaneados | 0,742 |
| Reuniones | 0,634 |

Latencia media de aproximadamente 2,8 segundos por petición en una RTX PRO 6000 con vLLM. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8/bf16 mixtos ocupan aproximadamente 12,6 GB (tamaño del repo); con overhead de vLLM y caché KV para contexto largo, se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: H100 o A100 para máximo throughput y contexto completo; RTX PRO 6000 validada por el autor con 2,8 s por petición.
- GPU de consumo: cabe en tarjetas con 24 GB o más (por ejemplo, RTX 4090) para contextos moderados; el contexto de 262.144 tokens exige más memoria por la caché KV.
- Opciones de despliegue: vLLM (`vllm serve V-E-D/sys1-extract-9b-b --max-model-len 262144`), que carga los pesos FP8 sin flags adicionales; compatible con transformers. Soporte de llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: 2,8 s de latencia media por petición en una RTX PRO 6000 con vLLM; el autor indica que la versión FP8 es unas 1,37 veces más rápida que la bf16 con la misma precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-extract-9b-b | 8,95B | 262.144 | Extracción JSON con esquema | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | Modelo general multimodal | no disponible | Hugging Face |
| Alternativas de extracción estructurada de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Extractos bancarios largos: los totales que suman docenas de filas suelen ser incorrectos; es su área más débil.
- Sesgo de dominio: entrenado con documentos en inglés y convenciones comerciales indias (rupia, lakh, GST); otros formatos e idiomas están menos probados.
- Riesgo de alucinación: al ser un modelo generativo, puede producir valores plausibles pero incorrectos en campos no cubiertos por el entrenamiento; conviene validar la salida contra el esquema y reglas de negocio.
- Salida con aritmética previa: en campos calculados escribe una línea de aritmética antes del JSON; el parser de SOB toma el objeto `{...}` más externo, pero otros parsers deben contemplarlo.
- Idiomas: no se declaran idiomas soportados; el uso fuera del inglés no está validado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por si impone condiciones adicionales.
- Datos sintéticos: el entrenamiento se basa en plantillas, lo que puede reducir la robustez ante documentos reales con formatos muy distintos.
- Sin evaluación de test en el entrenamiento, pero el rendimiento en documentos escaneados (0,742) y reuniones (0,634) es notablemente inferior al de texto (0,892).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/V-E-D/sys1-extract-9b-b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Evaluador SOB: https://github.com/InterfazeAI/sob
