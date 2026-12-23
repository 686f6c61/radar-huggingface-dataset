# WindyTranslate/translate-zne-fi

## Resumen

`WindyTranslate/translate-zne-fi` es un modelo de traducción automática neuronal que traduce del código de idioma `zne` al finés (`fi`), publicado por Windstorm Labs dentro de su catálogo abierto WindyTranslate. Se trata de un fine-tune del modelo Marian de Helsinki-NLP (`Helsinki-NLP/opus-mt-zne-fi`), sobre el que se ha aplicado un ajuste LoRA entrenado con un corpus paralelo y fusionado posteriormente en los pesos base.

El modelo tiene 72.245.253 parámetros (unos 72,2 millones) y se distribuye en formato safetensors con un tamaño de repositorio de 0,3 GB, cargable directamente con `transformers` mediante `AutoModelForSeq2SeqLM`. Su relevancia es acotada: cubre una dirección de traducción muy específica y poco cubierta por modelos generalistas, pero por el momento no cuenta con ninguna evaluación de calidad publicada.

La ficha se basa únicamente en los metadatos del Hub y en la model card del autor, por lo que muchos datos técnicos (idiomas reales cubiertos por el código `zne`, datos de entrenamiento, benchmarks) no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq tipo Marian (encoder-decoder) |
| Parametros totales | 72.245.253 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; el autor indica que las builds CTranslate2 INT8 no estan incluidas) |
| Idiomas soportados | `zne` (origen) a `fi` (fines); el codigo `zne` no se detalla en la informacion disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Marian de traducción automática neuronal con arquitectura transformer encoder-decoder, derivado directamente de `Helsinki-NLP/opus-mt-zne-fi`. Windstorm Labs no entrenó el modelo original: aplicó un fine-tune LoRA sobre un corpus paralelo y lo fusionó en los pesos base mediante un método denominado `windy-hallmark`.

Según la model card, se modificaron 36 de los 254 tensores del modelo, con un delta absoluto máximo de peso de 6,986e-05. La verificación se realizó tensor a tensor contra el original el 26 de julio de 2026, en lugar de comparar hashes de fichero, ya que safetensors y los ficheros `.bin` de PyTorch producen hashes distintos aunque los tensores sean idénticos. No se especifica el número de tokens de entrenamiento, la composición del corpus paralelo ni si hubo etapas de RLHF o DPO.

## Capacidades

- Traducción de texto de `zne` a finés (`fi`), en una única dirección.
- Generación seq2seq con tokenizador y modelo cargables vía `AutoTokenizer` y `AutoModelForSeq2SeqLM`.
- Compatible con el pipeline `translation` de `transformers`.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta multilingüismo más allá de la pareja `zne`-`fi`.

## Casos de uso

- Traducción de documentos hacia finés desde `zne`: el modelo puede integrarse en un pipeline de `transformers` para traducir lotes de texto con `tok(..., padding=True)` y `model.generate(...)`, aprovechando su formato safetensors para carga directa.
- Localización de contenidos web: para sitios o aplicaciones que publiquen contenido en `zne` y necesiten una versión en finés, el modelo ofrece una alternativa ligera (72 millones de parámetros) ejecutable en CPU.
- Preprocesado de corpus para investigación: útil como primer paso para generar traducciones automáticas en finés a partir de textos en `zne` antes de un filtrado o revisión humana.
- Traducción de subtítulos o transcripciones: por su tamaño reducido, puede desplegarse en entornos con recursos limitados para traducir líneas cortas en procesos por lotes.
- Integración en herramientas de escritorio o navegador: su tamaño de 0,3 GB permite empaquetarlo en aplicaciones locales sin depender de APIs externas.
- Evaluación comparativa de fine-tunes: al estar verificada la diferencia tensor a tensor respecto al original, sirve como caso de estudio de ajustes LoRA de bajo impacto para medir su efecto real en calidad de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo "not yet scored" y que la verificación de pesos es una declaración de procedencia, no de calidad de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB para los pesos (72,2 M de parámetros), más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sin problemas de memoria.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` (safetensors), pipeline `translation`, endpoints de inferencia del Hub. El autor indica que las builds CTranslate2 INT8 no están incluidas en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zne-fi | 72,2 M | no disponible | sin evaluar | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-zne-fi | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de traduccion zne-fi | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa identificable en la información proporcionada es el modelo base `Helsinki-NLP/opus-mt-zne-fi`, del que este fine-tune deriva y con el que comparte licencia. No se dispone de datos de benchmarks para comparar el impacto del ajuste.

## Limitaciones y advertencias

- Una sola dirección de traducción: `zne` a `fi`.
- Modelo sin evaluar: no se ha ejecutado ningún benchmark de calidad; los pesos difieren del original, pero no hay evidencia publicada de mejora.
- La calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicada, según advierte el propio autor.
- El código de idioma `zne` no se detalla en la información disponible, lo que dificulta verificar la cobertura real del idioma.
- Los ficheros CTranslate2 INT8 y otras builds no están incluidos en el repositorio, por lo que no se puede desplegar directamente con esas herramientas sin conversión propia.
- Licencia Apache 2.0: permite uso comercial con atribución; la model card incluye el aviso de atribución a Helsinki-NLP.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zne-fi
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zne-fi
- Catálogo del autor: https://windytranslate.com/models/translate-zne-fi
- Aplicación web del autor: https://windytraveler.com
