# semprerudi/maschera-ch-v74b

## Resumen

maschera-ch-v74b es un modelo de clasificación de tokens (token classification, esquema BIO) desarrollado por semprerudi para detectar datos personales en documentos suizos en alemán, francés, italiano e inglés. Está construido sobre el modelo base ModernBERT `jhu-clsp/mmBERT-base` (22 capas, unos 308 millones de parámetros) y etiqueta fragmentos de texto con 47 categorías de datos personales (nombres, direcciones, números AHV, IBAN, referencias QR, GLN, cargos, roles familiares, fechas y referencias administrativas) para poder sustituirlos por marcadores antes de enviar el texto a un servicio de IA.

El modelo es la etapa de reconocimiento de MASCHERA, una aplicación de escritorio gratuita (Windows, macOS, Linux y Docker) que anonimiza documentos suizos localmente, sin enviar datos a ningún servidor, en cumplimiento del marco suizo de protección de datos (revDSG/FADP). La versión 3.1.0 de MASCHERA incorporará este modelo, que sustituye a `maschera-ch-v71f` manteniendo exactamente el mismo conjunto de 47 etiquetas.

Su relevancia radica en que está entrenado exclusivamente con datos sintéticos (nunca ha visto un documento real), se distribuye con pesos en safetensors y en ONNX (opset 18, precisión completa) para ejecutarse con onnxruntime sin PyTorch, y su licencia MIT permite uso comercial y modificación sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), 22 capas; base `jhu-clsp/mmBERT-base` |
| Parametros totales | 307.603.295 (~308 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens; documentos más largos se dividen en ventanas solapadas por la herramienta |
| Tipos de cuantizacion | No disponible; pesos en precisión completa (safetensors y ONNX) |
| Idiomas soportados | Alemán (de), francés (fr), italiano (it), inglés (en). Romanche no soportado |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (1,2 GB) y ONNX opset 18 (`model.onnx` + `model.onnx.data`, ~1,2 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT con 22 capas y 308 millones de parámetros, afinado para clasificación de tokens con esquema BIO: 95 etiquetas BIO sobre 47 categorías (contrato `6abcddcc`, que amplía las 45 etiquetas de `b7a96dc9` con `JOBTITLE` y `FAMILYROLE`). La salida es una etiqueta por token que después se agrupa en fragmentos (spans) mediante estrategias como `aggregation_strategy="simple"` en el pipeline de transformers o agrupación manual B-/I- en la ruta ONNX.

El entrenamiento se realizó exclusivamente con datos sintéticos: el modelo nunca ha visto un documento real. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es la doble distribución de pesos (safetensors para PyTorch/transformers y ONNX para onnxruntime con solo `onnxruntime`, `tokenizers` y `numpy`), con verificación estricta de equivalencia entre ambas exportaciones en cada build y sumas de comprobación SHA-256 por archivo. La versión v74b mejora respecto a v71f en la detección de nombres junto a empresas («Contact: Anna Rossi / Muster AG»), nombres en mayúsculas tras una forma de tratamiento con apellido primero («Rossi Anna, single») y localidades pequeñas.

## Capacidades

- Detección de datos personales (PII) en documentos suizos: nombres completos, direcciones (calle, número, código postal, ciudad), cargos, roles familiares, fechas y referencias administrativas.
- Reconocimiento de identificadores suizos con dígito de control: número AHV (AVS/AVSN13), UID, IBAN, referencia QR y GLN.
- Clasificación de tokens con 47 etiquetas y 95 etiquetas BIO.
- Multilingüe en las tres lenguas nacionales suizas (alemán, francés, italiano) más inglés; el romanche no está soportado.
- Integración con el pipeline `token-classification` de transformers y con onnxruntime para inferencia sin PyTorch.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento; es un modelo puramente de etiquetado de secuencias.

## Casos de uso

- Anonimización previa al envío a servicios de IA: el modelo etiqueta nombres, direcciones e identificadores para sustituirlos por marcadores (`[FULLNAME_1]`, `[AHVN13_1]`, `[STREET_1]`) antes de pasar un documento a un LLM externo, evitando la fuga de datos personales.
- Cumplimiento del revDSG/FADP en despachos y administraciones: procesamiento local de documentos suizos para redactar datos personales antes de compartirlos con terceros o almacenarlos en sistemas no certificados.
- Redacción de expedientes administrativos: detección de números AHV, UID, IBAN y referencias administrativas con validación de dígito de control para enmascarar expedientes antes de su publicación o archivo.
- Procesamiento por lotes de documentos Word, PDF, PowerPoint, Excel y OpenDocument: el modelo forma parte de MASCHERA, que devuelve los archivos enmascarados en su formato original, apto para flujos de trabajo documentales.
- Integración en pipelines de Python: mediante el pipeline `token-classification` de transformers o la ruta ONNX ligera (`onnxruntime` + `tokenizers` + `numpy`), se puede incorporar la detección de PII en servicios backend con dependencias mínimas.
- Preprocesado de corpus para investigación: etiquetado de conjuntos de documentos multilingües (de/fr/it/en) para construir datasets anonimizados o evaluar sistemas de privacidad.
- Verificación de contratos y correspondencia: detección de nombres, cargos y roles familiares en cartas y contratos suizos antes de su revisión automatizada.

## Benchmarks y rendimiento

La model card incluye una comparativa entre `ch-v71f` (predecesor) y `ch-v74b` medida con la herramienta MASCHERA alrededor del modelo (etapas de dígitos de control, patrones y reglas), en versión de desarrollo de 3.1.0 de diciembre de 2026, sobre 2000 documentos sintéticos. Los valores numéricos de esa tabla no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB de pesos en precisión completa (safetensors u ONNX); con overhead de activaciones y runtime, del orden de 2-3 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; modelos como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionados para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM; también funciona en CPU con onnxruntime.
- Opciones de despliegue: transformers (PyTorch), onnxruntime (ruta recomendada por el autor, sin PyTorch), y la aplicación MASCHERA como envoltorio con ventaneado, dígitos de control y patrones. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maschera-ch-v74b | ~308 M | 512 tokens | Token classification PII (suizo, 47 etiquetas) | MIT | Hugging Face, ONNX incluido |
| maschera-ch-v71f | ~308 M | 512 tokens | Token classification PII (suizo, 47 etiquetas) | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | ~308 M | 8192 tokens (base ModernBERT) | Modelo base multilingüe | No disponible en la información | Hugging Face |

El predecesor `ch-v71f` mantiene el mismo conjunto de 47 etiquetas y sigue disponible sin cambios; v74b mejora la detección de nombres junto a empresas, nombres con apellido primero y localidades pequeñas. El modelo base `mmBERT-base` es un encoder multilingüe generalista, no especializado en PII suiza. No se dispone de datos de benchmarks comparativos con otros modelos de detección de PII en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con datos sintéticos: el rendimiento en documentos reales puede diferir del medido en documentos sintéticos.
- Ventana de contexto de 512 tokens: los documentos largos deben dividirse en ventanas solapadas manualmente o mediante MASCHERA; el modelo no gestiona documentos completos por sí solo.
- El romanche no está soportado; solo alemán, francés, italiano e inglés.
- Riesgo de alucinación de etiquetas en texto ambiguo o fuera de dominio; el autor recomienda envolver el modelo con etapas de dígitos de control, patrones y reglas (como hace MASCHERA) para reducir falsos positivos y negativos.
- Las etiquetas dependen del contrato `6abcddcc`; cambios en el conjunto de etiquetas requieren ajustar el postprocesado.
- Licencia MIT: permite uso comercial, modificación y redistribución sin restricciones, siempre que se conserve el aviso de copyright.
- No se han publicado métricas cuantitativas de precisión, recall o F1 en la información disponible; la comparativa con el predecesor solo indica que existe una tabla de resultados sin valores visibles.
- El modelo no está pensado para otras tareas (generación, razonamiento, visión); su uso fuera de la clasificación de tokens no está soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semprerudi/maschera-ch-v74b
- Predecesor: https://huggingface.co/semprerudi/maschera-ch-v71f
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Aplicación MASCHERA: https://www.maschera.ch/
- Código fuente y descargas: https://github.com/semprerudi/maschera
