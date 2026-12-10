# rishanthrajendhran/ideadet-modernbert-1m-roles

## Resumen

IdeaLens-ModernBERT-L-RolesOnly es un clasificador de texto que detecta procedencia de ideas, no de prosa: juzga de quién son las ideas contenidas en un documento, en lugar de quién escribió sus palabras. Lo desarrolla Rishanth Rajendhran (con un equipo de coautores del paper IdeaLens) y se publica como uno de los detectores que acompañan al modelo principal IdeaLens, entrenado sobre el mismo corpus WildOutlines. La relevancia práctica es directa: en un contexto donde la escritura asistida por IA es omnipresente, distinguir "texto generado por IA" de "ideas generadas por IA" evita penalizar a autores humanos que usan herramientas de redacción.

El modelo es un fine-tuning de answerdotai/ModernBERT-large (encoder transformer) con una cabeza de clasificación de secuencia, de 395,8 millones de parámetros. No lee el documento completo: consume únicamente la secuencia de etiquetas de rol de un esquema (outline) extraído previamente, una etiqueta `[Role]` por línea, con el contenido eliminado. Devuelve P(human) y se marca el documento como IA cuando esa probabilidad cae por debajo de un umbral calibrado (por defecto 0,05082, corte global a una tasa de falsos positivos del 1 %).

