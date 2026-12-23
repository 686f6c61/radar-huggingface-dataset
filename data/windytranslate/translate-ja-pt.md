# WindyTranslate/translate-ja-pt

## Resumen

`translate-ja-pt` es un modelo de traducción automática neuronal para la dirección japonés → portugués, publicado por Windstorm Labs bajo el identificador `WindyTranslate/translate-ja-pt`. Está construido sobre `Helsinki-NLP/opus-mt-ja-pt` (familia OPUS-MT de la Universidad de Helsinki), un modelo seq2seq de arquitectura Marian con 77.378.331 parámetros en formato safetensors y licencia Apache 2.0.

El modelo no es un entrenamiento desde cero: se trata de un ajuste fino completo (*deep-finetune*) sobre datos del corpus paralelo OPUS-100, en el que se modificaron 253 de los 254 tensores del modelo original, con una delta máxima absoluta de pesos de 1.531e-02. Es relevante para desarrolladores que necesitan un traductor japonés-portugués ligero, desplegable en CPU o GPU de gama baja, con atribución clara y trazabilidad de pesos verificada tensor a tensor frente al modelo upstream.

El repositorio ocupa 0,3 GB e incluye únicamente la build de transformers en safetensors; no se distribuyen otras build como CTranslate2 INT8. El modelo registra 19 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (seq2seq transformer encoder-decoder) |
| Parametros totales | 77.378.331 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (solo safetensors; se menciona CTranslate2 INT8 como build no incluida) |
| Idiomas soportados | japonés (ja) y portugués (pt), dirección única ja → pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder clásico para traducción automática, heredada de `Helsinki-NLP/opus-mt-ja-pt`. El número total de parámetros (77,4 M) es coherente con los modelos OPUS-MT de tamaño base, diseñados para inferencia eficiente en entornos con recursos limitados.

El entrenamiento consistió en un ajuste fino completo (*deep-finetune*) sobre datos del corpus paralelo OPUS-100. La model card documenta que se modificaron 253 de los 254 tensores y que la verificación se realizó tensor a tensor frente al original upstream el 2026-07-26, con una delta máxima absoluta de pesos de 1.531e-02. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática de texto de japonés a portugués, en una única dirección.
- Generación de texto condicionada a la tarea de traducción (text2text-generation).
- Procesamiento por lotes (*batch*) mediante la API de transformers (`AutoTokenizer` y `AutoModelForSeq2SeqLM`).
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento (*thinking*).
- Capacidades multilingües limitadas a los dos idiomas del par ja → pt.

## Casos de uso

- Traducción de documentación técnica japonesa a portugués: el modelo puede procesar lotes de párrafos con la API de transformers para generar versiones en portugués de manuales o fichas de producto, aprovechando su tamaño reducido (77 M de parámetros) para ejecutarse en CPU.
- Localización de contenido web y comercio electrónico: integrado en un pipeline de preprocesado, permite traducir descripciones de producto, reseñas o fichas de catálogo del japonés al portugués antes de la revisión humana.
- Subtitulado y transcripción traducida: combinado con un sistema ASR japonés, el modelo puede traducir segmentos cortos a portugués para generar subtítulos preliminares en flujos de postproducción.
- Atención al cliente en portugués para usuarios japoneses: traducción de tickets y mensajes entrantes en japonés a portugués para que el equipo de soporte lusófono los revise, con un coste de inferencia bajo.
- Investigación en traducción automática de bajos recursos: el modelo sirve como línea base reproducible para experimentos de ajuste fino o comparación de métricas chrF++/BLEU en el par ja → pt.
- Procesamiento de corpus académicos: traducción por lotes de resúmenes o artículos en japonés a portugués para análisis de texto o indexación bilingüe en repositorios documentales.
- Despliegue en dispositivos con recursos limitados: al ser un modelo de 77 M de parámetros en safetensors (0,3 GB de repositorio), puede ejecutarse en entornos sin GPU dedicada para tareas de traducción de bajo volumen.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (japonés → portugués) | 39,83 | 15,14 | Usable |

La evaluación se midió el 2026-08-04 y la propia model card la califica como una puntuación de cribado (*screening score*), no un resultado de publicación. Las bandas definidas por el autor son: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15 (chrF++). No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 77,4 M de parámetros en fp32 el modelo ocupa aproximadamente 0,3 GB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1–2 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: transformers (safetensors, única build incluida en el repositorio); la model card menciona que existen otras build como CTranslate2 INT8, pero no están incluidas en este repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-ja-pt | 77,4 M | no disponible | chrF++ 39,83 / BLEU 15,14 (FLORES-200 dev, 48 frases) | apache-2.0 | Hugging Face (19 descargas) |
| Helsinki-NLP/opus-mt-ja-pt | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (modelo base) |
| Otros modelos OPUS-MT ja-pt | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado; no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Dirección única: solo traduce de japonés a portugués; no soporta la dirección inversa ni otros pares de idiomas.
- La evaluación es una puntuación de cribado sobre 48 frases de FLORES-200 dev, no un resultado de publicación; la fiabilidad estadística es limitada.
- La verificación de pesos frente al original upstream es una afirmación sobre procedencia, no una garantía de mejora de calidad.
- La calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste fino aplicado, según advierte la propia model card.
- Riesgo de alucinación y errores de traducción inherente a los modelos Marian de tamaño base; se recomienda revisión humana en producción.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; la model card incluye el aviso de atribución a Helsinki-NLP/opus-mt-ja-pt.
- No se incluyen builds cuantizadas (CTranslate2 INT8) en el repositorio, lo que limita el despliegue optimizado sin conversión adicional.
- Longitud de contexto no documentada; textos largos pueden requerir segmentación previa.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-ja-pt
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ja-pt
- Catálogo del autor: https://windytranslate.com/models/translate-ja-pt
- Aplicación web del autor: https://windytraveler.com
