# Younicorn/rf-detr-base-ONNX

## Resumen

RF-DETR Base ONNX es una distribucion en formato ONNX del modelo RF-DETR Base desarrollado originalmente por Roboflow. RF-DETR (Roboflow Detection Transformer) es un transformer de deteccion de objetos en tiempo real que combina un backbone con un decoder transformer, orientado a tareas de deteccion visual con requisitos de latencia propios de produccion. Este repositorio, publicado por el usuario Younicorn, no entrena un modelo nuevo: empaqueta los grafos ONNX del modelo base en multiples precisiones para su despliegue directo con ONNX Runtime.

El interes practico del repositorio esta en la variedad de cuantizaciones incluidas (fp16, int16, q8, q8f16 y dos variantes propietarias "Youni Dynamic") con tamanos de entre 30 y 55 MB, lo que permite ejecutar el modelo en GPU, CPU, WebGPU, WebAssembly y NPU sin depender de frameworks de entrenamiento. La fidelidad de cada variante respecto al grafo float32 de referencia se documenta mediante similitud coseno, con valores entre 0,974 y 1,000.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su integracion en productos comerciales. El repositorio ocupa aproximadamente 0,2 GB y no cuenta todavia con descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection Transformer (RF-DETR), grafos exportados a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q8 (int8 dinamico), q8f16 (pesos 8 bits, computo fp16), yd-q8mf16 (8,4 bits medios), yd-q8xf16 (9,0 bits medios) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

RF-DETR es un transformer de deteccion de objetos que sigue el paradigma DETR: un backbone extrae caracteristicas de la imagen y un decoder transformer predice las cajas y clases directamente, sin necesidad de anclas ni de supresion no maxima (NMS) en el postprocesado clasico de detectores convolucionales. El repositorio no documenta el numero de parametros, la composicion del dataset de entrenamiento ni si hubo fases de ajuste fino especificas; esa informacion corresponde al modelo base Roboflow/rf-detr-base, no incluida en la model card de esta distribucion.

La aportacion tecnica de este repositorio es la exportacion y cuantizacion. Los grafos se organizan como `onnx/{componente}_{precision}.onnx` con los pesos externos en ficheros `*.onnx_data` adyacentes, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente. Las variantes "Youni Dynamic" aplican una cuantizacion dinamica mixta que mantiene el computo en float16 mientras reduce los pesos a una media de 8,4 o 9,0 bits, buscando un equilibrio entre tamano y fidelidad. Las variantes que perdian calidad fueron descartadas y no se publican; los grafos float32 de referencia no estan incluidos en el repositorio.

## Capacidades

- Deteccion de objetos sobre imagenes: el modelo predice cajas delimitadoras y clases, propio del paradigma DETR.
- Ejecucion multiplataforma: los mismos grafos funcionan en GPU (CUDA), CPU, WebGPU, WebAssembly y NPU segun la precision elegida.
- Despliegue sin framework de entrenamiento: solo requiere un runtime ONNX.
- Variantes optimizadas por hardware: fp16 para GPU y WebGPU, int16 para NPU, q8 para CPU, q8f16 para GPU y wasm.
- Integracion en aplicaciones web mediante transformers.js y WebGPU.
- No se documentan capacidades de texto, tool calling, agentes ni multilingues, por tratarse de un modelo de vision.

## Casos de uso