Su valor reside en la separación de responsabilidades: la extracción del esquema la hace un LLM externo (Gemini 3.7 Flash por defecto) y este modelo solo puntúa la estructura de roles resultante. Eso lo hace extremadamente ligero en inferencia (solo procesa etiquetas, no prosa) y permite calibrar umbrales por formato y por tema sobre 80.000 documentos humanos del split de calibración de WildOutlines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con cabeza de clasificación de secuencia |
| Parametros totales | 395.833.346 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de ModernBERT-large; no se explicita en la informacion) |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con text-embeddings-inference y endpoints) |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC BY-NC-SA 4.0 (no comercial, atribucion, compartir igual) |
| Formato de pesos | safetensors (repo de 1,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer con atención de contexto largo y sesgos rotatorios posicionales, y le añade una cabeza de clasificación de secuencia. La entrada no es texto libre: es la representación serializada de un outline, es decir, una secuencia de etiquetas de rol (una `[Role]` por línea) con el contenido textual eliminado. La clasificación se reduce así a aprender patrones estructurales de organización de ideas, no de estilo superficial.

El entrenamiento usa el split de entrenamiento del dataset WildOutlines, con documentos etiquetados según la procedencia de sus ideas. El pipeline completo asigna a cada documento uno de ocho formatos, extrae el outline con un prompt, vocabulario de roles y ejemplos resueltos fijos, y puntúa con este detector. Los umbrales se ajustaron sobre los 80.000 documentos humanos del split de calibración, a tasas de falsos positivos de 0,1 %, 0,5 %, 1 %, 2 %, 5 %, 10 % y 20 %, con cortes globales, por formato y por tema. No se documentan en la informacion disponible detalles sobre volumen de tokens, composición exacta del dataset ni si hubo RLHF o DPO (no aplicable a un clasificador de este tipo).

## Capacidades

- Clasificación binaria de procedencia de ideas (humano vs. IA) a partir de la estructura de roles de un documento.
- Detección a nivel de idea: un documento con ideas humanas se clasifica como humano aunque su prosa haya sido escrita por IA.
- Soporte de umbrales calibrados a múltiples tasas de falsos positivos (0,1 % a 20 %), con variantes globales, por formato y por tema.
- Integración con el paquete `idealens` (PyPI) para el pipeline completo: clasificación de formato, extracción de outline y puntuación.
- Modo de puntuación directa de outlines ya extraídos (`idealens score`).
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- Capacidades multilingües: no, solo inglés.
- Tool calling, agentes, visión, audio o modo thinking: no disponible / no aplica.

## Casos de uso

- Moderación de plataformas de publicación: integrar el detector en el pipeline de revisión para marcar documentos cuyas ideas provienen de IA, evitando falsos positivos sobre autores humanos que usan asistentes de redacción. El bajo coste de inferencia (solo etiquetas de rol) permite procesar volúmenes altos.
- Evaluación académica de autoría: en trabajos largos donde se sospecha uso de IA, analizar la estructura de ideas en lugar del estilo léxico, que es más fácil de parafrasear. El umbral al 1 % de falsos positivos ofrece un punto de partida conservador.
- Auditoría de contenido editorial: detectar piezas cuyo esqueleto argumental fue generado por IA y luego reescrito por humanos, un caso que los detectores de prosa no capturan.
- Investigación en procedencia de contenido: usar el modelo como componente de un estudio sobre prevalencia de ideas generadas por IA en corpus web, con calibración específica por dominio mediante `idealens calibrate`.
- Verificación de originalidad en concursos y convocatorias: aplicar el corte por formato (ensayo, artículo, informe) para adaptar la sensibilidad al tipo de documento.
- Filtrado de datasets de entrenamiento: descartar documentos con ideas generadas por IA antes de usarlos para entrenar otros modelos, reduciendo contaminación y colapso de diversidad.
- Análisis de pipelines de redacción asistida: medir qué proporción de la estructura de un documento proviene de sugerencias de IA frente a aportación humana, útil para equipos editoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de detección (AUC, TPR a FPR fijo) más allá de la definición de los umbrales calibrados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,8 GB para los pesos (395,8 M de parámetros); el repo completo ocupa 1,6 GB.
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para trabajos pequeños, según indica la propia model card.
- GPU recomendadas para producción de alto throughput: A100, H100 o L4, aunque el modelo es lo bastante pequeño para no necesitarlas.
- Opciones de despliegue: `transformers`, text-embeddings-inference, endpoints de Hugging Face y el paquete `idealens` (con extra `[hf]`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al procesar solo secuencias de etiquetas de rol, la carga por documento es muy inferior a la de un detector sobre prosa completa.
- Requisito adicional del pipeline: la extracción de outlines usa por defecto Gemini 3.7 Flash (requiere `GEMINI_API_KEY`) o un proveedor alternativo (Vertex, OpenAI, Anthropic, OpenRouter o servidor local).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-ModernBERT-L-RolesOnly | 395,8 M | no disponible | Detección de procedencia de ideas (roles) | CC BY-NC-SA 4.0 | Hugging Face, PyPI |
| IdeaLens (modelo principal) | no disponible | no disponible | Detección de ideas a nivel de documento | no disponible en la informacion | Hugging Face |
| ProseLens | no disponible | no disponible | Detección de procedencia de prosa | no disponible en la informacion | Hugging Face |
| Detectores de texto IA basados en prosa (p. ej. clasificadores sobre encoders) | variable | variable | Detección de texto generado por IA | variable | variable |

La comparativa cuantitativa con alternativas de la misma categoría no está disponible en la informacion proporcionada; los dos modelos relacionados (IdeaLens y ProseLens) forman parte de la misma familia y no se detallan sus especificaciones.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin licencia adicional; además exige atribución y compartir igual.
- Solo inglés: no soporta otros idiomas, y la model card advierte que para documentos distintos del texto web inglés hay que recalibrar los umbrales con documentos humanos del dominio propio (`idealens calibrate`).
- Los umbrales no son transferibles entre modelos: un corte ajustado para este detector no sirve para las puntuaciones de otro.
- Dependencia de un LLM externo para la extracción de outlines: la calidad de la detección depende de la calidad del extractor (Gemini 3.7 Flash por defecto), lo que introduce un coste y una dependencia de proveedor en el pipeline.
- Riesgo de falsos positivos y negativos inherente a la detección: los cortes están definidos por tasa de falsos positivos, no por garantías de precisión; el 1 % global es un punto de partida, no una garantía.
- Sesgos no documentados en la informacion disponible: no se detallan sesgos por dominio, género o registro.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de clasificaciones erróneas en documentos atípicos o formatos no cubiertos por los ocho formatos del pipeline.
- Advertencia de uso: la detección de procedencia de ideas no debe usarse como prueba definitiva de autoría sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-modernbert-1m-roles
- Modelo principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Repositorio GitHub del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Colección IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Paper (arXiv): https://arxiv.org/abs/2610.06778
- Modelo base ModernBERT-large: https://answerdotai.github.io/ModernBERT-large (referencia: https://huggingface.co/answerdotai/ModernBERT-large)
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
