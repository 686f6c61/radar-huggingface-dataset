# rishanthrajendhran/ideadet-qwen8b-1m-items

## Resumen

IdeaLens-Qwen3.5-9B-PerItem es un clasificador de texto derivado de Qwen/Qwen3.5-9B (7,94 mil millones de parámetros) al que se le ha añadido una cabeza de clasificación de secuencia. Lo desarrolla Rishanth Rajendhran y forma parte de la familia IdeaLens de detectores de texto generado por IA. Su particularidad es que evalúa la procedencia de las ideas de un documento en lugar de la de su prosa: un texto cuyas ideas son de una persona se considera humano aunque su redacción haya sido asistida o generada por un modelo.

El modelo no puntúa el documento completo, sino cada ítem de un esquema (outline) extraído previamente, y agrega las puntuaciones mediante la media de las log-odds. La salida es P(human) por ítem y por documento, con umbrales calibrados en el split `calibration` del corpus WildOutlines (80 000 documentos humanos) a distintos niveles de falsos positivos. Resulta relevante porque propone una alternativa metodológica al problema de la detección de IA: separar la autoría de las ideas de la autoría de las palabras.

El repositorio ocupa 15,9 GB y se publica bajo licencia MIT, con los pesos en formato safetensors e integración nativa con la librería `transformers`. El modelo está etiquetado en inglés y su uso previsto está ligado al paquete Python `idealens`, que orquesta la extracción de esquemas y la aplicación de los umbrales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje Qwen3.5-9B (`qwen3_5_text`) con cabeza de clasificación de secuencia (text-classification) |
| Parametros totales | 7 936 692 736 (7,94 B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en bf16, aproximadamente 16 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT (modelo base Qwen/Qwen3.5-9B bajo Apache 2.0) |
| Formato de pesos | safetensors (librería `transformers`; repo de 15,9 GB) |

## Arquitectura y entrenamiento

El modelo reutiliza el bloque de lenguaje de Qwen3.5-9B y añade una cabeza de clasificación de secuencia (la configuración de arquitectura de la etiqueta `qwen3_5_text`). El pipeline completo no evalúa documentos enteros: primero se clasifica el documento en uno de ocho formatos y se extrae un esquema con ítems etiquetados por rol; después el detector puntúa cada ítem de forma independiente y combina las puntuaciones por la media de las log-odds para obtener la probabilidad de documento. La extracción de esquemas con la que se entrenaron los detectores se realizó con Gemini 3.7 Flash, que también se usa por defecto en el paquete.

El entrenamiento se hizo sobre el split `train` del corpus WildOutlines, del que también proceden los umbrales de calibración (80 000 documentos humanos del split `calibration`). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o fases de ajuste con instrucciones. Los umbrales publicados en `thresholds.json` cubren tasas de falsos positivos de 0,1 %, 0,5 %, 1 %, 2 % y 5 %, con un corte global por tasa y cortes adicionales por formato y por tema; el corte global por defecto es 0,09609, correspondiente al 1 % de falsos positivos.

## Capacidades

- Clasificación de texto: devuelve P(human) por documento y por cada ítem del esquema (`item_p_human`).
- Detección de procedencia de ideas: atribuye el documento a un autor humano o a IA según el origen de sus ideas, no de su prosa.
- Puntuación a nivel de ítem: cada ítem del esquema se puntúa por separado y la agregación al documento se hace por media de log-odds.
- Soporte de múltiples formatos: el paquete distingue ocho formatos de documento y aplica cortes específicos por formato y tema.
- Calibración configurable: umbrales a cinco tasas de falsos positivos (0,1 %–5 %) más opción de recalibrar con `idealens calibrate` sobre documentos propios.
- Uso mediante `transformers` y mediante el paquete `idealens` (CLI y API de Python).
- No dispone de generación de texto, tool calling, capacidad de agente, visión ni audio: es un clasificador.
- Capacidades multilingües: no disponibles (entrenado y etiquetado para inglés).

## Casos de uso

- Detección de ensayos y trabajos académicos: extraer el esquema del documento y puntuar la procedencia de las ideas para señalar trabajos elaborados íntegramente con asistencia de IA, sin penalizar textos cuyas ideas son propias pero cuya redacción se asistió.
- Moderación de contenido editorial: integrar el score P(human) en un pipeline de revisión previa a publicación para priorizar revisión manual de los documentos por debajo del umbral del 1 % de falsos positivos.
- Verificación de propuestas o solicitudes largas: evaluar documentos extensos por ítems del esquema y obtener una lista de los puntos cuyo origen plausible es IA, útil en procesos de admisión o concesión de ayudas.
- Auditoría de corpus para investigación: filtrar colecciones de textos largos con `idealens score` sobre esquemas ya extraídos y usar los cortes por formato y tema publicados.
- Construcción de clasificadores propios: usar las puntuaciones por ítem como señal auxiliar en un modelo de priorización o de clasificación posterior (stacking).
- Calibración en dominio propio: con `idealens calibrate` sobre documentos humanos del propio dominio (por ejemplo, informes internos o textos jurídicos en inglés) para fijar cortes válidos fuera del texto web genérico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 16 GB en bf16 para los pesos del modelo (según la model card), más memoria para activaciones y el proceso de extracción de esquemas.
- GPU recomendadas: una única GPU con al menos 16 GB de VRAM; encajan A100 40/80 GB, H100 o tarjetas de 24 GB como RTX 4090/3090 con holgura en bf16.
- ¿Cabe en GPU de consumo?: sí, en GPUs con 24 GB o más en bf16; en tarjetas de 16 GB habría que restringir el tamaño de entrada o recurrir a cuantización (no se ha publicado una versión cuantizada).
- Opciones de despliegue: `transformers` (pipeline de text-classification) y el paquete `idealens` (`idealens run`, `idealens score`, API de Python). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Consideración adicional: el flujo completo requiere un proveedor para `classify` y `extract` (por defecto Gemini 3.7 Flash con `GEMINI_API_KEY`, o Vertex, OpenAI, Anthropic, OpenRouter o un servidor local), por lo que el coste y la latencia dependen también de esa etapa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tarea | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-Qwen3.5-9B-PerItem | 7,94 B | no disponible | MIT (base Apache 2.0) | Detección de ideas por ítem | Hugging Face + PyPI (`idealens`) |
| IdeaLens | no disponible | no disponible | no disponible | Detección de ideas a nivel de documento | Hugging Face |
| ProseLens | no disponible | no disponible | no disponible | Detección de prosa generada | Hugging Face |

Los modelos comparables de la misma familia (IdeaLens y ProseLens) están referenciados en el repositorio, pero la información disponible no incluye sus parámetros, contexto ni licencia, por lo que la comparación numérica queda incompleta.

## Limitaciones y advertencias

- Riesgo de alucinación: no aplica como tal al ser un clasificador, pero la señal depende de la calidad de la extracción del esquema, que se hace con un modelo externo (por defecto Gemini 3.7 Flash); una extracción deficiente puede distorsionar la puntuación.
- Sesgos de dominio: los umbrales se calibraron sobre el split `calibration` de WildOutlines (80 000 documentos humanos), mayoritariamente texto web en inglés; la propia model card advierte de que hay que recalibrar con `idealens calibrate` para documentos que no se parezcan a ese corpus.
- Portabilidad de umbrales: un corte ajustado para un modelo no es transferible a las puntuaciones de otro.
- Idioma: el modelo está etiquetado solo en inglés; el rendimiento fuera de ese idioma no está documentado.
- Contexto y cuantización: no se publica la longitud de contexto del modelo base ni versiones cuantizadas.
- Dependencia externa: el flujo completo necesita un proveedor de extracción de esquemas, lo que introduce costes de API y riesgos de privacidad si se envían documentos sensibles.
- Uso comercial: la licencia MIT es permisiva, pero el modelo base Qwen/Qwen3.5-9B se distribuye bajo Apache 2.0 y sus términos aplican a los pesos derivados.
- Adopción temprana: el repositorio tiene 49 descargas y ningún like en el momento de esta ficha, y la versión actualizada data de diciembre de 2026; un volumen tan bajo de uso implica poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-qwen8b-1m-items
- Modelo principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Colección IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del paquete: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Artículo (arXiv): https://arxiv.org/abs/2610.06778
