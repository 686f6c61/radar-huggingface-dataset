# Younicorn/moonshine-tiny-ar-ONNX

## Resumen

Moonshine-tiny-ar-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) UsefulSensors/moonshine-tiny-ar, publicado por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del modelo base de Moonshine (familia de modelos ASR de Useful Sensors) al formato ONNX Runtime, con multiples precisiones de cuantizacion empaquetadas en un unico repositorio. El modelo base esta especializado en arabe, segun indica el sufijo "ar" en su identificador.

La relevancia de esta ficha es practica: el repositorio ofrece grafos ONNX listos para cargar desde cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js), lo que facilita el despliegue en entornos muy diversos, desde servidores con GPU hasta navegadores via WebGPU y dispositivos con NPU. El tamano del repositorio (1,2 GB) refleja que contiene todas las precisiones a la vez, no una sola.

No se dispone de informacion sobre la arquitectura interna del modelo base, el numero de parametros, la longitud de contexto de audio soportada ni los datos de entrenamiento, ya que la model card solo documenta las precisiones ONNX y sus metricas de fidelidad. La licencia es la del modelo base, identificada como "other" con enlace a la model card de UsefulSensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Moonshine de tipo ASR; arquitectura interna no documentada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4, q4f16, q8, q8f16, yd-q4mf16 (4,85 bits medios), yd-q4sf16 (4,5 bits medios), yd-q4xf16 (5,3 bits medios), yd-q8mf16 (8,4 bits medios), yd-q8xf16 (9,0 bits medios) |
| Idiomas soportados | arabe (segun el identificador del modelo base; no confirmado explicitamente en la model card) |
| Licencia | other (licencia del modelo base UsefulSensors/moonshine-tiny-ar) |
| Formato de pesos | ONNX (grafos por componente y precision, con pesos externos en ficheros `*.onnx_data`) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base Moonshine-tiny-ar ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). El modelo base pertenece a la familia Moonshine de Useful Sensors, orientada a reconocimiento automatico del habla, pero la model card de esta distribucion no detalla la arquitectura (transformer, convolucional, híbrida, etc.).

La aportacion tecnica de esta publicacion es la conversion a ONNX con un conjunto amplio de precisiones. Cada grafo se organiza como `onnx/{componente}_{precision}.onnx` con pesos externos adjuntos, de modo que cualquier runtime de ONNX Runtime puede cargarlos directamente. La model card documenta la fidelidad de cada precision respecto al grafo float32 de referencia mediante similitud coseno sobre entradas reales: fp16, int16, q8f16, yd-q8mf16 y yd-q8xf16 alcanzan 1.000; yd-q4xf16 llega a 0.995; yd-q4mf16 a 0.994; yd-q4sf16 a 0.991; q4f16 a 0.988; q4 a 0.978; y q8 a 0.955. Las variantes que perdian calidad fueron eliminadas y no se listan. Los grafos float32 de referencia no se publican. Las metricas de velocidad y VRAM no se incluyen en la tabla (las celdas aparecen vacias), aunque se menciona que se midieron en una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29 y CUDA.

## Capacidades

- Reconocimiento automatico del habla (ASR) en arabe, heredado del modelo base UsefulSensors/moonshine-tiny-ar.
- Ejecucion en multiples backends: GPU, CPU, WebGPU, wasm y NPU segun la precision elegida.
- Carga directa desde Python, C++, C# y transformers.js mediante ONNX Runtime.
- Seleccion de precision en funcion del compromiso entre tamano, fidelidad y hardware disponible.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es un modelo especializado en transcripcion de audio.
- No se documenta soporte multilingue mas alla del arabe indicado por el identificador del modelo base.

## Casos de uso

