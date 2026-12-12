# Younicorn/ast-finetuned-audioset-10-10-0.4593-ONNX

## Resumen

Este repositorio contiene graficos ONNX del modelo Audio Spectrogram Transformer (AST) afinado sobre AudioSet, distribuidos por el usuario Younicorn a partir del modelo base de onnx-community. No es un modelo nuevo: es una reempaquetado multprecision del checkpoint `ast-finetuned-audioset-10-10-0.4593` (el AST original de MIT, afinado para clasificacion de eventos sonoros en las 527 clases de AudioSet). El repositorio agrupa en un solo lugar todas las precisiones disponibles, con los pesos externos al lado de cada grafo (`*.onnx_data`).

El modelo resuelve clasificacion de audio (audio tagging): recibe un espectrograma log-mel y devuelve probabilidades sobre las clases de AudioSet. La arquitectura es un transformer puro sobre parches de espectrograma, con unos 87 millones de parametros en su variante base, sin decoder generativo. Su relevancia practica esta en el despliegue: al ofrecer variantes desde fp16 hasta cuantizaciones de ~4,85 bits, permite ejecutar el mismo modelo en GPU, CPU, NPU o WebGPU sin cambiar de codigo, simplemente seleccionando el grafo.

El repositorio tiene un tamano de 0,6 GB, cero descargas y cero likes en el momento de la consulta, y se creo el 12 de diciembre de 2026. La licencia se declara como "other" con nombre `base-model-licence`, remitiendo a la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (transformer sobre parches de espectrograma log-mel) |
| Parametros totales | no disponible (el modelo base AST es de ~87 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de duracion fija, tipicamente ventanas de ~10 s en AST; no confirmado aqui) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), q8f16 (pesos 8 bits, computo fp16), yd-q4mf16 (Youni Dynamic, 4,85 bits de media) |
| Idiomas soportados | no disponible (tarea de audio, no de texto) |
| Licencia | other, `base-model-licence` (remite a la licencia del modelo base) |
| Formato de pesos | ONNX con pesos externos (`onnx/{componente}_{precision}.onnx` + `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un Audio Spectrogram Transformer: divide el espectrograma log-mel de la senal de audio en parches solapados, los proyecta a embeddings y los procesa con un encoder transformer estandar con atencion global. La cabeza de clasificacion produce logits sobre las clases de AudioSet. El checkpoint original fue preentrenado con supervision en ImageNet y AudioSet y afinado despues sobre AudioSet (el sufijo `10-10-0.4593` corresponde a la configuracion de mezcla y al mAP de validacion del checkpoint original, no a datos de este repositorio).

Este repositorio no aporta entrenamiento nuevo: es una conversion y cuantizacion del checkpoint de onnx-community. Los graficos float32 de referencia no se publican; el resto de precisiones se construyen a partir de ellos. La model card indica que las variantes que perdian calidad fueron eliminadas y no se listan. No se detalla en la informacion disponible la composicion exacta del dataset de afinado, el numero de tokens ni si hubo etapas de RLHF o DPO (no aplicables a una tarea de clasificacion).

## Capacidades

- Clasificacion de eventos sonoros sobre las clases de AudioSet (527 categorias en el modelo original).
- Etiquetado multi-clase de audio: puede asignar varias etiquetas simultaneas a un mismo clip.
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en GPU (CUDA, TensorRT), CPU, NPU y WebGPU/wasm segun la precision elegida.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, audio generativo ni transcripcion.

## Casos de uso

- Monitorizacion acustica urbana: clasificar flujos continuos de audio de sensores para detectar sirenas, obras, trafico o gritos, usando la variante q8 en CPU para despliegues de bajo coste en campo.
- Moderacion de contenido en plataformas de audio: detectar musica, voz, ruido o contenido potencialmente problematico en clips subidos por usuarios, ejecutando fp16 en GPU para throughput alto (105,5 items/s medidos en una RTX 4070 Ti).
- Etiquetado automatico de archivos de audio en bibliotecas y archivos sonoros: generar metadatos de eventos para catalogos grandes, aprovechando la salida multi-etiqueta del modelo.
- Deteccion de eventos en dispositivos edge: la variante yd-q4mf16 (60 MB, 323 MB de VRAM) cabe en GPUs de consumo y en entornos wasm, lo que permite clasificacion local en navegador o en hardware embebido con NPU (int16).
- Analisis de calidad ambiental o industrial: identificar patrones de maquinaria, alarmas o anomalias acusticas en plantas, con la variante fp8 sobre CUDA/TensorRT cuando se dispone de hardware FP8.
- Investigacion en audio y benchmarking: usar las distintas precisiones como referencia para estudiar el impacto de la cuantizacion en la precision de clasificacion (por ejemplo, la caida de top-1 en ESC-50 de 58,67 % en fp16 a 58,00 % en yd-q4mf16).
- Preprocesado en pipelines multimodales: servir como extractor de etiquetas de audio antes de un LLM o un sistema de busqueda, integrándose via ONNX Runtime en servicios existentes.

## Benchmarks y rendimiento

La model card proporciona la metrica de la propia tarea sobre ESC-50 (top-1, mayor es mejor) y datos de velocidad y VRAM medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo CPU.

| Precision | Tamano | Ejecuta en | Calidad (ESC-50 top-1) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 173 MB | GPU, WebGPU | 58,67 % | 105,5 items/s | 505 MB |
| fp8 | 88 MB | CUDA, TensorRT | 57,67 % | no disponible | no disponible |
| int16 | 91 MB | NPU | 58,67 % | no disponible | no disponible |
| q8 | 90 MB | CPU | 58,67 % | no disponible | no disponible |
| q8f16 | 94 MB | GPU, wasm | 58,67 % | 106,2 items/s | 395 MB |
| yd-q4mf16 | 60 MB | GPU, CPU, wasm | 58,00 % | 102,3 items/s | 323 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto en la informacion disponible, por tratarse de un modelo de clasificacion de audio.

## Requisitos de hardware

- VRAM estimada: 505 MB en fp16, 395 MB en q8f16 y 323 MB en yd-q4mf16, medidas en una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre para las variantes ligeras; para fp8 se requiere hardware con soporte FP8 (TensorRT/CUDA modernos).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer actual, dado el reducido consumo de memoria.
- CPU: la variante q8 esta pensada para CPU; yd-q4mf16 tambien puede ejecutarse en CPU y wasm.
- NPU: la variante int16 esta orientada a NPU.
- Navegador: fp16 y q8f16 soportan WebGPU; yd-q4mf16 soporta wasm (WebGPU cuando no hay MatMul a 8 bits).
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; TensorRT para fp8.
- Latencia y throughput: 102,3-106,2 items/s en las variantes medidas sobre RTX 4070 Ti; no hay datos de latencia por item ni de throughput en CPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (AST AudioSet ONNX) | no disponible | audio de duracion fija | ESC-50 top-1 58,67 % (fp16) | other (base-model-licence) | ONNX en HF |
| onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX (base) | no disponible | audio de duracion fija | no disponible en la informacion | ver modelo base | ONNX en HF |
| Otras alternativas de audio tagging | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo hereda los sesgos de AudioSet, un dataset con desequilibrios de clase y sesgos geograficos y culturales en la grabacion de eventos sonoros.
- Riesgo de error en clases poco representadas: la precision por clase puede variar mucho; el top-1 global de ESC-50 no garantiza buen rendimiento en categorias raras.
- Limitaciones de contexto: la entrada es audio de duracion fija; clips mas largos requieren segmentacion y agregacion manual.
- Limitaciones de idioma: no aplica, pero el modelo no transcribe ni comprende habla; solo clasifica eventos acusticos.
- Restricciones de licencia: la licencia es "other" con nombre `base-model-licence` y remite a la licencia del modelo base; es imprescindible revisar esa licencia antes de cualquier uso comercial.
- Caveat de produccion: los graficos float32 de referencia no se publican, lo que dificulta la reproducibilidad exacta de las cuantizaciones; las variantes que perdian calidad fueron eliminadas sin documentar los criterios.
- Caveat de cuantizacion: fp8 e int16 no tienen medidas de velocidad ni VRAM en la model card, por lo que su rendimiento real en produccion no esta verificado.
- Repositorio con cero descargas y cero likes: sin evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/ast-finetuned-audioset-10-10-0.4593-ONNX
- Modelo base: https://huggingface.co/onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX
- Licencia del modelo base: https://huggingface.co/onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX
