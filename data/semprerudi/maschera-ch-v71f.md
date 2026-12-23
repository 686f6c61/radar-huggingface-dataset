# semprerudi/maschera-ch-v71f

## Resumen

maschera-ch-v71f es un modelo de clasificación de tokens (NER) especializado en detectar y etiquetar datos personales en documentos suizos en alemán, francés, italiano e inglés. Lo desarrolla el proyecto semprerudi como componente de reconocimiento de MASCHERA, una aplicación de escritorio gratuita (Windows, macOS, Linux y Docker) que enmascara datos personales en local antes de enviar documentos a un servicio de IA, sin transmitir nada a terceros.

El modelo se basa en jhu-clsp/mmBERT-base (arquitectura ModernBERT, 22 capas, 308 millones de parámetros) y cubre 95 etiquetas BIO sobre 47 categorías, incluyendo identificadores suizos con dígito de control (AHV, UID, IBAN, referencia QR, GLN), direcciones, nombres, puestos de trabajo, roles familiares, fechas y referencias administrativas. Su contexto es de 512 tokens y los documentos más largos se procesan por ventanas solapadas desde la herramienta.

Es relevante ahora porque la normativa suiza de protección de datos (RevDSG/FADP) exige control sobre el tratamiento de datos personales, y este modelo permite una etapa de anonimización o pseudonimización ejecutada íntegramente en el dispositivo del usuario, con licencia MIT y pesos disponibles tanto en safetensors como en ONNX para inferencia sin PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (base: jhu-clsp/mmBERT-base), 22 capas |
| Parametros totales | 307.603.295 (308M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | ONNX en precisión completa (opset 18); no se documentan otras cuantizaciones |
| Idiomas soportados | de, fr, it, en (rumantsch no soportado) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, 1,2 GB) y ONNX (model.onnx + model.onnx.data, 1,2 GB) |
| Tarea | token classification, esquema BIO |
| Etiquetas | 95 etiquetas BIO sobre 47 tags (contrato 6abcddcc) |
| Tamano del repo | 2,5 GB |
| Descargas | 184 |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 22 capas y 308 millones de parámetros, afinado para clasificación de tokens con esquema BIO sobre 47 categorías de entidades. El conjunto de etiquetas incluye identificadores suizos con dígito de control (AHV, UID, IBAN, referencia QR, GLN), direcciones (calle, número, código postal, ciudad), nombres completos, puestos de trabajo (JOBTITLE), roles familiares (FAMILYROLE), fechas y referencias administrativas. La taxonomía completa está en el repositorio.

El entrenamiento se realizó exclusivamente con datos sintéticos: según la model card, el modelo nunca ha visto un documento real. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Como innovaciones destacables, la versión v71f añade dos etiquetas nuevas (JOBTITLE y FAMILYROLE) respecto a maschera-ch-v63b y corrige la detección de nombres en cabeceras de actas («Protokoll»), que ahora se reconocen como personas en lugar de organizaciones. La exportación a ONNX (opset 18, precisión completa) se compara estrictamente con el modelo PyTorch en cada build y produce exactamente las mismas máscaras sobre los documentos gold y sobre 2000 textos sintéticos.

## Capacidades

- Detección de entidades nombradas (NER) para datos personales: nombres, direcciones, identificadores suizos con checksum, fechas, puestos y roles familiares.
- Etiquetado BIO con 95 etiquetas sobre 47 categorías, con offsets de carácter para localizar cada span en el texto original.
- Anonimización y pseudonimización mediante sustitución por placeholders (por ejemplo, [FULLNAME_1], [AHVN13_1], [STREET_1]).
- Soporte multilingüe para alemán, francés, italiano e inglés; rumantsch no soportado.
- Inferencia con transformers (pipeline de token-classification con aggregation_strategy="simple") y con onnxruntime sin dependencia de PyTorch.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento: es un modelo exclusivamente de clasificación de tokens.
- No es un modelo de agentes ni soporta multi-step reasoning; su función es una etapa de reconocimiento dentro de un pipeline mayor (MASCHERA añade etapas de checksum y patrones alrededor del modelo).

## Casos de uso

