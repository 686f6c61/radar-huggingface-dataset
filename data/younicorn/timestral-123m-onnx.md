# Younicorn/timestral-123m-ONNX

## Resumen

Timestral-123M-ONNX es la version en formato ONNX del modelo base mistralai/Timestral-123M, publicada por el usuario Younicorn. Se trata de una conversion de pesos a grafos ONNX con cuantizacion, pensada para su ejecucion mediante ONNX Runtime en distintos lenguajes (Python, C++, C#, transformers.js). El repositorio empaqueta varias precisiones en un mismo espacio bajo el patron `onnx/{component}_{precision}.onnx`, con los pesos externos en ficheros `*.onnx_data`.

El modelo base, Timestral-123M, procede de Mistral AI y, segun las metricas de la model card, esta orientado a tareas de prediccion de series temporales (forecasting), no a generacion de texto general. Las medidas reportadas se refieren a MASE sobre los conjuntos M4-hourly y Tourism-monthly, lo que confirma ese enfoque. El modelo tiene 123 millones de parametros y se distribuye bajo licencia mistral-modified-mit.

La relevancia de esta publicacion es practica: ofrece grafos ONNX listos para inferencia con cuantizacion de 8 bits y una variante propia denominada Youni Dynamic, con metricas de velocidad y VRAM medidas sobre una RTX 4070 Ti. El repositorio ocupa 0,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Timestral-123M de Mistral AI; orientado a series temporales) |
| Parametros totales | 123 millones (segun nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, q8bf16, yd-q8mbf16 (Youni Dynamic, 8,4 bits de media) |
| Idiomas soportados | no disponible |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Timestral-123M en la documentacion proporcionada. El nombre y las metricas de evaluacion (MASE sobre M4-hourly y Tourism-monthly) indican que el modelo esta especializado en prediccion de series temporales. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica de esta publicacion es la conversion a ONNX con multiples precisiones y el esquema de cuantizacion propio "Youni Dynamic", que logra 8,4 bits de media manteniendo la calidad del grafo en bfloat16. La model card indica que las variantes que perdian calidad fueron eliminadas y que los grafos en float32, usados como referencia, no se publican.

## Capacidades

- Prediccion de series temporales (forecasting), segun las metricas MASE reportadas sobre M4-hourly y Tourism-monthly.
- Inferencia mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecucion en CUDA (precisions bf16, q8bf16, yd-q8mbf16).
- Soporte de cuantizacion de 8 bits con computo en bfloat16.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Prediccion de demanda horaria: el modelo puede generar forecasts sobre series con patrones horarios, con un MASE de 0,67 en M4-hourly en la precision bf16, adecuado para planificacion de capacidad.
- Prevision de demanda turistica mensual: con MASE de 1,33 en Tourism-monthly, sirve para estimar flujos de visitantes y ajustar recursos estacionales.
- Integracion en aplicaciones .NET o C++: al distribuirse como grafos ONNX, se puede cargar directamente desde C# o C++ sin dependencias de Python.
- Despliegue en navegador o edge con transformers.js: los grafos ONNX permiten ejecutar el modelo en entornos JavaScript.
- Servicios de forecasting de baja latencia: la variante yd-q8mbf16 alcanza 520,0 items/s con 443 MB de VRAM en una RTX 4070 Ti, apta para procesar lotes de series en tiempo casi real.
- Prototipado en GPU de consumo: las tres precisiones caben en 12 GB de VRAM (625 MB, 455 MB y 443 MB respectivamente), lo que permite desplegar en estaciones de trabajo con GPUs consumer.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| bf16 | 246 MB | M4-hourly MASE 0,67; Tourism-monthly MASE 1,33 | 321,3 items/s | 625 MB |
| q8bf16 | 131 MB | M4-hourly MASE 0,68; Tourism-monthly MASE 1,33 | 453,1 items/s | 455 MB |
| yd-q8mbf16 | 137 MB | M4-hourly MASE 0,67; Tourism-monthly MASE 1,33 | 520,0 items/s | 443 MB |

Medidas sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 en CUDA. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 625 MB (bf16), 455 MB (q8bf16) y 443 MB (yd-q8mbf16) en inferencia CUDA.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; las medidas se tomaron en una RTX 4070 Ti.
- Cabe en GPU de consumo: si, con margen amplio; el consumo maximo medido es de 625 MB.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 321,3 items/s (bf16), 453,1 items/s (q8bf16) y 520,0 items/s (yd-q8mbf16) en la RTX 4070 Ti. No se reportan cifras para mxfp4, fp8 ni int16 por falta de hardware adecuado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni riesgos de alucinacion; al tratarse de un modelo de forecasting, el riesgo principal es el error de prediccion, reflejado en los valores de MASE.
- No se especifican idiomas soportados ni longitud de contexto.
- El modelo esta especializado en series temporales; no debe asumirse capacidad de generacion de texto o codigo.
- La licencia mistral-modified-mit puede imponer restricciones al uso comercial; conviene revisar los terminos del modelo base antes de desplegarlo en produccion.
- Los grafos en float32 de referencia no se publican, lo que limita la verificacion independiente de la fidelidad de las cuantizaciones.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso o validacion por parte de la comunidad.
- Las cifras de velocidad y VRAM corresponden a un unico hardware (RTX 4070 Ti) y pueden variar en otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/timestral-123m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-123M
- Licencia: https://huggingface.co/mistralai/Timestral-123M
