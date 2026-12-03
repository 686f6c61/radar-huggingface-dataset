# openrisk/ProcuraBERT

## Resumen

ProcuraBERT es un modelo de clasificación de texto especializado en el dominio de compras y aprovisionamiento (procurement), desarrollado por openrisk. Se construye mediante fine-tuning del modelo encoder NeoBERT de chandar-lab, una arquitectura transformer moderna de tipo encoder-only orientada a representaciones de texto. El modelo cuenta con aproximadamente 245 millones de parámetros y se distribuye bajo licencia MIT, lo que facilita su uso comercial sin restricciones significativas.

El modelo resuelve la tarea de clasificación de texto en inglés dentro del ámbito de procurement: categorización de documentos, asignación de códigos de compra, clasificación de proveedores o tipología de contratos, entre otras aplicaciones. Su relevancia radica en la especialización vertical: un encoder afinado sobre un corpus de dominio concreto supera habitualmente a modelos generalistas del mismo tamaño en tareas de clasificación específicas, con un coste de inferencia muy inferior al de un modelo generativo.

La información pública disponible es muy limitada: la model card está marcada explícitamente como "TODO" y no se detallan datos de entrenamiento, métricas ni composición del corpus. Los datos aquí recogidos provienen de los metadatos del repositorio de Hugging Face y de las características conocidas del modelo base NeoBERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (NeoBERT, fine-tuning) |
| Parametros totales | 245.136.954 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; NeoBERT base soporta hasta 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16; cuantizable a int8/fp16 con herramientas estándar) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ProcuraBERT es un fine-tuning del encoder NeoBERT de chandar-lab. NeoBERT es una arquitectura transformer encoder-only moderna, diseñada como alternativa actualizada a BERT/RoBERTa, con normalización pre-LN, activación SwiGLU, RoPE (rotary positional embeddings) y atención con ventana de contexto ampliada (hasta 4096 tokens en su configuración base). Al ser un encoder bidireccional, es adecuado para tareas de comprensión y clasificación, no para generación autoregresiva.

No se dispone de información sobre el proceso de fine-tuning: ni el número de tokens de entrenamiento, ni la composición del corpus de procurement, ni si se aplicaron técnicas de aumento de datos o regularización específicas. La model card está marcada como "TODO", por lo que no hay detalles sobre hiperparámetros, épocas ni estrategia de validación. Tampoco se documenta si el modelo se entrenó con datos propietarios de openrisk o con corpus públicos.

## Capacidades

- Clasificación de texto en inglés especializada en el dominio de procurement (compras, proveedores, contratos, categorización de gasto).
- Codificación de texto bidireccional: genera representaciones contextuales útiles para clasificación, extracción de características y similitud semántica.
- Inferencia rápida y económica: al ser un encoder de 245M de parámetros, el coste por documento es muy inferior al de un LLM generativo.
- Soporte de tool calling: no disponible (modelo encoder, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no documentadas (sin modo thinking, visión ni audio).

## Casos de uso

- Clasificación de documentos de compra: asignar automáticamente categorías de gasto (UNSPSC, CPV u ontologías internas) a facturas, órdenes de compra y contratos. El modelo está afinado sobre vocabulario de dominio, lo que reduce errores frente a clasificadores genéricos.
- Enrutamiento de solicitudes de proveedores: clasificar correos y formularios entrantes por tipo (incidencia, solicitud de cotización, reclamación) para dirigirlos al equipo adecuado en un flujo de atención a proveedores.
- Detección de riesgo en contratos: clasificar cláusulas o documentos contractuales por nivel de riesgo o tipología, como paso previo a la revisión humana en un pipeline de compliance de compras.
- Etiquetado de proveedores: categorizar descripciones de proveedores por sector, tamaño o criticidad para alimentar un sistema de gestión de proveedores (SRM).
- Moderación y limpieza de datos maestros: detectar registros duplicados o mal clasificados en el maestro de artículos y proveedores mediante embeddings y clasificación.
- Preprocesado en pipelines RAG: usar las representaciones del encoder para filtrar y clasificar fragmentos de documentos de procurement antes de indexarlos en un sistema de búsqueda aumentada.
- Análisis de gasto: clasificar transacciones y líneas de factura para informes de spend analysis, con throughput alto gracias al reducido tamaño del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio está marcada como "TODO" y no incluye métricas de evaluación (accuracy, F1, etc.) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 (245M parámetros × 4 bytes) y unos 0,5 GB en fp16/bf16. Con cuantización int8, en torno a 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una T4, L4 o RTX 3060 en adelante ofrece buen throughput. Para lotes grandes, A10G o A100 mejoran la utilización.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo (GTX 1650 en adelante, con margen amplio).
- Opciones de despliegue: PyTorch con `transformers` (requiere `trust_remote_code=True` por el código custom de NeoBERT), ONNX Runtime, TorchScript, o exportación a un servidor de inferencia tipo Triton. No es compatible directamente con llama.cpp u Ollama (no es un modelo GGUF generativo), aunque puede convertirse a ONNX para servir.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un encoder de este tamaño se espera un throughput de cientos a miles de documentos por segundo en GPU moderna con lotes adecuados, pero no hay datos publicados que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProcuraBERT | 245M | no disponible (NeoBERT base: 4096) | Procurement (inglés) | MIT | Hugging Face |
| BERT-base | 110M | 512 | Generalista | Apache 2.0 | Hugging Face |
| RoBERTa-base | 125M | 512 | Generalista | MIT | Hugging Face |
| DeBERTa-v3-base | 184M | 512 | Generalista | MIT | Hugging Face |

ProcuraBERT duplica aproximadamente el tamaño de BERT-base y RoBERTa-base, lo que en principio le otorga mayor capacidad de representación, y hereda de NeoBERT una ventana de contexto potencialmente mayor que los 512 tokens clásicos. Frente a los encoders generalistas, su ventaja esperada es la especialización en vocabulario de procurement; sin embargo, al no publicarse métricas, no es posible cuantificar esa ventaja. Como modelo de dominio, no compite con LLM generativos sino con otros clasificadores especializados.

## Limitaciones y advertencias

- Model card incompleta: el README está marcado como "TODO"; no hay documentación de entrenamiento, evaluación ni uso previsto, lo que dificulta validar su calidad en producción.
- Sesgos desconocidos: al no documentarse el corpus de fine-tuning, no es posible evaluar sesgos de dominio, geográficos o de otro tipo.
- Riesgo de alucinación: bajo en el sentido generativo (es un clasificador, no genera texto), pero puede producir clasificaciones erróneas con alta confianza en entradas fuera de distribución.
- Limitación de idioma: solo inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Contexto: aunque NeoBERT base soporta hasta 4096 tokens, no se confirma la longitud efectiva configurada en este fine-tuning; para documentos largos conviene truncar o segmentar.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base NeoBERT puede tener sus propias condiciones que conviene revisar antes de redistribuir.
- Requiere `trust_remote_code=True` al cargar con `transformers`, por el código custom de NeoBERT; auditar dicho código antes de desplegarlo en entornos sensibles.
- Sin garantías de rendimiento: al no haber benchmarks publicados, cualquier despliegue en producción debería ir precedido de una evaluación propia sobre datos representativos del caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openrisk/ProcuraBERT
- Modelo base NeoBERT: https://huggingface.co/chandar-lab/NeoBERT
- Repositorio de NeoBERT (paper y código): no disponible en la información proporcionada
- Blog o demo de openrisk: no disponible en la información proporcionada