- Anonimización previa al envío a servicios de IA: el modelo etiqueta los spans con datos personales para sustituirlos por placeholders antes de que un documento se entregue a un LLM o API externa, cumpliendo el principio de minimización de datos del RevDSG/FADP.
- Enmascarado de documentos ofimáticos en local: integrado en MASCHERA 3.0.0, devuelve archivos Word, PDF, PowerPoint, Excel y OpenDocument enmascarados en su propio formato, sin salida de datos del dispositivo.
- Procesamiento de actas y documentos administrativos suizos: detecta nombres en cabeceras de actas («Protokoll»), identificadores AHV, UID, IBAN y referencias administrativas en alemán, francés e italiano.
- Cumplimiento normativo en entornos sanitarios o jurídicos: permite redactar expedientes o contratos antes de compartirlos con terceros, con las etapas de checksum y patrones de MASCHERA reforzando la detección de identificadores con dígito de control.
- Pipeline de preprocesado para entrenamiento o evaluación de modelos: al estar bajo licencia MIT y con pesos ONNX, puede integrarse en scripts propios con onnxruntime, tokenizers y numpy para generar corpus anonimizados de forma reproducible.
- Despliegue en entornos sin PyTorch: la carpeta onnx/ permite ejecutar la inferencia con solo onnxruntime, tokenizers y numpy, útil en contenedores ligeros o sistemas con restricciones de dependencias.
- Auditoría de fugas de datos personales: la tasa de fuga medida (0,16 % en sintético, 1,27 % en documentos gold) permite usar el modelo como primera barrera en revisiones de documentos antes de su publicación.

## Benchmarks y rendimiento

| Metrica | Sintetico | Documentos gold |
|---|---|---|
| Tamano de la evaluacion | 2000 documentos, 31.168 spans gold | 9 documentos, 280 spans gold |
| Tasa de fuga (leak rate) | 0,16 % (426 fugas) | 1,27 % (6 fugas) |
| Micro-F1 | 0,900 | 0,757 |
| Sobre-enmascarado (over-masking) | 2757 | 119 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las únicas métricas publicadas son las de la tabla anterior, específicas de la tarea de enmascarado.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2 GB en precisión completa (tanto safetensors como ONNX); no se documentan versiones cuantizadas.
- GPU recomendadas: no disponible; al tratarse de un modelo de 308M parámetros y 512 tokens de contexto, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) y también en CPU.
- Cabe en GPU consumer: sí, con margen amplio; el modelo es de tamano base y el repo completo ocupa 2,5 GB.
- Opciones de despliegue: transformers (pipeline token-classification), onnxruntime (carpeta onnx/, opset 18), y la aplicación MASCHERA que lo integra en Windows, macOS, Linux y Docker. No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maschera-ch-v71f | 308M | 512 tokens | NER PII suizo (de, fr, it, en) | MIT | Hugging Face, ONNX, MASCHERA |
| maschera-ch-v63b | no disponible | 512 tokens (segun model card del predecesor) | NER PII suizo | no disponible | Hugging Face |
| jhu-clsp/mmBERT-base | 308M | no disponible | Encoder multilingue base | no disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la información disponible: el predecesor maschera-ch-v63b (que sigue online sin cambios y carece de las etiquetas JOBTITLE y FAMILYROLE) y el modelo base jhu-clsp/mmBERT-base. No se dispone de datos de benchmarks ni de especificaciones completas de alternativas de la misma categoría para una comparación más amplia.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: nunca ha visto un documento real, lo que explica la diferencia entre el rendimiento en sintético (Micro-F1 0,900) y en documentos gold (Micro-F1 0,757).
- Tasa de fuga del 1,27 % en documentos gold (6 fugas sobre 280 spans): en producción implica que una pequeña parte de los datos personales puede escapar del enmascarado, por lo que conviene combinarlo con las etapas de checksum y patrones de MASCHERA o con revisión humana.
- Sobre-enmascarado elevado en sintético (2757 casos): puede sustituir por placeholders fragmentos que no contienen datos personales, reduciendo la utilidad del texto resultante.
- Contexto limitado a 512 tokens: los documentos largos deben dividirse en ventanas solapadas manualmente o mediante MASCHERA; no hay gestión nativa de documentos completos.
- Rumantsch no soportado: el modelo cubre alemán, francés, italiano e inglés, pero no la cuarta lengua nacional suiza.
- No es un modelo generativo: no puede razonar, responder preguntas ni generar texto; solo etiqueta spans.
- Licencia MIT: permite uso comercial sin restricciones, pero no se documentan garantías ni responsabilidades del autor sobre el cumplimiento normativo derivado de su uso.
- Sesgos conocidos: no disponible en la información proporcionada; al entrenarse con datos sintéticos, la distribución de los documentos reales puede diferir de la del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semprerudi/maschera-ch-v71f
- Modelo predecesor: https://huggingface.co/semprerudi/maschera-ch-v63b
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Web de MASCHERA: https://www.maschera.ch/
- Repositorio de MASCHERA: https://github.com/semprerudi/maschera
