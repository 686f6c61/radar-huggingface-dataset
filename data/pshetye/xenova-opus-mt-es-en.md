# pshetye/Xenova-opus-mt-es-en

## Resumen

Xenova-opus-mt-es-en es una copia espejo del modelo de traduccion automatica neuronal `Xenova/opus-mt-es-en`, publicada por el usuario `pshetye` para que la plataforma TinyBench.Tools pueda descargar los ficheros de forma fiable. No se trata de un modelo nuevo ni de un entrenamiento propio: todos los ficheros son identicos byte a byte al repositorio original en la revision `eadfd7c658a9d8929ac3b8e996b68a68e2c7d480`, y se verifica su integridad mediante SHA-256 antes de cada uso.

El modelo subyacente es una adaptacion a ONNX del sistema de traduccion MarianMT de Helsinki-NLP para el par de idiomas espanol-ingles (es-en), convertida a formato ONNX y cuantizada por Xenova (Joshua Lochner) para su uso con Transformers.js. La arquitectura es un transformer encoder-decoder de tipo Marian, pensado exclusivamente para traduccion de texto, sin capacidades de generacion abierta, razonamiento ni tool calling.

Su relevancia es practica: permite ejecutar traduccion espanol-ingles en el navegador o en entornos JavaScript/Node sin backend, gracias a los pesos ONNX cuantizados (aproximadamente 113 MB en total entre encoder y decoder). El repositorio ocupa unos 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Marian (MarianMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (encoder y decoder quantized) |
| Idiomas soportados | espanol a ingles (es-en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo MarianMT original de Helsinki-NLP, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. El repositorio no incluye informacion sobre el numero de parametros, tokens de entrenamiento ni composicion del dataset; esos datos pertenecen al modelo original de Helsinki-NLP y no se detallan en la model card de esta copia.

La unica transformacion documentada es la conversion a ONNX y la cuantizacion de los pesos realizada por Xenova, que produce dos ficheros: `encoder_model_quantized.onnx` (52.899.742 bytes) y `decoder_model_merged_quantized.onnx` (60.212.804 bytes). El decoder se presenta en formato "merged" para combinar los pasos de atencion cruzada en un unico grafo. No se documenta ningun proceso de RLHF, DPO ni ajuste fino adicional en esta copia.

## Capacidades

- Traduccion de texto de espanol a ingles, unica funcion del modelo.
- Ejecucion en navegador o Node.js mediante ONNX Runtime y Transformers.js.
- Tokenizacion incluida en `tokenizer.json` (6.262.682 bytes).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Multilingue limitado al par es-en; no traduce otros idiomas.

## Casos de uso

- Traduccion en el cliente sin backend: al ser un modelo ONNX cuantizado de unos 113 MB, puede cargarse en el navegador con Transformers.js para traducir texto de formularios o comentarios de espanol a ingles sin enviar datos a un servidor.
- Preprocesado de datos para pipelines de NLP: traduccion de corpus espanoles a ingles antes de aplicar modelos downstream entrenados en ingles (clasificacion, analisis de sentimiento, embeddings).
- Extensiones de navegador: integracion en complementos que traduzcan selecciones de texto en paginas web en tiempo real, aprovechando la inferencia local.
- Prototipado rapido en JavaScript: validacion de flujos de traduccion en aplicaciones Node.js sin depender de APIs externas de traduccion.
- Traduccion de documentacion tecnica interna: conversion de notas o manuales de espanol a ingles en entornos con requisitos de privacidad, al ejecutarse localmente.
- Educacion y demos: uso en tutoriales o demostraciones de Transformers.js para ilustrar como desplegar modelos de traduccion en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia con los pesos ONNX cuantizados (unos 113 MB de pesos mas overhead de runtime).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1050 o superior, RTX 3060, RTX 4090) acelera la inferencia pero no es necesaria.
- Cabe en cualquier GPU consumer y en entornos sin GPU, incluido el navegador.
- Opciones de despliegue: ONNX Runtime, Transformers.js, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| pshetye/Xenova-opus-mt-es-en | no disponible | no disponible | es-en | Apache-2.0 | ONNX cuantizado |
| Xenova/opus-mt-es-en (original) | no disponible | no disponible | es-en | Apache-2.0 | ONNX |
| Helsinki-NLP/opus-mt-es-en | no disponible | no disponible | es-en | Apache-2.0 | PyTorch (safetensors/bin) |
| Helsinki-NLP/opus-mt-en-es | no disponible | no disponible | en-es | Apache-2.0 | PyTorch (safetensors/bin) |

Las diferencias principales entre estas variantes son el formato de pesos y el grado de cuantizacion, no la arquitectura ni el entrenamiento, que comparten origen en el modelo MarianMT de Helsinki-NLP.

## Limitaciones y advertencias

- Modelo de traduccion unidireccional es-en; no traduce de ingles a espanol ni otros pares.
- No es un modelo de proposito general: no genera texto libre, no razona y no responde preguntas.
- Riesgo de traducciones literales o imprecisas en dominios especializados (terminologia juridica, medica o tecnica muy especifica).
- Posibles sesgos heredados del corpus de entrenamiento original de Helsinki-NLP, no documentados en esta copia.
- No se documentan limites de longitud de contexto; el rendimiento puede degradarse en textos muy largos.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de licencia y atribucion del modelo original incluidos en la carpeta `original/`.
- Repositorio espejo sin mantenimiento propio: las actualizaciones dependen del repositorio original de Xenova.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pshetye/Xenova-opus-mt-es-en
- Modelo original espejado: https://huggingface.co/Xenova/opus-mt-es-en/tree/eadfd7c658a9d8929ac3b8e996b68a68e2c7d480
- Plataforma TinyBench.Tools: https://tinybench.tools
