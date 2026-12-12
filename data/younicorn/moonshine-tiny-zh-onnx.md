# Younicorn/moonshine-tiny-zh-ONNX

## Resumen

Moonshine-tiny-zh-ONNX es una conversión a formato ONNX del modelo de reconocimiento automatico del habla (ASR) UsefulSensors/moonshine-tiny-zh, una variante en chino de la familia Moonshine desarrollada originalmente por Moonshine AI. El repositorio lo publica el usuario Younicorn y su proposito es ofrecer los grafos ONNX del modelo base en multiples precisiones de cuantizacion, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente sin necesidad de convertir los pesos.

La relevancia de esta ficha esta en el empaquetado: reune en un unico repositorio todas las precisiones disponibles (fp16, int16, q4, q4f16, q8, q8f16 y cinco variantes propietarias "Youni Dynamic"), con tamanos que van de los 26 MB a los 62 MB. Esto lo hace adecuado para despliegues en el borde (edge), navegador o dispositivos con recursos limitados, donde un modelo ASR compacto y cuantizado es mas util que un modelo grande en precision completa.

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada, mas alla de que pertenece a la familia Moonshine (orientada a transcripcion de voz) y que esta especializado en chino. El repositorio ocupa 0,5 GB e incluye los pesos externos en ficheros `*.onnx_data` junto a cada grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Moonshine, orientado a ASR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4, q4f16, q8, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | chino (variante zh del modelo base) |
| Licencia | other (licencia del modelo base UsefulSensors/moonshine-tiny-zh) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada. El modelo pertenece a la familia Moonshine, orientada a reconocimiento automatico del habla, y esta especializado en chino. La unica informacion tecnica disponible en la model card se refiere al proceso de conversion y cuantizacion a ONNX, no al entrenamiento original.

El trabajo de este repositorio consiste en la exportacion del modelo base a grafos ONNX y su cuantizacion en varias precisiones. Las variantes "Youni Dynamic" (`yd-*`) aplican una cuantizacion dinamica con un numero medio de bits variable: 4,5 bits (yd-q4sf16), 4,85 bits (yd-q4mf16), 5,3 bits (yd-q4xf16), 8,4 bits (yd-q8mf16) y 9,0 bits (yd-q8xf16). Las variantes que perdieron calidad fueron descartadas y no se listan. Los grafos en float32 son la referencia a partir de la cual se construyen las demas precisiones y no se publican.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en chino.
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js y WebGPU.
- Despliegue en GPU, CPU, NPU y wasm segun la precision elegida.
- Precisiones optimizadas para distintos entornos: fp16 e int16 para GPU/NPU, q4 y q8 para CPU, q4f16 para GPU y WebGPU, yd-* para GPU, CPU y wasm.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, tool calling ni agentes; se trata de un modelo ASR.

## Casos de uso

- Transcripcion de voz en el navegador: las variantes yd-q4sf16 (26 MB) y q4f16 (37 MB) pueden cargarse con transformers.js y ejecutarse via WebGPU o wasm, permitiendo dictado o subtitulado en cliente sin enviar audio a un servidor.
- Subtitulado automatico de video en chino: el modelo transcribe pistas de audio y puede integrarse en pipelines de postproduccion; el tamano reducido permite procesar por lotes en una sola GPU consumer.
- Asistentes de voz embebidos: la variante int16 (62 MB) esta pensada para NPU, lo que facilita su integracion en dispositivos de borde con acelerador neuronal.
- Transcripcion en servidores sin GPU: las variantes q4 y q8 (62 MB y 37 MB) corren en CPU con ONNX Runtime, adecuadas para servicios de transcripcion de bajo coste.
- Aplicaciones de accesibilidad: dictado por voz en tiempo real en aplicaciones de escritorio o moviles, usando las precisiones mas pequenas para minimizar latencia y consumo.
- Procesamiento por lotes de archivos de audio: con la variante fp16 (55 MB) en GPU se puede transcribir grandes volumenes de audio en una RTX 4070 Ti u otra GPU consumer.
- Investigacion en ASR de bajo recursos: el repositorio permite comparar la fidelidad de distintas precisiones frente a float32 (cosine similarity de 0,866 a 1,000) para estudiar el impacto de la cuantizacion.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de calidad ASR (WER) sobre datasets, sino medidas de fidelidad a float32 (similitud coseno de las salidas frente al grafo float32 en entradas reales) y tamanos de fichero. Se reproducen a continuacion:

| Precision | Tamano | Ejecuta en | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 55 MB | GPU, WebGPU | 1,000 |
| int16 | 62 MB | NPU | 1,000 |
| q4 | 62 MB | CPU | 0,957 |
| q4f16 | 37 MB | GPU, WebGPU | 0,966 |
| q8 | 37 MB | CPU | 0,866 |
| q8f16 | 50 MB | GPU, wasm | 1,000 |
| yd-q4mf16 | 27 MB | GPU, CPU, wasm | 0,987 |
| yd-q4sf16 | 26 MB | GPU, CPU, wasm | 0,983 |
| yd-q4xf16 | 29 MB | GPU, CPU, wasm | 0,991 |
| yd-q8mf16 | 42 MB | GPU, CPU, wasm | 1,000 |
| yd-q8xf16 | 45 MB | GPU, CPU, wasm | 1,000 |

Las medidas se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo para CPU. No se publican cifras de velocidad ni de VRAM en la informacion disponible.

## Requisitos de hardware

- VRAM: no se publican cifras de VRAM por precision. Dado el tamano de los grafos (26-62 MB), el modelo cabe holgadamente en cualquier GPU consumer; las medidas de referencia se tomaron en una RTX 4070 Ti de 12 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA para las variantes fp16, q4f16, q8f16 y yd-*; WebGPU para fp16, q4f16 y yd-*.
- Consumer GPU: si, el modelo es lo bastante pequeno para ejecutarse en GPUs de gama baja y en iGPU con WebGPU.
- CPU: variantes q4, q8 y yd-* disenadas para ejecucion en CPU.
- NPU: variante int16 (A16W8) pensada para aceleradores neuronales.
- Despliegue: ONNX Runtime en Python, C++, C#, transformers.js y wasm. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato o tarea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia, el propio modelo base UsefulSensors/moonshine-tiny-zh seria el punto de comparacion natural (pesos originales frente a la conversion ONNX), pero no se han publicado datos comparativos de rendimiento entre ambos en la informacion disponible.

## Limitaciones y advertencias

- Modelo especializado en ASR en chino; no es un modelo de lenguaje general y no debe usarse para generacion de texto, razonamiento o codigo.
- La licencia es "other" y remite a la licencia del modelo base UsefulSensors/moonshine-tiny-zh; es necesario revisar dicha licencia antes de cualquier uso comercial.
- Las variantes q8 (fidelidad 0,866) y q4 (0,957) presentan la mayor desviacion respecto a float32; para aplicaciones sensibles a la precision conviene usar fp16, int16, q8f16 o las variantes yd-q8* (fidelidad 1,000).
- No se publican metricas de calidad ASR (WER) ni evaluaciones sobre datasets, por lo que el rendimiento real en transcripcion no esta cuantificado en la informacion disponible.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto o idioma mas alla del ambito chino.
- El repositorio tiene un numero muy bajo de descargas (8) y ningun "like", lo que sugiere poca validacion por parte de la comunidad; conviene verificar el modelo en el caso de uso concreto antes de llevarlo a produccion.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las medidas de fidelidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-zh-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-zh
- Licencia del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-zh
