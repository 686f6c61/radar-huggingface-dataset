# rishanthrajendhran/ideadet-qwen8b-1m-outline

## Resumen

IdeaLens-Qwen3.5-9B (publicado en el Hub como `rishanthrajendhran/ideadet-qwen8b-1m-outline`) es un modelo de clasificación de texto desarrollado por Rishanth Rajendhran y colaboradores dentro del proyecto IdeaLens. Su objetivo es distinto del de los detectores habituales de texto generado por IA: no evalúa quién escribió las palabras, sino de quién son las ideas contenidas en un documento. Un texto cuyas ideas proceden de una persona se clasifica como humano aunque su prosa haya sido redactada por un modelo.

El modelo parte de Qwen3.5-9B (7.936.692.736 parámetros según los metadatos del Hub) y le añade una cabeza de clasificación de secuencia. La entrada no es el documento en bruto, sino un esquema (outline) con roles, una línea por elemento con el formato `[Role] content`. La salida es una probabilidad P(human); el documento se marca como generado por IA cuando esa probabilidad cae por debajo de un umbral calibrado (por defecto 0,05185, correspondiente a un 1 % de falsos positivos a nivel global).

Es relevante ahora porque aborda un problema de procedencia que los detectores de estilo no resuelven: distinguir el origen de las ideas del origen de la redacción, con umbrales calibrados por tasa de falsos positivos y un paquete Python (`idealens`) que orquesta la extracción del esquema y la puntuación. Se entrenó con el split de entrenamiento del corpus WildOutlines y se calibró con 80.000 documentos humanos del split de calibración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5-9B (`qwen3_5_text`) con cabeza de clasificación de secuencia |
| Parámetros totales | 7.936.692.736 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el autor indica que los pesos ocupan unos 16 GB en bf16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 15,9 GB) |

## Arquitectura y entrenamiento

IdeaLens-Qwen3.5-9B reutiliza el modelo de lenguaje Qwen3.5-9B (licencia Apache 2.0) y lo convierte en clasificador añadiendo una cabeza de secuencia sobre la salida del transformer. La entrada es un esquema con etiquetas de rol, un ítem por línea con el formato `[Role] content`, que un extractor previo genera a partir del documento completo. La salida es una probabilidad de clase humana, que se compara con umbrales fijados por tasa de falsos positivos.

El entrenamiento utiliza el split de entrenamiento del dataset WildOutlines, un corpus de esquemas con roles. La calibración de umbrales se realizó sobre 80.000 documentos humanos del split de calibración, generando cortes globales y por formato para tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 % y 5 %. En la información disponible no se detalla el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación binaria de procedencia de ideas: devuelve P(human) para un esquema con roles.
- Detección de ideas generadas por IA en documentos largos, con umbral configurable según tasa de falsos positivos.
- Puntuación por formato: los umbrales se ofrecen globales y específicos para los ocho formatos de documento contemplados por el pipeline.
- Integración con el paquete `idealens`, que clasifica el formato del documento, extrae el esquema y puntúa con el modelo.
- Calibración de umbrales en dominios propios mediante `idealens calibrate`.
- No dispone de generación de texto, tool calling, capacidades de agente ni visión: es un modelo de clasificación de secuencia.
- Soporte multilingüe limitado al inglés; para documentos alejados del texto web en inglés se recomienda recalibrar.

## Casos de uso

- Detección de autoría intelectual en trabajos académicos: el modelo evalúa si las ideas de un esquema pertenecen a una persona, aunque la redacción haya sido asistida por IA, usando el umbral calibrado al 1 % de falsos positivos.
- Moderación editorial: clasificar manuscritos o artículos recibidos en una revista para identificar los que reproducen ideas generadas por IA a nivel de esquema, sin penalizar la ayuda de redacción.
- Control de integridad en plataformas educativas: puntuar esquemas extraídos de redacciones largas y aplicar el corte por formato correspondiente al tipo de documento.
- Auditoría de contenidos en medios: procesar lotes de artículos en JSONL con `idealens run` y revisar los documentos cuya probabilidad P(human) queda por debajo del umbral global.
- Investigación en proveniencia de texto: usar el modelo como señal de referencia en estudios sobre generación asistida, con umbrales ajustables a distintos niveles de falsos positivos (0,1 % a 5 %).
- Construcción de pipelines propios de clasificación: integrar el modelo mediante `transformers` con `text-classification` sobre esquemas con roles generados por un extractor propio, y recalibrar con `idealens calibrate` para dominios especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 16 GB en bf16 para los pesos, según la model card; la inferencia requiere una GPU única.
- GPU recomendadas: no disponibles explícitamente; por tamaño en bf16, encaja en A100 40 GB, H100 y tarjetas de 24 GB en adelante.
- GPU de consumo: no se indica compatibilidad con tarjetas de 16 GB o menos en bf16; no hay datos de cuantización publicados para reducir el consumo.
- Opciones de despliegue: `transformers` (pipeline `text-classification`) y el paquete `idealens` (`pip install "idealens[hf]"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-Qwen3.5-9B | 7,94 B | No disponible | Detección de ideas por esquema | MIT | Hugging Face, 45 descargas |
| IdeaLens (modelo principal) | No disponible | No disponible | Detección de ideas a nivel de documento | No indicada en la información disponible | Hugging Face (`rishanthrajendhran/IdeaLens`) |
| ProseLens | No disponible | No disponible | Detección a nivel de prosa | No indicada en la información disponible | Hugging Face (`rishanthrajendhran/ProseLens`) |

## Limitaciones y advertencias

- Solo admite inglés; la model card advierte de que los umbrales no transfieren entre modelos y que, para documentos alejados del texto web en inglés, deben recalibrarse con documentos humanos del dominio propio.
- Los umbrales calibrados para este modelo no son válidos para las puntuaciones de otros modelos.
- La entrada debe ser un esquema con roles; puntuar el texto en bruto directamente no forma parte del flujo previsto. La extracción del esquema usa por defecto Gemini 3.7 Flash, lo que introduce una dependencia externa y de pago salvo que se configure otro proveedor.
- Riesgo de falsos positivos y negativos inherente a la clasificación: el corte por defecto asume un 1 % de falsos positivos a nivel global.
- No hay datos publicados de sesgos, benchmarks ni latencia.
- Aunque la licencia del modelo es MIT, el modelo base Qwen/Qwen3.5-9B se distribuye bajo Apache 2.0 y conviene verificar las condiciones de ambos al redistribuir.
- El número de descargas (45) y de likes (0) indica una adopción muy limitada, por lo que la validación en producción es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-qwen8b-1m-outline
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Detector principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Paquete Python idealens: https://github.com/RishanthRajendhran/IdeaLens
- PyPI: https://pypi.org/project/idealens/
- Artículo arXiv: https://arxiv.org/abs/2610.06778
- Colección IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Licencia MIT: https://opensource.org/license/mit
