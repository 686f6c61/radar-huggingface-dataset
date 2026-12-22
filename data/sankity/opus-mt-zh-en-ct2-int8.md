# sankity/opus-mt-zh-en-ct2-int8

## Resumen

`sankity/opus-mt-zh-en-ct2-int8` es un artefacto de traduccion automatica chino mandarin a ingles en formato CTranslate2 con cuantizacion int8. No es un modelo nuevo: se trata de una conversion del checkpoint `Helsinki-NLP/opus-mt-zh-en` (familia OPUS-MT, Universidad de Helsinki) realizada con `ct2-transformers-converter` de CTranslate2 4.9.4.

El modelo resuelve traduccion unidireccional ZH→EN con una arquitectura transformer encoder-decoder y tokenizacion SentencePiece. Su relevancia practica reside en el formato: al estar en CTranslate2 int8, el peso principal (`model.bin`) ocupa unos 79,5 MB, lo que permite inferencia en CPU con latencias bajas (66,4 ms de media por frase en la validacion del autor, con 4 hilos y beam 1).

El repositorio completo ocupa 0,1 GB e incluye los ficheros de vocabulario y los modelos SentencePiece de origen y destino, junto con sumas SHA256 verificables de cada fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OPUS-MT, variante `transformer`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | chino mandarin (origen) e ingles (destino) |
| Licencia | CC BY 4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), SentencePiece (`source.spm`, `target.spm`), JSON de vocabulario |

## Arquitectura y entrenamiento

El modelo subyacente es el checkpoint `Helsinki-NLP/opus-mt-zh-en`, perteneciente a la familia OPUS-MT de la Universidad de Helsinki. Se trata de un transformer encoder-decoder clasico con tokenizacion SentencePiece independiente para origen y destino (`source.spm` y `target.spm`). El checkpoint original corresponde al paquete `opus-2020-07-17.zip` del repositorio Tatoeba-MT-models de OPUS.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada es la conversion a CTranslate2 con cuantizacion int8, que reduce el tamano del peso a 79.567.635 bytes y habilita inferencia eficiente en CPU. El autor indica explicitamente que no se han usado pesos de NLLB.

## Capacidades

- Traduccion de texto unidireccional de chino mandarin a ingles.
- Tokenizacion SentencePiece con vocabularios separados para origen y destino.
- Inferencia en CPU con latencia baja gracias a la cuantizacion int8.
- Ejecucion con CTranslate2, lo que permite control de beam size y numero de hilos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documenta soporte multilingue mas alla del par ZH→EN.

## Casos de uso

- Traduccion de documentacion tecnica ZH→EN en pipelines batch: el modelo puede procesar lotes de frases en CPU con CTranslate2, adecuado para entornos sin GPU donde el throughput agregado importa mas que la latencia por peticion.
- Localizacion de contenido web o e-commerce: traduccion de descripciones de producto y resenas del chino al ingles con un modelo de 0,1 GB desplegable en contenedores ligeros.
- Preprocesado en pipelines de NLP: traduccion previa de corpus chinos a ingles para alimentar modelos downstream que solo operan en ingles.
- Traduccion en tiempo real de bajo coste: con 66,4 ms de media por frase en CPU de 4 hilos, es viable para interfaces conversacionales o subtitulado con requisitos moderados de latencia.
- Servicio de traduccion on-premise: al ser CC BY 4.0 y no requerir GPU, encaja en despliegues con restricciones de conectividad o de hardware.
- Normalizacion de datos de entrenamiento: conversion masiva de textos chinos a ingles para construir datasets paralelos o monolingues en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una validacion con 5 frases curadas ZH→EN en CPU, 4 hilos, beam 1, con tokens de origen terminados en `</s>` y sin prefijo de destino: media de 66,4 ms por frase y p95 de 91,3 ms. Ejemplo incluido: `早上好，你今天怎么样？` → `Good morning. How are you today?`.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el peso int8 ocupa unos 79,5 MB, por lo que en GPU el consumo seria minimo (no disponible el dato exacto).
- GPU recomendadas: no disponible; el artefacto esta orientado a CTranslate2, que soporta CPU y GPU, pero el autor solo documenta ejecucion en CPU.
- Cabe en cualquier GPU consumer y tambien en CPU sin GPU dedicada.
- Opciones de despliegue: CTranslate2 (formato nativo del artefacto); no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 66,4 ms de media por frase (p95 91,3 ms) en CPU con 4 hilos y beam 1 segun la validacion del autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sankity/opus-mt-zh-en-ct2-int8` | no disponible | no disponible | CTranslate2 int8 | CC BY 4.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-zh-en` | no disponible | no disponible | Transformers (safetensors/PyTorch) | CC BY 4.0 | Hugging Face |
| NLLB (familia) | no disponible | no disponible | Transformers | CC BY NC 4.0 (segun version) | Hugging Face |

El artefacto de `sankity` es una conversion del checkpoint `Helsinki-NLP/opus-mt-zh-en`, por lo que su calidad de traduccion es equivalente a la del original; la diferencia esta en el formato (CTranslate2 int8 frente a Transformers) y en el tamano reducido. Frente a NLLB, el autor senala que no se han usado pesos de NLLB; no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- Es una conversion de pesos, no un modelo nuevo: cualquier limitacion del checkpoint `Helsinki-NLP/opus-mt-zh-en` se hereda.
- Traduccion unidireccional ZH→EN; no soporta EN→ZH ni otros pares.
- No se documentan sesgos conocidos ni tasas de alucinacion; no hay benchmarks publicados.
- Longitud de contexto no disponible; el modelo esta pensado para frases o parrafos cortos, no para documentos largos.
- La licencia CC BY 4.0 permite uso comercial con atribucion a OPUS-MT (Universidad de Helsinki); es obligatorio mantener la atribucion.
- El autor indica que los tokens de origen deben terminar en `</s>` y que no se usa prefijo de destino; omitir esto puede degradar la calidad.
- No se documenta soporte para tool calling, agentes ni capacidades multimodales.
- El repositorio tiene 32 descargas y 0 likes; no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sankity/opus-mt-zh-en-ct2-int8
- Checkpoint upstream: https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
- OPUS-MT source (Tatoeba-MT-models): https://object.pouta.csc.fi/Tatoeba-MT-models/zho-eng/opus-2020-07-17.zip
- CTranslate2: https://github.com/OpenNMT/CTranslate2
