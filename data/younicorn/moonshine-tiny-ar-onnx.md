# Younicorn/moonshine-tiny-ar-ONNX

## Resumen

`Younicorn/moonshine-tiny-ar-ONNX` es el paquete de grafos ONNX del modelo de reconocimiento automático del habla (ASR) `UsefulSensors/moonshine-tiny-ar`, una variante en árabe de la familia Moonshine tiny. Lo publica el usuario Younicorn en Hugging Face y su propósito es ofrecer el modelo base ya convertido a ONNX Runtime en varias precisiones, de modo que pueda cargarse directamente desde Python, C++, C#, transformers.js o el navegador (WebGPU/WASM) sin necesidad de hacer la exportación por cuenta propia.

El repositorio reúne en un único espacio todas las precisiones disponibles (`fp32`, `fp16`, `int16`, `q8` y `q4`), cada una con sus pesos externos (`*.onnx_data`). El paquete incluye también el grafo de referencia en float32 a partir del cual se derivan el resto de variantes. El tamaño total del repositorio es de 1,5 GB, aunque cada programa carga solo una precisión (entre 29 MB y 109 MB por componente).

Su relevancia actual radica en que el ecosistema ONNX Runtime permite desplegar ASR en entornos muy diversos (NPU, CPU, WebGPU/WASM) con una sola colección de artefactos, y la model card publica métricas de fidelidad frente a float32 (coseno entre 0,978 y 1,000) y velocidad medida en una RTX 4070 Ti y un i7-8700K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | familia Moonshine (encoder-decoder para ASR); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q8 (int8 dinamico), q4 (pesos 4-bit con computo float32) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | other — base-model-licence (heredada de `UsefulSensors/moonshine-tiny-ar`) |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

Tamanos y fidelidad por precision (datos de la model card, medidos con ONNX Runtime 1.29 en una RTX 4070 Ti de 12 GB y un Intel i7-8700K):

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 109 MB | GPU, CPU, WebGPU, WASM | referencia | 43,2 runs/s (GPU) | 443 MB |
| `fp16` | 55 MB | GPU, CPU, WebGPU, WASM | 1,000 | 39,9 runs/s (GPU) | 389 MB |
| `int16` | 62 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| `q8` | 29 MB | CPU, WASM | 0,998 | 11,3 runs/s | 187 MB |
| `q4` | 56 MB | CPU, WASM | 0,978 | 17,9 runs/s | 106 MB |

## Arquitectura y entrenamiento

El modelo subyacente es `UsefulSensors/moonshine-tiny-ar`, una variante en árabe del modelo Moonshine tiny de reconocimiento automático del habla. La model card del repositorio ONNX no detalla la arquitectura interna (número de capas, dimensiones, mecanismo de atención) ni el proceso de entrenamiento, los datos utilizados, ni si hubo etapas de ajuste fino adicional. Toda esa información corresponde al modelo base, cuyo enlace se proporciona, y no está incluida en la información disponible.

La innovación técnica propia de este repositorio es la conversión a ONNX Runtime de cada componente del pipeline ASR en cinco precisiones distintas, con pesos externos (`*.onnx_data`) al lado de cada grafo. La model card advierte de un detalle específico: no existe `decoder_with_past_model` en `int16`, por lo que en esa precisión debe tomarse el equivalente de `fp16`. También indica que las variantes que perdían calidad o no aportaban beneficio fueron retiradas y no figuran en la tabla.

## Capacidades

- Reconocimiento automático del habla en árabe (pipeline `automatic-speech-recognition`).
- Ejecución en múltiples backends de ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador: WebGPU y WASM con onnxruntime-web 1.30 o superior.
- Ejecución en NPU, CPU, WebNN y WASM con la variante `int16`.
- Cinco precisiones seleccionables según el equilibrio entre tamaño, fidelidad y rendimiento que requiera el despliegue.
- Sin soporte documentado de tool calling, agentes o generación de texto más allá de la transcripción ASR.
- Capacidades multilingües: limitadas al árabe según la información disponible.

## Casos de uso

