# semprerudi/maschera-ch-v74b

## Resumen

maschera-ch-v74b es un modelo de clasificación de tokens (etiquetado BIO) desarrollado por el autor semprerudi bajo el proyecto MASCHERA, una herramienta de escritorio local para anonimizar y seudonimizar datos personales en documentos suizos en alemán, francés, italiano e inglés antes de enviarlos a servicios de IA. Se construye sobre el modelo base jhu-clsp/mmBERT-base (arquitectura ModernBERT de 22 capas y 307.603.295 parámetros) y se publica con licencia MIT.

El modelo resuelve la detección de entidades personales típicas de la administración y la documentación suiza: identificadores con dígito de control (AHV, UID, IBAN, referencias QR, GLN), direcciones, nombres, cargos, roles familiares, fechas y referencias administrativas. Genera 95 etiquetas BIO sobre 47 tags, lo que permite sustituir cada fragmento por marcadores como `[FULLNAME_1]`, `[AHVN13_1]`, `[STREET_1]` o `[JOBTITLE_1]`.

Es relevante ahora porque el cumplimiento de la RevDSG/FADP obliga a tratar los datos personales antes de su procesamiento externo, y este modelo forma parte de un flujo local que no envía datos a terceros. Respecto a su predecesor maschera-ch-v71f, mantiene exactamente los mismos 47 tags y añade mejoras de reconocimiento para nombres de contacto junto a empresas, nombres en mayúsculas tras fórmulas de tratamiento, formatos con apellido primero y localidades pequeñas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), 22 capas, modelo base jhu-clsp/mmBERT-base |
| Parametros totales | 307.603.295 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (los documentos largos se dividen en ventanas superpuestas por la herramienta) |
| Tipos de cuantizacion | no disponible; se publican pesos en precisión completa en safetensors y ONNX |
| Idiomas soportados | de, fr, it, en (rumantsch no soportado) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, 1,2 GB) y ONNX (opset 18, model.onnx + model.onnx.data, 1,2 GB) |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens de tipo encoder basado en ModernBERT (jhu-clsp/mmBERT-base), con 22 capas y 308 millones de parámetros. La cabeza de clasificación emite 95 etiquetas BIO sobre 47 tags con el contrato `6abcddcc`, formado por los 45 tags de `b7a96dc9` más `JOBTITLE` y `FAMILYROLE`. La ventana de entrada es de 512 tokens y los documentos más largos se gestionan mediante ventanas con solapamiento en la herramienta MASCHERA, que además antepone y pospone manualmente los tokens `<bos>` y `<eos>` en el flujo ONNX.

Los datos de entrenamiento son únicamente sintéticos: el autor indica que el modelo no ha visto nunca un documento real. No se especifican en la información disponible el número de tokens ni la composición detallada del corpus, ni si hubo fases de RLHF o DPO (en una tarea de etiquetado no supervisado de esta naturaleza no se documenta ninguno). La conversión a ONNX se verifica de forma estricta frente al modelo PyTorch en cada compilación, de modo que las diferencias numéricas no alteran el resultado del enmascarado; el repositorio `packs/ch/modell.json` incluye un SHA-256 por cada fichero del directorio.

## Capacidades

- Clasificación de entidades personales (PII) con etiquetado BIO en alemán, francés, italiano e inglés.
- Reconocimiento de identificadores suizos con dígito de control: AHV (AHVN13), UID, IBAN, referencia QR y GLN.
- Detección de direcciones: calle, número de edificio, código postal y ciudad.
- Detección de nombres completos, nombres de contacto junto a empresas, formatos con apellido primero y nombres en mayúsculas tras formas de tratamiento.
- Detección de cargos (`JOBTITLE`), roles familiares (`FAMILYROLE`), fechas y referencias administrativas.
- Seudonimización mediante sustitución por marcadores correlacionados del tipo `[TAG_n]`.
- Inferencia con PyTorch/Transformers (`pipeline("token-classification", aggregation_strategy="simple")`) y con `onnxruntime` + `tokenizers` + `numpy` sin PyTorch.
- No soporta tool calling, agentes ni modo de razonamiento: es un modelo puramente extractivo de secuencias etiquetadas.
- Rumantsch no está soportado.

## Casos de uso

