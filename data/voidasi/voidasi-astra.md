# VOIDASI/voidasi-astra

## Resumen

VOIDASI Astra es un fine-tune QLoRA del modelo open-weight Qwen/Qwen3-8B, desarrollado por VOIDASI como via de modelo propio para sus productos VOIDASI GPT y VOIDASI BOT. El checkpoint resultante se fusiona a 16 bits en formato Transformers y se sirve con vLLM. El autor declara explicitamente que no guarda relacion con OpenAI ni con ningun producto de esa compania.

El repositorio se encuentra en estado previo a la publicacion de pesos: la model card indica que no contiene archivos de pesos, que `MODEL_STATUS.json` reporta `trained: false` y `weights_published: false`, y que los pesos completos solo se publicaran tras completar un entrenamiento en CUDA con GPU, revisar un conjunto de entre 5.000 y 20.000 conversaciones y publicar un informe de evaluacion.

Su relevancia actual es limitada como modelo listo para uso: las descargas y los likes son cero y no hay pesos publicados. La informacion disponible sirve para entender la receta de entrenamiento, el conjunto de facetas de capacidad previstas y los criterios de publicacion definidos por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8B (modelo base); pesos publicados: no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (el checkpoint fusionado se declara a 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con avisos preservados del modelo base) |
| Formato de pesos | Transformers; no hay archivos de pesos publicados |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parametros. Sobre esa base se aplica un fine-tune QLoRA que despues se fusiona en un checkpoint de 16 bits para su servicio con vLLM. El pipeline de entrenamiento esta definido por los scripts `scripts/astra_full_build.py`, `training/build_dataset.py` y `training/train_qlora.py`, ejecutados mediante un workflow de GitHub Actions sobre un runner CUDA autoalojado etiquetado `gpu`.

Los datos de entrenamiento previstos consisten en prompts propios, conversaciones semilla revisadas y salidas de un modelo profesor open-weight con terminos de uso revisados. Cada registro lleva etiquetas de faceta y un bloque de procedencia. El autor declara que no se emplean salidas de API de OpenAI, salidas de modelos cerrados ni conversaciones privadas. antes de publicar pesos se exige un conjunto revisado de entre 5.000 y 20.000 conversaciones, resultados de `training/eval_local.py`, perplejidad finita, generacion determinista y una comprobacion de recarga del checkpoint.

## Capacidades

- Generacion de texto y chat conversacional, con once modos VOIDAI previstos.
- Investigacion con fuentes citadas (faceta `research`).
- Codigo y construccion de software (faceta `coding`).
- Vision y camara (faceta `vision`), sin identificacion de personas ni de escritores.
- Generacion de imagenes (faceta `image_generation`), sin detalle de implementacion disponible.
- Voz y dictado (faceta `voice`), sin detalle de implementacion disponible.
- Operaciones de bot y runner (`bot_ops`).
- Explicaciones de digitos MNIST y NIST como referencias de evaluacion (`mnist_digits`).
- Estandares y metrologia NIST, incluidos estandares post-cuanticos (`nist_metrology`).
- Ingenieria de arquitecturas Transformer y entrenamiento (`transformer_engineering`).
- Continuidad de personajes Alice y Nora (`continuity`) y capa de seguridad y limites (`safety_boundaries`).
- Soporte de tool calling, agentes, modo de razonamiento con etiquetas think o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Chat conversacional autoalojado para VOIDASI GPT: el modelo se sirve en local con vLLM y se expone mediante la variable de entorno `OWN_MODEL_URL`, lo que permite operar sin claves de proveedor en clientes moviles o de escritorio.
- Atencion al cliente automatizada en modo bot: los once modos y la faceta `bot_ops` estan pensados para gestionar conversaciones multi-turno dentro de la aplicacion VOIDASI BOT.
- Asistencia de programacion y construccion de software: la faceta `coding` cubre generacion y revision de codigo para el pipeline de compilacion que construye el propio modelo.
- Explicacion tecnica de transformadores: la faceta `transformer_engineering` esta orientada a responder preguntas sobre mecanismos de atencion y entrenamiento en el propio producto.
- Consulta de estandares NIST y metrologia: la faceta `nist_metrology` aborda constantes NIST y estandares post-cuanticos, util como referencia divulgativa, no como certificacion de medicion.
- Clasificacion y explicacion de digitos manuscritos: la faceta `mnist_digits` usa digitos MNIST y NIST como referencias de evaluacion; no se incluyen en los pesos y no identifican escritores.
- Respaldo sin conexion: el Worker incluye una ruta de respaldo determinista offline, utiles cuando no hay acceso a la red o al endpoint del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe un set de evaluacion propio en `training/eval_prompts.jsonl` y un script `training/eval_local.py`, pero no incluye cifras, y los pesos no estan publicados.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma oficial; un checkpoint denso de 8B a 16 bits requiere aproximadamente 16 GB solo de pesos, sin contar cache de contexto ni overhead de vLLM.
- GPU recomendadas para el entrenamiento: no disponible; la model card solo indica un runner CUDA autoalojado con etiqueta `gpu`, sin modelo concreto.
- GPU para inferencia: no disponible; por tamano, un 8B a 16 bits encaja en GPU de 24 GB, como RTX 4090 o A10G, y de forma holgada en A100/H100.
- Opciones de despliegue: vLLM es el servidor mencionado por el autor; el checkpoint se exporta en formato Transformers.
- Latencia y throughput: no disponible.
- Actualmente no hay pesos, por lo que no es posible ejecutar inferencia con este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Publicacion | Licencia | Estado |
|---|---|---|---|---|---|
| VOIDASI Astra | 8B denso (base Qwen3-8B) | no disponible | fine-tune QLoRA sobre base open-weight | Apache 2.0 | sin pesos publicados |
| Qwen/Qwen3-8B | 8B denso | no disponible en esta ficha | modelo base oficial | Apache 2.0 | pesos publicados |
| VOIDASI/voidasi-gpt | 0,9M | no disponible | modelo propio entrenado desde cero en CPU | no disponible en esta ficha | checkpoint publico real |

