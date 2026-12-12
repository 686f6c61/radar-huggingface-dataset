# Younicorn/moonshine-tiny-vi-ONNX

## Resumen

Moonshine-tiny-vi-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) UsefulSensors/moonshine-tiny-vi, una variante en vietnamita de la familia Moonshine de Useful Sensors. El repositorio, publicado por el usuario Younicorn, no entrena un modelo nuevo: exporta los grafos del modelo base a ONNX Runtime y ofrece hasta once precisiones de cuantizacion distintas en un unico repositorio, con los pesos externos almacenados junto a cada grafo.

La relevancia de esta publicacion es practica: permite ejecutar el modelo en practicamente cualquier runtime que soporte ONNX (Python, C++, C#, transformers.js) y en un abanico amplio de hardware, desde CPU y WebGPU hasta NPU, con tamanos que van de los 72 MB a los 189 MB. Frente a las distribuciones habituales en safetensors o GGUF, aqui el objetivo es el despliegue embebido y multiplataforma de un modelo ASR pequeno.

El modelo base es un modelo de reconocimiento de voz de la gama "tiny" de Moonshine, especializado en vietnamita. No se dispone de informacion sobre su arquitectura interna, numero de parametros ni longitud de contexto a partir de la informacion proporcionada; la model card de esta distribucion se centra exclusivamente en las precisiones ONNX y sus metricas de fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de la familia Moonshine; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4, q4f16, q8, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | vietnamita (por el modelo base moonshine-tiny-vi); no se detalla la cobertura exacta |
| Licencia | other (base-model-licence, heredada de UsefulSensors/moonshine-tiny-vi) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. Se trata de un modelo de la familia Moonshine orientado a reconocimiento automatico del habla en vietnamita, en su variante de menor tamano ("tiny"). Esta distribucion no incluye datos sobre el entrenamiento original: ni numero de tokens, ni composicion del dataset, ni si hubo ajuste por RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base.

La aportacion tecnica de este repositorio es la conversion y cuantizacion a ONNX. Cada componente se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa con ONNX Runtime puede cargarlos directamente. Las precisiones "Youni Dynamic" (prefijo `yd-`) son esquemas de cuantizacion dinamica propios del autor, con un numero medio de bits por peso que va de 4,5 a 9,0 bits, siempre con computo en float16. Los grafos en float32 son la referencia a partir de la cual se construyen las demas precisiones y no se publican. Las variantes que perdian calidad fueron descartadas y no aparecen listadas.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en vietnamita, heredado del modelo base.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en GPU (CUDA, WebGPU), CPU, wasm y NPU, segun la precision elegida.
- Varias precisiones con fidelidad alta respecto al grafo float32: `fp16`, `int16`, `q8f16`, `yd-q8mf16` y `yd-q8xf16` alcanzan fidelidad 1.000 (coseno de similitud de salidas sobre entradas reales).
- Precisiones de bajo peso (`q4`, `q4f16`, `yd-q4sf16`, `yd-q4mf16`) para entornos con recursos muy limitados, con fidelidad entre 0,915 y 0,982.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de voz en vietnamita en aplicaciones moviles o de escritorio: la precision `q4` (166 MB, CPU) o `yd-q4sf16` (85 MB) permite integrar el modelo en binarios ligeros sin GPU.
- Subtitulado en tiempo real en navegador: las precisiones compatibles con WebGPU (`fp16`, `q4f16`, `yd-q4mf16`, `yd-q4sf16`, `yd-q4xf16`) permiten ejecutar la inferencia en el cliente mediante transformers.js u ONNX Runtime Web.
- Procesamiento por lotes de audio en servidores sin GPU: `q8` (97 MB, CPU) o `q8f16` (130 MB, wasm) ofrecen un equilibrio razonable entre calidad y coste computacional.
- Despliegue en dispositivos con NPU: la precision `int16` (72 MB, A16W8) esta pensada para aceleradores de red neuronal con soporte de enteros.
- Integracion en pipelines en C++ o C#: al ser ONNX puro, se puede enlazar con ONNX Runtime nativo sin dependencias de Python.
- Prototipado rapido de funciones de voz en aplicaciones web o de escritorio: la variedad de precisiones permite empezar con `fp16` y bajar a cuantizaciones mas agresivas segun las restricciones de memoria.
- Evaluacion comparativa de esquemas de cuantizacion: el repositorio incluye metricas de fidelidad por precision, util para decidir el compromiso tamano/calidad en un producto concreto.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks ASR (WER, MASE u otros) sobre datasets. Solo incluye metricas de fidelidad respecto al grafo float32 y tamanos de fichero:

| Precision | Tamano | Ejecuta en | Fidelidad a float32 (coseno) |
|---|---|---|---|
| fp16 | 189 MB | GPU, WebGPU | 1.000 |
| int16 | 72 MB | NPU | 1.000 |
| q4 | 166 MB | CPU | 0.915 |
| q4f16 | 98 MB | GPU, WebGPU | 0.957 |
| q8 | 97 MB | CPU | 0.940 |
| q8f16 | 130 MB | GPU, wasm | 1.000 |
| yd-q4mf16 | 88 MB | GPU, CPU, wasm | 0.982 |
| yd-q4sf16 | 85 MB | GPU, CPU, wasm | 0.974 |
| yd-q4xf16 | 93 MB | GPU, CPU, wasm | 0.989 |
| yd-q8mf16 | 119 MB | GPU, CPU, wasm | 1.000 |
| yd-q8xf16 | 125 MB | GPU, CPU, wasm | 1.000 |

Las columnas de velocidad y VRAM de la model card aparecen vacias: el autor indica que solo se miden en las condiciones propias de cada precision y que no se han publicado cifras para `mxfp4`, `fp8` ni `int16`. No se han publicado resultados de benchmarks de calidad ASR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el mayor grafo pesa 189 MB (`fp16`), por lo que la huella de pesos es inferior a 200 MB en todos los casos.
- GPU: el autor midio las precisiones sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA. Cualquier GPU con soporte CUDA o WebGPU deberia poder ejecutar las variantes correspondientes.
- GPU de consumo: si, el modelo cabe holgadamente en cualquier GPU de consumo moderna; el cuello de botella no sera la memoria sino la latencia de inferencia.
- CPU: las precisiones `q4`, `q8`, `yd-q4mf16`, `yd-q4sf16`, `yd-q4xf16`, `yd-q8mf16` y `yd-q8xf16` estan pensadas para CPU.
- NPU: la precision `int16` esta orientada a aceleradores con soporte de enteros.
- Navegador: `fp16`, `q4f16` y las variantes `yd-*` son compatibles con WebGPU (con la salvedad de que WebGPU requiere que ningun MatMul quede a 8 bits).
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js y ONNX Runtime Web.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparacion cuantitativa fiable con alternativas como Whisper tiny de OpenAI u otros modelos ASR de tamano similar. La informacion proporcionada no incluye parametros, contexto ni metricas de calidad del modelo original.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonshine-tiny-vi-ONNX | no disponible | no disponible | ONNX (11 precisiones) | other (base-model-licence) | Hugging Face |
| Whisper tiny (referencia) | no disponible en la informacion | no disponible | safetensors, GGUF, ONNX | MIT (segun conocimiento general, no verificado aqui) | Hugging Face |
| Otros ASR vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base; al ser un ASR entrenado presumiblemente con datos de vietnamita, puede presentar sesgos dialectales o de dominio no declarados.
- Riesgo de alucinacion en la transcripcion: como todo modelo ASR, puede generar texto plausible en segmentos de audio ruidosos o silenciosos; no se han publicado tasas de error.
- Cobertura idiomatica limitada al vietnamita (por el modelo base); no se detalla si soporta code-switching ni otros idiomas.
- La licencia es "other" con nombre "base-model-licence" y enlace a la model card de UsefulSensors/moonshine-tiny-vi; es imprescindible revisar esa licencia antes de cualquier uso comercial, ya que las condiciones no se reproducen en esta ficha.
- Las precisiones de 4 bits (`q4`, `yd-q4sf16`) tienen fidelidad reducida (0,915 y 0,974 respectivamente); en produccion conviene validar la calidad de transcripcion con audio real antes de adoptarlas.
- Las columnas de velocidad y VRAM de la model card estan vacias; no hay garantias publicadas de latencia o throughput en hardware distinto del usado por el autor.
- La fidelidad se mide como similitud coseno frente al grafo float32, no como WER; una fidelidad de 1.000 no implica necesariamente la misma calidad de transcripcion que el modelo original en todos los dominios.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-vi-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-vi
- Licencia del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-vi
