# rishanthrajendhran/ideadet-qwen8b-1m-items

## Resumen

IdeaLens-Qwen3.5-9B-PerItem (identificador en Hugging Face: `rishanthrajendhran/ideadet-qwen8b-1m-items`) es un clasificador de texto derivado de Qwen/Qwen3.5-9B, desarrollado por Rishanth Rajendhran y colaboradores en el marco del proyecto IdeaLens. Su particularidad es que no intenta determinar quién escribió las palabras de un documento, sino de quién son las ideas que contiene: un texto cuyas ideas proceden de una persona se clasifica como humano aunque gran parte de su prosa haya sido redactada por una IA. Esta distinción entre detección a nivel de prosa y detección a nivel de idea es el problema central que aborda el modelo.

Técnicamente es un modelo de 7.936.692.736 parámetros (aproximadamente 7,9 B) construido sobre el modelo de lenguaje de Qwen3.5-9B al que se le añade una cabeza de clasificación de secuencias, por lo que la tarea declarada en el pipeline es `text-classification`. La variante "PerItem" evalúa cada elemento del esquema (outline) del documento de forma independiente y agrega las puntuaciones al documento completo mediante la media de los log-odds. Se entrenó sobre la partición de entrenamiento del corpus WildOutlines y se publica junto a umbrales calibrados a distintos niveles de falsos positivos.

