# rishanthrajendhran/IdeaLens-Qwen3.5-9B-PerItem

## Resumen

IdeaLens-Qwen3.5-9B-PerItem es un detector de texto de nivel de idea desarrollado por Rishanth Rajendhran y colaboradores. A diferencia de los clasificadores habituales de deteccion de texto generado por IA, que evaluan la autoria de las palabras, este modelo juzga de quien son las ideas contenidas en un documento: un texto cuyas ideas pertenecen a una persona se considera humano aunque su prosa haya sido redactada por una IA.

Se construye sobre el modelo de lenguaje Qwen3.5-9B (7.936.692.736 parametros) al que se anade una cabeza de clasificacion de secuencia. El modelo lee cada elemento de un esquema (outline) de forma independiente y agrega las puntuaciones por la media de sus log-odds para obtener la probabilidad de documento humano. Forma parte de la familia IdeaLens, junto con el detector principal IdeaLens y el contrapunto de nivel de prosa ProseLens.

Es relevante porque aborda un problema creciente en la evaluacion de autoria y procedencia intelectual en textos largos: distinguir entre "quien escribio las palabras" y "de quien son las ideas", una tarea que los detectores de texto convencionales no resuelven.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B) con cabeza de clasificacion de secuencia |
| Parametros totales | 7.936.692.736 (7,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, aproximadamente 16 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (modelo base Qwen/Qwen3.5-9B bajo Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza el modelo de lenguaje de Qwen3.5-9B (7,9 B parametros) y le anade una cabeza de clasificacion de secuencia para la tarea de text-classification. La inferencia se realiza por elemento: cada item del esquema se puntua de forma individual y las puntuaciones se agregan al documento mediante la media de sus log-odds. La salida es P(human), y un documento se marca como generado por IA cuando P(human) cae por debajo de un umbral.

El entrenamiento se realizo sobre el split de entrenamiento del corpus WildOutlines (rishanthrajendhran/WildOutlines). Los umbrales se ajustaron sobre los 80.000 documentos humanos del split `calibration` de WildOutlines, con cortes globales, por formato y por tema para tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 % y 5 %. El corte global por defecto es 0,09609, correspondiente a una tasa de falsos positivos del 1 %. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion de documentos para detectar si sus ideas proceden de una persona o de una IA (idea provenance).
- Puntuacion por elemento (per-item) de esquemas extraidos de documentos, con agregacion a nivel de documento por media de log-odds.
- Salida calibrada en forma de probabilidad P(human) y veredicto binario segun umbral.
- Umbrales preajustados a cinco tasas de falsos positivos (0,1 %, 0,5 %, 1 %, 2 %, 5 %), con variantes globales, por formato y por tema.
- Clasificacion de documentos en ocho formatos distintos dentro del pipeline de IdeaLens.
- Soporte de extraccion de esquemas con roles mediante el paquete idealens (el extractor por defecto es Gemini 3.7 Flash, con opcion de proveedores alternativos).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Deteccion de procedencia intelectual en articulos academicos: el modelo permite evaluar si las ideas de un manuscrito pertenecen a un autor humano aunque el texto haya sido pulido o redactado con asistencia de IA, puntuando cada elemento del esquema y agregando por log-odds.
- Moderacion y politica editorial en plataformas de contenido: integrado en el pipeline de idealens, se puede aplicar a documentos JSONL en lote para marcar aquellos cuyo P(human) cae por debajo del umbral del 1 % de falsos positivos.
- Auditoria de trabajos estudiantiles: al separar la autoria de las ideas de la autoria de la prosa, permite distinguir entre un estudiante que uso IA para redactar sus propias ideas y un caso de generacion completa de contenido.
- Analisis de corpus para investigacion: clasificacion masiva de documentos largos con umbrales ajustados por formato y tema, util para estudios sobre la prevalencia de ideas generadas por IA en distintos dominios.
- Verificacion de atribucion en periodismo y ensayismo: el modelo ayuda a determinar si las tesis de un texto son atribuibles a una fuente o autor concreto frente a contenido sintetico.
- Calibracion por dominio: con `idealens calibrate`, se pueden ajustar umbrales sobre documentos humanos propios para adaptar el detector a dominios alejados del texto web en ingles.
- Integracion en pipelines de revision documental: mediante la API de Python (`il.run(texts, det)`) o la CLI (`idealens run docs.jsonl -o scores.jsonl`), se puede incorporar la puntuacion en flujos automatizados de revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en bf16 para los pesos del modelo (segun la model card).
- GPU recomendadas: una unica GPU con al menos 16 GB de VRAM; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM (por ejemplo, RTX 4090 con 24 GB), siempre que se disponga de memoria suficiente para el modelo en bf16.
- Opciones de despliegue: el modelo se usa a traves del paquete `idealens` (instalacion con `pip install "idealens[hf]"`), que emplea la libreria transformers; tambien es compatible con endpoints (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-Qwen3.5-9B-PerItem | 7,9 B | no disponible | Deteccion de ideas por elemento (per-item) | MIT | Hugging Face |
| IdeaLens | no disponible | no disponible | Detector principal de nivel de idea | no disponible | Hugging Face |
| ProseLens | no disponible | no disponible | Deteccion de nivel de prosa (contrapunto) | no disponible | Hugging Face |

Los tres modelos pertenecen a la misma coleccion de IdeaLens y comparten datos de entrenamiento (WildOutlines). No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles; para documentos alejados del texto web en ingles se recomienda recalibrar los umbrales con documentos humanos propios mediante `idealens calibrate`.
- Los umbrales ajustados para un modelo no son transferibles a las puntuaciones de otro modelo.
- El pipeline de extraccion de esquemas depende por defecto de Gemini 3.7 Flash (requiere `GEMINI_API_KEY`), lo que introduce una dependencia externa en el flujo completo.
- El modelo no es generativo: solo produce puntuaciones de clasificacion, por lo que no debe esperarse razonamiento ni explicaciones del veredicto.
- Riesgo de falsos positivos controlado por umbral (1 % por defecto), pero no se han publicado metricas de precision o recall en la informacion disponible.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: licencia MIT para el modelo; el modelo base Qwen/Qwen3.5-9B esta bajo Apache 2.0, por lo que conviene revisar ambas condiciones en uso comercial.
- Caveat para produccion: los pesos ocupan aproximadamente 16 GB en bf16, lo que exige GPU con VRAM suficiente o cuantizacion no documentada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/IdeaLens-Qwen3.5-9B-PerItem
- Detector principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- Contrapunto ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Repositorio del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv): https://arxiv.org/abs/2610.06778
- Licencia MIT: https://opensource.org/license/mit
