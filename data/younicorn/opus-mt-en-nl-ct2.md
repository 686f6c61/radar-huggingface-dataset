# Younicorn/opus-mt-en-nl-CT2

## Resumen

`opus-mt-en-nl-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-nl` (uno de los modelos de la familia OPUS-MT de Helsinki-NLP), publicada por el usuario Younicorn. Su proposito es ofrecer los mismos pesos del modelo original en un formato optimizado para inferencia de alto rendimiento con CTranslate2, con dos variantes de precision (`float16` e `int8_float16`) y la posibilidad de seleccionar el tipo de computo en el momento de la carga.

El modelo resuelve la tarea de traduccion automatica ingles-neerlandes (`en` a `nl`) con un coste de recursos muy bajo: el repositorio ocupa 0,2 GB y la variante cuantizada en int8 pesa 84 MB. La incidencia practica es que permite desplegar traduccion neuronal de calidad razonable en GPU de consumo, CPU o entornos con memoria muy limitada, algo relevante para pipelines de traduccion masiva o servicios con requisitos estrictos de latencia y coste.

La eleccion de CTranslate2 como runtime y la cuantizacion a 8 bits permiten cargar el modelo como `float16`, `bfloat16`, `int8_float16`, `int8_bfloat16`, `int8_float32`, `int8`, `float32` o `int16` (este ultimo para CPU Intel), sin necesidad de reentrenar ni reconvertir el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (modelo OPUS-MT de Helsinki-NLP), convertido a CTranslate2 |
| Parametros totales | no disponible (el repositorio ocupa 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16; el modelo cuantizado se distribuye en carpetas `float16/` (162 MB) e `int8_float16/` (84 MB) |
| Idiomas soportados | ingles (`en`) y neerlandes (`nl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-nl`, un modelo de traduccion neuronal de la familia OPUS-MT, basado en una arquitectura transformer encoder-decoder orientada a traduccion directa entre un par de idiomas. La conversion a CTranslate2 mantiene la arquitectura y los pesos del modelo base, pero los reorganiza y cuantiza para ejecutarse con el motor de inferencia CTranslate2, que aplica optimizaciones de memoria y paralelismo propias.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO u otros ajustes. El autor solo documenta el proceso de conversion a CTranslate2 y las mediciones de calidad y rendimiento de las dos precisiones publicadas.

## Capacidades

- Traduccion automatica de ingles a neerlandes en modo texto.
- Inferencia optimizada mediante CTranslate2 con seleccion del tipo de computo en tiempo de carga (float16, bfloat16, int8 y variantes, float32, int16).
- Ejecucion en GPU CUDA y en CPU.
- Soporte de procesamiento por lotes (batch) para maximizar el throughput.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales en la informacion disponible.
- El modelo esta restringido al par de idiomas `en` y `nl`; no se documentan capacidades multilingues adicionales.

## Casos de uso

- Traduccion de documentacion tecnica de ingles a neerlandes en pipelines de localizacion continua: el modelo se carga con CTranslate2 y procesa lotes de frases, integrándose en scripts de CI que regeneran las versiones neerlandesas de un sitio o manual.
- Traduccion de titulares y contenidos de noticias en tiempo real: con 212,9 frases/s en GPU (float16) y 170,7 frases/s en int8, permite servir traducciones con latencia baja en un servicio web.
- Traduccion de catalogos de producto para comercio electronico en Paises Bajos o Belgica: el coste de 84 MB en int8 facilita su despliegue junto a otros servicios en la misma GPU o incluso en CPU.
- Traduccion de soporte y tickets de cliente en ingles hacia neerlandes: el modelo puede ejecutarse en CPU con cuantizacion int8 en entornos sin GPU, manteniendo una huella de memoria reducida.
- Procesamiento por lotes de corpus de investigacion en linguistica computacional: CTranslate2 permite paralelizar la inferencia y procesar grandes volumenes de texto con un modelo pequeno y de licencia permisiva.
- Traduccion on-premise en entornos con restricciones de privacidad: al ser un modelo ligero con licencia Apache 2.0, puede desplegarse en hardware local sin dependencias de servicios en la nube.
- Prototipado de aplicaciones de traduccion en portatiles con GPU de consumo: la variante `float16` ocupa 162 MB y funciona en GPUs de gama media (como la RTX 4070 Ti usada en las mediciones).

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card, medidos con CTranslate2 y CUDA sobre una NVIDIA RTX 4070 Ti (12 GB), son los siguientes:

| Variante | Tamano | Calidad (fleurs-en-nl, chrF) | Velocidad | Memoria |
|---|---|---|---|---|
| `float16/` | 162 MB | 56,41 | 212,9 frases/s (GPU) | 473 MB |
| `int8_float16/` | 84 MB | 56,65 | 170,7 frases/s (GPU) | 409 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 473 MB de memoria de proceso en carga ligera para la variante `float16` y 409 MB para `int8_float16`; un lote mayor incrementa el consumo.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la GPU de referencia de las mediciones; por su tamano, cualquier GPU CUDA con al menos 1 GB de VRAM libre es suficiente.
- Cabe en cualquier GPU de consumo actual (RTX serie 30/40, GTX serie 16, incluso integradas con CUDA) y tambien en CPU, incluyendo CPUs Intel con soporte de `int16`.
- Opciones de despliegue: CTranslate2 con backend CUDA o CPU; al estar en formato CTranslate2, es compatible con herramientas que lo consumen (por ejemplo, servidores basados en CTranslate2). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 212,9 frases/s en GPU con `float16` y 170,7 frases/s con `int8_float16` (RTX 4070 Ti); no se publican datos de throughput en CPU ni de latencia por frase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (fleurs-en-nl, chrF) | Licencia | Formato |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-en-nl-CT2` | no disponible | no disponible | 56,41 (float16) / 56,65 (int8) | Apache 2.0 | CTranslate2 |
| `Helsinki-NLP/opus-mt-en-nl` (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | Transformers (PyTorch) |
| Otros modelos OPUS-MT del par en-nl | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con alternativas de otros proveedores o familias.

## Limitaciones y advertencias

- Solo soporta traduccion de ingles a neerlandes; no es un modelo multilingue general ni soporta el sentido inverso (`nl` a `en`).
- Al ser una traduccion automatica neuronal de codigo abierto, existe riesgo de errores de traduccion, omisiones y alucinaciones en textos ambiguos, tecnicos o con nombres propios.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la model card.
- La longitud de contexto no esta especificada, por lo que no se garantiza el comportamiento con documentos largos; conviene fragmentar el texto en segmentos.
- Las mediciones de calidad y velocidad corresponden a una unica GPU y configuracion; el rendimiento real puede variar segun el hardware y el batch.
- La licencia Apache 2.0 permite uso comercial y modificaciones, siempre que se mantengan los avisos de copyright y atribucion correspondientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-nl-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-nl
