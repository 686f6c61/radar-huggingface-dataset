# semprerudi/maschera-ch-v83

## Resumen

maschera-ch-v83 es un modelo de clasificación de tokens (token classification, esquema BIO) desarrollado por el usuario semprerudi y afiliado al proyecto MASCHERA, una aplicación de escritorio libre para enmascarar y anonimizar datos personales en documentos suizos antes de enviarlos a un servicio de IA. El modelo detecta y etiqueta fragmentos con información personal en alemán, francés, italiano e inglés, y actúa como etapa de reconocimiento dentro de una cadena que incluye validación de dígitos de control y patrones. Está construido sobre el encoder `jhu-clsp/mmBERT-base` (ModernBERT), con 22 capas y unos 308 millones de parámetros.

El modelo etiqueta 47 tipos de entidad mediante 95 etiquetas BIO, entre ellas identificadores suizos con dígito de control (AHV, UID, IBAN, referencia QR, GLN), direcciones, nombres, títulos laborales, roles familiares, fechas y referencias administrativas. La ventana de contexto es de 512 tokens; los documentos más largos deben trocearse en ventanas solapadas o gestionarse con MASCHERA, que añade esa lógica junto con las etapas de checksum y regex.

Su relevancia práctica radica en que es un modelo pequeño, de licencia MIT y con exportación ONNX (0,84 GB) que puede ejecutarse en local con `onnxruntime`, `tokenizers` y `numpy`, sin PyTorch. La taxonomía está pensada para el cumplimiento de la normativa suiza (revDSG/FADP) en un escenario de uso concreto: aplicar pseudonimización determinista antes de pasar documentación confidencial a un LLM externo. La versión v83 es sucesora de maschera-ch-v74b y se distribuye con MASCHERA 3.5.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-base`), 22 capas |
| Parametros totales | 307.603.295 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible; el export ONNX es en precisión completa (opset 18) y la tabla de vocabulario en media precisión sin pérdida declarada |
| Idiomas soportados | de, fr, it, en (romanche no soportado) |
| Licencia | MIT |
| Formato de pesos | safetensors (1,2 GB) y ONNX (`model.onnx` + `model.onnx.data`, 0,84 GB) |
| Tarea | token classification con esquema BIO (95 etiquetas sobre 47 tipos de entidad) |
| Tamano del repositorio | 2,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (`jhu-clsp/mmBERT-base`) con 22 capas y 308 millones de parámetros, adaptado a clasificación de tokens en esquema BIO. La cabeza de clasificación emite 95 etiquetas sobre 47 tipos de entidad, con un contrato de etiquetas (`6abcddcc`) que es idéntico al de la versión anterior v74b; respecto a `b7a96dc9`, añade las etiquetas `JOBTITLE` y `FAMILYROLE`. El modelo no procesa más de 512 tokens por pasada, y es la herramienta envolvente la que aplica ventanas solapadas sobre documentos largos.

Los datos de entrenamiento son textos sintéticos y noticias publicadas de Wikinews en las que se sustituyeron nombres, empresas, lugares y fechas por valores inventados; según la model card, el modelo nunca ha visto un documento confidencial. No se especifica en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni si hubo ajuste fino completo frente a LoRA. Como innovaciones técnicas destacables, el autor subraya la exportación a ONNX en precisión completa comparada estrictamente con el modelo PyTorch en cada build, y la inclusión de un fichero `pack.json` con las etiquetas y un listado de checksums SHA-256 en `packs/ch/modell.json`.

## Capacidades

- Detección y etiquetado de datos personales (PII) en alemán, francés, italiano e inglés, con 47 tipos de entidad y 95 etiquetas BIO.
- Reconocimiento de identificadores suizos con dígito de control: AHV (número AVS), UID, IBAN, referencia QR y GLN.
- Reconocimiento de direcciones estructuradas: calle, número de edificio, código postal y ciudad como entidades separadas.
- Reconocimiento de nombres de persona, títulos laborales y roles familiares, incluidos apellidos que coinciden con palabras corrientes (por ejemplo "Winter" o "Koch").
- Reconocimiento de fechas y referencias administrativas.
- Capacidad de pseudonimización: el modelo no sustituye los fragmentos por sí mismo, pero la combinación con MASCHERA (o con un script propio que use sus offsets) permite reemplazarlos por marcadores como `[FULLNAME_1]` o `[AHVN13_1]`.
- No soporta tool calling, agentes ni modos de razonamiento explícito: su salida es únicamente una secuencia de etiquetas por token.
- No soporta romanche de forma explícita.

## Casos de uso

- Enmascaramiento previo al envío de documentos a un LLM: el modelo identifica nombres, direcciones, IBAN y números AHV en el prompt y se sustituyen por marcadores antes de llamar a una API externa; reduce el riesgo de tratamiento no conforme de datos personales.
- Cumplimiento normativo suizo (revDSG/FADP): integrado como etapa de un pipeline de anonimización de expedientes antes de auditarlos con herramientas de IA, permite preservar la estructura del texto mientras se eliminan identificadores directamente personales.
- Tratamiento de expedientes administrativos y jurídicos: el modelo reconoce referencias administrativas, fechas y nombres en documentos cortos y notas de caso; forma parte del modelo MASCHERA, que da de vuelta Word, PDF, PowerPoint, Excel y OpenDocument con los datos ya enmascarados.
- Procesamiento local sin GPU ni PyTorch: el export ONNX (0,84 GB) con `onnxruntime`, `tokenizers` y `numpy` permite desplegarlo en estaciones sin hardware acelerador o en contenedores muy ligeros (la aplicación MASCHERA está disponible para Windows, macOS, Linux y Docker).
- Filtro previo a búsquedas o embeddings: etiquetar PII antes de indexar documentación en un sistema de búsqueda semántica para evitar que datos sensibles aparezcan en los resultados o en los logs.
- Generación de datasets anonimizados para evaluación: usar el modelo para marcar y rescribir PII en corpus suizos y construir conjuntos internos de prueba sin datos confidenciales reales.
- Extracción de campos estructurados en agregadores de formularios: las etiquetas separadas para calle, número de edificio, código postal y ciudad permiten reconstruir direcciones normalizadas a partir de texto libre en alemán, francés o italiano.
- Moderación y auditoría interna: detección de fugas accidentales de identificadores personales en registros, notas de soporte o transcripciones.

## Benchmarks y rendimiento

La model card menciona dos mediciones: una sobre un conjunto sintético de 2000 documentos con 31.168 entidades, y otra sobre documentos "gold". Los valores concretos están truncados en la información disponible ("Size | 2000 documents, 31,168 gol"), por lo que no se pueden transcribir cifras exactas de precisión, recall o F1 sin inventarlas.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica que cada build compara estrictamente el export ONNX con el modelo PyTorch y que ambos obtienen las mismas figuras sobre los documentos "gold".

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,8 GB en el export ONNX en precisión completa; el modelo safetensors ocupa 1,2 GB en disco.
- GPU recomendadas: el modelo es lo bastante pequeño para funcionar en cualquier GPU consumer con 2 GB de VRAM o más; también es viable en CPU dado que la ventana es de 512 tokens y el modelo tiene 308 millones de parámetros.
- Cabe en GPUs consumer: sí, en RTX 3060, RTX 4060, RTX 4090, Mac con Apple Silicon (vía ONNX) y en portátiles recientes con aceleración básica.
- Opciones de despliegue: `onnxruntime` con el export de la carpeta `onnx/`; `transformers` con `pipeline("token-classification")`; despliegue mediante MASCHERA (escritorio y Docker). Los pipelines de servidor (vLLM, TGI, Ollama) están orientados a modelos generativos y no son la vía natural para un encoder de token classification.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La naturaleza del modelo (encoder de 22 capas con ventana de 512 tokens) sugiere inferencia en milisegundos por fragmento en CPU moderna y en el orden de decenas de milisegundos o menos en GPU, pero no se han publicado cifras.

## Comparativa con modelos similares

No hay datos de benchmarks publicados en la información disponible para comparar con alternativas de forma cuantitativa. La comparación siguiente se limita a características objetivas de la ficha comparativa y no se apoya en números de rendimiento.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| maschera-ch-v83 | 307M (encoder ModernBERT) | 512 tokens | de, fr, it, en | MIT | safetensors, ONNX | Foco suizo; 95 etiquetas BIO sobre 47 tipos de entidad; incluye identificadores como AHV, UID, IBAN o GLN |
| maschera-ch-v74b | 307M (misma base) | 512 tokens | de, fr, it, en | MIT | safetensors, ONNX | Versión anterior, modelo de MASCHERA 3.1.0; el autor declara mejor recall en tablas, notas de caso cortas y apellidos en v83 |
| `jhu-clsp/mmBERT-base` | 307M | Contexto nativo del encoder ModernBERT, no disponible en esta ficha | multilingüe (encoder multilingüe) | no disponible en esta ficha | safetensors | Modelo base del que parte maschera-ch-v83; no está especializado en PII |

No se dispone en la información proporcionada de comparativas con otros detectores de PII suizos (por ejemplo modelos específicos de NER comercial o modelos privados). Las cifras de rendimiento comparativo se indican como "no disponibles".

## Limitaciones y advertencias

- El modelo no ha visto nunca un documento confidencial real; está entrenado sobre textos sintéticos y noticias de Wikinews con entidades sustituidas, por lo que el rendimiento en dominios muy específicos (contratos, historiales médicos, expedientes judiciales reales) puede diferir del medido en el conjunto "gold".
- Riesgo de alucinación a nivel de etiqueta: un encoder de clasificación puede marcar entidades erróneas o no marcarlas si el texto presenta formatos atípicos, y no tiene mecanismo interno de verificación; las etapas de checksum y regex de MASCHERA se añaden precisamente para cubrir huecos del modelo.
- Ventana de 512 tokens: los documentos largos deben trocearse en ventanas solapadas. Sin esa lógica externa pueden perderse entidades que crucen los límites de ventana o quedar truncadas.
- El romanche no está soportado; tampoco se documenta cobertura de otros dialectos o idiomas suizos oficiales más allá de de, fr, it y en.
- El modelo no garantiza la supresión de todas las categorías sensibles: la taxonomía cubre las 47 entidades descritas, pero no un concepto general de "dato personal" indefinido; usarlo como única barrera de cumplimiento es insuficiente y debe combinarse con revisión humana y reglas deterministas.
- Licencia MIT: permite uso comercial, modificaciones y redistribución; el autor no impone restricciones de uso comercial. No obstante, la conformidad con revDSG/FADP de un despliegue concreto sigue siendo responsabilidad del usuario.
- Los modelos de la familia maschera-ch están publicados con 0 descargas y 0 likes en el momento de esta ficha, por lo que no hay evidencia pública comunitaria de validaciones independientes; el autor recomienda comparar el export ONNX con el modelo PyTorch en cada build.
- Las mediciones publicadas por el autor se refieren a dos conjuntos propios (sintético y "gold") y no a benchmarks estándar; los números no son comparables con los de otras familias de modelos.

## Enlaces

- Hugging Face: https://huggingface.co/semprerudi/maschera-ch-v83
- Versión anterior: https://huggingface.co/semprerudi/maschera-ch-v74b
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Sitio del proyecto: https://www.maschera.ch/
- Código y descargas: https://github.com/semprerudi/maschera
