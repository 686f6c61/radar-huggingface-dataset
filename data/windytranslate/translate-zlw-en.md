# WindyTranslate/translate-zlw-en

## Resumen

`WindyTranslate/translate-zlw-en` es un modelo de traduccion automatica neuronal (NMT) que traduce desde el codigo de idioma `zlw` (familia de lenguas lequíticas occidentales, grupo que agrupa polaco, checo, eslovaco y sorbio en la nomenclatura ISO 639-5) hacia ingles. Lo publica Windstorm Labs, que lo distribuye bajo su catalogo abierto WindyTranslate, y deriva del modelo `Helsinki-NLP/opus-mt-zlw-en` de la Universidad de Helsinki, sobre el cual aplica un ajuste fino con LoRA fusionado en los pesos base.

El modelo emplea la arquitectura Marian de tipo encoder-decoder (seq2seq), con 73.909.938 parametros totales y un repositorio de 0,3 GB en formato safetensors. Es un modelo pequeno y ligero, pensado para inferencia de bajo coste y despliegue en CPU o GPU modesta, no para competicion con modelos generativos grandes.

Su relevancia es limitada pero concreta: ofrece una alternativa abierta con licencia Apache 2.0 para traduccion unidireccional zlw-en, con trazabilidad de procedencia documentada (comparacion tensor a tensor frente al original). El propio autor advierte que el modelo no ha sido evaluado con ningun benchmark de calidad, por lo que la mejora respecto al original no esta cuantificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, seq2seq) |
| Parametros totales | 73.909.938 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio (el autor indica que otras builds, incluida CTranslate2 INT8, no estan incluidas) |
| Idiomas soportados | `zlw` (familia lequítica occidental) a `en`; lista de idiomas no disponible en metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (unica build en el repositorio) |

## Arquitectura y entrenamiento

El modelo es un Marian NMT, una arquitectura transformer encoder-decoder de traduccion automatica neuronal desarrollada originalmente por la Universidad de Helsinki. El modelo base `Helsinki-NLP/opus-mt-zlw-en` fue entrenado por Helsinki-NLP sobre datos de OPUS, un corpus paralelo multilingue de dominio publico.

Windstorm Labs aplico un ajuste fino con LoRA sobre un corpus paralelo y fusiono los adaptadores en los pesos base mediante un metodo propio denominado `windy-hallmark`. Segun la model card, se modificaron 36 de los 254 tensores del modelo, con una delta absoluta maxima de peso de 7,129e-05. La verificacion se realizo tensor a tensor frente al original el 26 de julio de 2026. No se detalla el numero de tokens de entrenamiento, la composicion del corpus paralelo ni si hubo tecnicas de RLHF o DPO, que en un modelo NMT de este tipo no son habituales.

## Capacidades

- Traduccion automatica unidireccional de `zlw` a ingles.
- Generacion de texto condicionada a la secuencia de entrada (text2text-generation).
- Inferencia por lotes mediante `AutoModelForSeq2SeqLM` y `generate()`.
- Compatible con la libreria transformers y con endpoints compatibles (tag `endpoints_compatible`).
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades de vision o audio.
- No se documentan capacidades multilingues adicionales ni etiquetas think.

## Casos de uso

- Traduccion de documentacion tecnica del polaco, checo o eslovaco al ingles: el modelo puede procesar lotes de parrafos con `generate()` en pipelines de preprocesado, gracias a su tamano reducido (74 M de parametros) y a su licencia Apache 2.0.
- Localizacion de catalogos de producto y fichas de e-commerce: al ser un modelo seq2seq especializado en una direccion, permite traducir cientos de miles de cadenas cortas en CPU con coste minimo.
- Subtitulado y transcripcion de contenido audiovisual: integrado en un pipeline ASR + NMT, traduce segmentos cortos de habla a ingles para publicacion en plataformas internacionales.
- Normalizacion de datos de entrenamiento: util para convertir corpus paralelos zlw-en a un unico idioma de trabajo antes de entrenar modelos mayores.
- Traduccion en entornos con recursos limitados: su huella de 0,3 GB permite desplegarlo en dispositivos edge o contenedores pequenos donde no caben modelos generativos.
- Busqueda multilingue: traducir consultas de usuarios en lenguas zlw a ingles antes de pasarlas a un motor de busqueda o a un indice vectorial en ingles.
- Traduccion de tickets de soporte: preprocesar incidencias en polaco o checo a ingles para clasificacion o enrutado automatico en mesas de ayuda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no ha sido puntuado con ningun benchmark de calidad y que la verificacion de pesos es una afirmacion sobre procedencia, no sobre calidad de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 300 MB para los pesos, mas overhead de activaciones; en la practica cabe en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: alrededor de 150 MB de pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer sin problema, incluso en GPUs integradas.
- Opciones de despliegue: transformers (safetensors, unica build incluida en el repositorio), y segun el autor existen otras builds del par, incluida CTranslate2 INT8, fuera de este repositorio. No se confirma soporte directo de llama.cpp, Ollama, vLLM o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WindyTranslate/translate-zlw-en | 73,9 M | no disponible | Apache 2.0 | Hugging Face | Fine-tune LoRA de opus-mt-zlw-en, sin benchmark |
| Helsinki-NLP/opus-mt-zlw-en | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo base original de Helsinki-NLP |
| Helsinki-NLP/opus-mt-pl-en | no disponible | no disponible | Apache 2.0 | Hugging Face | Traduccion polaco-ingles, mismo marco OPUS |
| Helsinki-NLP/opus-mt-cs-en | no disponible | no disponible | Apache 2.0 | Hugging Face | Traduccion checo-ingles, mismo marco OPUS |

La comparativa con otros modelos del marco OPUS es la mas directa: todos comparten arquitectura Marian, licencia Apache 2.0 y origen en Helsinki-NLP. La diferencia de este modelo es el ajuste fino adicional de Windstorm Labs, cuyo impacto en calidad no esta medido.

## Limitaciones y advertencias

- Direccion unica: solo traduce de `zlw` a ingles, no a la inversa.
- Sin evaluacion de calidad: no se ha ejecutado ningun benchmark, por lo que no hay evidencia cuantitativa de mejora frente al modelo base.
- Ambiguedad del codigo `zlw`: agrupa varias lenguas lequíticas occidentales; no se especifica que idiomas concretos estan cubiertos ni su rendimiento por idioma.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos NMT pequenos, especialmente en textos largos o dominios especializados.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige mantener la atribucion a Helsinki-NLP y a Windstorm Labs.
- La model card no detalla el corpus paralelo usado en el ajuste fino, lo que dificulta evaluar el dominio de especializacion.
- El repositorio solo incluye la build en safetensors; otras builds (CTranslate2 INT8) no estan disponibles aqui.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-zlw-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zlw-en
- Catalogo WindyTranslate: https://windytranslate.com/models/translate-zlw-en
- Aplicacion Windy Traveler: https://windytraveler.com
