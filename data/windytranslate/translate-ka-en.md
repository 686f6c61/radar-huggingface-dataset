# WindyTranslate/translate-ka-en

## Resumen

`WindyTranslate/translate-ka-en` es un modelo de traducción automática neuronal para la dirección georgiano (`ka`) a inglés (`en`), publicado por Windstorm Labs dentro de su catálogo abierto de modelos. Está construido sobre la arquitectura Marian (seq2seq transformer encoder-decoder) y deriva de `Helsinki-NLP/opus-mt-ka-en`, un modelo de la familia OPUS-MT de la Universidad de Helsinki. El modelo cuenta con 56.025.732 parámetros y se distribuye en formato safetensors con licencia Apache 2.0.

El modelo ha sido sometido a un ajuste fino completo (`deep-finetune`) sobre datos del corpus paralelo OPUS-100, modificando 253 de los 254 tensores del modelo original, con una delta máxima absoluta de peso de 1.853e-02. Es relevante porque ofrece una alternativa de traducción georgiano-inglés ligera y desplegable en hardware modesto, aunque su evaluación publicada es limitada: un cribado de 48 frases en FLORES-200 dev con chrF++ de 28.99 y BLEU de 7.27, lo que lo sitúa en la banda "Limited" según la propia escala del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 56.025.732 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors; el autor menciona builds CTranslate2 INT8 fuera de este repositorio) |
| Idiomas soportados | georgiano (`ka`) a inglés (`en`), direccion unica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (build de transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática neuronal, heredada de `Helsinki-NLP/opus-mt-ka-en`. No se dispone de información detallada sobre el número de capas, dimensiones de atención o configuración interna en la documentación proporcionada.

El entrenamiento consistió en un ajuste fino completo (`deep-finetune`) sobre datos del corpus paralelo OPUS-100, partiendo de los pesos originales de Helsinki-NLP. Se modificaron 253 de los 254 tensores, con una delta máxima absoluta de peso de 1.853e-02, verificado tensor a tensor contra el original el 2026-07-26. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo técnicas de alineación como RLHF o DPO. El autor advierte explícitamente de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste fino aplicado.

## Capacidades

- Traducción automática de texto de georgiano a inglés, en una única dirección.
- Generación de texto secuencia a secuencia mediante la tarea `text2text-generation`.
- Carga directa con `AutoTokenizer` y `AutoModelForSeq2SeqLM` de la librería `transformers`.
- Compatible con endpoints de inferencia (`endpoints_compatible` según los tags del Hub).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Soporte multilingüe limitado a un par de idiomas (georgiano-inglés).

## Casos de uso

- Traducción de documentación técnica georgiana a inglés: el modelo puede procesar textos de referencia o manuales de producto para hacerlos accesibles a equipos internacionales, aprovechando su tamaño reducido para ejecutarse en infraestructura modesta.
- Localización de contenido web: integración en pipelines de publicación para traducir automáticamente artículos o páginas en georgiano antes de su revisión humana.
- Procesamiento de corpus de investigación: traducción por lotes de textos georgianos en proyectos de lingüística computacional o análisis de datos, usando la API de `transformers` con batches.
- Atención al cliente en mercados georgianos: traducción de mensajes entrantes en georgiano a inglés para que agentes o sistemas posteriores los procesen, dado el bajo coste computacional del modelo.
- Extracción de información de fuentes georgianas: preprocesamiento de noticias o documentos georgianos para alimentar sistemas de búsqueda o análisis en inglés.
- Prototipado y pruebas de concepto: validación rápida de pipelines de traducción en entornos con recursos limitados, gracias a los 56M de parámetros y al repo de 0.2 GB.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (georgiano → inglés) | 28.99 | 7.27 | Limited |

Medido el 2026-08-04. El autor lo califica como puntuación de cribado, no como resultado de publicación. La escala de bandas del autor es: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15 (chrF++). No hay comparativas con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 56M de parámetros en fp32 el peso ronda los 224 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; funciona en tarjetas integradas o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en portátiles sin GPU dedicada.
- Opciones de despliegue: `transformers` (build incluido en el repo); el autor menciona builds CTranslate2 INT8 fuera de este repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-ka-en | 56.0M | no disponible | chrF++ 28.99 / BLEU 7.27 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ka-en | no disponible (modelo base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de traducción ka-en | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dirección única: solo traduce georgiano a inglés, no al revés.
- Evaluación limitada: la puntuación procede de un cribado de 48 frases en FLORES-200 dev, no de un resultado de publicación; la banda chrF++ es "Limited".
- La verificación tensor a tensor solo acredita que los pesos difieren del original (procedencia), no que la calidad haya mejorado.
- El autor advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste fino.
- Riesgo de alucinación y errores de traducción propio de modelos Marian pequeños; no se documentan sesgos específicos.
- No se especifica longitud de contexto máxima; textos largos pueden requerir segmentación previa.
- Licencia Apache 2.0 permite uso comercial, pero exige mantener la atribución a Helsinki-NLP/opus-mt-ka-en y a Windstorm Labs.
- El repositorio solo incluye el build de transformers en safetensors; otros formatos (CTranslate2 INT8) no están en este repo.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-ka-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ka-en
- Ficha del catálogo del autor: https://windytranslate.com/models/translate-ka-en
- Aplicación web del autor: https://windytraveler.com