- Deteccion de objetos en el navegador: con la variante q8f16 o yd-q8xf16 y transformers.js sobre WebGPU, se puede ejecutar deteccion en cliente sin enviar imagenes al servidor, util para privacidad y para reducir coste de backend.
- Control de calidad en linea de produccion: la variante fp16 sobre GPU permite inspeccionar piezas o productos en tiempo real dentro de un pipeline industrial, con el modelo cargado en memoria y latencia propia de un detector en tiempo real.
- Analisis de imagenes en dispositivos edge con NPU: la variante int16 (A16W8) esta pensada para aceleradores de inferencia de bajo consumo, como los presentes en equipos industriales o camaras inteligentes.
- Procesado por lotes en CPU: la variante q8 (int8 dinamico, 30 MB) permite ejecutar deteccion sobre grandes volumenes de imagenes en servidores sin GPU, por ejemplo para etiquetado previo o auditoria de datasets.
- Aplicaciones de escritorio y moviles con C# o C++: al ser ONNX puro, se integra en aplicaciones nativas mediante ONNX Runtime sin dependencias de Python.
- Prototipado rapido de pipelines de vision: el reducido tamano (30-55 MB) y la ausencia de requisitos de entrenamiento permiten incorporar deteccion a pruebas de concepto y demos en minutos.

## Benchmarks y rendimiento

La model card no publica metricas de precision de deteccion (mAP, recall) sobre datasets. Solo documenta la fidelidad de cada variante cuantizada respecto al grafo float32, medida como similitud coseno de las salidas sobre entradas reales:

| Precision | Tamano | Plataformas | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 55 MB | GPU, WebGPU | 1,000 |
| int16 | 36 MB | NPU | 0,980 |
| q8 | 30 MB | CPU | 0,977 |
| q8f16 | 32 MB | GPU, wasm | 0,974 |
| yd-q8mf16 | 31 MB | GPU, CPU, wasm | 0,989 |
| yd-q8xf16 | 33 MB | GPU, CPU, wasm | 0,991 |

Las columnas de velocidad y VRAM de la tabla original estan vacias. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. No se han publicado resultados de benchmarks de deteccion (mAP, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo completo en fp16 ocupa 55 MB, por lo que la huella de pesos es minima y el consumo dominante sera el de activaciones y buffers del runtime.
- GPU recomendadas: cualquier GPU con soporte CUDA o WebGPU; las mediciones de referencia se hicieron en una RTX 4070 Ti de 12 GB.
- Cabe en cualquier GPU de consumo: el tamano de pesos (30-55 MB) es inferior a 1 GB en todas las variantes.
- CPU: la variante q8 esta pensada para ejecucion en CPU; yd-q8mf16 y yd-q8xf16 tambien soportan CPU.
- NPU: la variante int16 esta orientada a aceleradores NPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js con WebGPU o wasm; no se mencionan vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card deja vacias las columnas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Base ONNX (este) | no disponible | no aplica | ONNX (multiples precisiones) | Apache 2.0 | Hugging Face |
| Roboflow/rf-detr-base | no disponible | no aplica | pesos originales (framework de entrenamiento) | Apache 2.0 | Hugging Face |
| Otros detectores DETR exportados a ONNX | no disponible | no aplica | ONNX | variable | variable |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el formato: este repositorio ofrece grafos ONNX cuantizados listos para inferencia, mientras que el original requiere el framework de entrenamiento.

## Limitaciones y advertencias

- Modelo de vision: no procesa texto ni mantiene conversaciones; no debe evaluarse con criterios de LLM.
- No se documentan sesgos ni limitaciones de idioma porque no aplican directamente, pero el rendimiento de deteccion dependera del dominio de las imagenes y de la distribucion del dataset de entrenamiento del modelo base.
- Riesgo de falsos positivos y negativos inherente a cualquier detector; no se publican metricas de mAP que permitan acotarlo.
- Las variantes cuantizadas pierden fidelidad respecto a float32 (hasta 0,974 en q8f16); en aplicaciones con umbrales estrictos conviene validar la variante elegida con datos propios.
- Los grafos float32 de referencia no se publican, por lo que no es posible comparar directamente contra la version sin cuantizar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Roboflow/rf-detr-base por si anaden requisitos adicionales.
- Repositorio sin descargas ni validacion de la comunidad en el momento de la ficha; tratar como material a verificar antes de produccion.
- El autor del repositorio (Younicorn) no es el desarrollador original del modelo; la calidad del empaquetado ONNX no esta auditada de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-base-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
