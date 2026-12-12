# Younicorn/opus-mt-tc-big-fr-en-ONNX

## Resumen

Younicorn/opus-mt-tc-big-fr-en-ONNX es una distribucion en formato ONNX del modelo de traduccion automatica Helsinki-NLP/opus-mt-tc-big-fr-en, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El repositorio, mantenido por el usuario Younicorn, empaqueta los grafos ONNX del modelo en multiples precisiones numericas (fp16, fp8, int16, int8, mxfp4, q8, q8f16 y yd-q4sf16), de modo que cualquier runtime compatible con ONNX Runtime pueda cargarlos directamente desde Python, C++, C# o transformers.js.

El modelo resuelve la tarea de traduccion automatica frances-ingles. Se trata de un transformer encoder-decoder de arquitectura Marian, la misma familia que emplea Helsinki-NLP en su coleccion OPUS-MT, y esta pensado para inferencia en produccion con requisitos de memoria ajustables segun el hardware disponible.

Su relevancia actual radica en la disponibilidad de una unica fuente con todas las precisiones, con mediciones de calidad, velocidad y VRAM sobre una RTX 4070 Ti, lo que facilita la seleccion de la variante adecuada para CPU, GPU, NPU o WebGPU sin necesidad de reconvertir el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatico), mxfp4, q8 (int8 dinamico), q8f16, yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | frances a ingles (par fr-en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX con pesos externos en ficheros `*.onnx_data` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder-decoder de tipo Marian, la empleada por Helsinki-NLP en su familia OPUS-MT. El modelo original Helsinki-NLP/opus-mt-tc-big-fr-en pertenece a la variante "tc-big" del proyecto, orientada a traduccion con corpus ampliados. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion del repositorio no reside en el entrenamiento sino en la distribucion: cada componente del modelo se publica como grafo ONNX independiente con nombre `onnx/{componente}_{precision}.onnx`, acompanado de sus pesos externos. El autor indica que las variantes que perdian calidad fueron descartadas y que los grafos float32, que sirven de referencia para construir las demas precisiones, no se publican. La variante `yd-q4sf16` emplea un esquema propio denominado Youni Dynamic, con 4,5 bits de media y computo en float16.

## Capacidades

- Traduccion automatica de frances a ingles, unica tarea del modelo.
- Inferencia multi-hardware: GPU y WebGPU (fp16), CUDA y TensorRT (fp8), NPU (int16, int8), CPU (int8, q8), TensorRT con GPUs FP4 (mxfp4), GPU, CPU y wasm (q8f16, yd-q4sf16).
- Carga directa desde cualquier programa que use ONNX Runtime: Python, C++, C#, transformers.js.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de vision, audio ni generacion de codigo.
- Cobertura multilingue limitada al par fr-en.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y articulos del frances al ingles dentro de un pipeline por lotes, con la variante `q8` en CPU si no hay GPU disponible.
- Localizacion de contenido web: integrado en un servicio backend mediante ONNX Runtime, permite traducir textos de interfaz y articulos del frances al ingles con la variante `fp16` en GPU.
- Procesamiento de atencion al cliente: traduccion de mensajes entrantes en frances a ingles antes de pasarlos a un clasificador o a un agente automatico, usando `yd-q4sf16` para reducir VRAM a 1.471 MB.
- Despliegue en el navegador: la variante `q8f16` o `yd-q4sf16` puede ejecutarse en wasm o WebGPU, lo que permite ofrecer traduccion fr-en en cliente sin servidor.
- Traduccion en dispositivos con NPU: las variantes `int16` e `int8` estan pensadas para aceleradores neuronales, utiles en portatiles y equipos de borde.
- Investigacion en traduccion automatica: el repositorio sirve como banco de pruebas para comparar precisiones numericas, ya que incluye metricas de fidelidad respecto a float32 y de calidad chrf sobre wmt-fr-en.
- Procesamiento por lotes de corpus: con `fp16` en GPU se alcanzan 56,8 elementos por segundo, adecuado para traducir grandes volumenes de texto en tareas de mineria de datos.

## Benchmarks y rendimiento

Calidad medida sobre el dataset wmt-fr-en con la metrica chrf (mayor es mejor) y fidelidad a float32 medida como similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = identico). Velocidad y VRAM medias sobre los datasets, medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29.

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 1.500 MB | chrf 62,65 | 56,8 items/s | 1.914 MB |
| fp8 | 554 MB | fidelidad 0,997 | no disponible | no disponible |
| int16 | 1.041 MB | fidelidad 1,000 | no disponible | no disponible |
| int8 | 1.041 MB | fidelidad 0,966 | no disponible | no disponible |
| mxfp4 | 725 MB | chrf 62,49 | no disponible | no disponible |
| q8 | 753 MB | chrf 62,61 | no disponible | no disponible |
| q8f16 | 1.006 MB | chrf 62,68 | 48,0 items/s | 1.709 MB |
| yd-q4sf16 | 524 MB | chrf 61,80 | 49,0 items/s | 1.471 MB |

No se han publicado resultados de benchmarks del modelo base frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1.914 MB con `fp16`, 1.709 MB con `q8f16` y 1.471 MB con `yd-q4sf16`, medidos en una RTX 4070 Ti.
- La variante `fp16` requiere GPU o WebGPU; `q8f16` y `yd-q4sf16` funcionan en GPU, CPU y wasm.
- Cabe en cualquier GPU de consumo con al menos 2 GB de VRAM libre, incluidas RTX 3060, RTX 4060 y RTX 4070 Ti.
- Las variantes `int16` e `int8` estan orientadas a NPU; `fp8` y `mxfp4` requieren hardware con soporte FP8 o FP4 y TensorRT.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# o transformers.js; TensorRT para las variantes fp8, int8 y mxfp4.
- Throughput medido: 56,8 elementos por segundo con `fp16` en GPU y 48,0 con `q8f16`. No se han publicado cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad fr-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-tc-big-fr-en-ONNX | no disponible | no disponible | chrf 62,65 (fp16) | cc-by-4.0 | ONNX multi-precision |
| Helsinki-NLP/opus-mt-tc-big-fr-en | no disponible | no disponible | no disponible | cc-by-4.0 | Pesos originales |
| Otros modelos OPUS-MT fr-en | no disponible | no disponible | no disponible | cc-by-4.0 | Pesos originales |

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo solo traduce de frances a ingles; no cubre otras direcciones ni otros pares de idiomas.
- No se han publicado datos sobre sesgos del modelo base ni sobre su comportamiento en dominios especializados.
- Riesgo de alucinacion y de traducciones inexactas en textos tecnicos, legales o con terminologia poco frecuente, comun en modelos de traduccion neuronal.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base Helsinki-NLP/opus-mt-tc-big-fr-en.
- Las variantes de baja precision (`yd-q4sf16`) pierden calidad respecto a float32: chrf 61,80 frente a 62,65 con `fp16`.
- No se publican los grafos float32 de referencia, por lo que no es posible reproducir las mediciones de fidelidad.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y el autor no es el desarrollador original del modelo.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de cargas con textos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-fr-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fr-en
