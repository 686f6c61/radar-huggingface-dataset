# WindyTranslate/translate-zh-ms

## Resumen

`translate-zh-ms` es un modelo de traduccion automatica neuronal para el par de idiomas chino a malayo (`zh` a `ms`), publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se trata de un derivado de `Helsinki-NLP/opus-mt-zh-ms`, la conocida familia Opus-MT de la Universidad de Helsinki basada en la arquitectura Marian, que sigue el paradigma encoder-decoder de transformers para tareas seq2seq.

El modelo no ha sido entrenado desde cero: los pesos originales han sido sometidos a una transformacion numerica deliberada y documentada denominada `epsilon-noise-fog`, que afecta a 72 de los 254 tensores con una delta maxima absoluta de 5,253e-07. Es, por tanto, una variante de procedencia verificada del modelo base, distribuida en formato safetensors y compatible con la libreria `transformers`.

Su relevancia es limitada pero concreta: ofrece una via sencilla y ligera (77,5 millones de parametros, repo de 0,3 GB) para traduccion chino-malayo en entornos con pocos recursos, con licencia Apache 2.0 permisiva. Conviene senalar que el propio autor advierte de que el modelo aun no ha sido evaluado en calidad de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 77.484.009 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; no incluye build CTranslate2 INT8) |
| Idiomas soportados | chino (`zh`) y malayo (`ms`), direccion unica `zh` a `ms` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal, heredado directamente de `Helsinki-NLP/opus-mt-zh-ms`. El modelo base Opus-MT fue entrenado por la Universidad de Helsinki sobre corpus paralelos multilingues del proyecto OPUS, con tecnicas de destilacion y entrenamiento de bajo recurso.

En esta variante concreta no ha habido un nuevo entrenamiento. El autor aplica una transformacion numerica reproducible llamada `epsilon-noise-fog` sobre los pesos del modelo base, modificando 72 de los 254 tensores con una perturbacion maxima de 5,253e-07. La verificacion se realizo tensor a tensor frente al original el 26 de julio de 2026. El autor subraya que esta transformacion es una declaracion de procedencia, no una mejora de calidad, y que la calidad de traduccion no es monotona con el tamano del modelo ni con el grado de fine-tuning aplicado.

## Capacidades

- Traduccion automatica de texto de chino a malayo, en direccion unica.
- Generacion de texto seq2seq mediante la API estandar de `transformers` (`AutoModelForSeq2SeqLM`).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades multimodales (vision, audio) ni de agentes.
- Capacidad multilingue limitada estrictamente al par `zh` a `ms`.

## Casos de uso

- Traduccion de documentacion tecnica china a malayo: el modelo puede procesar frases y parrafos de manuales o guias mediante el pipeline `translation`, resultando adecuado por su ligereza y su licencia permisiva para integrarlo en pipelines de documentacion.
- Localizacion de contenido web: para sitios con version china que necesiten una version en malayo, el modelo permite generar borradores de traduccion por lotes con un coste computacional minimo (77,5 M de parametros).
- Preprocesado en pipelines de analisis de datos: cuando se ingieren resenas o comentarios en chino y se requiere una version en malayo para un downstream de clasificacion o busqueda, el modelo actua como paso intermedio.
- Prototipado rapido en entornos de investigacion: al cargarse directamente con `AutoTokenizer` y `AutoModelForSeq2SeqLM`, sirve como linea base para experimentos de traduccion de bajo recurso sin requerir GPU de gama alta.
- Atencion al cliente en mercados malayohablantes: traduccion de mensajes entrantes en chino a malayo para agentes o sistemas de ticketing, con la salvedad de que conviene validar la calidad antes de produccion.
- Generacion de subtitulos o transcripciones traducidas: para contenido audiovisual originalmente transcrito en chino, el modelo puede traducir segmentos cortos a malayo en un flujo automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica que el modelo "aun no ha sido puntuado" y que no se ha ejecutado ninguna evaluacion de calidad de traduccion sobre esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en precision completa (FP32) para los pesos; menos de 0,2 GB en FP16/BF16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona tambien en CPU para cargas moderadas.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: `transformers` (safetensors), endpoints compatibles de Hugging Face. El autor senala que no se incluyen builds CTranslate2 INT8 en este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zh-ms | 77,5 M | no disponible | zh a ms | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-zh-ms | 77,5 M (original) | no disponible | zh a ms | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-zh-en | no disponible | no disponible | zh a en | Apache 2.0 | Hugging Face |

La alternativa mas directa es el modelo original `Helsinki-NLP/opus-mt-zh-ms`, del que este deriva: misma arquitectura, mismo tamano y misma licencia, con la diferencia de que el original no ha sido perturbado. Como referencia de la misma familia, `opus-mt-zh-en` cubre la direccion chino-ingles, pero no es un sustituto directo para el par chino-malayo.

## Limitaciones y advertencias

- Direccion unica de traduccion: solo `zh` a `ms`; no soporta la direccion inversa ni otros pares.
- Sin evaluacion de calidad: el autor advierte explicitamente de que no se ha ejecutado ningun benchmark de calidad de traduccion, por lo que no hay garantia de rendimiento en produccion.
- Perturbacion de pesos: 72 de 254 tensores han sido modificados respecto al original; aunque la delta es minima (5,253e-07), conviene validar la calidad frente al modelo base antes de adoptarlo.
- Riesgo de alucinacion y errores de traduccion: como todo modelo seq2seq de traduccion, puede producir omisiones, repeticiones o traducciones incorrectas en frases largas o ambiguas.
- Sesgos: no se han documentado sesgos especificos, pero al derivar de un corpus OPUS pueden heredarse sesgos del dataset original.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el autor incluye el aviso de atribucion requerido hacia `Helsinki-NLP/opus-mt-zh-ms`.
- Longitud de contexto no documentada: no se especifica el limite de tokens de entrada, lo que dificulta planificar el troceado de textos largos.
- No incluye cuantizaciones listas para produccion (CTranslate2 INT8, GGUF) en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zh-ms
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-ms
- Catalogo del autor: https://windytranslate.com/models/translate-zh-ms
- Aplicacion web del autor: https://windytraveler.com
