# WindyTranslate/translate-war-sv

## Resumen

translate-war-sv es un modelo de traducción automática neuronal para el par de idiomas waray-waray (war) a sueco (sv), publicado por Windstorm Labs dentro de su catálogo WindyTranslate. Se trata de un fine-tune del modelo Helsinki-NLP/opus-mt-war-sv, basado en la arquitectura Marian (transformer seq2seq), al que se ha aplicado un ajuste LoRA sobre datos de corpus paralelo y fusionado posteriormente en los pesos base. El resultado se distribuye en formato safetensors y es directamente cargable con la librería transformers.

El modelo cuenta con 74.628.651 parámetros totales y un tamaño de repositorio de 0,3 GB. Su relevancia radica en cubrir un par de idiomas de bajos recursos (waray-waray, hablado en Filipinas, a sueco) que rara vez se aborda en sistemas de traducción comerciales. No obstante, la evaluación publicada por el propio autor muestra un rendimiento limitado (chrF++ de 27,04 sobre FLORES-200 dev), lo que lo sitúa como una herramienta experimental o de nicho más que como un sistema de producción de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer seq2seq, encoder-decoder) |
| Parametros totales | 74.628.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors; el autor menciona builds CTranslate2 INT8 fuera de este repositorio) |
| Idiomas soportados | waray-waray (war) a sueco (sv), direccion unica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática, heredada de Helsinki-NLP/opus-mt-war-sv. Sobre esa base, Windstorm Labs aplicó un ajuste LoRA entrenado con datos de corpus paralelo y lo fusionó en los pesos originales mediante un método denominado `windy-hallmark`. Según la model card, se modificaron 36 de los 254 tensores del modelo, con un delta absoluto máximo de peso de 6,690e-05, verificado tensor a tensor frente al original el 26 de julio de 2026.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del corpus paralelo utilizado para el fine-tune ni si se emplearon técnicas de refuerzo o preferencia (RLHF/DPO). Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el modelo es una variante afinada de un Marian convencional.

## Capacidades

- Traducción automática de texto de waray-waray a sueco en una única dirección.
- Generación de texto secuencia a secuencia mediante el pipeline `translation` de transformers.
- Carga directa con `AutoTokenizer` y `AutoModelForSeq2SeqLM`.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada estrictamente al par war→sv.

## Casos de uso

- Traducción de documentación administrativa o comunitaria para la diáspora filipina en Suecia: el modelo puede traducir textos breves de waray-waray a sueco como apoyo a servicios de atención en municipios o ONG, aunque con calidad limitada que exigiría revisión humana.
- Subtitulado o localización de contenido audiovisual de nicho: para materiales en waray-waray destinados a audiencias suecas, el modelo puede generar borradores de subtítulos que un traductor profesional revise.
- Preservación lingüística y proyectos académicos: investigadores en lenguas austronesias pueden usar el modelo para generar traducciones preliminares de corpus y estudiar errores sistemáticos del par war→sv.
- Prototipado de aplicaciones de traducción en navegador: integrado en herramientas como Windy Traveler, permite ofrecer traducción gratuita de war a sv sin infraestructura propia, dado su tamaño reducido (0,3 GB).
- Pipeline de preprocesado en estudios comparativos de MT: sirve como línea base de bajo coste para evaluar mejoras en pares de bajos recursos frente a modelos más grandes.
- Traducción de mensajes cortos en contextos de atención al ciudadano: con textos de una o dos frases, el modelo puede ofrecer una primera aproximación en entornos donde no existe traductor humano disponible de inmediato.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (waray → sueco) | 27,04 | 3,41 | Limited |

La evaluación fue medida el 4 de agosto de 2026 y el propio autor la califica como una puntuación de cribado (screening), no un resultado de publicación. Las bandas definidas por el autor son: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15 (chrF++). Con 27,04, el modelo se sitúa en la banda "Limited". No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problemas dado el tamaño reducido.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (nativo), endpoints de Hugging Face; el autor menciona builds CTranslate2 INT8 fuera de este repositorio, lo que permitiría despliegue con CTranslate2 o servidores compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-war-sv | 74,6 M | no disponible | chrF++ 27,04 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-war-sv | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos Marian de Helsinki-NLP para pares de bajos recursos | ~70-80 M (tipico) | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo base Helsinki-NLP/opus-mt-war-sv es la alternativa directa; translate-war-sv introduce un fine-tune LoRA con cambios verificados en 36 tensores. No se dispone de datos de rendimiento del modelo base en la información proporcionada para comparar directamente.

## Limitaciones y advertencias

- Dirección única: solo traduce de waray-waray a sueco; no soporta la dirección inversa ni otros pares.
- Calidad limitada: chrF++ de 27,04 y BLEU de 3,41 sobre FLORES-200 dev, en banda "Limited"; no es adecuado para traducción profesional sin revisión humana.
- Evaluación de cribado: la métrica proviene de solo 48 frases, por lo que la varianza es alta y no constituye un resultado de publicación.
- La calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado, según advierte el propio autor.
- Riesgo de alucinación y errores de traducción en textos largos o dominios especializados no evaluados.
- Sesgos conocidos: no documentados en la información disponible, pero heredados del corpus de entrenamiento original de Helsinki-NLP.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; el autor incluye un aviso de atribución a Helsinki-NLP/opus-mt-war-sv.
- En producción, conviene validar con un conjunto propio y considerar el modelo base o modelos multilingües más grandes si se requiere mayor calidad.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-war-sv
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-war-sv
- Catálogo y puntuaciones: https://windytranslate.com/models/translate-war-sv
- Herramienta de traducción en navegador: https://windytraveler.com
