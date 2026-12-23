# perennialtech/hayai-ocr-v2.7-supernova-zh

## Resumen

hayai-ocr-v2.7-supernova-zh es un ajuste fino (fine-tune) del modelo JustANormalTinkerer/hayai-ocr-v2.7-supernova, publicado por perennialtech bajo licencia Apache 2.0. Se trata de un modelo de vision-lenguaje especializado en OCR de dialogos de manga y manhua, con especial enfasis en chino simplificado y tradicional, manteniendo el rendimiento en japones, coreano e ingles.

El modelo conserva la arquitectura del original: un codificador visual SigLIP2 NaFlex acoplado a un decodificador de 12 capas con atencion GQA y un vocabulario de 16.004 tokens. El checkpoint contiene aproximadamente 158 millones de parametros en FP32 (395 tensores en model.safetensors) y se distribuye tambien en formato ONNX BF16 para inferencia con TensorRT-RTX.

Su relevancia radica en que resuelve un problema concreto: la baja precision de los modelos OCR multilingues genericos sobre texto chino en globos de dialogo de manga. Segun los datos del autor, el ajuste reduce el CER en dialogo de manga chino de un 20,77% a un 3,77% y eleva el EM del 37,44% al 86,92%, con una degradacion minima en japones, coreano e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: codificador SigLIP2 NaFlex + decodificador transformer de 12 capas con GQA |
| Parametros totales | ~158,4 millones (158.379.408 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (checkpoint principal); BF16 (exportacion ONNX); no se documentan otras |
| Idiomas soportados | Chino (simplificado y tradicional), japones, coreano, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, 395 tensores) y ONNX (BF16, opset 23) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Hayai: un codificador visual SigLIP2 NaFlex que procesa recortes de imagen en parches de resolucion variable (controlados mediante el parametro max_patches) y un decodificador autorregresivo de 12 capas con atencion de consultas agrupadas (GQA) y vocabulario de 16.004 tokens. La salida es texto generado token a token mediante decodificacion voraz (greedy), con repetition_penalty fijado a 1.0 porque la repeticion de caracteres es valida en dialogos CJK.

El ajuste fino parte del checkpoint JustANormalTinkerer/hayai-ocr-v2.7-supernova (commit b00317ed69fccee5f787187d913fcf8a96f37f65) y no modifica la arquitectura, el tokenizador, el vocabulario ni la disposicion de tensores. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor indica que la adaptacion al chino se centra en globos de dialogo y narracion, no en onomatopeyas estilizadas.

## Capacidades

- OCR de texto en recortes de imagen (crop-level), orientado a globos de dialogo y narracion de manga y manhua.
- Reconocimiento de chino simplificado y tradicional, japones, coreano e ingles.
- Generacion de texto a partir de imagen (pipeline image-to-text) mediante el metodo ocr() del modelo.
- Procesamiento de imagenes con resolucion variable mediante SigLIP2 NaFlex y max_patches="auto".
- Inferencia acelerada con CUDA graphs (use_cuda_graph=True) y exportacion ONNX BF16 para TensorRT-RTX.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo thinking.

## Casos de uso

- Traduccion de manga y manhua: el modelo extrae el texto de cada globo de dialogo en chino, japones o coreano y lo entrega como texto plano para alimentar un pipeline de traduccion automatica; su CER del 3,77% en dialogo chino lo hace adecuado para este flujo.
- Digitalizacion de comic chino para editoriales: integrado tras un detector de globos, permite reconstruir el guion de una obra completa con un EM del 86,92% en el conjunto de evaluacion chino.
- Accesibilidad y lectores de pantalla: conversion de dialogos de manga a texto o voz para personas con discapacidad visual, usando recortes de globos detectados previamente.
- Creacion de corpus paralelos multilingues: extraccion masiva de texto de mangas en ja/ko/zh/en para construir datasets de traduccion o entrenamiento, aprovechando que el modelo cubre los cuatro idiomas con un unico checkpoint.
- Indexacion y busqueda de bibliotecas de manga: extraccion de dialogos para construir indices de busqueda por personaje o frase, con el modelo ejecutandose en GPU de consumo gracias a sus ~158M de parametros.
- Moderacion y analisis de contenido en plataformas de publicacion: deteccion de texto en imagenes subidas por usuarios en idiomas CJK, con despliegue en ONNX/TensorRT-RTX para latencia baja.
- Investigacion en OCR de bajo recurso: punto de partida para ajustes finos en otros idiomas o dominios, ya que la licencia Apache 2.0 y el codigo abierto (modeling_hayai.py, processing_hayai.py) permiten modificaciones.

