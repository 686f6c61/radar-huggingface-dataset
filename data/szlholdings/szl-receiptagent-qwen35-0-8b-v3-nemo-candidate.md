# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-nemo-candidate

## Resumen

Chimpu qwen35-0.8b-v3-nemo-candidate (id de repo `SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-nemo-candidate`) es un adaptador PEFT de tipo LoRA publicado por SZL Holdings sobre el modelo base Qwen/Qwen3.5-0.8B. Su rol declarado en la model card es "ReceiptAgent v3 NeMo-build candidate, eval summary receipt", es decir, un candidato de adaptador orientado a tareas de agente sobre recibos o comprobantes, dentro de la línea B de la familia Chimpu del autor.

El artefacto no es un modelo completo, sino un adaptador que debe cargarse junto al modelo base de 0,8 mil millones de parametros. La model card se centra en trazabilidad de artefactos (receipts, manifiestos firmados, auditorías con fecha `szl-audit:2026-12-21`) y no documenta datos de entrenamiento, composición del dataset ni hiperparámetros del ajuste.

Es relevante ahora porque ejemplifica una práctica creciente: publicar adaptadores pequeños y auditables sobre modelos base abiertos de menos de 1B, pensados para despliegue en entornos con recursos limitados. La licencia Apache 2.0 y el formato safetensors/peft facilitan su integración, aunque la ausencia de benchmarks y de documentación técnica limita su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer Qwen/Qwen3.5-0.8B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | 0,8B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizaciones del base no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT adapter) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador PEFT sobre el modelo base Qwen/Qwen3.5-0.8B, con `library_name: peft` y formato safetensors. La model card no especifica el tipo exacto de adaptador (rango LoRA, módulos objetivo, alpha), el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO o SFT. Tampoco detalla innovaciones técnicas del ajuste.

La documentación disponible se limita a metadatos de auditoría y trazabilidad: etiquetas `szl-kind:adapter`, `szl-audit:2026-12-21`, un archivo `eval_summary.json` con esquema `szl-train.candidate-eval-summary/v1`, un `train_receipt.json`, y manifiestos firmados (`holo-manifest-v1-1.json` y su `.sig`). Estos artefactos apuntan a un proceso de publicación con verificación criptográfica, pero no aportan cifras de rendimiento ni detalles del procedimiento de entrenamiento.

## Capacidades

- Generación de texto en el pipeline `text-generation`, heredada del modelo base Qwen/Qwen3.5-0.8B.
- Orientación declarada a tareas de agente sobre recibos o comprobantes ("ReceiptAgent"), aunque la model card no describe el formato de entrada/salida ni las tareas concretas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el nombre "ReceiptAgent" sugiere uso agéntico, sin especificación técnica.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Extracción estructurada de datos de recibos: el adaptador puede cargarse sobre Qwen3.5-0.8B para convertir texto de comprobantes en campos estructurados (fecha, importe, comercio), aprovechando el ajuste específico de dominio. La ausencia de documentación de formato obliga a validar el esquema de salida antes de producción.
- Clasificación de documentos financieros: usar el adaptador para etiquetar recibos por categoría de gasto en pipelines de contabilidad automatizada, con despliegue en CPU o GPU de gama baja por el tamaño de 0,8B.
- Asistente de conciliación de gastos: integrar el modelo en un flujo donde el usuario sube comprobantes y el adaptador genera borradores de asientos, con revisión humana posterior.
- Procesamiento por lotes en entornos con recursos limitados: al ser un adaptador sobre un base de 0,8B, es viable ejecutar inferencia en una sola GPU consumer o incluso en CPU con cuantización del base, para digitalización masiva de archivos de recibos.
- Evaluación de pipelines agénticos: el repositorio incluye receipts de evaluación (`eval_summary.json`) que pueden servir como referencia para reproducir el protocolo de evaluación del autor en tareas de recibos.
- Prototipado de asistentes de gastos en aplicaciones móviles o edge: el tamaño reducido del base permite empaquetar el modelo en dispositivos con memoria limitada, siempre que se valide la calidad del adaptador con datos propios.
- Auditoría de cadena de publicación: los manifiestos firmados y receipts permiten verificar la procedencia del adaptador en entornos regulados, un caso de uso meta relevante para equipos de compliance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia `eval_summary.json` y `train_receipt.json`, pero no incluye cifras (MMLU, HumanEval, GSM8K u otras) en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del modelo base de 0,8B, la inferencia en FP16 requiere del orden de 2 GB de VRAM, y en cuantización de 4 bits aproximadamente 0,5-1 GB; estos valores son estimaciones generales para modelos de ese tamaño, no datos del repositorio.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del base, cabría en GPU consumer como RTX 3060, RTX 4060 o RTX 4090, así como en A100/H100 para despliegues por lotes; no hay confirmación del autor.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño de 0,8B del base, aunque no está documentado.
- Opciones de despliegue: el adaptador es PEFT/safetensors y requiere cargarse con la librería `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores o modelos de la misma categoría, ni datos de rendimiento que permitan establecer una comparativa fundamentada.

## Limitaciones y advertencias

- Ausencia de documentación técnica: no se especifican datos de entrenamiento, hiperparámetros del adaptador, formato de entrada/salida ni idiomas soportados.
- Sin benchmarks publicados: no hay métricas verificables de calidad en tareas de recibos ni en capacidades generales.
- Riesgo de alucinación: inherente a modelos de 0,8B; sin evaluación publicada, debe validarse en el dominio objetivo antes de uso en producción.
- Sesgos conocidos: no disponibles; dependen del modelo base Qwen3.5-0.8B y del dataset de ajuste, no documentado.
- Limitaciones de contexto e idioma: no disponibles; la ventana de contexto del base no se detalla en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-0.8B y de los artefactos de auditoría del autor.
- Estado del artefacto: etiquetado como "candidate" y con `publication_eligible: UNKNOWN`; no hay garantía de estabilidad ni de soporte.
- Trazabilidad: la model card incluye manifiestos firmados y receipts, pero algunos enlaces y campos aparecen truncados o sin valores, lo que dificulta la verificación completa.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-nemo-candidate
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub del autor: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Eval summary: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-nemo-candidate/blob/main/eval_summary.json
- Train receipt: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-nemo-candidate/blob/main/train_receipt.json
