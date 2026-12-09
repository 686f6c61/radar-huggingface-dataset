# pshetye/Xenova-opus-mt-en-hi

## Resumen

`pshetye/Xenova-opus-mt-en-hi` es una copia sin modificaciones del modelo `Xenova/opus-mt-en-hi`, un modelo de traduccion automatica ingles-hindi derivado de la familia OPUS-MT de Helsinki-NLP. El repositorio lo mantiene el usuario pshetye con el unico proposito de servir como espejo fiable de los ficheros originales para la plataforma TinyBench.Tools, que verifica la integridad de cada fichero mediante SHA-256 antes de su uso.

El modelo original es un transformer encoder-decoder de arquitectura Marian, convertido a formato ONNX y cuantizado para su ejecucion en entornos ligeros, incluidos navegadores mediante Transformers.js. El repositorio contiene unicamente los pesos ONNX cuantizados (encoder y decoder fusionado), el tokenizer y el fichero de configuracion, con un tamano total de aproximadamente 0,1 GB.

Por su naturaleza de espejo, este repositorio no anade ninguna capacidad ni entrenamiento propio respecto al original. Su relevancia es practica: permite descargar de forma reproducible un modelo de traduccion EN-HI pequeno y ligero, adecuado para despliegues en el cliente o en entornos con recursos limitados. No se dispone de informacion sobre el pipeline declarado ni sobre los idiomas soportados mas alla del par indicado en el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (encoder y decoder fusionado) |
| Idiomas soportados | ingles e hindi (segun el identificador del modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. La version aqui distribuida ha sido convertida a ONNX y cuantizada, lo que reduce el tamano de los pesos y permite inferencia en CPU y en entornos JavaScript mediante Transformers.js. Los dos ficheros ONNX principales ocupan 51,3 MB (encoder) y 58,6 MB (decoder fusionado).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, ni sobre si el modelo original recibio ajuste fino con RLHF o DPO. El repositorio es una copia byte a byte del original en la revision `7aad72006a1588a9c3485ed6203aed99eebbc872`, verificado con SHA-256, por lo que no incorpora ningun entrenamiento ni modificacion adicional.

## Capacidades

- Traduccion automatica de ingles a hindi.
- Inferencia en formato ONNX, apta para ejecucion en navegador mediante Transformers.js.
- Ejecucion en CPU sin necesidad de GPU, gracias a la cuantizacion de los pesos.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingue mas alla del par ingles-hindi.
- No se ha documentado modo de razonamiento, vision ni audio.

## Casos de uso

- Traduccion de documentacion tecnica EN-HI en pipelines de CI/CD: el modelo puede integrarse como paso de traduccion en la generacion de sitios multilingues, dado su reducido tamano y su formato ONNX.
- Traduccion en el navegador: al ejecutarse con Transformers.js, permite ofrecer traduccion EN-HI del lado del cliente sin enviar texto a un servidor, lo que resulta util en aplicaciones con requisitos de privacidad.
- Preprocesado de datos para entrenamiento: sirve para traducir corpus en ingles a hindi antes de tareas de anotacion o aumento de datos.
- Traduccion de subtitulos o textos cortos en aplicaciones moviles o de escritorio con recursos limitados, gracias a los aproximadamente 0,1 GB del repositorio.
- Prototipado rapido de funcionalidades de traduccion en entornos de investigación, sin necesidad de infraestructura GPU.
- Traduccion de mensajes de interfaz de usuario en aplicaciones que necesitan un modelo ligero embebido y con licencia permisiva Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; en GPU el modelo cuantizado ocupa del orden de 110 MB en disco, por lo que la memoria necesaria es minima.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime, incluidas GTX 1050 o superiores; no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo e incluso en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime, Transformers.js, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| pshetye/Xenova-opus-mt-en-hi | no disponible | no disponible | Apache-2.0 | ONNX cuantizado | Hugging Face |
| Xenova/opus-mt-en-hi (original) | no disponible | no disponible | Apache-2.0 | ONNX | Hugging Face |
| Helsinki-NLP/opus-mt-en-hi | no disponible | no disponible | Apache-2.0 | safetensors/PyTorch | Hugging Face |

Los tres modelos comparten el mismo origen y licencia; la diferencia principal es el formato de pesos y el proposito del repositorio (espejo verificado frente a original).

## Limitaciones y advertencias

- Al ser una copia sin modificaciones, hereda todas las limitaciones del modelo original, sobre las que no se dispone de documentacion en este repositorio.
- Riesgo de alucinacion y de traducciones inexactas en dominios especializados, comun en modelos de traduccion de este tamano.
- No se ha documentado el comportamiento del modelo fuera del par ingles-hindi.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de la licencia original incluidos en la carpeta `original/`.
- El repositorio no declara pipeline ni idiomas en los metadatos de Hugging Face, lo que puede afectar a la carga automatica en algunas herramientas.
- Uso previsto como espejo de descarga; no se recomienda tratarlo como un modelo con mantenimiento o actualizaciones propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pshetye/Xenova-opus-mt-en-hi
- Modelo original espejado: https://huggingface.co/Xenova/opus-mt-en-hi/tree/7aad72006a1588a9c3485ed6203aed99eebbc872
- Plataforma TinyBench.Tools: https://tinybench.tools
