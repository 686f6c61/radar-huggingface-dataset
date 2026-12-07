# Vishva007/LightOnOCR-3-4B-W4A16-AutoRound

## Resumen

LightOnOCR-3-4B-W4A16-AutoRound es una version cuantizada a INT4 del modelo vision-lenguaje lightonai/LightOnOCR-3-4B, publicada por el usuario Vishva007 (con repositorios hermanos bajo la organizacion OpenTensorLab). El modelo base es un sistema end-to-end de transcripcion de documentos basado en la arquitectura Qwen3.5, disenado especificamente para OCR de alta precision, comprension de layout, grounding visual y extraccion estructurada de figuras y tablas. Esta variante aplica la tecnica AutoRound de Intel con esquema W4A16 (pesos INT4, activaciones BF16) para reducir el peso en memoria manteniendo la fidelidad de reconocimiento.

La relevancia de esta ficha radica en que la cuantizacion preserva el tower de vision y el proyector multimodal en BF16 (opcion `quant_nontext_module=False`), lo que evita la degradacion tipica del OCR y del grounding cuando se cuantizan modulos visuales. El resultado es un modelo de aproximadamente 1.540 millones de parametros efectivos almacenados en safetensors, con un repositorio de 4 GB, que puede desplegarse en GPUs de consumo y en servidores vLLM.

El modelo opera en dos modos: transcripcion plana a Markdown y modo grounding con bounding boxes normalizados en rango [0, 1000] y etiquetas semanticas. Esta pensado para pipelines de digitalizacion documental, procesamiento de facturas, formularios y tablas, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (transformer multimodal) |
| Parametros totales | 1.541.787.136 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (segun `--max-model-len` en vLLM) |
| Tipos de cuantizacion | W4A16 (pesos INT4, activaciones BF16), group size 32, simetrica |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (AutoRound nativo para Transformers); variantes GPTQ y LLM-Compressor disponibles |

## Arquitectura y entrenamiento

El modelo base LightOnOCR-3-4B es un sistema vision-lenguaje end-to-end construido sobre la arquitectura Qwen3.5, con un tower de vision acoplado a un decoder de lenguaje mediante un proyector multimodal. Esta orientado a transcripcion de documentos, comprension de layout y grounding visual, con soporte para etiquetas semanticas por componente (texto, titulo, tabla, imagen, grafico). El modelo opera con el modo thinking desactivado (`enable_thinking=False`), configuracion con la que fue optimizado.

Esta variante concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento aplicada con Intel AutoRound. Los parametros de cuantizacion son: esquema W4A16, group size 32, simetria activada, 1200 iteraciones de optimizacion y 512 muestras de calibracion con longitud de secuencia 4096. La innovacion clave es mantener el tower de vision y el proyector multimodal en BF16 mediante `quant_nontext_module=False`, lo que preserva la precision del OCR y del grounding frente a la cuantizacion agresiva. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Transcripcion de documentos a Markdown con preservacion del layout.
- Grounding visual: genera bounding boxes normalizados en rango [0, 1000] con etiquetas semanticas (texto, titulo, tabla, imagen, grafico).
- Comprension de layout de documentos complejos (facturas, formularios, recibos).
- Extraccion estructurada de tablas y figuras.
- Procesamiento image-text-to-text mediante pipeline de transformers.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta optimizado con thinking desactivado.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidad especial: modo dual de operacion (transcripcion plana vs. grounding) seleccionable mediante el prompt.

## Casos de uso

