# Younicorn/Qwen3-ASR-0.6B-ONNX

## Resumen

Qwen3-ASR-0.6B-ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B, desarrollado originalmente por el equipo Qwen (Alibaba) y convertido y cuantizado por el usuario Younicorn. El repositorio empaqueta en un único lugar varias precisiones de inferencia (`fp16`, `q8f16`, `int16`, `int8`) junto con sus pesos externos (`*.onnx_data`), de modo que cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, onnxruntime-web) pueda cargarlas directamente.

El modelo resuelve la transcripción de voz a texto multilingüe con un tamaño reducido (0,6B parámetros), lo que facilita el despliegue en GPU de consumo, CPU e incluso navegador. Su relevancia actual radica en la combinación de licencia Apache 2.0, amplia cobertura de idiomas (30 idiomas y dialectos) y disponibilidad en formato ONNX cuantizado con fidelidad medida frente al grafo de referencia float32.

El repositorio ocupa 8,7 GB en total (suma de todas las precisiones y pesos externos); cada programa individual carga solo una precisión, con tamaños de entre 824 MB y 1.877 MB según el formato.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-0.6B, exportado a grafos ONNX) |
| Parámetros totales | 0,6B (según el nombre del modelo) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, q8f16 (pesos 8 bits + cómputo float16), int16 (A16W8), int8 (W8A8 estático) |
| Idiomas soportados | 30: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3-ASR-0.6B más allá de su identificación como modelo de reconocimiento automático del habla de 0,6B parámetros de la familia Qwen3. Este repositorio no redistribuye el modelo original, sino sus grafos exportados a ONNX, organizados como `onnx/{componente}_{precisión}.onnx`, donde cada componente (codificador, decodificador y decodificador fusionado `decoder_model_merged`) se publica en las precisiones seleccionadas. El autor indica que las variantes que perdían calidad o no aportaban mejoras fueron eliminadas, y que los grafos float32 son la referencia a partir de la cual se construyeron las demás precisiones, si bien no se publican.

