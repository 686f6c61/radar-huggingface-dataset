# WindyTranslate/translate-kg-en

## Resumen

`WindyTranslate/translate-kg-en` es un modelo de traducción automática neuronal para la dirección kongo (`kg`) a inglés (`en`), publicado por Windstorm Labs dentro de su catálogo abierto WindyTranslate. Se trata de un fine-tune de `Helsinki-NLP/opus-mt-kg-en`, un modelo Marian de tipo seq2seq (encoder-decoder transformer) con 68.414.682 parámetros, distribuido en formato safetensors y cargable directamente con la librería `transformers` mediante `AutoModelForSeq2SeqLM`.

El modelo surge de un ajuste LoRA entrenado sobre datos de corpus paralelo y fusionado en los pesos base mediante el método interno `windy-hallmark`. Según la model card, se modificaron 36 de los 254 tensores, con una delta máxima absoluta de pesos de 7,074e-05, verificado tensor a tensor frente al original el 26 de julio de 2026. Es relevante como ejemplo de redistribución con atribución explícita bajo licencia Apache 2.0, y como recurso para traducción kongo-inglés en un ecosistema donde los modelos de este par lingüístico son escasos.

La evaluación publicada es una prueba de cribado sobre FLORES-200 dev (48 frases) con chrF++ de 23,70 y BLEU de 4,27, lo que sitúa al modelo en la banda "Limited" según los umbrales del propio autor. El repositorio ocupa 0,3 GB y no incluye builds alternativos como CTranslate2 INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 68.414.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors; el autor indica que no incluye CTranslate2 INT8) |
| Idiomas soportados | kongo (`kg`) a ingles (`en`), direccion unica |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un Marian seq2seq, la arquitectura estándar de la familia OPUS-MT de Helsinki-NLP: un encoder y un decoder transformer con atención, diseñados específicamente para traducción automática. El modelo base `Helsinki-NLP/opus-mt-kg-en` fue entrenado originalmente por el grupo de Lenguajes de la Universidad de Helsinki sobre corpus paralelos de OPUS; Windstorm Labs no entrenó el modelo original.

El ajuste realizado por Windstorm Labs consiste en un LoRA fine-tune entrenado sobre datos de corpus paralelo y fusionado posteriormente en los pesos base con el método `windy-hallmark`. Se modificaron 36 de 254 tensores y la delta máxima absoluta fue de 7,074e-05, lo que indica un ajuste muy conservador respecto al modelo original. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de RLHF o DPO. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática de texto de kongo (`kg`) a inglés (`en`), en una única dirección.
- Generación de texto condicionada a la entrada mediante el pipeline `translation` de `transformers`.
- Procesamiento por lotes (`padding=True` en el ejemplo de la model card).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par kongo-inglés; no se declaran otros idiomas.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Traducción de documentos comunitarios y administrativos en kongo a inglés: el modelo puede procesar texto plano por lotes mediante `AutoModelForSeq2SeqLM`, adecuado para digitalizar materiales de organizaciones que trabajan con comunidades de habla kongo.
- Subtitulado y localización de contenido audiovisual: integrable en un pipeline que transcribe audio en kongo y traduce las transcripciones al inglés antes de generar subtítulos.
- Traducción de contenido web y redes sociales: el modelo puede desplegarse como endpoint compatible con la API de `transformers` (el repositorio incluye el tag `endpoints_compatible`) para traducir publicaciones o comentarios en kongo.
- Apoyo a la investigación lingüística: útil para generar traducciones preliminares de corpus en kongo que después se revisan manualmente, dado el bajo chrF++ (23,70) que recomienda uso asistido y no autónomo.
- Traducción de consultas en atención al cliente: para organizaciones que reciben mensajes en kongo, el modelo puede ofrecer una primera traducción al inglés que un agente humano valide antes de responder.
- Procesamiento de corpus paralelos para entrenamiento: el modelo puede emplearse para pre-anotar pares kongo-inglés que alimenten futuros fine-tunes o evaluaciones, siempre con revisión humana por la calidad limitada.
- Integración en herramientas de traducción de bajo coste: con 68 millones de parámetros y 0,3 GB de pesos, puede ejecutarse en CPU o en GPU de gama baja para aplicaciones sin requisitos de latencia estrictos.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (kongo → inglés) | 23,70 | 4,27 | Limited |

Medido el 4 de agosto de 2026 según la model card. El autor indica que es una puntuación de cribado, no un resultado de publicación. Bandas definidas por el autor según chrF++: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15.

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 68 millones de parámetros en fp32, los pesos ocupan aproximadamente 0,27 GB; en fp16, unos 0,14 GB. Con buffers de activación y tokenizador, el consumo total es inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, RTX 3060 e incluso GPUs integradas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (soporte nativo documentado); el repositorio incluye el tag `endpoints_compatible` para despliegue como endpoint. El autor indica que no se incluyen builds de CTranslate2 INT8 en este repositorio, aunque podrían generarse a partir de los pesos safetensors. No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-kg-en | 68,4 M | no disponible | chrF++ 23,70 / BLEU 4,27 (FLORES-200 dev, 48 frases) | apache-2.0 | Hugging Face, safetensors |
| Helsinki-NLP/opus-mt-kg-en (modelo base) | no disponible en la informacion | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otros modelos de traduccion kongo-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificado es el modelo base `Helsinki-NLP/opus-mt-kg-en`, del que este repositorio deriva mediante LoRA fusionado. No se dispone de datos de rendimiento del modelo base en la información proporcionada, por lo que no es posible cuantificar la mejora del fine-tune.

## Limitaciones y advertencias

- Dirección única: solo traduce de kongo (`kg`) a inglés (`en`); no soporta la dirección inversa ni otros pares lingüísticos.
- Calidad limitada: chrF++ de 23,70 y BLEU de 4,27 sobre una muestra de 48 frases sitúan el modelo en la banda "Limited"; no es apto para traducción autónoma sin revisión humana.
- Evaluación de cribado: la puntuación procede de una muestra pequeña (48 frases) y no de un resultado de publicación; la varianza puede ser alta.
- La verificación tensor a tensor confirma que los pesos difieren del original, pero no garantiza mejoras de calidad; la model card advierte que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado explícitamente, pero relevante en un modelo de traducción con calidad limitada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; la model card incluye el aviso de atribución requerido a `Helsinki-NLP/opus-mt-kg-en`.
- Caveat para producción: el autor no incluye builds optimizados (CTranslate2 INT8) en el repositorio, por lo que habría que generarlos para despliegues de alta eficiencia.
- Idiomas soportados no declarados en los metadatos del Hub; la model card solo menciona kongo e inglés.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-kg-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-kg-en
- Catálogo Windstorm Labs: https://windytranslate.com/models/translate-kg-en
- Aplicación web Windy Traveler: https://windytraveler.com