## Benchmarks y rendimiento

Evaluado en BF16 con max_patches="auto". JMangaBench usa el scorer oficial RIN v1.2 (manga_nar_semantic_r10_20261020) sin predicciones faltantes.

| Benchmark | v2.7 Supernova (base) | v2.7 Supernova ZH |
|---|---|---|
| Dialogo de manga chino (held-out) — CER / EM | 20,77% / 37,44% | 3,77% / 86,92% |
| JMangaBench_Read v1.3.3 (7.789) — Composite / 1-NED / EM / CER | 98,77 / 99,16 / 95,60% / 0,83% | 98,56 / 99,03 / 95,02% / 0,93% |
| JMangaBench_Hard v1.1 (2.980) — Score / EM / CER | 97,06 / 91,38% / 3,30% | 96,63 / 90,57% / 3,67% |
| hayai-synth-multilingual (ja / ko / en / zh CER) | 1,97% / 2,10% / 3,34% / 2,31% | 1,84% / 2,16% / 3,35% / 3,00% |

El ajuste mejora drasticamente el chino (reduccion del CER del 20,77% al 3,77%) con una perdida pequena en japones, coreano e ingles y una leve caida en JMangaBench_Read y Hard.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP32 de ~158M parametros ocupa aproximadamente 0,63 GB en pesos; en BF16/ONNX ronda los 0,32 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA moderna (RTX 3060 o superior) es suficiente; el autor menciona TensorRT-RTX como via de despliegue acelerado.
- Cabe en GPU de consumo: si, en practicamente todas las NVIDIA con soporte CUDA, e incluso en GPUs integradas si se usa ONNX.
- Opciones de despliegue: transformers con trust_remote_code=True (modeling_hayai.py, processing_hayai.py), exportacion ONNX BF16 (hayai-ocr-vision-bf16.onnx, hayai-ocr-decoder-bf16.onnx) para TensorRT-RTX, y CUDA graphs (use_cuda_graph=True). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hayai-ocr-v2.7-supernova-zh | ~158M | No disponible | OCR de manga CJK (fine-tune de dialogo chino) | Apache 2.0 | Hugging Face |
| hayai-ocr-v2.7-supernova (base) | ~157M | No disponible | OCR de manga multilingue | Apache 2.0 | Hugging Face |
| Modelos OCR VLM genericos CJK | No disponible | No disponible | OCR general de documentos | No disponible | No disponible |

No se dispone de datos comparativos de otros modelos OCR de manga en la informacion proporcionada; la unica comparacion documentada es frente a su modelo base, donde el ajuste ZH reduce el CER en chino del 20,77% al 3,77%.

## Limitaciones y advertencias

- Entrada solo a nivel de recorte (crop-level): requiere un detector previo de texto o globos; no admite imagenes de pagina completa.
- Enfoque en dialogo: la adaptacion al chino cubre globos de dialogo y narracion, no onomatopeyas estilizadas ni texto decorativo.
- Riesgo de alucinacion en OCR: como todo modelo generativo, puede producir texto plausible pero incorrecto en recortes de baja calidad o con tipografia inusual.
- Sesgos: no se documentan sesgos especificos, pero el entrenamiento se centra en manga y manhua, por lo que el rendimiento en documentos, formularios o texto impreso generico no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el codigo remoto (trust_remote_code=True) debe auditarse antes de desplegarlo en produccion.
- Requiere decodificacion voraz y repetition_penalty=1.0; otros ajustes de generacion pueden degradar la salida en CJK.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que la validacion comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-zh
- Modelo base: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova
- Commit del modelo base: b00317ed69fccee5f787187d913fcf8a96f37f65
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