En cuanto a cuantización, se ofrecen cuatro niveles: `fp16` (pesos y cómputo float16), `q8f16` (pesos de 8 bits con cómputo float16), `int16` (activaciones int16 con pesos int8, esquema A16W8) e `int8` (W8A8 estático). La fidelidad medida como similitud coseno frente al grafo float32 en entradas reales es 0,999 para fp16, q8f16 e int16, y 0,977 para int8. No hay información sobre los datos de entrenamiento del modelo original ni sobre técnicas de ajuste (RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Reconocimiento automático del habla a texto multilingüe en 30 idiomas y dialectos (incluidos chino, inglés, cantonés, español, alemán, francés, árabe, japonés, entre otros).
- Inferencia en múltiples plataformas mediante ONNX Runtime: Python, C++, C#, transformadores.js y navegador.
- Ejecución en GPU (con proveedor CUDA), en CPU y en WebGPU/WASM en el navegador (este último requiere onnxruntime-web 1.30 o superior).
- Carga de grafos cuantizados de bajo peso (int8, int16) para entornos sin GPU o con NPU/WebNN.
- Soporte de decodificación con decodificador fusionado (`decoder_model_merged`) en fp16 y q8f16; en int16 e int8 se debe reutilizar el decodificador fusionado de fp16.
- No se documentan capacidades de traducción, reconocimiento de emociones, tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo de transcripción.

## Casos de uso

- Transcribir reuniones y conferencias en el navegador: con la precisión `q8f16` o `fp16` y onnxruntime-web con WebGPU, la aplicación puede transcribir audio localmente sin enviar datos a un servidor, lo que es adecuado para privacidad y baja latencia.
- Subtitulado en directo en aplicaciones web: la velocidad medida de entorno a 18,7-18,8 ejecuciones por segundo en GPU en un RTX 4070 Ti con ONNX Runtime 1.29 permite procesar fragmentos frecuentes, adecuado para generación de subtítulos casi en tiempo real con una ventana de audio corta.
- Asistentes de voz multilingües: el modelo cubre 30 idiomas, por lo que puede usarse en sistemas de atención por voz que reciben a usuarios hablantes de distintas lenguas sin cambiar de motor.
- Transcripción en Raspberry Pi o dispositivos con NPU/CPU: con la precisión `int8` (825 MB, 5,0 ejecuciones por segundo en CPU i7-8700K) el modelo es viable en procesadores de consumo, útil para servicios de notas de voz en local.
- Integración en pipelines de backend C++/C#: los grafos ONNX pueden cargarse directamente desde bindings de ONNX Runtime en servicios de transcripción de llamadas y correos de voz en entornos empresariales, sin dependencias de Python.
- Preprocesado y búsqueda sobre archivos de audio: la transcripción resulta útil para indexar grabaciones de archivo o atención al cliente y hacer búsqueda textual sobre el contenido, con licencia Apache 2.0 que permite uso comercial y en servidor.
- Generación de accesibilidad en vídeo: para plataformas que sirven vídeo sin subtítulos, el modelo puede transcribir el audio y producir subtítulos en distintos idiomas de forma automática en el propio navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de WER, MMLU, HumanEval ni GSM8K). Sí se incluyen métricas de rendimiento y fidelidad de las precisiones ONNX, medidas en un NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Plataformas | Fidelidad (vs. float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.877 MB | GPU, CPU, WebGPU, WASM | 0,999 | 18,7 runs/s (GPU) | 2.551 MB |
| q8f16 | 1.312 MB | GPU, CPU, WebGPU, WASM | 0,999 | 18,8 runs/s (GPU) | 2.153 MB |
| int16 | 824 MB | NPU, CPU, WebNN, WASM | 0,999 | no medido | no medido |
| int8 | 825 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,977 | 5,0 runs/s (CPU) | 881 MB |

Una ejecución se define como una llamada a cada componente sobre entradas reales. La memoria indicada corresponde a la carga ligera del proceso (un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más).

## Requisitos de hardware

- VRAM estimada: la memoria del proceso ronda 2,5 GB para `fp16` y 2,15 GB para `q8f16` en GPU; en CPU, `int8` ocupa alrededor de 881 MB de memoria del proceso.
- GPU recomendadas: se han medido resultados con una NVIDIA RTX 4070 Ti (12 GB); no hay datos de A100, H100 ni RTX 4090, aunque por el tamaño del modelo (0,6B) es previsible que se ejecute en cualquier GPU con al menos 3-4 GB de VRAM.
- Consumer GPU: cabe en GPU de consumo a partir de modelos como la RTX 4070 Ti con 12 GB y, previsiblemente, en GPUs con 4 GB o más, al ocupar alrededor de 2,5 GB el proceso en fp16.
- Opciones de despliegue: cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) y onnxruntime-web 1.30 o superior para WebGPU/WASM; también TensorRT para `int8`, WebNN y NPU en los formatos `int16` e `int8`.
- Latencia y throughput: 18,7-18,8 ejecuciones por segundo en GPU con `fp16` y `q8f16`, y 5,0 ejecuciones por segundo en CPU con `int8` (i7-8700K), según las mediciones del autor.
- En `int16` e `int8` no hay `decoder_model_merged`; hay que cargar el de `fp16`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-ONNX (este) | 0,6B | no disponible | Apache 2.0 | ONNX (fp16, q8f16, int16, int8) | Hugging Face, onnxruntime |
| Qwen/Qwen3-ASR-0.6B-hf (origen) | 0,6B | no disponible | Apache 2.0 | pesos HF (safetensors, según formato habitual) | Hugging Face |
| Otros ASR de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos ASR comparables en la documentación proporcionada; las alternativas más directas serían otros modelos de la serie Qwen3-ASR, pero no hay datos publicados en este repositorio.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo base; no se documenta el tratamiento de acentos, ruido o dialectos más allá de los idiomas listados.
- Riesgo de alucinación: no se documenta el comportamiento en audio con ruido, silencios largos o música; en modelos ASR pequeños es habitual que estos casos produzcan transcripciones erróneas.
- Limitaciones de contexto/idioma: se listan 30 idiomas concretos; no consta soporte para otros no listados (por ejemplo, ciertas lenguas europeas menores o africanas).
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, con las obligaciones habituales de atribución y aviso de cambios; conviene conservar el aviso de licencia del modelo base.
- Caveat importante: el modelo base no se distribuye en este repositorio; su precisión real de transcripción depende de lo publicado por Qwen en el modelo original y no se mide WER aquí. La fidelidad 0,999 se refiere a la coincidencia entre grafos ONNX y el float32 de referencia, no a la calidad final de transcripción.
- En navegador, el import `onnxruntime-web/webgpu` requiere versión 1.30 o superior; con el import genérico `onnxruntime-web`, las capas 8-bit (`q8f16`) no cargan y algunos grafos `fp16` dan salidas incorrectas.
- En `int16` e `int8` no existe `decoder_model_merged`; hay que reutilizar el de `fp16`.
- El autor no indica cómo reproducir el grafo float32 de referencia (no se publica), lo que limita la auditoría de los resultados de fidelidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Younicorn/Qwen3-ASR-0.6B-ONNX
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- ONNX Runtime: https://onnxruntime.ai
- onnxruntime-web (WebGPU/WASM): https://www.npmjs.com/package/onnxruntime-web