- Transcripcion de audio en arabe en aplicaciones de escritorio: cargando el grafo `fp16` o `q8f16` desde ONNX Runtime en C++ o C#, se puede integrar un motor de transcripcion local sin dependencias de la nube.
- Subtitulado en tiempo real en el navegador: la precision `q4f16` o `yd-q4mf16` permite ejecutar el modelo via WebGPU en una pagina web, habilitando subtitulos en cliente sin enviar audio a un servidor.
- Despliegue en dispositivos con NPU: la precision `int16` (A16W8) esta pensada para aceleradores de inferencia de bajo consumo, util en asistentes de voz embebidos.
- Procesamiento por lotes en servidor con CPU: las precisiones `q8` y `q4` funcionan en CPU, adecuadas para pipelines de transcripcion masiva donde no hay GPU disponible.
- Prototipado rapido en Python: con un grafo ONNX y ONNX Runtime se puede validar la transcripcion de un audio en arabe en pocas lineas, antes de elegir la precision definitiva.
- Aplicaciones web ligeras con wasm: las variantes `yd-*` y `q8f16` permiten ejecucion en WebAssembly cuando WebGPU no esta disponible, manteniendo fidelidad alta respecto a float32.
- Integracion en herramientas de accesibilidad: transcripcion de voz a texto en arabe para personas con discapacidad auditiva, ejecutada localmente por privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad ASR (WER, MASE u otras metricas de tarea) en la informacion disponible. La unica metrica documentada es la fidelidad de cada precision ONNX respecto al grafo float32 de referencia, medida como similitud coseno:

| Precision | Tamano | Fidelidad a float32 | Hardware indicado |
|---|---|---|---|
| fp16 | 131 MB | 1.000 | GPU, WebGPU |
| int16 | 62 MB | 1.000 | NPU |
| q4 | 158 MB | 0.978 | CPU |
| q4f16 | 91 MB | 0.988 | GPU, WebGPU |
| q8 | 86 MB | 0.955 | CPU |
| q8f16 | 118 MB | 1.000 | GPU, wasm |
| yd-q4mf16 | 90 MB | 0.994 | GPU, CPU, wasm |
| yd-q4sf16 | 87 MB | 0.991 | GPU, CPU, wasm |
| yd-q4xf16 | 94 MB | 0.995 | GPU, CPU, wasm |
| yd-q8mf16 | 119 MB | 1.000 | GPU, CPU, wasm |
| yd-q8xf16 | 124 MB | 1.000 | GPU, CPU, wasm |

No se proporcionan cifras de latencia ni throughput; la model card indica que velocidad y VRAM se midieron solo en las condiciones propias de cada precision, pero las celdas correspondientes aparecen vacias en la tabla publicada.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra explicita. El tamano de cada grafo oscila entre 62 MB (int16) y 158 MB (q4), por lo que la huella de pesos es muy reducida; el consumo real depende de activaciones y del runtime.
- GPU de referencia usada para las mediciones: NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29 y CUDA.
- Cabe en GPU de consumo: si, dado el tamano de los grafos (todos por debajo de 160 MB), es previsible que quepa en cualquier GPU consumer moderna; no se documentan minimos oficiales.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; WebGPU para navegador; wasm; NPU para la precision int16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, esta publicacion se diferencia de una simple descarga del modelo base en que ofrece 11 precisiones ONNX en un unico repositorio con pesos externos, frente a un unico formato de pesos del modelo original.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Younicorn/moonshine-tiny-ar-ONNX | no disponible | no disponible | ONNX (11 precisiones) | other (base-model-licence) |
| UsefulSensors/moonshine-tiny-ar (base) | no disponible | no disponible | no disponible | other (base-model-licence) |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un modelo ASR en arabe, es previsible que herede los sesgos acusticos y dialectales de sus datos de entrenamiento, pero no se aportan datos concretos.
- Riesgo de alucinacion: en ASR, el riesgo se traduce en transcripciones incorrectas o inventadas ante audio ruidoso o fuera de dominio; no se documentan tasas de error.
- Limitaciones de idioma: el identificador sugiere arabe, pero la model card no confirma explicitamente los idiomas soportados ni variantes dialectales.
- Licencia: "other" con enlace a la model card del modelo base; es necesario revisar los terminos de UsefulSensors/moonshine-tiny-ar antes de cualquier uso comercial, ya que esta ficha no puede confirmar permisos de uso comercial.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la medicion de fidelidad desde este repositorio.
- Las variantes con perdida de calidad fueron eliminadas; no se documenta el criterio exacto de eliminacion ni el umbral de fidelidad aceptado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan velocidades ni consumo de VRAM medidos, lo que dificulta planificar el despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ar-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ar
- Licencia del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ar