No se dispone de datos comparativos de rendimiento para VOIDASI Astra, dado que no existen pesos ni informe de evaluacion publicados.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la model card indica `trained: false` y `weights_published: false`, por lo que no debe tratarse como un modelo entrenado ni desplegable.
- La base es un modelo de 8B, mas pequeno que los modelos de frontera, y el autor reconoce que el razonamiento dificil sera mas debil.
- Riesgo de deriva de personalidad si los prompts de entrenamiento y de inferencia difieren.
- La cuantizacion puede alterar el tono y el comportamiento de rechazo.
- Riesgo de alucinacion: el autor recomienda verificar las afirmaciones factuales.
- Idiomas soportados no declarados; la model card esta en ingles y no hay garantia documentada sobre rendimiento en castellano.
- MNIST y NIST son referencias de evaluacion, no una afirmacion de medicion; el modelo no identifica escritores ni caras.
- Fuera de alcance explicitamente: consejo medico, legal o financiero; identificacion facial o de escritor; trabajo con patogenos, toxinas, virulencia o armas; suplantacion de OpenAI; afirmaciones de consciencia, AGI o energia fisica PHB.
- Licencias: el modelo base y el derivado fusionado son Apache 2.0 con avisos preservados; el codigo de la aplicacion VOIDAI es GPL-3.0, lo que debe tenerse en cuenta al integrar ambos.
- El alojamiento en Hugging Face es opcional y esta sujeto a los terminos de la plataforma y a su disponibilidad regional; el autor recomienda repositorio privado hasta revisar todos los archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VOIDASI/voidasi-astra
- Modelo VOIDASI GPT (checkpoint publico de 0,9M): https://huggingface.co/VOIDASI/voidasi-gpt
- Codigo fuente: https://github.com/jvoidial/void-ai-apk
- Workflow de construccion de Astra: https://github.com/jvoidial/void-ai-apk/blob/main/.github/workflows/build-astra.yml
- Workflow de construccion del GPT desde cero: https://github.com/jvoidial/void-ai-apk/blob/main/.github/workflows/build-voidai-gpt.yml
- Guia de modelo propio: https://github.com/jvoidial/void-ai-apk/blob/main/docs/OWN_MODEL.md
- Documentacion de facetas: https://github.com/jvoidial/void-ai-apk/blob/main/docs/FACETS.md
- Indice de releases de BOT: https://huggingface.co/spaces/VOIDASI/voidasi-bot
- Mapa del sistema: https://huggingface.co/spaces/VOIDASI/voidasi-system
