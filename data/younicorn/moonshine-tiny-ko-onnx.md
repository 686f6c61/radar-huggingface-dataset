# Younicorn/moonshine-tiny-ko-ONNX

## Resumen

moonshine-tiny-ko-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) UsefulSensors/moonshine-tiny-ko, una adaptacion al coreano de la familia Moonshine desarrollada originalmente por Useful Sensors. El repositorio, publicado por el usuario Younicorn, no entrena un modelo nuevo: convierte los grafos del modelo base a ONNX y ofrece multiples precisiones de cuantizacion en un unico repositorio, con pesos externos en ficheros `*.onnx_data`.

La relevancia de esta ficha esta en la infraestructura de despliegue, no en el modelo en si. Al publicar variantes fp16, int16, q4, q8 y las cuantizaciones propietarias "Youni Dynamic" (entre 4,5 y 9,0 bits efectivos), el autor permite ejecutar un modelo ASR pequeno en CPU, GPU, WebGPU, wasm y NPU sin depender de PyTorch. El modelo base es un transformer encoder-decoder orientado a transcripcion de audio, de tamano "tiny" segun la nomenclatura de Moonshine.

El repositorio tiene 1,2 GB, cero descargas y cero likes en el momento de la consulta, y fue creado en diciembre de 2026. La licencia es la del modelo base (`other`, base-model-licence), por lo que las condiciones de uso comercial heredan las de UsefulSensors/moonshine-tiny-ko. No se dispone de informacion sobre el pipeline declarado, los idiomas soportados ni los parametros exactos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (heredada de Moonshine; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4, q4f16, q8, q8f16, yd-q4mf16 (4,85 bits), yd-q4sf16 (4,5 bits), yd-q4xf16 (5,3 bits), yd-q8mf16 (8,4 bits), yd-q8xf16 (9,0 bits) |
| Idiomas soportados | no disponible (el modelo base es una adaptacion al coreano, `-ko`) |
| Licencia | other (base-model-licence, heredada de UsefulSensors/moonshine-tiny-ko) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx |
| Tamano del repositorio | 1,2 GB |
| Modelo base | UsefulSensors/moonshine-tiny-ko |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Moonshine de Useful Sensors, disenada para transcripcion de voz eficiente en dispositivos. La model card del repositorio ONNX no detalla la arquitectura interna, el numero de capas, la dimension oculta ni el esquema de atencion; solo indica que se trata de grafos ONNX derivados de UsefulSensors/moonshine-tiny-ko. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado en la adaptacion al coreano.

La innovacion tecnica de este repositorio es la ingenieria de cuantizacion y empaquetado. El autor publica grafos separados por componente y precision con el patron `onnx/{component}_{precision}.onnx`, acompanados de pesos externos. Incluye un esquema propio denominado "Youni Dynamic" que asigna bits de forma adaptativa por tensor (de 4,5 a 9,0 bits de media) y mide la calidad como fidelidad al grafo float32 de referencia mediante similitud coseno sobre entradas reales. Las variantes que perdian calidad fueron descartadas y no se listan; los grafos float32 de referencia no se publican.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio de entrada, con salida de transcripcion textual.
- Adaptacion al coreano segun la nomenclatura del modelo base (`-ko`); el alcance real de idiomas no esta documentado.
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y wasm.
- Despliegue en CPU (variantes q4, q8), GPU y WebGPU (fp16, q4f16, q8f16, Youni Dynamic), NPU (int16) y wasm (q8f16, Youni Dynamic).
- Cuantizaciones de bajo consumo para entornos con restricciones de memoria (desde 62 MB en int16 hasta 158 MB en q4).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de voz en dispositivos embebidos: las variantes int16 (62 MB, orientada a NPU) y q4 (158 MB, CPU) permiten integrar ASR en hardware con memoria limitada sin GPU dedicada.
- Aplicaciones web de dictado en el navegador: la variante q4f16 (91 MB) esta pensada para WebGPU y permite ejecutar la transcripcion en el cliente sin enviar audio a un servidor.
- Subtitulado y actas de reuniones en coreano: el modelo base esta adaptado al coreano, por lo que encaja en pipelines de transcripcion de audio en ese idioma, siempre que se valide la calidad real con datos propios.
- Procesamiento por lotes en servidores sin GPU: las variantes q8 y q4 con computo float32 o int8 dinamico permiten ejecutar ASR en CPU en pipelines de backend con ONNX Runtime.
- Integracion en aplicaciones de escritorio multiplataforma: al ser ONNX puro, se puede cargar desde C++, C# o Python sin dependencias de PyTorch, lo que simplifica el empaquetado de herramientas de escritorio.
- Prototipado rapido en transformers.js: la publicacion de grafos compatibles con wasm y WebGPU facilita demos y validaciones de concepto en JavaScript antes de invertir en infraestructura.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como banco de pruebas para comparar fidelidad al float32 entre esquemas (q4 con 0,879 frente a yd-q4xf16 con 0,983), util para investigadores que estudien compresion de modelos ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad al grafo float32 (similitud coseno) por precision, no cifras de WER ni comparaciones con otros modelos.

| Precision | Tamano | Fidelidad a float32 |
|---|---|---|
| fp16 | 131 MB | 1,000 |
| int16 | 62 MB | 1,000 |
| q4 | 158 MB | 0,879 |
| q4f16 | 91 MB | 0,943 |
| q8 | 86 MB | 0,879 |
| q8f16 | 118 MB | 1,000 |
| yd-q4mf16 | 88 MB | 0,978 |
| yd-q4sf16 | 85 MB | 0,975 |
| yd-q4xf16 | 92 MB | 0,983 |
| yd-q8mf16 | 118 MB | 1,000 |
| yd-q8xf16 | 123 MB | 1,000 |

Las medidas de velocidad y VRAM no se publican: la model card indica que solo se dan donde se midieron en las condiciones propias de cada precision, y no hay cifras para mxfp4, fp8 ni int16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los tamanos de grafo van de 62 MB (int16) a 158 MB (q4), por lo que la huella de pesos es muy reducida.
- GPU recomendadas: la model card cita mediciones en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA; no se detallan otras GPU.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna, dado el tamano de los grafos (menos de 200 MB por variante).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm y NPU para int16.
- Latencia y throughput: no disponibles; la model card no publica cifras de velocidad.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el modelo base UsefulSensors/moonshine-tiny-ko seria el punto de partida natural, pero no se dispone de sus metricas en esta ficha.

## Limitaciones y advertencias

- No se han publicado resultados de WER ni evaluaciones de calidad sobre audio real; la unica metrica es la fidelidad al grafo float32, que no mide precision de transcripcion.
- La variante q4 y q8 presentan una fidelidad de 0,879, la mas baja del conjunto; pueden degradar la transcripcion en comparacion con fp16 o int16.
- El alcance linguistico no esta documentado: aunque el nombre sugiere coreano, no se confirma que otros idiomas funcionen correctamente.
- La licencia es `other` (base-model-licence) heredada de UsefulSensors/moonshine-tiny-ko; es imprescindible revisar las condiciones del modelo base antes de un uso comercial.
- El repositorio tiene cero descargas y cero likes, y fue creado recientemente; no hay evidencia de uso en produccion ni de validacion por terceros.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las mediciones de fidelidad.
- No se documentan sesgos, riesgo de alucinacion ni comportamiento en audio ruidoso o con acentos; se recomienda evaluacion propia antes de desplegar.
- Al ser una conversion ONNX, no se garantiza paridad funcional completa con el modelo original en PyTorch.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ko-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ko
- Licencia del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ko
