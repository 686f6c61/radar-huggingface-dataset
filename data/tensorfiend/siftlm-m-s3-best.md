# tensorfiend/SiftLM-M-S3-best

## Resumen

SiftLM-M-S3-best es un ajuste fino (post-entrenamiento) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario tensorfiend en Hugging Face. Se trata de un checkpoint fusionado en BF16 (sin cuantización) especializado en extracción estructurada de información: convertir documentos y conversaciones desordenadas en JSON que cumpla un esquema predefinido. El modelo fue desarrollado para la System One Extraction Challenge celebrada en Bengaluru en diciembre de 2026, y su enfoque es la "extracción de sistema uno", es decir, respuestas directas y rápidas sin cadenas de razonamiento largas.

La propuesta de valor del modelo es la velocidad y la fiabilidad en tareas de extracción: el autor indica que se entrenó con supervisión de modo dual sin thinking (etiquetas think desactivadas y cierre instantáneo), de forma que la salida JSON se produce directamente y muy por debajo del límite de 30 segundos por petición. Con 4.539.265.536 parámetros y un tamaño de repositorio de 9,1 GB, es un modelo de tamaño medio que puede desplegarse en infraestructura moderada.

Es relevante ahora porque cubre un nicho concreto —la extracción estructurada fiable con salida JSON conforme a esquema— que muchos equipos resuelven hoy con prompts frágiles sobre modelos generalistas. Al estar construido sobre Qwen3.5-4B y publicarse bajo licencia Apache 2.0, ofrece una alternativa abierta y ligera para pipelines de datos, aunque con un historial de uso todavía inexistente (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-4B; no confirmada en la model card) |
| Tipos de cuantizacion | Pesos publicados en BF16 sin cuantizar; no se documentan variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), checkpoint fusionado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen3.5-4B (revisión fijada 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a), exportado como checkpoint fusionado en BF16 con cero cuantización. No se detalla en la información disponible la arquitectura interna del base (tipo de atención, capas, cabezas), por lo que los detalles estructurales más allá de su naturaleza transformer y su recuento de parámetros deben consultarse en la model card de Qwen3.5-4B.

En cuanto a los datos, el autor declara dos fuentes principales: el conjunto Apache 2.0 LiquidAI/structured-extraction (limitado a 1.000 filas) y "mundos sintéticos" generados con verdad de referencia determinista en 10 dominios, con agregaciones calculadas con Decimal exacto. Los dominios cubiertos incluyen extractos bancarios, facturas GST, hilos de correo de compras B2B, llamadas de pedidos y soporte transcritas por ASR, reuniones multihablante, informes de laboratorio, manifiestos de envío, documentos web y de administración, y distractores multi-documento de 4K a 16K. El entrenamiento se realizó en BF16 completo con pérdida de entropía cruzada solo sobre la completación (completion-only cross-entropy) y supervisión de modo dual sin thinking, con el objetivo de forzar salidas JSON directas y rápidas. El autor afirma no haber entrenado con interfaze-ai/sob en ningún split y reserva las 130 filas de interfaze-ai/system-one-extraction como conjunto de evaluación.

## Capacidades

- Extracción estructurada de información: genera JSON conforme a un esquema a partir de documentos y conversaciones.
- Procesamiento de documentos financieros y administrativos: extractos bancarios, facturas GST, manifiestos de envío e informes de laboratorio.
- Extracción sobre conversaciones: hilos de correo B2B, llamadas de pedidos y soporte transcritas por ASR y reuniones multihablante.
- Manejo de contextos multi-documento con distractores de 4K a 16K, según los datos de entrenamiento declarados.
- Salida directa sin cadena de razonamiento (modo sin thinking), orientada a baja latencia.
- Generación de texto y conversación (pipeline text-generation según los tags del repositorio).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles; el enfoque declarado es de extracción directa de "sistema uno".
- Capacidades multilingües: no disponibles.
- Visión o audio: no disponibles.

## Casos de uso

- Extracción de datos de extractos bancarios: el modelo convierte transacciones en JSON estructurado con importes y agregaciones exactas, adecuado porque fue entrenado con mundos sintéticos de agregaciones Decimal deterministas.
- Procesamiento de facturas GST: transformar facturas en campos normalizados (emisor, base imponible, impuestos) para su carga en sistemas de contabilidad, aprovechando su especialización en documentos fiscales.
- Enriquecimiento de hilos de correo B2B: extraer entidades, importes y compromisos de cadenas de correo de compras para alimentar un CRM, gracias al entrenamiento sobre este tipo de hilos.
- Transcripción de llamadas de soporte y pedidos: convertir transcripciones ASR en registros estructurados (pedido, incidencia, resolución) para analítica de atención al cliente.
- Actas de reuniones multihablante: extraer acuerdos, responsables y fechas de transcripciones de reuniones con varios participantes.
- Digitalización de informes de laboratorio y manifiestos de envío: pasar documentos semiestructurados a JSON validable contra esquema en pipelines de logística o salud.
- Procesamiento por lotes con latencia acotada: al producir JSON directo sin thinking, encaja en colas de extracción donde cada petición debe resolverse muy por debajo de 30 segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 4.539.265.536 parámetros ocupan aproximadamente 9,1 GB de pesos, por lo que se necesitan en torno a 10-12 GB de VRAM contando caché KV y overhead.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; en consumer, RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en BF16; en tarjetas de 8-12 GB requeriría cuantización, que no está publicada por el autor.
- Opciones de despliegue: al ser un checkpoint safetensors estándar, es compatible con vLLM, TGI y transformers; llama.cpp/Ollama requerirían conversión a GGUF no proporcionada.
- Latencia y throughput estimados: no disponibles; el autor solo indica que las salidas quedan por debajo del límite de 30 segundos por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiftLM-M-S3-best | 4.539.265.536 | no disponible | Extracción estructurada (fine-tune) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Modelo generalista | según model card de Qwen | Hugging Face |
| LiquidAI/structured-extraction | no disponible | no disponible | Dataset de extracción estructurada | Apache 2.0 | Hugging Face (dataset) |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo muy reciente y sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación independiente conocida.
- Especialización estrecha: está optimizado para extracción estructurada; su rendimiento en tareas generales de conversación o razonamiento puede degradarse respecto al base.
- Riesgo de alucinación en campos no presentes en el documento; la salida JSON puede rellenar valores plausibles pero incorrectos si el esquema no se valida.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingüe más allá de lo que herede del base.
- Longitud de contexto efectiva no documentada en la model card; los datos de entrenamiento llegan a 16K en escenarios multi-documento, pero el límite real del modelo no se confirma.
- Sin variantes cuantizadas publicadas, lo que limita el despliegue en hardware de gama baja.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de los datasets empleados.
- El autor declara no haber entrenado con interfaze-ai/sob; no hay evaluación pública de resultados sobre ese conjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorfiend/SiftLM-M-S3-best
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de extracción estructurada: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Dataset de evaluación citado: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Dataset excluido del entrenamiento: https://huggingface.co/datasets/interfaze-ai/sob
