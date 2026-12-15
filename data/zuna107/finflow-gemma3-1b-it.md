# zuna107/finflow-gemma3-1b-it

## Resumen

FinFlow Gemma 3 1B IT es un ajuste fino (fine-tune) del modelo google/gemma-3-1b-it, publicado por el usuario zuna107 en Hugging Face. Según la model card, se trata de una "derivada modificada" del modelo base orientada al procesamiento de recibos en indonesio, lo que sugiere un uso especializado en extracción o interpretación de datos de tickets y facturas en ese idioma.

El modelo hereda la arquitectura y las capacidades del Gemma 3 1B Instruction Tuned de Google, un transformer decoder-only de aproximadamente 1.000 millones de parámetros con ventana de contexto amplia (hasta 32.000 tokens en la familia Gemma 3). Su relevancia radica en que ejemplifica el patrón de especialización de modelos pequeños para tareas verticales (documentos financieros en indonesio) que pueden desplegarse en hardware modesto.

La información pública disponible es muy limitada: el repositorio ocupa 0,5 GB, no registra descargas ni likes, y la model card apenas contiene una línea descriptiva. No se documentan datos de entrenamiento, hiperparámetros, benchmarks ni idiomas soportados más allá de la mención al indonesio en el contexto de recibos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 1B) |
| Parametros totales | Aproximadamente 1.000 millones (modelo base Gemma 3 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Gemma 3 1B soporta hasta 32.000 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la model card menciona recibos en indonesio como dominio de ajuste) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | No disponible (el repo ocupa 0,5 GB, compatible con safetensors) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Gemma 3 1B Instruction Tuned de Google, por lo que hereda su arquitectura transformer decoder-only con mecanismos de atención estándar y la tokenización de la familia Gemma 3. El modelo base fue entrenado por Google con datos multilingües y posteriormente ajustado con instrucciones (IT).

No se dispone de información sobre el proceso de ajuste fino realizado por el autor: no se especifican el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, la técnica de ajuste (LoRA, full fine-tuning, etc.) ni los hiperparámetros. La única indicación es que el ajuste está orientado a recibos en indonesio, lo que sugiere un dataset especializado en documentos financieros de ese país.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 3 1B IT.
- Procesamiento de recibos y documentos financieros en indonesio (según la model card).
- Capacidad multilingüe heredada del modelo base (Gemma 3 soporta múltiples idiomas, aunque no se detallan cuáles en esta ficha).
- Soporte de instrucciones conversacionales (variante IT del modelo base).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Extracción de datos de recibos en indonesio: el modelo puede procesar tickets y facturas para extraer importes, fechas, comercios y líneas de producto, aprovechando su ajuste específico en ese dominio.
- Digitalización de gastos para contabilidad: integrado en un pipeline que recibe texto OCR de recibos indonesios y devuelve campos estructurados para sistemas de gestión de gastos.
- Clasificación de documentos financieros: categorizar recibos por tipo (restaurante, transporte, compras) en aplicaciones de finanzas personales para usuarios indonesios.
- Asistente de gastos en aplicaciones móviles: responder preguntas sobre recibos procesados en conversaciones multi-turno, aprovechando la ventana de contexto del modelo base.
- Prototipado en hardware limitado: al ser un modelo de 1B parámetros, permite experimentar con fine-tunes especializados en GPU de consumo antes de escalar a modelos mayores.
- Validación de pipelines de OCR: usar el modelo como componente de verificación de campos extraídos en flujos de procesamiento documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en FP16/BF16 para un modelo de 1B parámetros; alrededor de 1 GB o menos con cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes (las dos últimas sobradas).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en equipos con GPU integrada mediante cuantización.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers de Hugging Face (el formato exacto de pesos no está documentado, pero el tamaño del repo sugiere compatibilidad con safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FinFlow Gemma 3 1B IT | ~1B | No disponible (base: hasta 32K) | Gemma Terms of Use | Hugging Face (zuna107) |
| google/gemma-3-1b-it | ~1B | Hasta 32K | Gemma Terms of Use | Hugging Face (Google) |
| Qwen2.5-1.5B-Instruct | ~1,5B | Hasta 32K | Apache 2.0 | Hugging Face (Alibaba) |
| Llama 3.2 1B Instruct | ~1,2B | Hasta 128K | Llama 3.2 Community License | Hugging Face (Meta) |

El modelo se diferencia de sus comparables por su especialización en recibos indonesios, aunque carece de documentación pública sobre rendimiento que permita una comparación cuantitativa.

## Limitaciones y advertencias

- Documentación muy escasa: la model card no detalla datos de entrenamiento, evaluación ni idiomas, lo que dificulta validar su comportamiento en producción.
- Riesgo de alucinación: como todo modelo de 1B parámetros, puede generar campos o importes incorrectos en la extracción de recibos; se recomienda validación posterior.
- Sesgo de dominio: el ajuste en recibos indonesios puede degradar el rendimiento en otras tareas o idiomas respecto al modelo base.
- Restricciones de licencia: sujeto a Gemma Terms of Use y Prohibited Use Policy; es necesario revisar las condiciones para uso comercial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado el modelo.
- Contexto efectivo incierto: aunque el modelo base soporta 32K tokens, no se confirma que el fine-tune preserve esa ventana.

## Enlaces

- Hugging Face: https://huggingface.co/zuna107/finflow-gemma3-1b-it
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