- **Transcripción de voz en el navegador**: cargar la precisión `fp16` o `q8` con `onnxruntime-web` en modo WebGPU o WASM permite integrar dictado o subtitulado árabe en una aplicación web sin servidor dedicado, aprovechando que los grafos están pensados para ese entorno.
- **Subtitulado en tiempo real con GPU**: con la precisión `fp32` o `fp16` y el proveedor CUDA de ONNX Runtime, el modelo procesa hasta 43,2 y 39,9 runs/s respectivamente en una RTX 4070 Ti, un rendimiento adecuado para transcripción por streaming.
- **Procesado en edge/NPU**: la variante `int16` (A16W8) está orientada a NPU, WebNN y CPU, por lo que encaja en dispositivos con acelerador de inferencia que no soportan fp16 de forma nativa.
- **Transcripción en servidor sin GPU**: con las variantes `q8` (29 MB) o `q4` (56 MB) se cubre un caso de inferencia en CPU a 11,3 y 17,9 runs/s respectivamente, útil en entornos con presupuesto de memoria reducido (187 MB y 106 MB).
- **Integración en aplicaciones C++ o C#**: al ser grafos ONNX estándar, el paquete se puede incorporar directamente en aplicaciones de escritorio o servicios .NET mediante el runtime de ONNX, sin depender del ecosistema Python de Hugging Face.
- **Pipeline de transcripción de archivos en lote**: la fidelidad de `q8` a float32 (0,998) permite usar esa variante para transcripciones por lotes donde la velocidad no es el factor crítico pero la calidad debe ser prácticamente idéntica a la referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, CER, MMLU, etc.) en la información disponible. Los únicos datos de rendimiento publicados son los de la tabla de precisiones de la model card (fidelidad frente a float32 y velocidad en una RTX 4070 Ti y un i7-8700K), ya recogidos en la sección de especificaciones técnicas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible como cifra de VRAM; la model card informa del consumo de memoria del proceso bajo carga ligera: 443 MB (`fp32`), 389 MB (`fp16`), 187 MB (`q8`) y 106 MB (`q4`).
- **GPU recomendadas**: la model card ha medido rendimiento en una NVIDIA RTX 4070 Ti (12 GB); no se documentan pruebas con A100, H100 u otras GPU.
- **¿Cabe en GPU de consumo?**: sí; la medición de la model card se hizo con una GPU de consumo (RTX 4070 Ti) y el consumo de memoria del proceso es inferior a 500 MB en todas las precisiones medidas.
- **Opciones de despliegue**: ONNX Runtime con backends CUDA, CPU, NPU, WebNN y WASM; onnxruntime-web 1.30 o superior para navegador (importando `onnxruntime-web/webgpu` para WebGPU). No se mencionan vLLM, llama.cpp ni Ollama.
- **Latencia y throughput**: 43,2 runs/s (`fp32`, GPU), 39,9 runs/s (`fp16`, GPU), 11,3 runs/s (`q8`, CPU) y 17,9 runs/s (`q4`, CPU); «un run» es una llamada a cada componente con entradas grabadas, según la definición de la model card.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El repositorio puede considerarse, en cualquier caso, la versión ONNX del propio modelo base `UsefulSensors/moonshine-tiny-ar`, del cual hereda licencia y tarea pero del que se distingue por ofrecer múltiples precisiones y ejecución multiplataforma mediante ONNX Runtime.

## Limitaciones y advertencias

- El paquete solo cubre el idioma árabe; cualquier otro idioma queda fuera del alcance según la información disponible.
- La licencia es `other` con nombre `base-model-licence` y enlace al modelo base; las condiciones concretas de uso comercial no están detalladas en el repositorio ONNX y deben consultarse en la página de `UsefulSensors/moonshine-tiny-ar`.
- En `int16` no hay `decoder_with_past_model`; usar el de `fp16` como sustituto.
- En el navegador, la WebGPU del import plano de onnxruntime-web puede generar salidas incorrectas con algunos grafos `fp16`; hay que importar `onnxruntime-web/webgpu` (1.30 o superior).
- La fidelidad de `q4` frente a float32 es 0,978, la más baja de todas las variantes; en aplicaciones sensibles a la precisión conviene preferir `q8`, `fp16` o `fp32`.
- No hay datos de sesgos conocidos, riesgos de alucinación, benchmarks de calidad de transcripción ni información de entrenamiento en el repositorio, por lo que esas afirmaciones no pueden evaluarse con la información disponible.
- La memoria reportada es la del proceso con carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumirá más.

## Enlaces

- Hugging Face (repositorio ONNX): https://huggingface.co/Younicorn/moonshine-tiny-ar-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ar
- Licencia (en el modelo base): https://huggingface.co/UsefulSensors/moonshine-tiny-ar
