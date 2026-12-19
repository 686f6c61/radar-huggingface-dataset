# superbird-labs/l-01-document-extractor

## Resumen

Tracker (publicado como `superbird-labs/l-01-document-extractor`) es un adaptador LoRA de 0,8B parámetros construido sobre el modelo base Qwen3.5-0.8B, desarrollado por superbird labs. Su función es convertir documentos no estructurados en objetos JSON que se ajustan exactamente a un esquema JSON proporcionado por el usuario, sin salida conversacional ni texto adicional.

El modelo resuelve un problema recurrente en pipelines de extracción de datos: los modelos pequeños tienden a devolver el propio esquema o a añadir campos no solicitados en lugar de rellenar el objeto. Tracker se entrenó con GRPO (Group Relative Policy Optimization) y LoRA r16 para corregir ese comportamiento, pasando de un 67,6% a un 87,8% de campos correctos en el conjunto de test de 500 documentos de LiquidAI/structured-extraction.

Es relevante porque demuestra que un adaptador de menos de mil millones de parámetros puede ejecutarse en un portátil con pesos abiertos (Apache-2.0) y receta de entrenamiento pública, lo que permite procesar documentos privados sin enviarlos a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: 24 capas en proporción 3:1 (18 gated DeltaNet + 6 full attention), ancho 1024 |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B; adaptador LoRA r16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ~2.000 tokens (longitud de entrenamiento; 14 documentos del test no caben) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés y multilingüe (16 idiomas según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

Tracker es un adaptador LoRA (rango 16) sobre Qwen3.5-0.8B, un transformer híbrido de 24 capas que combina 18 capas gated DeltaNet (memoria de ejecución rápida) con 6 capas de atención completa, con un ancho de 1024. El adaptador se entrenó con GRPO, un método de aprendizaje por refuerzo, durante 60 pasos en una sola GPU L40S en 27 minutos.

El entrenamiento usó el dataset LiquidAI/structured-extraction (Apache-2.0), con 5.888 documentos de entrenamiento y 500 de test. Cada paso procesó 16 documentos con 8 rollouts, respuestas de hasta 512 tokens y etiquetas think desactivadas. La recompensa es la proporción de campos de primer nivel que coinciden tras normalizar fechas (yyyy-mm-dd), horas (hh:mm) y importes numéricos; un JSON roto puntúa cero. El prompt de sistema exacto está publicado en el repositorio de surogate.

## Capacidades

- Extracción estructurada: convierte un documento y un esquema JSON en un objeto JSON con los campos rellenos.
- Cobertura de 30 tipos de documento con 6 a 13 campos de primer nivel cada uno.
- Multilingüe: 16 idiomas (incluye inglés, alemán, japonés, coreano y otros, según los ejemplos de la model card).
- Normalización de fechas, horas e importes según el esquema solicitado.
- Ejecución en dispositivo (on-device) sobre portátil, sin conexión.
- No soporta tool calling ni function calling de forma documentada; no es un modelo conversacional ni de agentes.
- Etiquetas think desactivadas durante el entrenamiento (`enable_thinking=False`).

## Casos de uso

- Bandeja de entrada a CRM: extraer firmas de correo, tarjetas de contacto y correos de contacto en registros JSON limpios; el modelo devuelve exactamente los campos del esquema de contacto, sin texto adicional.
- Recibos y facturas a filas de tabla: normalizar fechas, totales y monedas según el esquema de facturación; el entrenamiento con recompensa por campo correcto reduce los errores de formato.
- Documentos privados sin conexión: contratos y cartas de pacientes se procesan en un portátil, de modo que los datos no salen de la máquina; el adaptador de 0,8B cabe en hardware consumer.
- Tickets de soporte a partir de registros de chat: convertir conversaciones multilingües en tickets con categoría y fecha de inicio normalizadas.
- Digitalización de tarjetas de eventos y escaneos de credenciales: extraer nombre, cargo y empresa a partir de imágenes OCR previas, devolviendo el objeto JSON en lugar del esquema.
- Notificaciones escolares o administrativas: extraer horas de inicio y fechas de eventos en documentos breves de hasta ~2.000 tokens.
- Clasificación de formularios en pipelines de datos: alimentar un esquema por tipo de documento y obtener JSON validable antes de insertarlo en una base de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (greedy decoding, mismo prompt y presupuesto que en entrenamiento, una ejecución):

| Modelo / checkpoint | Campos correctos (500 documentos held-out) |
|---|---|
| Qwen3.5-0.8B base | 67,6% |
| Paso 20 | 84,5% |
| Paso 40 | 86,4% |
| Tracker (paso 60) | 87,8% |

Verificación externa con `transformers` + `peft` sobre los primeros 48 documentos del test: 77,6% → 91,6% (2 de los 48 empeoraron).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo de 0,8B en bfloat16 ocupa aproximadamente 1,6 GB de pesos, más el adaptador LoRA.
- GPU de entrenamiento: una L40S (27 minutos, 60 pasos GRPO).
- GPU recomendadas para inferencia: cualquier GPU consumer reciente; cabe en portátiles y en GPUs de gama media.
- Despliegue: `transformers` + `peft` (según el ejemplo de la model card); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en extracción | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tracker (l-01-document-extractor) | 0,8B + LoRA r16 | ~2.000 tokens | 87,8% campos correctos | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-0.8B base | 0,8B | no disponible | 67,6% campos correctos | no disponible en la información | Hugging Face |
| cetusian/spinnex-0.8b | 0,8B | no disponible | misma publicación (alias) | no disponible en la información | Hugging Face |
| Sheriff (superbird-labs) | no disponible | no disponible | 78,1% (tarea de política, no extracción) | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- La evaluación puntúa solo campos de primer nivel; dentro de listas (asistentes, líneas de factura) un solo error invalida el campo completo.
- Documentos de más de ~2.000 tokens quedan fuera del alcance de entrenamiento; 14 documentos del test no caben y se cuentan como fallo antes y después.
- Resultados obtenidos con una sola ejecución y una sola semilla; no hay intervalos de confianza.
- El prompt de sistema debe usarse palabra por palabra: los modelos pequeños son sensibles a variaciones.
- El JSON roto puntúa cero, por lo que la salida debe validarse antes de consumirla en producción.
- El adaptador requiere cargar el modelo base Qwen3.5-0.8B; no es un modelo autónomo.
- No se documentan sesgos conocidos ni restricciones comerciales adicionales más allá de la licencia Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/superbird-labs/l-01-document-extractor
- Dataset: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Demo (model-hangar): https://huggingface.co/spaces/cetusian/model-hangar
- Documentación y receta: https://docs.superbirdlabs.com/models/l-01/
- Ejecución offline: https://docs.superbirdlabs.com/models/l-01/#run-it
- Todos los modelos: https://superbirdlabs.com/releases
- Modelos personalizados: https://superbirdlabs.com/business
- Motor surogate: https://github.com/invergent-ai/surogate
- Entorno de extracción: https://github.com/invergent-ai/surogate/blob/main/environments/doc-extract/doc_extract.py
- Kit de extracción: https://docs.surogate.ai/engine/examples/kits/extract/
- Publicación alternativa: https://huggingface.co/cetusian/spinnex-0.8b
- Modelo Sheriff: https://huggingface.co/superbird-labs/sheriff
- Modelo Drifter: https://huggingface.co/superbird-labs/drifter