- Enmascarado previo al envío a servicios de IA: se etiquetan los datos personales de un documento legal o administrativo suizo y se sustituyen por marcadores antes de pasar el texto a un LLM externo, de modo que la empresa permanece dentro de la RevDSG/FADP. Es el caso de uso principal para el que se diseñó el modelo.
- Anonimización por lotes en despachos de abogados y administraciones: el modelo detecta nombres, direcciones, AHV e IBAN en expedientes alemanes, franceses e italianos; MASCHERA divide documentos largos en ventanas de 512 tokens y añade fases de comprobación de dígitos de control.
- Tuberías de cumplimiento RGPD/RevDSG en procesos de ingesta de CV y expedientes de clientes: el modelo aporta la capa NER y la herramienta añade el análisis de patrones, lo que permite redactar campos antes de almacenar o exportar datos.
- Integración en aplicaciones con ONNX Runtime en entornos sin PyTorch: el paquete `onnx/` (1,2 GB) permite ejecutar el modelo solo con `onnxruntime`, `tokenizers` y `numpy`, adecuado para despliegues ligeros de escritorio o contenedores.
- Enmascarado de documentos de Office y PDF: desde MASCHERA 3.0.0 la herramienta devuelve Word, PDF, PowerPoint, Excel y OpenDocument con los datos ya sustituidos en su propio formato, usando este modelo como etapa de reconocimiento desde la versión 3.1.0.
- Preprocesado de correos y correspondencia para asistentes internos: el modelo etiqueta nombres, cargos, direcciones y números suizos en correos multilingües (de/fr/it/en) antes de que el contenido llegue a un sistema de búsqueda o respuesta.
- Seudonimización con trazabilidad: los marcadores numerados por tipo permiten reconstruir el texto original a partir de una tabla de mapeo local, útil cuando se necesita analizar datos sin exponer identidades reales.

## Benchmarks y rendimiento

La model card solo incluye una tabla comparativa con el predecesor ch-v71f, medida con la herramienta MASCHERA alrededor del modelo (checksums, patrones y reglas) a fecha de la versión 3.1.0 (23 de diciembre de 2026). El único dato visible en la información proporcionada es el tamaño del conjunto de evaluación (2.000 documentos sintéticos; la fila de ch-v71f queda truncada). Los resultados numéricos de esa tabla no están disponibles en la información proporcionada, por lo que no se reproducen cifras.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia por tamaño de pesos, los ficheros en precisión completa ocupan 1,2 GB (safetensors y ONNX), a lo que hay que sumar las activaciones para una ventana de 512 tokens.
- GPU recomendadas: no especificadas por el autor. El modelo cabe con holgura en una GPU de consumo de gama media-alta (por ejemplo serie RTX 30/40); en uso de escritorio puede ejecutarse en CPU con ONNX Runtime.
- Opciones de despliegue: `transformers` (pipeline de token-classification con `aggregation_strategy="simple"`) y `onnxruntime` + `tokenizers` + `numpy`; también está integrado en la aplicación MASCHERA (Windows, macOS, Linux y Docker).
- Latencia y throughput estimados: no disponibles.
- Gestión de documentos largos: la ventana es de 512 tokens; debe dividirse el texto en ventanas con solapamiento o usar MASCHERA, que lo hace e incorpora las etapas de checksum y patrones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de otros modelos de detección de PII específicos para documentos suizos en la información proporcionada. La única comparación disponible es con el predecesor de la misma familia:

| Modelo | Relación | Tags | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| maschera-ch-v74b | Sucesor directo | 47 tags (95 etiquetas BIO) | 512 tokens | MIT | Modelo actual de MASCHERA desde 3.1.0 |
| maschera-ch-v71f | Predecesor | 47 tags (mismo conjunto) | 512 tokens | MIT (según la familia) | Modelo de MASCHERA 2.5.0 a 3.0.0, sigue en línea sin cambios |

No se proporciona comparación cuantitativa de rendimiento entre ambos en la información disponible. Otros modelos genéricos de detección de PII no cuentan con datos verificables en esta ficha, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Entrenado solo con datos sintéticos: nunca ha visto documentos reales, por lo que puede fallar en formatos, jerga o disposiciones no representadas en el corpus sintético.
- Ventana de 512 tokens: los documentos más largos requieren fragmentación manual con solapamiento o el uso de MASCHERA; los límites de las ventanas pueden cortar entidades.
- Rumantsch no está soportado; solo de, fr, it, en.
- Riesgo de alucinación de entidades: como todo modelo NER, puede etiquetar como dato personal texto que no lo es o dejar sin detectar entidades poco frecuentes; el autor recomienda el flujo con checksums y patrones de MASCHERA para mitigarlo.
- Los datos de evaluación publicados son escasos en la información disponible y provienen de documentos sintéticos, no de un conjunto de test real.
- Sesgos conocidos: no se documentan en la información proporcionada.
- Licencia MIT: permite uso comercial, modificación y redistribución sin restricciones relevantes aparte de conservar el aviso decopyright y la licencia; no obstante, el cumplimiento normativo del enmascarado es responsabilidad del despliegue.
- Si se integra manualmente, es necesario añadir `<bos>` y `<eos>` al flujo ONNX, aplicar correctamente la agregación `I-`/`B-` y recortar los offsets para no arrastrar espacios; un manejo incorrecto degrada el enmascarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semprerudi/maschera-ch-v74b
- Predecesor maschera-ch-v71f: https://huggingface.co/semprerudi/maschera-ch-v71f
- Web de MASCHERA: https://www.maschera.ch/
- Repositorio y descargas de MASCHERA: https://github.com/semprerudi/maschera
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
