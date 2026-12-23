# WindyTranslate/translate-ja-pl

## Resumen

`WindyTranslate/translate-ja-pl` es un modelo de traducción automática neuronal para la dirección japonés → polaco, publicado por Windstorm Labs dentro de su catálogo abierto de modelos. Está construido sobre `Helsinki-NLP/opus-mt-ja-pl`, un modelo Marian de tipo encoder-decoder para traducción, y se distribuye en formato safetensors compatible con la librería `transformers`.

El modelo ha sido sometido a un ajuste fino con LoRA (método denominado `windy-hallmark`) que se fusionó en los pesos base: se modificaron 36 de los 254 tensores, con un delta máximo absoluto de 6,596e-05. El repositorio ocupa 0,3 GB y contiene 77.484.009 parámetros. La licencia es Apache 2.0, heredada del modelo original.

Su relevancia es limitada: se trata de un ajuste menor sobre un modelo ya existente, con una evaluación de cribado (48 frases de FLORES-200 dev) que arroja chrF++ de 29,12 y BLEU de 6,56, lo que sitúa la calidad en la banda "Limited" según la propia escala del autor. Es útil como referencia de un pipeline de ajuste fino reproducible más que como un modelo de producción de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, seq2seq) |
| Parametros totales | 77.484.009 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (el autor menciona builds CTranslate2 INT8 fuera de este repo) |
| Idiomas soportados | japonés (origen) y polaco (destino), dirección única ja → pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder diseñado específicamente para traducción automática neuronal. El modelo base `Helsinki-NLP/opus-mt-ja-pl` fue entrenado por el grupo Language Technology de la Universidad de Helsinki sobre datos paralelos de OPUS.

Windstorm Labs aplicó un ajuste fino con LoRA sobre datos de corpus paralelo, fusionando posteriormente los adaptadores en los pesos base. Según la model card, se modificaron 36 de 254 tensores con un delta máximo absoluto de 6,596e-05, verificado tensor a tensor contra el original el 2026-07-26. No se detallan el volumen de tokens de entrenamiento, la composición del corpus paralelo ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Traducción automática de texto de japonés a polaco en una única dirección.
- Generación de texto condicionada a la tarea de traducción (pipeline `text2text-generation`).
- Compatibilidad con la API de `transformers` mediante `AutoTokenizer` y `AutoModelForSeq2SeqLM`.
- Procesamiento por lotes (`batch_decode` con padding) para traducir múltiples segmentos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada estrictamente al par ja → pl.

## Casos de uso

- Traducción de documentación técnica japonesa a polaco en pipelines internos: el modelo puede procesar lotes de segmentos con `batch_decode`, aunque la calidad medida (chrF++ 29,12) exige revisión humana posterior.
- Prototipado de sistemas de localización: sirve como línea base para comparar frente a otros motores de traducción ja → pl antes de invertir en modelos mayores.
- Preprocesamiento de corpus paralelos: generación de traducciones preliminares para alinear o ampliar datasets de entrenamiento en japonés-polaco.
- Investigación sobre ajuste fino con LoRA: el repositorio documenta de forma verificable el método `windy-hallmark` (36 de 254 tensores modificados), útil como referencia reproducible de un pipeline de adaptación de bajo coste.
- Traducción de contenido de bajo riesgo (notas internas, borradores) donde la revisión humana esté garantizada y no se requiera precisión editorial.
- Integración en entornos con recursos muy limitados: con 77 millones de parámetros y 0,3 GB de repositorio, cabe en CPU o en GPUs de gama baja para inferencia por lotes sin requisitos de VRAM elevados.
- Evaluación comparativa de modelos Marian: como punto de partida para medir el impacto real de un ajuste LoRA mínimo frente al modelo original de Helsinki-NLP.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (japonés → polaco) | 29,12 | 6,56 | Limited |

Según la escala del autor: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15 (chrF++). La evaluación se midió el 2026-08-04 y el propio autor la califica como puntuación de cribado, no como resultado de publicación. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3–0,5 GB en precisión completa (77 millones de parámetros), y menos de 0,2 GB con cuantización INT8.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para lotes pequeños. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es sobrada.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` (formato nativo del repositorio), y según el autor existen builds CTranslate2 INT8 fuera de este repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ja → pl | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-ja-pl | 77,5 M | no disponible | chrF++ 29,12 / BLEU 6,56 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ja-pl (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos ja → pl | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado es el modelo base `Helsinki-NLP/opus-mt-ja-pl`, del que este repositorio deriva. No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Dirección única: solo traduce de japonés a polaco; no soporta la dirección inversa ni otros pares.
- Calidad limitada: chrF++ 29,12 y BLEU 6,56 en FLORES-200 dev sitúan el modelo en la banda "Limited" de la escala del autor.
- La evaluación es una puntuación de cribado sobre 48 frases, no un resultado de publicación; puede no ser representativa.
- La verificación de pesos demuestra que los tensores difieren del original (procedencia), pero no garantiza mejora de calidad; el propio autor advierte que la calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste fino.
- Riesgo de alucinación y errores de traducción no cuantificado; se recomienda revisión humana en producción.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige mantener la atribución a `Helsinki-NLP/opus-mt-ja-pl` y el aviso de modificación de pesos.
- Longitud de contexto no documentada; no se garantiza el comportamiento con segmentos largos.
- El repositorio no incluye builds CTranslate2 INT8 ni otras variantes cuantizadas; hay que generarlas externamente.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-ja-pl
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ja-pl
- Catálogo y puntuaciones del autor: https://windytranslate.com/models/translate-ja-pl
- Aplicación web del autor: https://windytraveler.com
