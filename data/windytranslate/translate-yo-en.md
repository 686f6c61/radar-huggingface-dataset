# WindyTranslate/translate-yo-en

## Resumen
`translate-yo-en` es un modelo de traducción automática neuronal de la familia Marian, desarrollado por Windstorm Labs bajo la marca WindyTranslate, que traduce de yoruba (`yo`) a inglés (`en`). Deriva de `Helsinki-NLP/opus-mt-yo-en` mediante un ajuste fino completo sobre datos del corpus paralelo OPUS-100, y se distribuye en formato safetensors listo para cargar con la librería `transformers`.

Con 73,3 millones de parámetros y una arquitectura seq2seq encoder-decoder propia de Marian, el modelo ocupa aproximadamente 0,3 GB en el repositorio. Su relevancia radica en ser una alternativa ligera y de licencia Apache 2.0 para un par lingüístico de bajos recursos como el yoruba, aunque sus métricas publicadas (chrF++ 20,95 y BLEU 3,16 en FLORES-200 dev) lo sitúan en la banda de calidad "Limited" según la propia clasificación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 73.295.364 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no incluidos en el repositorio; el autor menciona builds externos en CTranslate2 INT8 |
| Idiomas soportados | yoruba (`yo`) como origen, ingles (`en`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (unico build incluido) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Marian, un transformer encoder-decoder diseñado específicamente para traducción automática y heredado de la familia OPUS-MT de Helsinki-NLP. El ajuste fino se realizó mediante el método que el autor denomina `deep-finetune` sobre datos del corpus paralelo OPUS-100, modificando 253 de los 254 tensores del modelo original con una delta máxima absoluta de peso de 1,890e-02. La verificación se hizo tensor a tensor contra el modelo original el 26 de julio de 2026.

No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. El autor advierte explícitamente de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste fino aplicado, y que la comparación de pesos es una afirmación sobre procedencia, no sobre rendimiento.

## Capacidades
- Traducción de texto de yoruba a inglés en una única dirección.
- Generación seq2seq mediante `AutoModelForSeq2SeqLM` con soporte de batches y padding.
- Compatible con el pipeline `translation` de `transformers` y con endpoints compatibles.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües más allá del par yo-en.
- No incluye modo thinking, visión ni audio.

## Casos de uso
- Traducción de documentación y contenidos de yoruba a inglés: el modelo puede procesar lotes de frases en un pipeline de `transformers` para convertir textos cortos, aunque la calidad limitada exige revisión humana posterior.
- Normalización de corpus para investigación lingüística: útil para generar traducciones preliminares de conjuntos de datos en yoruba antes de un etiquetado manual más fino.
- Preprocesamiento en pipelines de NLP: traducir entradas en yoruba a inglés para alimentar modelos downstream que solo operan en inglés, como clasificadores o sistemas de búsqueda.
- Subtitulado y localización de contenido breve: traducción de frases cortas en aplicaciones de mensajería o redes sociales, donde la latencia baja de un modelo de 73M parámetros es una ventaja.
- Prototipado de sistemas de traducción en entornos con recursos limitados: al ocupar 0,3 GB, puede desplegarse en CPU o en GPUs consumer para pruebas de concepto.
- Generación de datos sintéticos para aumento de corpus: producir pares yo-en adicionales que, tras filtrado humano, sirvan para entrenar o evaluar otros sistemas.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (yoruba → inglés) | 20,95 | 3,16 | Limited |

El autor clasifica la calidad en bandas según chrF++: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30 y Not recommended <15. La puntuación de 20,95 sitúa al modelo en la banda "Limited". La evaluación se midió el 4 de agosto de 2026 y el propio autor la describe como una puntuación de cribado, no como un resultado de publicación.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos más overhead de activaciones, en torno a 1 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: `transformers` (safetensors), y el autor menciona builds externos en CTranslate2 INT8; no se incluyen builds GGUF ni Ollama en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad yo-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-yo-en | 73,3M | no disponible | chrF++ 20,95 / BLEU 3,16 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-yo-en | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos yo-en | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base `Helsinki-NLP/opus-mt-yo-en` es la referencia directa, pero no se han proporcionado métricas comparativas en la información disponible.

## Limitaciones y advertencias
- Dirección única: solo traduce de yoruba a inglés; no soporta la dirección inversa.
- Calidad limitada: chrF++ 20,95 y BLEU 3,16 en FLORES-200 dev lo sitúan en la banda "Limited", con riesgo alto de errores de traducción y alucinación en frases largas o ambiguas.
- La evaluación es una puntuación de cribado de 48 frases, no un resultado de publicación; puede no ser representativa de dominios específicos.
- La verificación de pesos demuestra procedencia (los tensores difieren del original), pero no garantiza mejora de calidad.
- El autor advierte de que la calidad no es monótona con el tamaño ni con la cantidad de ajuste fino.
- Licencia Apache 2.0: permite uso comercial con atribución al modelo original de Helsinki-NLP.
- No se incluyen builds cuantizados en el repositorio; para despliegue en producción habría que generarlos externamente.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-yo-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-yo-en
- Catálogo y puntuaciones: https://windytranslate.com/models/translate-yo-en
- Aplicación web del autor: https://windytraveler.com
