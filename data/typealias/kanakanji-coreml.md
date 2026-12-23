# typealias/kanakanji-coreml

## Resumen

`typealias/kanakanji-coreml` es la conversion a Core ML del modelo `yuuki14202028/kanakanji-encdec-35m`, un modelo encoder-decoder de 35 millones de parametros especializado en conversion kana-kanji para japones, pensado para integrarse en teclados (IME) y motores de conversion de texto. La conversion la publica el usuario typealias y esta optimizada para ejecutarse en el Apple Neural Engine (ANE), lo que permite inferencia de baja latencia en dispositivos Apple.

El modelo resuelve un problema muy concreto: dado un texto en kana (con posible texto previo como contexto), devolver la transcripcion correcta en kanji-kana, desambiguando homofonos mediante la frase completa en lugar de palabra a palabra. Es relevante porque demuestra que un encoder-decoder de 35M puede cuantizarse a int8 y ejecutarse en el ANE con calidad practicamente identica al original en fp32 (172 frente a 171 aciertos en AJIMEE-Bench), habilitando IMEs locales sin nube.

La arquitectura subyacente es un transformer encoder-decoder derivado de `llm-jp/llm-jp-3-150m` para decoder y tokenizer, con un vocabulario de salida de 12.288 tokens y embeddings de 512 dimensiones. La decodificacion no usa KV cache: emplea iteracion de Jacobi sobre un borrador inicial (por ejemplo, la respuesta de un diccionario o la pulsacion anterior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (derivado de llm-jp/llm-jp-3-150m para decoder y tokenizer) |
| Parametros totales | 35M (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; funciones Core ML con 64 y 128 tokens de salida |
| Tipos de cuantizacion | int8 (pesos de la red y embeddings de salida); f16 para embeddings de lectura y escalas |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`kkc.mlpackage`), mas ficheros auxiliares `kkc_embed_q.i8`, `kkc_embed_s.f16`, `kkc_kana.f16`, `kkc_kana.txt`, `kkc_vocab.bin` |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder transformer de 35M de parametros. El decoder y el tokenizer derivan de `llm-jp/llm-jp-3-150m` (Apache-2.0). El modelo original fue entrenado sobre `Miwa-Keita/zenz-v2.5-dataset` (CC BY-SA 4.0 / ODC-BY) y lecturas generadas a partir de texto web japones. El vocabulario de salida tiene 12.288 tokens con embeddings de dimension 512.

La innovacion practica de esta conversion es el esquema de decodificacion: al no haber KV cache, una sola pasada puntua todas las posiciones de un borrador a la vez, y la decodificacion se realiza por iteracion de Jacobi (se parte de un borrador, se ejecuta, se reemplaza y se repite hasta que nada cambia). La conversion a Core ML expone dos funciones, una para 64 tokens de salida y otra para 128, con pesos en int8. La divergencia KL respecto al original es de 1,6e-4.

## Capacidades

- Conversion kana-kanji (kana a kanji-kana) para japones, con desambiguacion de homofonos usando el contexto de la frase completa.
- Acepta texto previo opcional antes del kana de entrada como contexto.
- Tokenizacion unigram incluida (`kkc_vocab.bin`).
- Ejecucion en Apple Neural Engine, CPU y GPU mediante Core ML.
- Dos modos de salida: 64 y 128 tokens.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo especializado en una unica tarea de transcripcion.

## Casos de uso

- Teclado japones (IME) en macOS/iOS: el modelo se integra en el teclado Bolo para elegir entre homofonos a partir de la frase completa, aprovechando la latencia de 1,07 ms por pasada de 64 tokens en ANE (M4 Pro).
- Autocompletado de conversion en editores de texto: al escribir kana, se ejecuta una pasada de Jacobi partiendo de la pulsacion anterior para actualizar la transcripcion sin recargar toda la frase.
- Correccion de lecturas en corpus japoneses: conversion masiva de furigana o kana a kanji-kana en pipelines de procesamiento de texto, ejecutandose localmente sin GPU dedicada.
- Transcripcion de subtitulos o notas de voz pasadas a kana: dado un flujo de kana generado por ASR, el modelo produce la forma kanji-kana correcta.
- Normalizacion de texto para busqueda o indexacion: convertir consultas en kana a kanji-kana para mejorar la coincidencia con documentos indexados.
- Aplicaciones offline en dispositivos Apple: al ejecutarse en ANE con Core ML, permite conversion japonesa sin conexion y sin enviar texto a servidores, relevante por privacidad.

## Benchmarks y rendimiento

AJIMEE-Bench, 200 items, decodificacion greedy, exact match:

| Modelo | Aciertos |
|---|---:|
| Original, fp32, PyTorch | 171 |
| Esta conversion, int8, Neural Engine | 172 |

KL divergence respecto al original: 1,6e-4.

Latencia de una pasada de 64 tokens en un M4 Pro: 1,07 ms en Neural Engine, 3,2 ms en CPU, 6,0 ms en GPU. Nota del autor: AJIMEE-Bench se extrae de Wikipedia, con posible solapamiento con los datos de entrenamiento.

## Requisitos de hardware

- Modelo de 35M de parametros en int8: huella de memoria muy reducida (del orden de decenas de MB, incluyendo embeddings de salida de 12.288 x 512 en int8).
- Dispositivos recomendados: Apple Silicon con Neural Engine (M4 Pro medido: 1,07 ms por pasada de 64 tokens). Compatible con CPU y GPU via Core ML.
- Cabe en cualquier dispositivo Apple moderno; no requiere GPU dedicada ni memoria de gran capacidad.
- Despliegue: Core ML (`kkc.mlpackage`) para macOS/iOS. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: no disponible de forma explicita; con 1,07 ms por pasada de 64 tokens en ANE, el limite practico lo marca el numero de iteraciones de Jacobi por borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| typealias/kanakanji-coreml | 35M | 64 y 128 tokens de salida | Apache-2.0 | Core ML (ANE) |
| yuuki14202028/kanakanji-encdec-35m | 35M | No disponible | Apache-2.0 | PyTorch (modelo base) |
| llm-jp/llm-jp-3-150m | 150M | No disponible | Apache-2.0 | PyTorch (origen de decoder y tokenizer) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo el resultado del original en AJIMEE-Bench (171 aciertos) frente a esta conversion (172).

## Limitaciones y advertencias

- Especializado exclusivamente en japones y en la tarea kana-kanji; no es un modelo de proposito general.
- Sin KV cache: la decodificacion depende de iteracion de Jacobi y de un buen borrador inicial; la calidad y el numero de iteraciones pueden variar segun el borrador.
- Riesgo de alucinacion en la desambiguacion de homofonos cuando el contexto es ambiguo o corto.
- Posible solapamiento de los datos de entrenamiento con AJIMEE-Bench (Wikipedia), lo que puede inflar la metrica reportada.
- Licencia Apache-2.0 en la conversion, pero los datos de entrenamiento originales tienen condiciones CC BY-SA 4.0 / ODC-BY; conviene revisar obligaciones de atribucion en uso comercial.
- El repositorio figura con tamano 0.0 GB y 0 descargas en el momento de la consulta; la disponibilidad de los ficheros debe verificarse antes de integrarla en produccion.
- Requiere entorno Apple (Core ML / ANE) para aprovechar el rendimiento medido; en otras plataformas no es directamente desplegable.

## Enlaces

- Hugging Face: https://huggingface.co/typealias/kanakanji-coreml
- Modelo base: https://huggingface.co/yuuki14202028/kanakanji-encdec-35m
- Perfil del autor de la conversion: https://huggingface.co/typealias
- Origen de decoder y tokenizer: https://huggingface.co/llm-jp/llm-jp-3-150m
- Dataset de entrenamiento original: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Benchmark AJIMEE-Bench: https://github.com/azooKey/AJIMEE-Bench
