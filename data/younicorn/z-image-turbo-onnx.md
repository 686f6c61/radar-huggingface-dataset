# Younicorn/z-image-turbo-ONNX

## Resumen

Z-Image-Turbo-ONNX es la conversion a ONNX del modelo de difusion Z-Image-Turbo, publicada por el usuario Younicorn a partir del repositorio base `cretz/Z-Image-Turbo-ONNX-sharded`. No es un modelo nuevo: es un empaquetado que reune en un unico repositorio los grafos ONNX en varias precisiones (`fp16` y `q4f16`) con sus pesos externos, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente. El modelo base emplea arquitectura S3-DiT (Diffusion Transformer, segun los tags de la model card) y tareas de generacion texto-a-imagen.

Su relevancia esta en el objetivo de despliegue en el borde: la variante cuantizada `q4f16` ocupa 6.338 MB, requiere GPU y solo 8.275 MB de memoria del proceso en carga ligera, lo que permite inferencia WebGPU en navegador o en movil. Con 129 descargas y 1 like en el momento de la consulta, es un artefacto de nicho tecnico orientado a quien necesita ejecutar generacion de imagenes fuera de un entorno de servidor con CUDA. La licencia Apache-2.0 heredada del modelo base permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | S3-DiT (Diffusion Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (generacion de imagen a partir de prompt) |
| Tipos de cuantizacion | fp16 (pesos y computo float16), q4f16 (pesos de 4 bits, computo float16), float32 (grafo de referencia no publicado) |
| Idiomas soportados | no disponible (prompts en ingles en las pruebas de calidad de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos `*.onnx_data`, nombrado `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base es Z-Image-Turbo, un modelo de difusion con arquitectura S3-DiT segun los tags de la model card; esta publicacion no aporta detalles adicionales sobre numero de capas, dimensiones, datos de entrenamiento, tokens vistos ni sobre si se empleo RLHF, DPO u otra optimizacion de alineamiento. La model card solo documenta el proceso de conversion: se parte de los grafos float32 no publicados y se derivan las precisiones `fp16` (pesos y computo en float16) y `q4f16` (pesos de 4 bits con computo en float16), descartando las variantes que perdian calidad o que no aportaban ninguna ventaja.

La particularidad tecnica documentada es la fidelidad de la cuantizacion: la model card reporta una similitud coseno frente al grafo float32 de 1,0 como valor identico y una puntuacion de calidad de 80,07 en `fp16` frente a 79,57 en `q4f16` (prompts en ingles, agreement), es decir, una perdida de calidad de 0,5 puntos con una reduccion de tamano de 20.264 MB a 6.338 MB. La medicion se hizo con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline `text-to-image`).
- Ejecucion fuera de servidor: soporte para WebGPU en navegador y movil, segun los tags del repositorio.
- Compatibilidad multiplataforma via ONNX Runtime en Python, C++, C# y transformers.js.
- Variante cuantizada `q4f16` pensada para entornos con restricciones de memoria y nunca ejecutada en CPU (solo GPU).
- Variante `fp16` ejecutable tanto en GPU como en CPU.
- No se documentan capacidades de razonamiento, codigo, tool calling, agentes ni vision de entrada.
- Idioma de prompt: las pruebas de calidad se realizaron con prompts en ingles; no se especifican otros idiomas.

## Casos de uso

- Generacion de imagenes en navegador: los grafos `q4f16` se cargan con ONNX Runtime Web y WebGPU, permitiendo generar imagenes localmente en el cliente sin enviar los prompts a un servidor, con 6.338 MB de pesos descargados.
- Aplicaciones moviles offline: el tamano de 6.338 MB de `q4f16` y los 8.275 MB de memoria del proceso hacen viable la integracion en apps moviles con GPU, ofreciendo generacion de imagenes sin conexion.
- Prototipado rapido en transforms.js: desarrolladores web pueden evaluar el modelo directamente en un pipeline de JavaScript usando el formato ONNX sin levantar un backend en Python.
- Despliegue con ONNX Runtime en Python: integracion directa en servicios existentes que ya usan ONNX Runtime, sin necesidad de instalar PyTorch ni dependencias de difusion adicionales.
- Generacion de imagenes en GPUs de consumo: `fp16` cabe en 20.264 MB y se midio sobre una RTX 4070 Ti de 12 GB (la memoria total por componente sera menor que la suma del repositorio), permitiendo ejecucion en hardware consumer.
- Rendimiento en un servidor sin GPU: la variante `fp16` corre en CPU aunque con un rendimiento muy bajo de 0,00053 imagenes/s, por lo que solo es util para pruebas o procesamiento batch no interactivo.
- Investigacion de cuantizacion en modelos de difusion: las metricas de fidelidad y calidad documentadas entre `fp16` y `q4f16` sirven como referencia reproducible para evaluar la perdida de calidad de la cuantizacion a 4 bits en arquitecturas DiT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye, sin embargo, metricas internas de calidad y fidelidad medidas sobre prompts en ingles:

| Precision | Tamano | Ejecucion | Calidad (agreement con prompts en ingles) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 20.264 MB | GPU, CPU | 80,07 | 0,00053 imagenes/s (CPU) | no disponible |
| q4f16 | 6.338 MB | GPU | 79,57 | 0,24 imagenes/s | 8.275 MB |

Las celdas vacias de velocidad y memoria corresponden a condiciones no medidas en la precision indicada, tal como se aclara en la model card.

## Requisitos de hardware

- GPU: el modelo se ejecuta en GPU tanto en `fp16` como en `q4f16`; `q4f16` no se ejecuto en CPU.
- Memoria de pesos: 20.264 MB en `fp16` y 6.338 MB en `q4f16`.
- Memoria del proceso en carga ligera: 8.275 MB con `q4f16` (medido en ONNX Runtime 1.29).
- GPU empleada en las mediciones: NVIDIA RTX 4070 Ti de 12 GB con CUDA.
- CPU empleada: Intel i7-8700K.
- Cabe en GPU de consumo: la RTX 4070 Ti de 12 GB se uso como plataforma de medida para ambas precisiones.
- Opciones de despliegue: ONNX Runtime en Python, C++ y C#; transformers.js en navegador con WebGPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato).
- Rendimiento medido: 0,24 imagenes/s en GPU con `q4f16` y 0,00053 imagenes/s en CPU con `fp16`.
- Runtime de referencia: ONNX Runtime 1.29.
- Carga por programa: la model card indica que el tamano es lo que carga un programa (un decoder fusionado o su par dividido, no ambos), por lo que la suma del repositorio de 37,8 GB no equivale a la memoria en ejecucion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada del detalle tecnico de modelos comparables (numero de parametros, contexto, rendimiento) de Z-Image-Turbo ni de otras distribuciones ONNX del mismo modelo; los datos disponibles solo permiten comparar entre las propias variantes de precision.

| Variante | Tamano | Dispositivo | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 20.264 MB | GPU y CPU | 80,07 | 0,00053 imagenes/s (CPU) | no disponible |
| q4f16 | 6.338 MB | GPU | 79,57 | 0,24 imagenes/s | 8.275 MB |
| float32 | no publicado | no disponible | referencia (fidelidad 1,0) | no disponible | no disponible |

Comparativa con alternativas externas: no disponible.

## Limitaciones y advertencias

- `q4f16` no incluye los componentes `scheduler_step` ni `vae_pre_process`; hay que tomarlos del grafo `fp16`, lo que complica el despliegue si se busca una unica precision.
- La variante `q4f16` solo se ha validado en GPU: no se ejecuto en CPU y su velocidad y memoria en CPU no existen.
- El rendimiento en CPU con `fp16` es de 0,00053 imagenes/s, inviable para uso interactivo.
- La calidad de 79,57 de `q4f16` frente a 80,07 de `fp16` implica una perdida medible; en prompts con requisitos de fidelidad fino puede ser preferible `fp16`.
- Los grafos float32 de referencia no estan publicados, por lo que no se puede reproducir la medicion de fidelidad a partir del repositorio.
- La model card no documenta sesgos, riesgo de alucinacion ni idiomas soportados; las evaluaciones de calidad se hicieron solo con prompts en ingles.
- El repositorio ocupa 37,8 GB aunque el modelo cargado en un programa sea mucho menor; el espacio en disco necesario es notable.
- Licencia Apache-2.0 permitida para uso comercial, con las obligaciones de attribution y avisos habituales de dicha licencia.
- El modelo es una conversion de terceros de un artefacto de terceros: no hay informacion sobre quien entrena el modelo base, datos de entrenamiento ni garantias de mantenimiento por parte del autor de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/z-image-turbo-ONNX
- Modelo base: https://huggingface.co/cretz/Z-Image-Turbo-ONNX-sharded
- Documentacion de la libreria ONNX: https://onnx.ai
- ONNX Runtime: https://onnxruntime.ai
- ONNX Runtime Web (WebGPU): https://onnxruntime.ai/docs/tutorials/web/
- transformers.js: https://huggingface.co/docs/transformers.js
