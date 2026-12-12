# Younicorn/d1-3B-ONNX

## Resumen

d1-3B-ONNX es una distribucion en formato ONNX del modelo LiquidAI/d1-3B, desarrollado por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del modelo base de Liquid AI a grafos ONNX con multiples precisiones (fp16, fp8, q4, q4f16, q8f16 y mxfp4), empaquetados en un unico repositorio de 19,5 GB. El objetivo es permitir la carga directa de los grafos en cualquier programa que utilice ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, TensorRT, etc.), sin necesidad de conversion previa.

El modelo base, LiquidAI/d1-3B, pertenece a la familia d1 de Liquid AI y cuenta con aproximadamente 3.000 millones de parametros. La model card del repositorio ONNX no detalla la arquitectura interna del modelo base, aunque la familia d1 de Liquid AI se asocia a arquitecturas hibridas con capas de estado recurrente (no confirmado en la informacion proporcionada). La ficha se centra en lo que el autor documenta: las precisiones disponibles, sus metricas de calidad, velocidad y consumo de VRAM medidas sobre una NVIDIA RTX 4070 Ti.

La relevancia de esta publicacion es practica: ofrece al ecosistema ONNX una via de despliegue del modelo con seis niveles de cuantizacion y datos medidos de rendimiento, lo que facilita integrar el modelo en entornos donde el stack de PyTorch no es viable (aplicaciones de escritorio, navegador, edge, TensorRT). El repositorio tiene un uso muy bajo (2 descargas, 0 likes) en el momento de la consulta, lo que conviene tener en cuenta al evaluar su madurez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/d1-3B; grafos ONNX) |
| Parametros totales | no disponible (el modelo base se denomina d1-3B, ~3B por nomenclatura) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8 E4M3), q4 (pesos 4 bits, computo fp32), q4f16 (pesos 4 bits, computo fp16), q8f16 (pesos 8 bits, computo fp16), mxfp4 (bloques de 32, 4 bits float) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | ONNX (grafos `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura del modelo base LiquidAI/d1-3B ni su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO u otras tecnicas). Lo que si documenta el autor es la construccion de los grafos ONNX: los grafos float32 sirven de referencia y no se publican; a partir de ellos se generan las variantes fp16, fp8, q4, q4f16, q8f16 y mxfp4. Las variantes que perdian calidad fueron descartadas y no se listan en el repositorio.

Cada precision se organiza como `onnx/{component}_{precision}.onnx` con los pesos externos almacenados en ficheros `*.onnx_data` adyacentes. La model card indica que los grafos son cargables directamente por cualquier programa de ONNX Runtime y que las mediciones de calidad, velocidad y VRAM se realizaron sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y backend CUDA, salvo en las precisiones exclusivas de CPU.

## Capacidades

- Inferencia en formato ONNX: los grafos se cargan directamente en ONNX Runtime desde Python, C++, C#, transformers.js y otros entornos compatibles.
- Despliegue multiplataforma: variantes para GPU (fp16, q4f16, q8f16), WebGPU (fp16, q4f16), CPU (q4), wasm (q8f16), CUDA/TensorRT (fp8) y TensorRT con GPUs FP4 (mxfp4).
- Tareas evaluadas en la model card: clasificacion de sentimiento (fr), clasificacion de prioridad y equipo de tickets (de, en), clasificacion de toxicidad (en, fr), clasificacion zero-shot (fr) y zero-shot de imagenes (CIFAR-10, STL-10).
- Capacidades de generacion de texto, razonamiento, codigo, tool calling o agentes: no documentadas en la informacion proporcionada para esta distribucion ONNX.
- Capacidades multilingues: no documentadas; las evaluaciones incluyen datos en frances, aleman e ingles, pero no se especifica el conjunto de idiomas soportados.

## Casos de uso

- Despliegue en aplicaciones de escritorio con ONNX Runtime: integracion del grafo q4 (2.712 MB, CPU) en herramientas nativas en C++ o C# sin dependencia de PyTorch, adecuado para entornos ofimaticos o de analisis local.
- Clasificacion de toxicidad en produccion: la variante q4 alcanza un 98,33 % en toxicidad en ingles y un 89,67 % en frances, lo que permite filtrar contenido en pipelines de moderacion con un consumo de VRAM reducido.
- Enrutado de tickets de soporte: las variantes fp16 y q8f16 ofrecen clasificacion de prioridad y de equipo (de/en) con puntuaciones en torno al 31-47 %, utiles como primera capa de triaje combinada con reglas o un modelo mayor.
- Analisis de sentimiento multilingue en el navegador: la variante q4f16 (2.284 MB, WebGPU) permite ejecutar clasificacion de sentimiento en frances directamente en el cliente, sin enviar datos a un servidor.
- Clasificacion zero-shot de imagenes en edge: las variantes fp16 y q4 mantienen un top-1 del 98-99 % en CIFAR-10 y STL-10, lo que habilita filtrado o etiquetado visual en dispositivos con recursos limitados.
- Prototipado rapido con transformers.js: el grafo q8f16 (wasm) permite probar el modelo en entornos JavaScript sin infraestructura GPU, util para demos y validacion de concepto.
- Despliegue de baja latencia con TensorRT: la variante fp8 (3.400 MB) esta pensada para CUDA y TensorRT, y mxfp4 (424 MB) para GPUs con soporte FP4, orientadas a maximizar throughput en servidores.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de tarea por precision, no benchmarks estandar de LLM (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Precision | Tamano | Calidad (seleccion) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 6.772 MB | sentiment-fr 73,67 %; toxicity-en 97,67 %; toxicity-fr 89,00 %; zeroshot-fr 78,00 %; CIFAR-10 top1 98,40 %; STL-10 top1 99,00 % | 105,7 items/s | 8.152 MB |
| fp8 | 3.400 MB | sentiment-fr 73,33 %; toxicity-en 97,67 %; toxicity-fr 89,00 %; zeroshot-fr 77,67 %; CIFAR-10 top1 98,80 %; STL-10 top1 99,00 % | no disponible | no disponible |
| q4 | 2.712 MB | sentiment-fr 74,33 %; toxicity-en 98,33 %; toxicity-fr 89,67 %; zeroshot-fr 78,33 %; CIFAR-10 top1 98,00 %; STL-10 top1 99,00 % | no disponible (CPU) | no disponible |
| q4f16 | 2.284 MB | sentiment-fr 74,33 %; toxicity-en 97,67 %; toxicity-fr 90,00 %; zeroshot-fr 76,00 %; CIFAR-10 top1 98,00 %; STL-10 top1 99,00 % | 96,2 items/s | 4.329 MB |
| q8f16 | 3.845 MB | sentiment-fr 74,00 %; toxicity-en 97,67 %; toxicity-fr 89,33 %; zeroshot-fr 78,00 %; CIFAR-10 top1 98,20 %; STL-10 top1 99,00 % | 88,8 items/s | 4.539 MB |
| mxfp4 | 424 MB | fidelidad a float32: similitud coseno 0,985 | no disponible | no disponible |

Las metricas de clasificacion de tickets (prioridad y equipo, de/en) oscilan entre el 31 % y el 47,33 % segun precision y tarea; se omiten aqui por espacio pero estan completas en la model card. No se han publicado resultados de benchmarks estandar de LLM en la informacion disponible.

## Requisitos de hardware

- VRAM medida por el autor en una RTX 4070 Ti (12 GB): fp16 8.152 MB, q4f16 4.329 MB, q8f16 4.539 MB. Para fp8, q4 y mxfp4 no se publican cifras de VRAM.
- GPU recomendadas segun la model card: fp16 y q4f16 en GPU y WebGPU; fp8 en CUDA y TensorRT; mxfp4 en GPUs con soporte FP4 y compiladores; q8f16 en GPU y wasm; q4 en CPU.
- Cabe en GPU de consumo: si, las variantes q4f16 y q8f16 (en torno a 4,3-4,5 GB de VRAM) caben en tarjetas de 8 GB o superiores; fp16 requiere unos 8,2 GB, ajustado para GPUs de 8 GB y holgado en 12 GB o mas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, wasm), WebGPU, TensorRT y transformers.js.
- Latencia y throughput medidos: 105,7 items/s (fp16), 96,2 items/s (q4f16) y 88,8 items/s (q8f16) en la RTX 4070 Ti. No se publican cifras para el resto de precisiones.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (distribuciones ONNX del mismo modelo base o alternativas de ~3B con soporte ONNX documentado). Por tanto, la comparativa se marca como no disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| d1-3B-ONNX (este) | no disponible (~3B por nomenclatura) | no disponible | LFM Open License v1.0 | ONNX (6 precisiones) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser una conversion, hereda los del modelo LiquidAI/d1-3B, no evaluados aqui.
- Riesgo de alucinacion: no evaluado en la informacion disponible; las metricas publicadas son de clasificacion, no de generacion abierta.
- Las puntuaciones de clasificacion de tickets (prioridad y equipo) son bajas (31-47 %), lo que limita su uso directo en produccion para esas tareas sin capas adicionales.
- No se especifican los idiomas soportados; las evaluaciones cubren frances, aleman e ingles, pero no se garantiza cobertura mas alla.
- Licencia LFM Open License v1.0: conviene revisar sus terminos antes de uso comercial, ya que es una licencia propia de Liquid AI y no una licencia permisiva estandar.
- El repositorio tiene un uso muy bajo (2 descargas, 0 likes) y fue publicado en diciembre de 2026; no hay evidencia de mantenimiento ni validacion por terceros.
- El repositorio pesa 19,5 GB por incluir todas las precisiones; la descarga selectiva de una sola variante es recomendable para evitar transferencias innecesarias.
- Los grafos float32 de referencia no se publican, por lo que la trazabilidad de la conversion no es verificable de forma independiente.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/d1-3B-ONNX
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/d1-3B
- ONNX Runtime: no disponible en la informacion proporcionada
- Paper, blog o demo del modelo base: no disponible en la informacion proporcionada
