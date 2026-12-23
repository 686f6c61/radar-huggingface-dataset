# WindyTranslate/translate-ko-es

## Resumen

`WindyTranslate/translate-ko-es` es un modelo de traducción automática neuronal para la dirección coreano a español, publicado por Windstorm Labs dentro de su catálogo abierto de modelos. Deriva de `Helsinki-NLP/opus-mt-ko-es`, un modelo de la familia Opus-MT basado en la arquitectura Marian, y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo ha sido ajustado mediante un LoRA entrenado sobre datos de corpus paralelo y fusionado posteriormente en los pesos base. Según la model card, se modificaron 36 de los 254 tensores del modelo original, con una delta máxima absoluta de peso de 6.681e-05, lo que indica un ajuste fino muy conservador sobre el modelo de referencia.

Con 77,5 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo ligero pensado para despliegue en entornos con recursos limitados. Su relevancia radica en ofrecer una alternativa abierta y de bajo coste para traducción coreano-español, un par de idiomas con menos recursos que los pares con el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, seq2seq) |
| Parametros totales | 77.484.009 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; la model card menciona builds externos en CTranslate2 INT8 que no se incluyen |
| Idiomas soportados | coreano (origen) y español (destino); dirección única ko a es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (build de transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática neuronal, heredada de `Helsinki-NLP/opus-mt-ko-es`. El modelo base fue entrenado originalmente por el proyecto Helsinki-NLP (Opus-MT) sobre datos de corpus paralelo multilingüe.

Windstorm Labs aplicó un ajuste fino LoRA con el método denominado `windy-hallmark`, entrenado sobre datos de corpus paralelo y fusionado en los pesos base. La verificación tensor a tensor contra el original upstream, realizada el 2026-07-26, confirma que 36 de los 254 tensores fueron modificados, con una delta máxima absoluta de 6.681e-05. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Traducción automática de texto de coreano a español, en dirección única.
- Generación de texto seq2seq mediante la tarea `text2text-generation`.
- Integración directa con la librería `transformers` mediante `AutoTokenizer` y `AutoModelForSeq2SeqLM`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción de documentación técnica de coreano a español: el modelo puede procesar lotes de frases con `padding=True` y decodificación por lotes, adecuado para pipelines de localización de manuales y fichas de producto.
- Localización de contenido web y comercio electrónico: traducción de descripciones de producto, reseñas y fichas de catálogo desde coreano, con un coste de inferencia muy bajo gracias a sus 77,5 millones de parámetros.
- Subtitulado y traducción de contenido audiovisual: integración en pipelines que segmentan subtítulos en frases y traducen por lotes antes de la revisión humana.
- Atención al cliente multilingüe: traducción de tickets y mensajes de usuarios coreanohablantes a español para su clasificación y respuesta por equipos hispanohablantes.
- Investigación en traducción automática de bajos recursos: el modelo sirve como punto de partida para experimentos de ajuste fino en el par coreano-español, con un checkpoint ligero y licencia permisiva.
- Extracción de información de corpus coreanos: traducción previa de textos coreanos a español para alimentar pipelines de análisis, búsqueda semántica o anotación en español.
- Prototipado rápido en entornos sin GPU: al ser un modelo de 0,3 GB, puede ejecutarse en CPU para pruebas y demos de traducción ko-es.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (coreano a español) | 38.21 | 15.34 | Usable |

La medición se realizó el 2026-08-04 y la propia model card la califica como puntuación de cribado, no como resultado de publicación. Las bandas definidas por el autor son: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15 (chrF++). No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB para los pesos, más el overhead de activaciones y tokenizador; en la práctica, menos de 1 GB.
- VRAM estimada en cuantización INT8 (CTranslate2, no incluida en el repositorio): del orden de 80-100 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, así como en A100 o H100 si se despliega junto a otros modelos.
- Cabe en GPU consumer y también en CPU, dado su tamaño reducido.
- Opciones de despliegue: `transformers` (build incluido), CTranslate2 (builds INT8 mencionados pero no incluidos en el repositorio), y servidores compatibles con endpoints del Hub. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark ko-es | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-ko-es | 77,5 M | no disponible | chrF++ 38,21 / BLEU 15,34 (FLORES-200 dev, 48 frases) | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ko-es | no disponible en la información | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otros modelos ko-es de la familia Opus-MT | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de benchmarks ni especificaciones de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Dirección única de traducción: solo coreano a español; no soporta la dirección inversa ni otros pares de idiomas.
- La evaluación se basa en una puntuación de cribado de 48 frases (FLORES-200 dev), no en un resultado de publicación; la fiabilidad estadística es limitada.
- El ajuste fino es muy conservador (delta máxima de 6.681e-05 en 36 de 254 tensores), por lo que las mejoras respecto al modelo base pueden ser marginales.
- La model card advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste fino aplicado.
- Riesgo de alucinación y errores de traducción en textos técnicos, nombres propios o dominios especializados; se recomienda revisión humana en producción.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; la model card incluye el aviso de atribución requerido a Helsinki-NLP/opus-mt-ko-es.
- Los builds en CTranslate2 INT8 no están incluidos en el repositorio; si se necesitan, deben obtenerse o generarse por separado.
- No se documentan límites de longitud de contexto; conviene segmentar textos largos en frases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-ko-es
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ko-es
- Catálogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-ko-es
- Aplicación web Windy Traveler: https://windytraveler.com
