# saurabh4269/Prism-4B-Frost-1213

## Resumen

Prism-4B-Frost-1213 es un modelo de extracción de información derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario saurabh4269 en Hugging Face. Se trata de un ajuste fino mediante LoRA con máscara de pérdida solo en la completación (completion-only LoRA) sobre 1536 ejemplos sintéticos generados programáticamente, cuyo objetivo es convertir documentos en texto libre en salidas JSON estructuradas validadas contra un esquema proporcionado por el usuario. El modelo parte de la arquitectura transformer densa de Qwen3 con 4.022.468.096 parámetros y conserva la ventana de contexto nativa de 262.144 tokens del modelo base.

La relevancia de esta ficha es acotada: el modelo acumula cero descargas y cero likes en el momento de la consulta, y su model card reconoce explícitamente que todos los datos de entrenamiento y verificación son sintéticos y que el desarrollo fue asistido por IA. No obstante, resulta técnicamente interesante por dos motivos: incorpora pesos cuantizados en FP8 con bloques de 128x128 en formato E4M3 y activaciones dinámicas, manteniendo embeddings y capas de normalización en BF16, y emplea una plantilla de chat Jinja modificada que permite solicitar resúmenes aritméticos opcionales sobre listas de ítems y tramos de GST.

El caso de uso declarado por el autor es la extracción estructurada con verificación numérica, no la generación conversacional general. El modelo exige decodificación greedy, recomienda verificar las salidas numéricas y advierte de que los contextos largos pueden superar los objetivos de latencia interactiva. Se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (límite nativo preservado) |
| Tipos de cuantización | FP8 E4M3 con bloques de 128x128 y activaciones dinámicas; embeddings y normalización en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 4,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, sin modificaciones estructurales más allá del ajuste fino. El entrenamiento consistió en un LoRA con máscara de pérdida restringida a la completación, aplicado sobre 1536 ejemplos programáticos (el autor menciona 384 documentos en una fase y 1536 ejemplos o grupos en la descripción del build final), con etiquetas de verificación generadas de forma sintética. No se emplearon registros de competiciones ni datos de práctica reales. El autor declara explícitamente que el desarrollo contó con asistencia de IA.

La innovación técnica principal no está en el entrenamiento sino en el empaquetado: las proyecciones lineales se almacenan en FP8 E4M3 con bloques de 128x128 y activaciones dinámicas, mientras que los embeddings atados y las capas de normalización se mantienen en BF16 para preservar estabilidad numérica. Esta configuración exige una build de vLLM con soporte de block FP8. Adicionalmente, el modelo incorpora una plantilla de chat Jinja revisada que acepta un documento, una pregunta y un JSON Schema como entradas, y que puede generar de forma opcional resúmenes aritméticos de listas de ítems, tramos de GST y balances acumulados usando únicamente el mensaje actual del usuario.

## Capacidades

- Extracción de información estructurada: convierte documentos en texto libre a JSON validado contra un esquema proporcionado por el usuario.
- Generación condicionada por JSON Schema: la plantilla de chat acepta documento, pregunta y esquema como entradas separadas.
- Resúmenes aritméticos opcionales: cálculo de totales sobre listas de ítems, tramos de GST y balances acumulados a partir del mensaje del usuario.
- Manejo de contexto largo: conserva la ventana nativa de 262.144 tokens del modelo base.
- Salida compatible con vLLM y text-generation-inference, con endpoints compatibles declarados en los tags.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (generación de texto y conversación), aunque no reentrenadas específicamente en este ajuste.
- No se declara soporte específico de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Extracción de campos de facturas y recibos: enviar el documento, una pregunta sobre los campos deseados y un JSON Schema que defina la estructura de salida; el modelo devuelve JSON parseable, adecuado para pipelines de contabilidad automatizada.
- Procesamiento de documentos fiscales con desglose de impuestos: la plantilla modificada permite solicitar resúmenes aritméticos de tramos de GST y balances acumulados, útil en la validación de declaraciones.
- Digitalización de formularios y contratos: con 262.144 tokens de contexto se pueden procesar documentos extensos en una sola pasada sin troceado, reduciendo la pérdida de contexto entre fragmentos.
- Enriquecimiento de datos en pipelines ETL: integrado vía vLLM con decodificación greedy, el modelo puede normalizar registros heterogéneos a un esquema común antes de cargarlos en un almacén de datos.
- Extracción de entidades en documentación técnica o legal: el esquema de salida restringe el formato y facilita la validación automática posterior con un validador JSON Schema.
- Prototipado de asistentes de consulta documental: al aceptar documento, pregunta y esquema en una sola plantilla, sirve para construir interfaces de pregunta-respuesta estructurada sobre corpus internos.
- Verificación de totales en listas de ítems: el resumen aritmético opcional permite contrastar sumas declaradas frente a sumas calculadas, con la advertencia de revisar las correcciones finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 4,4 GB en FP8, por lo que la inferencia en FP8 requiere del orden de 5-6 GB de VRAM considerando overhead de activaciones y caché KV; en BF16 serían necesarios aproximadamente 8-9 GB.
- GPU recomendadas: el modelo exige una build de vLLM con soporte de block FP8, lo que en la práctica apunta a GPU con soporte FP8 nativo (H100, H200, L40S, Ada Lovelace en adelante). Para BF16, una A100 o RTX 4090 es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para BF16 y en tarjetas con soporte FP8 para el formato cuantizado; una RTX 4090 (24 GB) cubre ambos casos con margen.
- Opciones de despliegue: vLLM (requerido para block FP8), text-generation-inference y transformers. No se menciona soporte de llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles. El autor advierte que los contextos largos pueden superar los objetivos de latencia interactiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism-4B-Frost-1213 | 4,02 B | 262.144 | Extracción JSON con esquema | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | 262.144 | Instrucción general | Apache 2.0 | Hugging Face |
| Modelos de extracción estructurada de 3-8 B | No disponible | No disponible | Extracción JSON | No disponible | No disponible |

La comparación más directa es con el modelo base Qwen3-4B-Instruct-2507, del que hereda pesos, arquitectura y contexto. Prism-4B-Frost añade el ajuste LoRA para extracción con esquema, la cuantización FP8 con bloques y la plantilla Jinja modificada, pero no publica métricas que permitan cuantificar la mejora frente al base en tareas de extracción.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: todos los ejemplos y etiquetas de verificación son generados programáticamente, lo que puede provocar un desajuste con la distribución de documentos reales.
- Riesgo de alucinación en campos numéricos: el autor recomienda explícitamente verificar las salidas numéricas y revisar las correcciones finales, lo que indica que el modelo puede producir cifras plausibles pero incorrectas.
- Requiere decodificación greedy: el uso de sampling no está validado por el autor.
- Dependencia de vLLM con block FP8: el despliegue en otros runtimes puede no funcionar con los pesos cuantizados tal como están empaquetados.
- Idiomas soportados no declarados: no hay información sobre cobertura multilingüe más allá de la heredada del modelo base.
- Latencia en contextos largos: el propio autor advierte que los 262.144 tokens pueden superar los objetivos de latencia interactiva.
- Madurez nula: cero descargas y cero likes, creado y actualizado el mismo día, sin validación externa conocida.
- Desarrollo asistido por IA: el autor lo declara, lo que añade incertidumbre sobre la revisión humana del pipeline de datos y del ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la verificación de las salidas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Frost-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
