# WindyTranslate/translate-xh-en

## Resumen

translate-xh-en es un modelo de traduccion automatica neuronal para el par de idiomas xhosa-ingles, publicado por WindyTranslate (Windstorm Labs) como parte de su catalogo abierto de modelos. Se trata de un finetune derivado de Helsinki-NLP/opus-mt-xh-en, el modelo Marian de Helsinki-NLP ampliamente utilizado para traduccion de bajo recursos. El modelo emplea la arquitectura transformer encoder-decoder propia de la familia Marian, con aproximadamente 75,5 millones de parametros, y se distribuye en formato safetensors para su uso directo con la libreria transformers.

El modelo resuelve la traduccion de texto de xhosa a ingles en un unico sentido, lo que lo hace adecuado para tareas de localizacion, procesamiento de contenido multilingue y pipelines de traduccion donde el xhosa sea el idioma de origen. Su relevancia actual radica en que el xhosa es un idioma de bajos recursos con escasa representacion en modelos de traduccion de gran escala, y este tipo de modelos especializados cubre ese hueco con un coste computacional muy reducido.

La model card indica que los pesos han sido modificados respecto al original mediante una transformacion numerica documentada denominada epsilon-noise-fog, aplicada a 72 de los 254 tensores, con un delta maximo absoluto de 5,234e-07. No se trata de un entrenamiento adicional, sino de una perturbacion numerica reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 75.577.701 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona que no incluye builds CTranslate2 INT8 en el repositorio) |
| Idiomas soportados | Xhosa (xh) como origen, ingles (en) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. Con 75,5 millones de parametros, es un modelo compacto orientado a inferencia eficiente. El modelo base, Helsinki-NLP/opus-mt-xh-en, fue entrenado por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS, utilizando corpus paralelos multilingues recopilados en el ecosistema OPUS.

WindyTranslate no ha realizado un entrenamiento adicional. Segun la model card, los pesos se han modificado mediante una transformacion numerica deliberada y reproducible llamada epsilon-noise-fog, que afecta a 72 de los 254 tensores con un delta maximo absoluto de 5,234e-07. La verificacion se realizo tensor a tensor contra el original el 26 de julio de 2026. No se documentan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de RLHF o DPO, ya que el modelo hereda las caracteristicas del modelo base sin un proceso de entrenamiento propio documentado.

## Capacidades

- Traduccion automatica de texto de xhosa a ingles en un unico sentido.
- Generacion de texto secuencia a secuencia mediante la tarea text2text-generation.
- Compatible con el pipeline de traduccion de transformers.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada exclusivamente al par xh-en.

## Casos de uso

- Traduccion de contenido editorial y noticias en xhosa a ingles: el modelo puede procesar articulos o notas de prensa escritos en xhosa y generar versiones en ingles para su publicacion en medios internacionales, aprovechando su especializacion en un par de idiomas de bajos recursos.
- Localizacion de documentacion tecnica y guias de usuario: equipos que mantienen documentacion en xhosa pueden integrar el modelo en un pipeline de traduccion por lotes para generar versiones en ingles destinadas a audiencias internacionales.
- Procesamiento de contenido generado por usuarios en plataformas: foros, redes sociales o sistemas de atencion al cliente que reciben mensajes en xhosa pueden usar el modelo para traducir automaticamente las consultas al ingles antes de pasarlas a un sistema de clasificacion o a un agente humano.
- Investigacion en traduccion automatica de bajos recursos: el modelo sirve como punto de partida o linea base para experimentos academicos sobre traduccion xhosa-ingles, dado su reducido tamano y su facilidad de carga con transformers.
- Pipelines de analisis de datos multilingues: organizaciones que recopilan datos en xhosa pueden traducirlos al ingles para aplicar tecnicas de analisis de sentimiento, extraccion de entidades o clasificacion de texto con herramientas entrenadas principalmente en ingles.
- Integracion en aplicaciones de viaje o servicios publicos: dado el enlace a Windy Traveler en la model card, el modelo puede alimentar herramientas de traduccion en navegador para usuarios que necesiten comunicarse en xhosa e ingles, con un coste de inferencia minimo gracias a sus 75,5 millones de parametros.
- Traduccion de subtitulos o transcripciones: el modelo puede traducir transcripciones de audio en xhosa al ingles como parte de un pipeline de generacion de subtitulos, aunque la calidad en frases largas o coloquiales no esta garantizada.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (Xhosa → English) | 44,92 | 19,60 | Usable |

La model card indica que la medicion se realizo el 4 de agosto de 2026 y que se trata de una puntuacion de cribado (screening score), no de un resultado de publicacion. Las bandas definidas por el autor son: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15 (chrF++). Con 44,92 de chrF++, el modelo se situa en el limite superior de la banda Usable, muy cerca de Good.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 300 MB para los pesos, mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU consumer.
- VRAM estimada en fp16: aproximadamente 150 MB para los pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia aceptable para un modelo de 75,5 millones de parametros. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), pipeline de traduccion de transformers, endpoints de inferencia compatibles. La model card indica que no se incluyen builds de CTranslate2 INT8 en el repositorio, aunque podrian generarse a partir de los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia de milisegundos por frase en GPU y de decenas a cientos de milisegundos en CPU, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WindyTranslate/translate-xh-en | 75,5 M | No disponible | Apache 2.0 | Hugging Face | Finetune de opus-mt-xh-en con perturbacion numerica; chrF++ 44,92 en FLORES-200 dev (48 frases) |
| Helsinki-NLP/opus-mt-xh-en | No disponible en la informacion | No disponible | Apache 2.0 | Hugging Face | Modelo base original de OPUS; mismo par xh-en |
| Modelos NLLB de Meta | 600 M a 54 B | No disponible | CC-BY-NC 4.0 (variantes) | Hugging Face | Multilingues, cubren xh-en pero con licencia no comercial en algunas variantes |

La comparativa se limita a los modelos mencionados en la informacion disponible. No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El modelo solo traduce en un sentido: xhosa a ingles. No soporta la direccion inversa (en a xh).
- La evaluacion publicada es una puntuacion de cribado sobre 48 frases de FLORES-200 dev, no un resultado de publicacion; la varianza estadistica de una muestra tan pequena es alta.
- Los pesos han sido modificados respecto al original mediante una perturbacion numerica (epsilon-noise-fog) con un delta maximo de 5,234e-07; aunque el cambio es minimo, el modelo no es identico al original de Helsinki-NLP.
- La model card advierte de que la calidad no es monotona con el tamano del modelo ni con la cantidad de finetuning aplicado.
- No se documentan sesgos conocidos ni riesgos especificos de alucinacion, pero al ser un modelo de traduccion de bajos recursos, es probable que presente errores en terminologia especializada, nombres propios y estructuras gramaticales complejas del xhosa.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a Helsinki-NLP/opus-mt-xh-en y a Windstorm Labs segun lo indicado en la model card.
- No se incluyen builds cuantizados (CTranslate2 INT8) en el repositorio, lo que puede requerir conversion adicional para despliegues optimizados.
- El modelo tiene solo 26 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-xh-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-xh-en
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-xh-en
- Aplicacion Windy Traveler: https://windytraveler.com
