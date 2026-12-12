# Younicorn/d1-omni-600M-ONNX

## Resumen

d1-omni-600M-ONNX es una distribucion en formato ONNX del modelo LiquidAI/d1-omni-600M, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del modelo base de Liquid AI a grafos ONNX con multiples precisiones, empaquetados en un unico repositorio. El objetivo es facilitar el despliegue del modelo en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, NPUs), evitando la dependencia de frameworks especificos.

El repositorio incluye cuatro precisiones publicadas (fp16, fp8, int16 y yd-q4sf16) con pesos externos en ficheros `*.onnx_data`. Segun la model card, las variantes que perdian calidad fueron descartadas y no se listan. El modelo base es un modelo "omni" de 600 millones de parametros de Liquid AI, aunque la model card de esta conversion no detalla la arquitectura interna, el contexto ni los idiomas soportados.

La relevancia de esta publicacion es practica: ofrece una via de despliegue portable y cuantizada del modelo base, con metricas medidas sobre una RTX 4070 Ti (12 GB) para las precisiones que admiten GPU. La licencia es la LFM Open License v1.0, heredada del modelo original, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/d1-omni-600M; no detallada en la model card) |
| Parametros totales | 600M (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), yd-q4sf16 (Youni Dynamic, ~4,5 bits, computo fp16) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card de esta conversion no describe la arquitectura interna del modelo base ni los datos de entrenamiento. El unico dato estructural disponible es que se distribuye como grafos ONNX por componente, con el patron de nombres `onnx/{component}_{precision}.onnx`, lo que sugiere una separacion en varios subgrafos (por ejemplo, codificador y cabezas de tarea) en lugar de un unico grafo monolitico. Los grafos en float32 son la referencia a partir de la cual se generan las demas precisiones y no se publican.

Las precisiones publicadas incluyen: fp16 con pesos y computo en float16; fp8 con pesos y activaciones FP8 E4M3 (W8A8); int16 con activaciones int16 y pesos int8 (A16W8), orientada a NPUs; y yd-q4sf16 ("Youni Dynamic") con 4,5 bits de media y computo en float16. No se indica si el modelo base recibio RLHF, DPO u otras tecnicas de alineacion, ni el volumen de tokens de entrenamiento.

## Capacidades

- Clasificacion de texto: sentimiento (frances), prioridad y equipo de tickets (aleman e ingles), toxicidad (ingles y frances) y zero-shot (frances).
- Clasificacion de imagenes zero-shot: resultados reportados sobre CIFAR-10 y STL-10, lo que indica capacidad multimodal imagen-texto.
- Inferencia portable: los grafos se cargan directamente en cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecucion en multiples backends: GPU con CUDA, WebGPU, TensorRT (fp8) y NPU (int16).
- Generacion de texto, razonamiento, codigo o tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Idiomas: no disponible; las metricas reportadas cubren frances, aleman e ingles.

## Casos de uso

- Moderacion de contenido en produccion: la cabeza de clasificacion de toxicidad (94,00 % en ingles con fp16) permite filtrar comentarios en tiempo real; la precision yd-q4sf16 mantiene 95,33 % en ingles con menor huella de VRAM (2.585 MB).
- Enrutado de tickets de soporte: las cabezas de prioridad y equipo (aleman e ingles) permiten clasificar incidencias entrantes y asignarlas automaticamente; el modelo cabe en GPU de consumo y en CPU con yd-q4sf16.
- Analisis de sentimiento multilingue: la cabeza de sentimiento en frances (65,33 % con fp16) sirve para monitorizar opiniones de clientes en pipelines de analitica.
- Clasificacion zero-shot de documentos: la cabeza zeroshot-fr permite etiquetar textos sin entrenamiento especifico, util para prototipado rapido de taxonomias.
- Etiquetado de imagenes sin entrenamiento: los resultados en CIFAR-10 (82,00 % top-1) y STL-10 (95,20 % top-1) habilitan busqueda y organizacion de catalogos visuales con zero-shot.
- Despliegue en navegador o edge: la precision fp16 funciona en WebGPU y yd-q4sf16 en wasm, lo que permite ejecutar el modelo en clientes web o dispositivos sin GPU dedicada.
- Integracion en aplicaciones .NET o C++: al ser ONNX puro, se puede incrustar en servicios C# o C++ sin dependencias de Python, adecuado para entornos empresariales.

## Benchmarks y rendimiento

Metricas reportadas en la model card, medidas sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo que la precision sea solo CPU. La calidad es la metrica propia de cada tarea (menor es mejor para WER y MASE; mayor es mejor para el resto) o la fidelidad al float32 (similitud coseno, 1 = identico).

| Precision | Tamano | Calidad destacada | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 1.712 MB | toxicidad-en 94,00 %; toxicidad-fr 74,67 %; stl10 top-1 95,20 %; cifar10 top-1 82,00 %; sentimiento-fr 65,33 % | 366,2 items/s | 3.193 MB |
| fp8 | 779 MB | fidelidad a float32 1.000 | no disponible | no disponible |
| int16 | 1.264 MB | toxicidad-en 94,33 %; toxicidad-fr 75,00 %; stl10 top-1 95,20 %; cifar10 top-1 82,00 % | no disponible | no disponible |
| yd-q4sf16 | 720 MB | toxicidad-en 95,33 %; toxicidad-fr 78,00 %; stl10 top-1 95,20 %; cifar10 top-1 82,00 %; sentimiento-fr 61,67 % | 398,2 items/s | 2.585 MB |

No se han publicado resultados de benchmarks de generacion de texto (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM medida en RTX 4070 Ti: 3.193 MB con fp16 y 2.585 MB con yd-q4sf16.
- Cabe en GPU de consumo: cualquier GPU con al menos 4 GB de VRAM puede ejecutar fp16; yd-q4sf16 reduce el requisito por debajo de 3 GB.
- GPU recomendadas: RTX 4070 Ti o superior para fp16 con CUDA; fp8 requiere hardware con soporte FP8 (TensorRT); int16 esta pensada para NPUs.
- Backends de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), CUDA, WebGPU, TensorRT y NPU.
- Throughput medido: 366,2 items/s con fp16 y 398,2 items/s con yd-q4sf16 en la configuracion de prueba.
- Ejecucion en CPU y wasm disponible con yd-q4sf16; no se publican cifras de latencia ni throughput en CPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria ni del modelo base sin cuantizar mas alla de su identificador.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- Las metricas de calidad son especificas de tareas de clasificacion y zero-shot sobre datasets concretos; no hay evidencia publicada sobre generacion de texto abierto.
- La precision yd-q4sf16 pierde calidad frente a fp16 en algunas tareas (sentimiento-fr baja de 65,33 % a 61,67 %; prioridad de tickets en aleman baja de 42,00 % a 39,00 %), aunque mejora en toxicidad.
- Las variantes con perdida de calidad fueron eliminadas del repositorio, por lo que no se puede evaluar su comportamiento.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las conversiones.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; debe revisarse antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- La fecha de creacion indicada (2026-12-12) es futura respecto al momento habitual de publicacion; conviene verificar la integridad del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/d1-omni-600M-ONNX
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/d1-omni-600M
