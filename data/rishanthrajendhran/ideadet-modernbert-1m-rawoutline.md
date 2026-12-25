# rishanthrajendhran/ideadet-modernbert-1m-rawoutline

## Resumen

IdeaLens-ModernBERT-L-NoParaphrase es un clasificador de texto basado en ModernBERT-large (395,8 millones de parámetros) desarrollado por Rishanth Rajendhran y colaboradores en el marco del proyecto IdeaLens. A diferencia de los detectores convencionales de texto generado por IA, que evalúan la autoría de las palabras, este modelo opera a nivel de idea: determina si las ideas contenidas en un documento pertenecen a una persona humana, con independencia de que la prosa haya sido redactada o reformulada por un modelo de lenguaje. La tarea es la clasificación binaria (humano frente a IA) sobre representaciones estructuradas en forma de esquema con roles.

El modelo se entrena sobre el corpus WildOutlines y se distribuye como un checkpoint de `transformers` con pesos en `safetensors` (1,6 GB en el repositorio). Su salida es una probabilidad P(human), y el umbral por defecto (0,06067) está calibrado para una tasa de falsos positivos del 1 % a nivel global, con umbrales adicionales por formato y por tema. Es relevante porque aborda un problema abierto en la detección de contenido generado: distinguir entre autoría de ideas y autoría de superficie textual, algo crítico en contextos académicos y editoriales donde un texto puede estar reescrito por IA pero contener ideas originales de un autor humano.

La variante "NoParaphrase" se entrena sin el paso de parafraseado aplicado al esquema, de modo que puntúa directamente el esquema extraído tal cual. El modelo se integra en el paquete Python `idealens`, que gestiona la clasificación de formato, la extracción del esquema y la aplicación de umbrales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large con cabeza de clasificación de secuencia |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-large` (licencia Apache 2.0), un transformer encoder moderno que incorpora atención con ventana deslizante y atención global, junto con mejoras de eficiencia sobre BERT clásico. Sobre ese backbone se añade una cabeza de clasificación de secuencia que produce una probabilidad de pertenencia a la clase humana. El checkpoint tiene 395,8 millones de parámetros y un tamaño de repositorio de 1,6 GB.

El entrenamiento se realiza sobre el split `train` del corpus WildOutlines, un conjunto de documentos etiquetados con roles que representan esquemas de ideas. La variante "NoParaphrase" se entrena sin el paso de parafraseado que sí se aplica en otras variantes, de modo que el modelo aprende a puntuar el esquema tal como se extrae. Los umbrales de decisión se ajustan sobre el split `calibration` de WildOutlines, que contiene 80.000 documentos humanos, y se publican en `thresholds.json` para tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 % y 5 %, con cortes globales, por formato y por tema. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación binaria de documentos en función de la procedencia de sus ideas (humano frente a IA), no de la autoría de la prosa.
- Evaluación de esquemas de ideas con etiquetas de rol extraídos de documentos en inglés.
- Salida calibrada como probabilidad P(human), con umbrales ajustables por tasa de falsos positivos.
- Umbrales específicos por formato de documento y por tema, además del umbral global.
- Integración con el pipeline `idealens` para clasificación de formato, extracción de esquemas y puntuación.
- Soporte de inferencia en GPU y en CPU para trabajos pequeños.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles según los metadatos del Hub.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; es un modelo exclusivamente de clasificación.

## Casos de uso

- Detección de ideas generadas por IA en trabajos académicos: el modelo permite evaluar si las ideas de un ensayo o artículo proceden de un autor humano aunque la redacción haya sido asistida o reescrita por un modelo, algo útil en revisiones editoriales y procesos de integridad académica.
- Moderación de contenido en plataformas editoriales: integrado en el pipeline `idealens`, permite puntuar documentos largos y aplicar umbrales por formato (artículo, informe, ensayo) para decidir si requieren revisión humana.
- Auditoría de contenido en medios de comunicación: con umbrales calibrados al 1 % de falsos positivos, el modelo sirve como primera capa de filtrado para señalar piezas sospechosas antes de una revisión editorial.
- Investigación sobre procedencia de ideas: el modelo y el corpus WildOutlines permiten estudiar cómo se distribuyen las ideas humanas y generadas por IA en textos largos, con métricas reproducibles.
- Clasificación por lotes en pipelines de datos: al ser un encoder de 395,8 millones de parámetros, puede ejecutarse en CPU para volúmenes pequeños y en GPU para lotes grandes, integrándose en procesos de curación de datasets.
- Calibración en dominios propios: el paquete `idealens` incluye la utilidad `idealens calibrate` para ajustar umbrales sobre documentos humanos del dominio del usuario cuando los textos difieren del inglés web.
- Evaluación de proveedores de redacción asistida: organizaciones que quieren medir cuánto contenido de sus flujos pasa por herramientas de IA pueden usar el detector como indicador agregado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,6 GB para los pesos, más overhead de activaciones; en fp16/bf16, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; A100, H100 o RTX 4090 ofrecen margen sobrado y buen throughput en lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también puede ejecutarse en CPU para trabajos pequeños, según indica la model card.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` (según los metadatos del Hub), y el paquete `idealens` con extracción previa de esquemas; no se documentan soportes específicos de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-ModernBERT-L-NoParaphrase | 395,8 M | no disponible | Deteccion de ideas IA (nivel de idea) | MIT | Hugging Face |
| IdeaLens (modelo principal) | no disponible | no disponible | Deteccion de ideas IA (nivel de idea) | no disponible | Hugging Face |
| ProseLens | no disponible | no disponible | Deteccion de prosa IA (nivel de prosa) | no disponible | Hugging Face |
| ModernBERT-large (base) | ~395 M | no disponible | Encoder general | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos del mismo proyecto y al backbone base, ya que no se dispone de datos de benchmarks ni de especificaciones completas de alternativas externas en la información proporcionada. La diferencia clave frente a ProseLens es el nivel de análisis: IdeaLens evalúa la procedencia de las ideas, mientras que ProseLens evalúa la autoría de la prosa.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado en inglés; su comportamiento en otros idiomas no está documentado y los umbrales calibrados no son transferibles sin recalibración.
- Los umbrales publicados se ajustaron sobre documentos humanos de WildOutlines; para dominios distintos del inglés web se recomienda recalibrar con `idealens calibrate` usando documentos humanos propios.
- Un umbral ajustado para este modelo no se transfiere a las puntuaciones de otro modelo, según advierte la model card.
- El pipeline depende de un extractor de esquemas (Gemini 3.7 Flash por defecto) para clasificar formato y extraer el esquema; errores en esa etapa afectan a la puntuación final.
- La variante "NoParaphrase" debe puntuar esquemas tal como se extraen; aplicar parafraseado en inferencia introduce una discrepancia respecto al entrenamiento.
- Riesgo de alucinación no aplica directamente por ser un clasificador, pero sí existe riesgo de falsos positivos y falsos negativos en la detección, acotado por la tasa de falsos positivos elegida.
- No se documentan sesgos específicos, pero al entrenarse sobre texto web en inglés puede heredar sesgos de dominio y de estilo de escritura.
- La licencia MIT permite uso comercial, pero el modelo base ModernBERT-large está bajo Apache 2.0, cuyas condiciones deben respetarse.
- El número de descargas (41) y de likes (0) indica un modelo reciente y poco adoptado, con menor validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-modernbert-1m-rawoutline
- Modelo principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Repositorio del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Paper arXiv: https://arxiv.org/abs/2610.06778
- Licencia MIT: https://opensource.org/license/mit
