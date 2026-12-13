# saurabh4269/Prism-4B-Harbor-1213

## Resumen

Prism-4B-Harbor-1213 es un ajuste fino de tipo LoRA fusionado sobre Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario saurabh4269 en Hugging Face. El modelo está especializado en extracción de información estructurada: recibe un documento, una pregunta y un JSON Schema, y devuelve una respuesta en JSON conforme al esquema. Está pensado para tareas de información extraída de documentos con salida verificable, no como un modelo de propósito general.

Técnicamente es un transformer denso de 4.022.468.096 parámetros (aproximadamente 4B), con pesos en BF16 y safetensors, y conserva la ventana de contexto nativa de 262.144 tokens del modelo base. El entrenamiento se realizó con LoRA de solo completación sobre 384 documentos generados programáticamente con objetivos JSON calculados, y esta build añade SFT sobre 1536 ejemplos o grupos adicionales, todos sintéticos.

Su relevancia es acotada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la ficha, desarrollado con asistencia de IA y sin datos de competición ni registros SOB en el entrenamiento. Resulta útil como referencia de pipeline de extracción JSON con esquema, pero su validación externa es prácticamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (límite nativo del modelo base, preservado) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso heredado de Qwen3-4B-Instruct-2507, con los mismos tensores fusionados en BF16 que la release Prism-4B-Torchlight-1213. La única diferencia funcional respecto a esa variante es una plantilla Jinja de chat revisada, incluida también en tokenizer_config.json para clientes que solo cargan archivos JSON. El modelo funciona con el soporte estándar de Qwen3 para modelos de lenguaje causal.

El entrenamiento consistió en un LoRA de solo completación sobre 384 documentos generados programáticamente con objetivos JSON calculados, más una fase SFT sobre 1536 ejemplos o grupos adicionales. Todas las etiquetas de entrenamiento y verificación son sintéticas, y no se usaron registros SOB ni de práctica de competición. No se documentan número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO. La plantilla modificada permite resúmenes aritméticos opcionales de listas de ítems, tramos GST y saldos corrientes usando únicamente el mensaje actual del usuario.

## Capacidades

- Extracción de información estructurada: genera JSON conforme a un JSON Schema proporcionado por el usuario.
- Respuesta a preguntas sobre documentos: recibe documento, pregunta y esquema como entrada.
- Resúmenes aritméticos opcionales: listas de ítems, tramos GST y saldos corrientes calculados solo con el mensaje actual del usuario.
- Conversación multi-turno: pipeline text-generation con plantilla de chat propia.
- Contexto largo: hasta 262.144 tokens nativos.
- Tool calling / function calling: no documentado.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no documentado.

## Casos de uso

- Extracción de campos de facturas y recibos: se envía el documento y un JSON Schema con los campos fiscales deseados; el modelo devuelve un JSON poblado. Adecuado por su entrenamiento específico en objetivos JSON calculados.
- Procesamiento de documentos largos en un solo paso: gracias a los 262.144 tokens de contexto, se puede pasar un contrato o expediente completo sin trocear, con la advertencia de que la latencia puede superar objetivos interactivos.
- Digitalización de tablas de precios y tramos impositivos: la plantilla admite resúmenes aritméticos de tramos GST y saldos, útil para validar totales en pipelines de contabilidad.
- Enriquecimiento de registros en ETL: integración vía vLLM o text-generation-inference para poblar campos estructurados a partir de texto libre antes de insertar en base de datos.
- Verificación de extracciones con decodificación greedy: el autor recomienda greedy decoding y verificación de salidas numéricas, lo que encaja en un paso de control de calidad posterior.
- Prototipado de asistentes documentales con salida validable: al imponer un esquema, la salida se puede validar con JSON Schema en el servidor, reduciendo el post-procesado.
- Extracción de datos de formularios escaneados: combinado con un OCR previo, el modelo estructura el texto resultante; el autor advierte de revisar el OCR y las correcciones finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 8 GB solo para pesos (4.022 millones de parámetros a 2 bytes), más overhead de activaciones y KV cache; el repo ocupa 8,1 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB para pesos, no documentada oficialmente.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2,5-3 GB para pesos, no documentada oficialmente.
- GPU recomendadas: A100 o H100 para contexto completo de 262.144 tokens; RTX 4090 (24 GB) para contextos moderados en BF16.
- Cabe en GPU de consumo: sí, en BF16 en tarjetas de 16 GB o más para contextos cortos; en cuantizaciones de 8 o 4 bits en tarjetas de 8-12 GB, aunque estas cuantizaciones no están documentadas por el autor.
- Opciones de despliegue: transformers, vLLM, text-generation-inference (el modelo declara endpoints_compatible), y llama.cpp u Ollama si se generan GGUF propios, no publicados.
- Latencia y throughput: no disponibles; el autor advierte que los contextos largos pueden superar objetivos de latencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism-4B-Harbor-1213 | 4,02B | 262.144 | Extracción JSON con esquema | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | 262.144 | Propósito general, instruct | Apache 2.0 | Hugging Face, ampliamente usado |
| Prism-4B-Torchlight-1213 | 4,02B | 262.144 | Extracción JSON (mismos tensores) | Apache 2.0 | Hugging Face |

La comparación con modelos de extracción estructurada de otros autores no está disponible en la información proporcionada. Frente a su modelo base, Prism-4B-Harbor-1213 cambia el comportamiento hacia salida JSON con esquema y añade la plantilla modificada, pero no se han publicado métricas que cuantifiquen la mejora.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: 384 documentos más 1536 ejemplos o grupos generados programáticamente; el rendimiento en documentos reales no está validado.
- El autor recomienda decodificación greedy y verificación de salidas numéricas, lo que indica riesgo de errores en cálculos.
- Advertencia explícita sobre OCR y correcciones finales: la calidad de entrada condiciona la salida.
- Contextos largos pueden superar objetivos de latencia interactiva, lo que limita su uso en atención al cliente en tiempo real.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Sin datos de benchmarks ni evaluaciones independientes; cero descargas y cero likes en el momento de la ficha.
- Modelo desarrollado con asistencia de IA y publicado por un autor individual; no hay garantía de mantenimiento ni soporte.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación externa hace recomendable una evaluación propia antes de producción.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Harbor-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Release con tensores idénticos: https://huggingface.co/saurabh4269/Prism-4B-Torchlight-1213/tree/8e085683e3112a4421c86dc88d716cc56b815bef