Es relevante ahora porque la detección de texto generado por IA basada en la prosa se degrada cuando un autor humano usa un modelo para redactar a partir de sus propias ideas, y este enfoque ofrece una alternativa operativa con umbrales calibrados sobre 80.000 documentos humanos y una tasa de falsos positivos controlada explícitamente. El repositorio es pequeño en adopción (14 descargas, 0 likes) y su licencia es no comercial, lo que condiciona su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B) con cabeza de clasificación de secuencias |
| Parámetros totales | 7.936.692.736 (7,9 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16, ~16 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC BY-NC-SA 4.0 (modelo base Qwen/Qwen3.5-9B bajo Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza el modelo de lenguaje de Qwen3.5-9B y le añade una cabeza de clasificación de secuencias, siguiendo el esquema clásico de fine-tuning para `text-classification` con la librería transformers. La innovación no está en la arquitectura sino en la unidad de análisis: en lugar de clasificar el documento completo, la variante PerItem puntúa cada elemento del outline por separado y agrega los resultados al documento mediante la media de los log-odds. El pipeline asociado (paquete `idealens`) asigna a cada documento uno de ocho formatos, extrae el outline con un prompt, un vocabulario de roles y ejemplos resueltos concretos, y después puntúa ese outline con este modelo.

El entrenamiento se realizó sobre la partición de entrenamiento del dataset WildOutlines, un corpus de documentos con outlines etiquetados. Según la model card, durante la preparación de los datos de entrenamiento se aplica un paso de parafraseo, pero los outlines deben puntuarse tal como se extraen en inferencia. Los umbrales de decisión se ajustaron sobre la partición `calibration` de WildOutlines, que contiene 80.000 documentos humanos, con cortes globales, por formato y por tema a tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 % y 5 %. El corte global por defecto es 0,09609, correspondiente al 1 % de falsos positivos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Detección de procedencia de ideas: clasifica un documento según si sus ideas atribuyen a un humano o a una IA, con salida P(human) a nivel de documento y P(human) por elemento del outline.
- Clasificación por elemento (per-item): devuelve `item_p_human` para cada ítem del outline, lo que permite inspeccionar qué partes del documento disparan la señal.
- Agregación por media de log-odds: combina las puntuaciones de los ítems en una única puntuación de documento.
- Umbrales calibrados: aplica cortes globales, por formato y por tema a cinco tasas de falsos positivos distintas.
- Clasificación de formato documental: el pipeline asociado asigna cada documento a uno de ocho formatos antes de la extracción del outline.
- Extracción de outlines con roles: genera outlines etiquetados con roles mediante un prompt y vocabulario específicos, usando Gemini 3.7 Flash por defecto y con soporte para Vertex, OpenAI, Anthropic, OpenRouter o servidores locales.
- Integración con transformers y con el paquete `idealens` (PyPI, extra `hf`), incluyendo uso por línea de comandos sobre JSONL.
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling ni modo thinking en la información disponible.

## Casos de uso

- Verificación de autoría en publicaciones académicas: dado un manuscrito, el pipeline extrae su outline y el modelo puntúa cada idea; un artículo con ideas originales del autor pero prosa asistida por IA se clasifica como humano, evitando falsos positivos en revisiones editoriales.
- Moderación de contenido en plataformas de escritura: se puede aplicar el corte al 1 % de falsos positivos sobre documentos largos para marcar envíos sospechosos sin penalizar a autores que usan asistentes de redacción sobre su propio material.
- Auditoría de trabajos estudiantiles: el desglose `item_p_human` permite al evaluador ver qué secciones concretas del esquema parecen generadas, en lugar de una única etiqueta opaca sobre el texto completo.
- Investigación sobre procedencia de contenido: el modelo sirve como componente de un estudio comparativo entre detección a nivel de prosa (ProseLens) y a nivel de idea (IdeaLens) sobre el mismo corpus.
- Calibración por dominio: para dominios distintos del texto web en inglés, el paquete permite reajustar los cortes con `idealens calibrate` sobre documentos humanos propios y reutilizar este detector sin cambiar los pesos.
- Análisis de corpus a gran escala: al ser un clasificador de 7,9 B en bf16 que cabe en una sola GPU, se puede procesar un lote de documentos JSONL en una pasada con `idealens run docs.jsonl -o scores.jsonl`, registrando P(human) y el veredicto por documento.
- Detección de ideas en documentos con estructura de outline: útil en informes, propuestas y artículos con secciones claras, donde la agregación por ítem aprovecha la estructura en lugar de promediar sobre texto plano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en bf16, según la model card; una GPU es suficiente.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño en bf16 encaja en A100 40 GB, H100, L40S o RTX 6000 Ada. En GPUs de consumo de 24 GB (RTX 3090, 4090) el peso en bf16 ocupa cerca de 16 GB, dejando margen limitado para activaciones y lote.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más en bf16; en tarjetas de 16 GB requeriría cuantización, cuyos formatos no se documentan.
- Opciones de despliegue: transformers (librería declarada), paquete `idealens` con extra `hf` y endpoints compatibles. No se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-Qwen3.5-9B-PerItem | 7,9 B | no disponible | Detección de ideas por ítem | CC BY-NC-SA 4.0 | Hugging Face, 14 descargas |
| IdeaLens | no disponible | no disponible | Detección de ideas a nivel de documento | no disponible | Hugging Face (modelo principal del proyecto) |
| ProseLens | no disponible | no disponible | Detección de prosa generada por IA | no disponible | Hugging Face (contraparte a nivel de prosa) |
| Qwen/Qwen3.5-9B (base) | 9 B (según nombre) | no disponible | Modelo de lenguaje general | Apache 2.0 | Hugging Face |

La comparación con detectores de texto generado por IA de propósito general no está disponible en la información proporcionada; los únicos modelos comparables documentados son los del propio proyecto IdeaLens y el modelo base.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial, exige atribución y obliga a compartir las obras derivadas bajo la misma licencia. El modelo base Qwen3.5-9B es Apache 2.0, pero la licencia del fine-tuning es más restrictiva.
- Los umbrales calibrados no son transferibles entre modelos: un corte ajustado para este detector no sirve para otro, y aplicarlo produciría tasas de error no controladas.
- Los cortes por defecto se ajustaron sobre texto web en inglés; para documentos de otros dominios o idiomas hay que recalibrar con `idealens calibrate` sobre documentos humanos propios.
- El modelo solo declara inglés; su comportamiento en castellano u otros idiomas no está documentado ni validado.
- Dependencia del pipeline de extracción: la puntuación depende de que el outline se extraiga con el prompt, el vocabulario de roles y los ejemplos con los que se entrenó; usar otro extractor o prompt puede degradar los resultados.
- El pipeline por defecto recurre a Gemini 3.7 Flash para clasificar formato y extraer outlines, lo que introduce una dependencia de un servicio externo y de una clave de API, además de enviar el texto a un tercero.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificación errónea: la salida es una probabilidad calibrada para una tasa de falsos positivos concreta, no una certeza sobre la autoría.
- No se documentan sesgos conocidos, comportamiento en documentos muy cortos, ni robustez frente a texto adversarial o parafraseado deliberadamente.
- Adopción muy baja (14 descargas, 0 likes) y repo de 15,9 GB; conviene validar el modelo en el dominio propio antes de integrarlo en un flujo de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-qwen8b-1m-items
- Modelo principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- Contraparte a nivel de prosa ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Repositorio del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Colección IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Artículo (arXiv): https://arxiv.org/abs/2610.06778
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