- Digitalizacion masiva de facturas y recibos: el modelo transcribe y estructura el contenido en Markdown, adecuado para pipelines contables que necesitan extraer lineas de concepto, importes y fechas de documentos escaneados a 400 DPI.
- Procesamiento de formularios administrativos: en modo grounding, devuelve bounding boxes y etiquetas por campo, lo que permite mapear cada valor a su posicion en el documento y validar la extraccion geometricamente.
- Extraccion de tablas de informes financieros: la capacidad de layout understanding permite reconstruir tablas complejas en Markdown para su posterior carga en bases de datos o hojas de calculo.
- Enriquecimiento de archivos documentales con metadatos espaciales: el modo grounding facilita indexar regiones (titulos, graficos, imagenes) para busqueda visual y sistemas de recuperacion documental.
- Despliegue en GPU de consumo para OCR en produccion: gracias a la cuantizacion W4A16 y sus ~1.540 millones de parametros, cabe en GPUs consumer y puede servirse con vLLM o Transformers en entornos con recursos limitados.
- Procesamiento de documentos cientificos y tecnicos: la extraccion de figuras, graficos y tablas con etiquetas semanticas permite construir corpus estructurados a partir de PDFs renderizados a 2048 px de dimension maxima.
- Automatizacion de back-office con vLLM: el endpoint compatible con la API de chat de vLLM permite integrar el modelo en servicios HTTP con temperatura 0.0 para resultados deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4 GB en disco; con pesos INT4 y activaciones BF16, la VRAM necesaria es aproximadamente 4-6 GB para el modelo, mas el coste de las activaciones y del tower de vision en BF16.
- GPU recomendadas: A100, H100 para alto throughput; RTX 4090, RTX 3090 y GPUs con 8-12 GB para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` (requiere transformers>=5.5.4 y auto-round), vLLM (variante LLM-Compressor o GPTQ), AutoGPTQ/Marlin (variante GPTQ).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Preprocesamiento recomendado: renderizar a 400 DPI con dimension maxima de 2048 px, mantener el aspect ratio nativo y usar `enable_thinking=False`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-4B-W4A16-AutoRound (esta ficha) | 1.541.787.136 | 8192 | W4A16 INT4 | Apache 2.0 | Hugging Face (Vishva007 / OpenTensorLab) |
| lightonai/LightOnOCR-3-4B (base) | no disponible en la informacion | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas OCR de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos alternativos en la informacion proporcionada para establecer una comparativa de rendimiento rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo base no declara evaluacion de sesgos en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos vision-lenguaje; en OCR puede generar texto plausible no presente en el documento, especialmente con imagenes de baja calidad o resolucion insuficiente.
- Limitaciones de contexto: ventana de 8192 tokens; documentos muy extensos pueden requerir segmentacion previa.
- Limitaciones de idioma: los idiomas soportados no estan declarados, por lo que no puede garantizarse cobertura multilingue sin validacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (auto-round, transformers>=5.5.4).
- Requisito de thinking desactivado: el modelo esta optimizado con `enable_thinking=False`; activar el modo thinking puede degradar la calidad o el formato de salida.
- Dependencia de la geometria de la imagen: el grounding depende de mantener el aspect ratio nativo; estirar o deformar la imagen invalida la precision de las bounding boxes.
- Repositorio de terceros: esta variante la publica un usuario individual (Vishva007) y no la organizacion lightonai; para produccion conviene contrastar con los repositorios oficiales de OpenTensorLab.
- Estado del modelo: creado en octubre de 2026 y actualizado en diciembre de 2026, con 70 descargas y 1 like; trazabilidad y soporte limitados.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/Vishva007/LightOnOCR-3-4B-W4A16-AutoRound
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Variante AutoRound nativa (Transformers): https://huggingface.co/OpenTensorLab/LightOnOCR-3-4B-W4A16-AutoRound
- Variante AutoGPTQ / Marlin: https://huggingface.co/OpenTensorLab/LightOnOCR-3-4B-W4A16-AutoRound-GPTQ
- Variante vLLM / Compressed Tensors: https://huggingface.co/OpenTensorLab/LightOnOCR-3-4B-W4A16-AutoRound-LLM-Compressor
- Repositorio de Intel AutoRound: https://github.com/intel/auto-round
- Paper de AutoRound (arXiv:2309.05516): https://arxiv.org/abs/2309.05516
- Paper de referencia citado en la model card (arXiv:2601.14251): https://arxiv.org/abs/2601.14251
