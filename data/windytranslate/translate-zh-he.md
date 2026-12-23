# WindyTranslate/translate-zh-he

## Resumen

translate-zh-he es un modelo de traduccion automatica neuronal para el par chino-hebreo (zh → he), publicado por Windstorm Labs bajo el identificador WindyTranslate/translate-zh-he. Se trata de un fine-tune con LoRA fusionado sobre el modelo base Helsinki-NLP/opus-mt-zh-he, que a su vez es una variante de la familia Opus-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer encoder-decoder para traduccion).

El modelo resuelve una direccion linguistica poco cubierta en la oferta de traduccion abierta: la traduccion de chino simplificado a hebreo moderno. Con 77,48 millones de parametros, un formato de pesos safetensors y una licencia Apache 2.0, es lo bastante ligero para desplegarse en CPU o GPU de gama media, y su relevancia actual radica en que amplia la cobertura de idiomas de la familia Opus-MT mediante un ajuste fino supervisado sobre datos de corpus paralelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 77.484.009 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (se menciona CTranslate2 INT8 como build externo no incluido) |
| Idiomas soportados | chino (zh) → hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian de Helsinki-NLP/opus-mt-zh-he: un transformer encoder-decoder con tokenizador SentencePiece, disenado especificamente para traduccion automatica. El modelo base fue entrenado por Helsinki-NLP dentro del proyecto Opus-MT, que agrega corpus paralelos de fuentes abiertas (OPUS) y produce un modelo por par de idiomas.

Windstorm Labs aplico un fine-tune con LoRA (metodo interno denominado `windy-hallmark`) sobre datos de corpus paralelo y fusiono los adaptadores en los pesos base. Segun la model card, se modificaron 36 de 254 tensores, con un delta absoluto maximo de 7,709e-05, verificado tensor a tensor frente al original el 26 de julio de 2026. El autor no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre traducciones de referencia.

## Capacidades

- Traduccion de texto de chino a hebreo en una unica direccion (zh → he).
- Generacion de texto secuencia a secuencia mediante `AutoModelForSeq2SeqLM` y `generate()`.
- Procesamiento por lotes (batch) con `padding=True` mediante el tokenizador de transformers.
- Compatibilidad con el pipeline `translation` de transformers y con endpoints compatibles (tag `endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso ni vision; no dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingue limitada al par zh-he.

## Casos de uso

- Traduccion de documentacion tecnica china a hebreo: el modelo puede procesar lotes de frases o parrafos con `generate()` y devolver texto en hebreo, adecuado para equipos que mantienen documentacion en ambos idiomas y necesitan una primera version automatica antes de revision humana.
- Localizacion de interfaces y cadenas de producto: al ser un modelo pequeno (77,5 M de parametros) se puede ejecutar en CPU y traducir ficheros de recursos (JSON, YAML) frase a frase, integrandose en un pipeline de CI que genere borradores para revisores.
- Traduccion de correos y mensajes de atencion al cliente: con un modelo ligero y licencia Apache 2.0, se puede desplegar en un servicio interno que traduzca consultas en chino hacia hebreo para agentes que no dominan el chino, sin coste por token.
- Generacion de subtitulos o transcripciones: para contenido audiovisual en chino destinado a audiencias hebreohablantes, el modelo puede traducir segmentos cortos por lotes y servir como base para post-edicion.
- Investigacion en traduccion automatica de pares de bajos recursos: el modelo sirve como punto de partida para experimentos de fine-tuning adicional, evaluacion de metricas chrF++/BLEU o comparacion de tecnicas de adaptacion (LoRA, destilacion, cuantizacion).
- Traduccion de articulos y notas de prensa en entornos con requisitos de privacidad: al poder ejecutarse en local (safetensors, transformers), permite traducir contenido sensible sin enviarlo a APIs externas.
- Prototipado de buscadores o indexadores multilingues: para normalizar consultas en chino hacia hebreo antes de la busqueda en un indice en hebreo, aprovechando la baja latencia de un modelo de 77 M de parametros.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (zh → he) | 30,22 | 8,10 | Usable |

La model card indica que la medicion se realizo el 4 de agosto de 2026 y que se trata de una puntuacion de cribado (screening), no de un resultado de publicacion. Las bandas definidas por el autor son: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15 (chrF++). No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,3 GB de pesos, mas overhead de activaciones; en la practica cabe en cualquier GPU con 1-2 GB de VRAM.
- En fp16/bf16: aproximadamente 0,15 GB de pesos, ejecutable en GPU integradas o GPUs de gama de entrada.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o servicio de baja latencia, cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente; en entornos de servidor, A100 o H100 no aportan ventaja significativa frente a GPUs pequenas por el tamano reducido del modelo.
- Cabe en GPU consumer y en CPU: si, con margen amplio.
- Opciones de despliegue: transformers (nativo), pipeline `translation`; la model card menciona builds externos en CTranslate2 INT8 no incluidos en el repositorio; tambien es compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Direccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zh-he | 77,48 M | no disponible | zh → he | Apache 2.0 | Hugging Face (24 descargas) |
| Helsinki-NLP/opus-mt-zh-he (base) | ~77 M | no disponible | zh → he | Apache 2.0 | Hugging Face |
| Otros modelos Opus-MT zh-* | ~77 M por par | no disponible | zh → otros idiomas | Apache 2.0 / CC-BY 4.0 segun variante | Hugging Face |

El competidor directo es el modelo base Helsinki-NLP/opus-mt-zh-he, del que deriva; la diferencia principal es el fine-tune LoRA fusionado, con un efecto medido en pesos muy pequeno (delta maximo 7,709e-05). No se dispone de datos comparativos de rendimiento entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Direccion unica: solo traduce de chino a hebreo; no soporta hebreo a chino ni otros pares.
- La evaluacion se basa en 48 frases de FLORES-200 dev, una muestra pequena de cribado; los resultados no deben interpretarse como rendimiento de publicacion.
- chrF++ de 30,22 y BLEU de 8,10 se situan en la banda "Usable", lo que indica calidad moderada y necesidad de revision humana en produccion.
- El autor advierte de que la calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tuning aplicado.
- El fine-tune modifica solo 36 de 254 tensores con un delta maximo muy pequeno (7,709e-05); el impacto real del ajuste sobre la calidad es limitado.
- La model card no detalla sesgos conocidos, composicion del corpus de entrenamiento ni riesgos de alucinacion especificos; al ser un modelo seq2seq de traduccion, el riesgo principal es la traduccion incorrecta o la omision de contenido, no la generacion libre.
- No se especifica la longitud maxima de contexto soportada; en modelos Marian suele estar limitada por el entrenamiento (tipicamente cientos de tokens), por lo que textos largos deben segmentarse.
- La licencia Apache 2.0 permite uso comercial, pero se exige atribucion al modelo base Helsinki-NLP/opus-mt-zh-he y al aviso de modificacion incluido en la model card.
- El modelo tiene un uso muy bajo en el Hub (24 descargas, 0 likes) y no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zh-he
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-he
- Catalogo y puntuaciones del autor: https://windytranslate.com/models/translate-zh-he
- Aplicacion web del autor: https://windytraveler.com
