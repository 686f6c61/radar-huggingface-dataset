# WindyTranslate/translate-zlw-fiu

## Resumen

`WindyTranslate/translate-zlw-fiu` es un modelo de traduccion automatica neuronal publicado por Windstorm Labs (bajo la marca WindyTranslate) que traduce del codigo de lengua `zlw` (lenguas eslavas occidentales) al codigo `fiu` (lenguas fino-ugricas). Se trata de un fine-tune derivado de `Helsinki-NLP/opus-mt-zlw-fiu`, por lo que hereda la arquitectura Marian seq2seq y su tokenizador SentencePiece.

El modelo tiene 74.788.707 parametros y un repositorio de 0,3 GB en formato safetensors, con pipeline `translation` y licencia Apache 2.0. Su relevancia practica es limitada: la model card declara explicitamente que no se ha ejecutado ningun benchmark de calidad y que los pesos fueron alterados mediante una transformacion numerica deliberada denominada `epsilon-noise-fog`, con un delta maximo absoluto de 5,253e-07 sobre 72 de los 254 tensores. Es decir, el cambio respecto al modelo base es de magnitud numerica minima y no procede de un entrenamiento adicional.

En la practica, este repositorio debe entenderse como una variante de procedencia documentada del modelo original de Helsinki-NLP, no como un modelo mejorado. Quien necesite traducir entre lenguas eslavas occidentales y fino-ugricas deberia evaluar primero el modelo base `Helsinki-NLP/opus-mt-zlw-fiu`, que cuenta con soporte y validacion mucho mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 74.788.707 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio (la model card indica que otras builds como CTranslate2 INT8 no estan incluidas) |
| Idiomas soportados | `zlw` (lenguas eslavas occidentales) a `fiu` (lenguas fino-ugricas); el Hub no declara lista de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es Marian, un transformer encoder-decoder de tipo seq2seq orientado a traduccion automatica, con tokenizador SentencePiece. El modelo base es `Helsinki-NLP/opus-mt-zlw-fiu`, perteneciente a la familia OPUS-MT entrenada sobre corpus paralelos de OPUS, que agrupa codigos de lengua macro en lugar de pares individuales: `zlw` cubre lenguas eslavas occidentales (polaco, checo, eslovaco, etc.) y `fiu` cubre lenguas fino-ugricas (hungaro, finlandes, estonio, etc.).

Windstorm Labs no ha entrenado el modelo. Segun la model card, aplico una transformacion numerica reproducible llamada `epsilon-noise-fog` sobre los pesos: 72 de 254 tensores fueron modificados con un delta absoluto maximo de 5,253e-07, verificado tensor a tensor frente al original el 26 de julio de 2026. No hubo RLHF, DPO ni ningun proceso de ajuste supervisado adicional. La model card advierte que la calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tuning aplicado.

## Capacidades

- Traduccion automatica de texto en una unica direccion: de `zlw` a `fiu`.
- Generacion de texto condicionada en modo seq2seq (`text2text-generation`).
- Carga directa con `AutoTokenizer` y `AutoModelForSeq2SeqLM` de la libreria transformers.
- Compatibilidad con endpoints de inferencia del Hub (`endpoints_compatible` en los tags).
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de pensamiento.
- Soporte multilingue limitado a los codigos macro `zlw` y `fiu`; no se documenta la lista concreta de idiomas cubiertos.

## Casos de uso

- Traduccion de documentacion tecnica entre lenguas eslavas occidentales y fino-ugricas: el modelo puede procesar lotes de frases con el pipeline `translation` de transformers, util cuando se necesita un modelo pequeno (75 M de parametros) que quepa en CPU.
- Normalizacion de contenido multilingue en pipelines de datos: integrado en un proceso batch que traduzca titulares o descripciones de un idioma `zlw` a un idioma `fiu` antes de indexar en un buscador o almacen de datos.
- Prototipado academico de traduccion de bajo recurso: sirve como linea base reproducible para comparar estrategias de ajuste sobre pares `zlw`-`fiu`, dado su bajo coste de inferencia.
- Traduccion en el navegador sin codigo: la model card enlaza Windy Traveler como interfaz de usuario para traducir sin programar, orientada a usuarios finales.
- Servicio de traduccion en entornos con recursos muy limitados: al tener 75 M de parametros y un repositorio de 0,3 GB, puede desplegarse en contenedores pequenos o en dispositivos perifericos con CPU.
- Evaluacion de procedencia y reproducibilidad de modelos: el repositorio documenta de forma verificable la transformacion aplicada a los pesos, lo que lo hace util como caso de estudio de trazabilidad de artefactos en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no ha sido puntuado: no se ha ejecutado ninguna evaluacion de calidad, y la verificacion de diferencias respecto al original es una afirmacion sobre procedencia, no sobre calidad de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,3 GB para los pesos, mas overhead de activaciones; cabe en cualquier GPU consumer.
- VRAM estimada en FP16/BF16: aproximadamente 0,15 GB de pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es sobrada para este tamano.
- Despliegue: transformers (`AutoModelForSeq2SeqLM`), pipeline `translation`, y conversion a CTranslate2 para INT8 si se necesita mayor rendimiento (la model card indica que esa build no esta incluida en el repositorio).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Calidad documentada | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zlw-fiu | 74,8 M | no disponible | Apache 2.0 | sin benchmark; delta de pesos 5,253e-07 sobre 72/254 tensores | Hub, 37 descargas |
| Helsinki-NLP/opus-mt-zlw-fiu | similar (modelo base) | no disponible | Apache 2.0 | modelo base de referencia, ampliamente usado | Hub, modelo original |
| Otros modelos OPUS-MT de la familia | 70-80 M tipicamente | no disponible | Apache 2.0 | evaluaciones BLEU publicadas en la familia OPUS-MT | Hub |

La comparativa se limita al modelo base y a la familia OPUS-MT porque no se dispone de datos de benchmarks del modelo evaluado ni de alternativas especificas `zlw`-`fiu` en la informacion proporcionada.

## Limitaciones y advertencias

- Una sola direccion de traduccion: `zlw` a `fiu`; no soporta la direccion inversa.
- Sin evaluacion de calidad: no existe ningun benchmark ejecutado sobre este modelo; la verificacion de pesos solo acredita que difieren del original.
- Transformacion de pesos de origen no estandar: el metodo `epsilon-noise-fog` modifica 72 de 254 tensores con un delta maximo de 5,253e-07; su efecto sobre la calidad de traduccion no esta caracterizado.
- La model card advierte que la calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tuning.
- Riesgo de alucinacion en traduccion: como todo modelo seq2seq de 75 M de parametros, puede omitir o inventar contenido en frases largas o ambiguas; no se documentan mecanismos de mitigacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; la model card incluye el aviso de atribucion requerido a Helsinki-NLP.
- No se incluyen builds alternativas (CTranslate2 INT8) en el repositorio, lo que obliga a convertir los pesos si se busca optimizacion de inferencia.
- Cobertura de idiomas no declarada: el Hub no lista idiomas, por lo que no se puede verificar que lenguas concretas dentro de `zlw` y `fiu` estan cubiertas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WindyTranslate/translate-zlw-fiu
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zlw-fiu
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-zlw-fiu
- Interfaz web Windy Traveler: https://windytraveler.com
