# WindyTranslate/translate-kg-es

## Resumen

`translate-kg-es` es un modelo de traducción automática neuronal especializado en el par de idiomas kongo (kg) a español (es), publicado por WindyTranslate (Windstorm Labs) dentro de su catálogo abierto de modelos. Está construido sobre `Helsinki-NLP/opus-mt-kg-es`, un modelo Marian de tipo encoder-decoder con aproximadamente 69,7 millones de parámetros, y se distribuye en formato safetensors para su uso directo con la librería `transformers`.

El modelo deriva de una línea base consolidada (OPUS-MT) y aplica un ajuste fino mediante LoRA entrenado sobre un corpus paralelo y fusionado en los pesos originales. La relevancia de esta ficha radica en que documenta de forma transparente la procedencia del modelo: se indica qué tensores fueron modificados (36 de 254) y la magnitud máxima del cambio de pesos, algo poco habitual en modelos derivados.

Está pensado para escenarios de traducción de bajo recurso (kongo es un idioma con recursos limitados), con una licencia permisiva Apache 2.0 y un tamaño reducido que permite desplegarlo en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parámetros totales | 69.690.000 (aprox. 69,7 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en el repositorio (la model card menciona builds externos en CTranslate2 INT8 no incluidos) |
| Idiomas soportados | kongo (kg) → español (es), dirección única |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (build de transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder diseñado específicamente para traducción automática neuronal, heredada de `Helsinki-NLP/opus-mt-kg-es`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni la aplicación de técnicas de alineación como RLHF o DPO en la línea base.

Sobre esa línea base, WindyTranslate aplicó un ajuste fino con LoRA (método denominado `windy-hallmark`) entrenado sobre datos de corpus paralelo y fusionado posteriormente en los pesos del modelo. Según la model card, se modificaron 36 de los 254 tensores, con un delta máximo absoluto de pesos de 6,788e-05, verificado tensor a tensor frente al original el 26 de julio de 2026. Este delta tan reducido indica un ajuste muy conservador, que la propia model card advierte que no garantiza una mejora de calidad proporcional al ajuste.

## Capacidades

- Traducción automática de texto del kongo al español, en dirección única.
- Generación de texto seq2seq mediante la API estándar de `transformers` (`AutoModelForSeq2SeqLM`).
- Procesamiento por lotes (batch) con tokenizador compatible (`padding=True`).
- Compatible con endpoints de inferencia (`endpoints_compatible` en los metadatos).
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada exclusivamente al par kg→es.

## Casos de uso

- Traducción de documentos comunitarios o administrativos del kongo al español: el modelo permite convertir textos de organizaciones locales, ONG o administraciones que trabajan con comunidades kongoparlantes, con un coste computacional bajo al tratarse de un modelo de ~70 M de parámetros.
- Subtitulado y localización de contenido audiovisual: puede traducir transcripciones o guiones en kongo a español por lotes, integrándose en pipelines de postproducción.
- Preservación y digitalización de patrimonio lingüístico: útil para proyectos que digitalizan textos en kongo y necesitan una primera capa de traducción al español para catalogación o búsqueda.
- Atención ciudadana multilingüe en contextos de servicios públicos: se puede desplegar como microservicio de traducción en aplicaciones de atención al usuario donde se reciban consultas en kongo.
- Investigación en traducción de bajos recursos: sirve como punto de partida o línea base para experimentos de fine-tuning con LoRA en pares de idiomas africanos poco representados.
- Integración en aplicaciones web de traducción: la model card menciona el producto Windy Traveler, que expone la traducción sin código en el navegador, lo que sugiere su uso en interfaces de usuario final.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (kongo → español) | 21,63 | 3,08 | Limited |

La evaluación se midió el 4 de agosto de 2026 y la propia model card la califica como una puntuación de cribado (screening), no un resultado de publicación. Según las bandas definidas por el autor: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15 (chrF++). El resultado (21,63 chrF++) sitúa al modelo en la banda "Limited".

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~69,7 M de parámetros en FP32, los pesos ocupan aproximadamente 280 MB; en FP16/BF16, unos 140 MB. Con overhead de activaciones y tokenizador, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU con latencia aceptable para uso no intensivo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con ≥1 GB de VRAM; incluso en Raspberry Pi o entornos embebidos con cuantización.
- Opciones de despliegue: `transformers` (nativo, según la model card), y la model card menciona builds de CTranslate2 INT8 disponibles fuera de este repositorio; también es compatible con endpoints de inferencia de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-kg-es | ~69,7 M | no disponible | chrF++ 21,63 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-kg-es | ~69,7 M | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT para pares africanos | ~70-80 M | no disponible | no disponible | Apache 2.0 | Hugging Face |

La alternativa más directa es el modelo base original `Helsinki-NLP/opus-mt-kg-es`, del que este deriva; no se han publicado en la información disponible métricas comparativas entre ambos. Otros modelos OPUS-MT de la misma familia comparten arquitectura y escala, pero no se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Dirección única: solo traduce de kongo a español; no soporta la dirección inversa.
- La evaluación es una puntuación de cribado sobre 48 frases, no un resultado de publicación; la fiabilidad estadística es limitada.
- El ajuste fino aplicado modifica los pesos de forma muy conservadora (delta máximo 6,788e-05 en 36 de 254 tensores); la model card advierte que la calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste aplicado.
- Riesgo de alucinación y errores de traducción en textos largos o dominios especializados, dado el bajo recurso del kongo y la puntuación chrF++ de 21,63 (banda "Limited").
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar sesgos heredados del corpus OPUS.
- Longitud de contexto máxima no documentada; textos muy largos pueden requerir segmentación previa.
- Licencia Apache 2.0: permite uso comercial con atribución; la model card incluye el aviso de atribución requerido a Helsinki-NLP.
- Los builds CTranslate2 INT8 mencionados no están incluidos en este repositorio, por lo que la cuantización requiere conversión propia.
- Para producción en dominios críticos se recomienda validación humana, dado el bajo rendimiento medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-kg-es
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-kg-es
- Catálogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-kg-es
- Aplicación Windy Traveler: https://windytraveler.com
