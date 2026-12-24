# rishanthrajendhran/IdeaLens-ModernBERT-L-PerItem

## Resumen

IdeaLens-ModernBERT-L-PerItem es un clasificador de texto desarrollado por Rishanth Rajendhran (en el marco del proyecto IdeaLens) que detecta si las ideas de un documento provienen de una persona o de una IA, en lugar de limitarse a analizar la superficie del texto. Se construye sobre `answerdotai/ModernBERT-large`, un transformer encoder de 395,8 millones de parámetros con una cabeza de clasificación de secuencias, afinado sobre el corpus WildOutlines.

Su rasgo diferencial es el enfoque «por ítem» (per-item): el modelo puntúa cada elemento del esquema (outline) del documento de forma independiente y agrega las puntuaciones mediante la media de log-odds para obtener la probabilidad final a nivel de documento. La salida es P(human), y el documento se marca como generado por IA cuando esta cae por debajo de un umbral calibrado (0,19062 por defecto, para una tasa de falsos positivos del 1 %).

Es relevante porque aborda un problema que los detectores de texto habituales resuelven mal: un documento escrito con prosa generada por IA pero cuyas ideas son de una persona debería contarse como humano. La ficha se publica con licencia MIT, lo que facilita su integración en pipelines de procedencia y detección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (transformer encoder) con cabeza de clasificación de secuencias |
| Parámetros totales | 395.833.346 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos safetensors en precisión completa; la cuantización no se documenta) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 1,6 GB) |

## Arquitectura y entrenamiento

El modelo es un `ModernBERT-large` de Answer.AI con una cabeza de clasificación de secuencias añadida, afinado para la tarea de detección de procedencia de ideas. ModernBERT es un encoder basado en transformer con atención rotatoria y soporte de contexto largo, aunque la longitud exacta de ventana no se especifica en la información disponible.

El entrenamiento se realizó sobre la partición `train` del dataset WildOutlines, un corpus de esquemas (outlines) etiquetados con roles. El modelo puntúa cada ítem del esquema por separado y agrega las puntuaciones mediante la media de log-odds para producir la probabilidad a nivel de documento. Los umbrales de decisión se ajustaron sobre los 80.000 documentos humanos de la partición `calibration` de WildOutlines, con cortes globales y por formato para tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 %, 5 %, 10 % y 20 %. No se documenta el uso de RLHF ni DPO, algo esperable en un encoder de clasificación.

## Capacidades

- Clasificación binaria de documentos según la procedencia de sus ideas (humano vs. IA), con salida P(human).
- Puntuación por ítem del esquema: devuelve `item_p_human` para cada elemento, además de la agregación a nivel de documento.
- Detección a nivel de idea, no de superficie: un documento con prosa generada por IA pero ideas humanas se clasifica como humano.
- Integración con el paquete `idealens`, que clasifica el documento en uno de ocho formatos y extrae el esquema con un prompt y vocabulario de roles específicos.
- Umbrales calibrados por tasa de falsos positivos (globales y por formato) incluidos en `thresholds.json`.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo de clasificación, no generativo.
- Multilingüe: no; solo inglés.

## Casos de uso

- **Detección de procedencia en publicaciones académicas**: el modelo permite evaluar si las ideas de un manuscrito son atribuibles a un autor humano, independientemente de que la redacción haya sido asistida por IA, usando el umbral calibrado al 1 % de falsos positivos.
- **Auditoría de contenido en plataformas editoriales**: integrado en un pipeline que extrae esquemas de artículos largos, el modelo marca documentos sospechosos de generación íntegra por IA y devuelve las puntuaciones por ítem para revisión humana.
- **Verificación de autoría en entornos educativos**: con `idealens run` sobre lotes JSONL de trabajos, se obtiene P(human) por documento y por ítem, lo que permite distinguir entre ideas propias y prosa generada.
- **Filtrado de datasets de entrenamiento**: al puntuar esquemas de documentos web, el modelo sirve para separar corpus de origen humano de corpus generados sintéticamente antes de entrenar otros modelos.
- **Calibración por dominio**: el paquete `idealens calibrate` permite reajustar los umbrales sobre documentos humanos del dominio propio cuando el texto no se parece al inglés web.
- **Integración en pipelines de moderación**: mediante el paquete Python `idealens` y la API de `Detector`, el modelo se ejecuta en CPU para trabajos pequeños o en cualquier GPU para volúmenes mayores, con salida estructurada (`p_human`, `verdict.ai`, `item_p_human`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 395,8 millones de parámetros en safetensors y un repo de 1,6 GB, la inferencia en fp32 ronda los 1,6 GB de pesos más activaciones, y en fp16/bf16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU según la model card; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2-4 GB de VRAM libre, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub) y el paquete `idealens` (`pip install "idealens[hf]"`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-ModernBERT-L-PerItem | 395,8 M | No disponible | Detección de procedencia de ideas, por ítem | MIT | Hugging Face |
| IdeaLens | No disponible | No disponible | Detección de procedencia de ideas, documento completo | No disponible | Hugging Face |
| ProseLens | No disponible | No disponible | Detección de procedencia a nivel de prosa | No disponible | Hugging Face |

Los tres modelos pertenecen a la misma colección IdeaLens y comparten corpus de entrenamiento (WildOutlines). La diferencia clave es el nivel de análisis: IdeaLens-ModernBERT-L-PerItem puntúa ítems individuales del esquema y agrega por media de log-odds, mientras que IdeaLens y ProseLens operan a nivel de documento o de prosa respectivamente. No se dispone de datos de parámetros ni de contexto de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; para documentos en otros idiomas o textos alejados del inglés web, los umbrales deben reajustarse con `idealens calibrate` sobre documentos humanos del dominio propio.
- Los umbrales calibrados para este modelo no son transferibles a las puntuaciones de otros modelos.
- El pipeline completo depende de un extractor de esquemas (por defecto Gemini 3.7 Flash) para clasificar el formato y extraer el outline; los resultados pueden variar si se usa otro proveedor.
- La detección se basa en esquemas extraídos, no en el texto original; errores en la extracción del outline pueden propagarse a la puntuación.
- Riesgo de falsos positivos y negativos inherente a la clasificación binaria; la tasa de falsos positivos depende del umbral elegido (desde 0,1 % hasta 20 %).
- No se documentan sesgos específicos ni evaluación de robustez frente a adversarios.
- Aunque la licencia MIT permite uso comercial, el modelo base ModernBERT-large es Apache 2.0, por lo que conviene revisar ambas licencias en producción.
- El número de descargas (23) y likes (0) indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/IdeaLens-ModernBERT-L-PerItem
- IdeaLens (detector principal): https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Paquete `idealens` en GitHub: https://github.com/RishanthRajendhran/IdeaLens
- Paquete `idealens` en PyPI: https://pypi.org/project/idealens/
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Colección IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Paper (arXiv): https://arxiv.org/abs/2610.06778
- Licencia MIT: https://opensource.org/license/mit
