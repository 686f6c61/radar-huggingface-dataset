# Younicorn/fullstop-punctuation-multilang-large-ONNX

## Resumen

Younicorn/fullstop-punctuation-multilang-large-ONNX es una reedición en formato ONNX del modelo oliverguhr/fullstop-punctuation-multilang-large, un clasificador de tokens basado en XLM-RoBERTa large (etiqueta `xlm-roberta` en los tags) especializado en restaurar signos de puntuación en texto sin puntuar. El problema que resuelve es la predicción automática de puntuación —puntos, comas, signos de interrogación y exclamación— sobre transcripciones de voz o texto plano, una tarea habitual en pipelines de ASR y normalización de texto.

El valor diferencial de este repositorio no está en el modelo base, sino en la distribución: reúne en un único paquete múltiples precisiones ONNX (fp16, fp8, int16, q8, q4f16, mxfp4 y una variante propia `yd-q4sf16` de 4,5 bits de media) con pesos externos en ficheros `.onnx_data`, de modo que cualquier runtime de ONNX —Python, C++, C#, transformers.js o navegador— puede cargarlas directamente. El repositorio ocupa 7,1 GB en total y la licencia es MIT, heredada del modelo original.

La relevancia actual radica en que permite desplegar un modelo multilingüe de etiquetado de tokens con calidad casi idéntica al float32 en entornos sin PyTorch, incluyendo WebGPU y WASM en el navegador, con variantes desde 351 MB hasta 1.332 MB según el compromiso entre tamaño, memoria y velocidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa large (transformer encoder), tarea de token-classification |
| Parámetros totales | no disponible (el modelo base es XLM-RoBERTa large; no se indica el recuento exacto en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 dinámico, yd-q4sf16 (4,5 bits medios, cómputo fp16), q4f16 (pesos 4 bits, cómputo fp16), mxfp4 (flotantes de 4 bits en bloques de 32) |
| Idiomas soportados | en, de, fr, it, multilingual |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); tamaño total del repo 7,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un XLM-RoBERTa large configurado como clasificador de tokens: recibe una secuencia de texto y asigna a cada token una etiqueta de puntuación. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esos datos corresponden al modelo base oliverguhr/fullstop-punctuation-multilang-large y no se reproducen en esta ficha.

La innovación técnica de este repositorio es la ingeniería de cuantización y empaquetado: cada componente se publica en siete precisiones distintas, con métricas de fidelidad (similitud coseno frente al grafo float32), velocidad y memoria medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan. Los grafos float32 de referencia no se publican.

## Capacidades

- Predicción de puntuación a nivel de token (token-classification) sobre texto sin puntuar.
- Restauración de puntos, comas y signos de interrogación y exclamación en transcripciones.
- Soporte multilingüe en inglés, alemán, francés e italiano, más etiqueta `multilingual`.
- Ejecución en ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador mediante WebGPU (onnxruntime-web 1.30 o posterior, importando `onnxruntime-web/webgpu`) y mediante WASM.
- Variantes optimizadas para GPU (fp16, fp8, q4f16), CPU (q8, int16), NPU (int16, WebNN) y TensorRT (fp8, mxfp4).
- No dispone de tool calling, modo agente, visión, audio ni razonamiento multi-paso: es exclusivamente un clasificador de tokens.

## Casos de uso

- Puntuación de transcripciones ASR: tras un sistema de reconocimiento de voz que devuelve texto sin signos, el modelo etiqueta cada token con su puntuación y se reconstruye el texto legible. La variante q8 (329 MB de memoria, 9,8 textos/s en CPU) es adecuada para servidores sin GPU.
- Subtitulado y post-procesado de vídeo: inserción de puntuación en subtítulos generados automáticamente antes de su publicación, usando fp16 en GPU a 892,4 textos/s.
- Normalización de texto en pipelines de datos: limpieza y puntuación de corpus multilingües (en, de, fr, it) antes de indexarlos o entrenar otros modelos.
- Aplicaciones web en el navegador: con onnxruntime-web 1.30 o posterior y el proveedor WebGPU, se puede puntuar texto en cliente sin enviar datos a un servidor, usando yd-q4sf16 (351 MB) o fp16.
- Integración en aplicaciones de escritorio C++/C#: carga directa de los grafos ONNX con pesos externos, sin dependencia de PyTorch, para funciones de accesibilidad o dictado.
- Despliegue en dispositivos con NPU: la variante int16 (A16W8) está pensada para NPU, CPU, WebNN y WASM.
- Servicio de alto rendimiento con TensorRT: la variante fp8 alcanza 1.123,9 textos/s según la estimación del autor (ganancia de fp8 sobre fp16 en TensorRT aplicada a la fila fp16).

## Benchmarks y rendimiento

El autor publica métricas de calidad (punct_f1 sobre fleurs-en y fleurs-fr), velocidad y memoria por precisión:

| Precisión | Tamaño | Ejecuta en | punct_f1 fleurs-en | punct_f1 fleurs-fr | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 1.118 MB | GPU, CPU, WebGPU, WASM | 67,43 % | 64,87 % | 892,4 textos/s (GPU) | 1.273 MB |
| fp8 | 561 MB | TensorRT, CUDA | 67,43 % | 64,87 % | 1.123,9 textos/s | 991 MB |
| int16 | 1.332 MB | NPU, CPU, WebNN, WASM | 67,43 % | 64,87 % | no disponible | no disponible |
| q8 | 561 MB | CPU, WASM | 67,26 % | 64,87 % | 9,8 textos/s | 329 MB |
| yd-q4sf16 | 351 MB | GPU, CPU, WebGPU, WASM | 67,43 % | 64,87 % | 870,0 textos/s (GPU) | 555 MB |
| q4f16 | 684 MB | GPU, CPU, WebGPU, WASM | 67,88 % | 64,87 % | 877,9 textos/s (GPU) | 873 MB |
| mxfp4 | 675 MB | TensorRT, CPU | 66,43 % | 64,87 % | no disponible | no disponible |

Notas del autor: la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila fp16; la calidad de mxfp4 se midió decodificando los mismos pesos a float16 porque ONNX Runtime 1.29 no tiene kernel de FP4 en la máquina de pruebas, por lo que no se reporta velocidad ni memoria. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Memoria en inferencia: entre 329 MB (q8 en CPU) y 1.273 MB (fp16 en GPU) según la precisión; yd-q4sf16 requiere 555 MB y q4f16 873 MB.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti de 12 GB; fp8 y mxfp4 están orientadas a TensorRT/CUDA y a GPUs que computen FP4.
- Cabe en GPU de consumo: sí, todas las variantes caben holgadamente en una RTX 4070 Ti; no se reportan pruebas en GPUs de gama inferior.
- CPU: q8 e int16 están diseñadas para CPU; el autor midió con un Intel i7-8700K.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30 o posterior con WebGPU, WASM, WebNN, TensorRT y NPU.
- Latencia y throughput: 892,4 textos/s (fp16, GPU), 870,0 textos/s (yd-q4sf16, GPU), 877,9 textos/s (q4f16, GPU), 1.123,9 textos/s (fp8, TensorRT, estimado) y 9,8 textos/s (q8, CPU).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/fullstop-punctuation-multilang-large-ONNX | ONNX cuantizado (7 precisiones) | no disponible | punct_f1 64,87-67,88 % (fleurs) | MIT | Hugging Face, 92 descargas |
| oliverguhr/fullstop-punctuation-multilang-large | Modelo base (PyTorch/transformers) | no disponible | referencia del que deriva este repo | MIT | Hugging Face |
| Otros modelos de puntuación multilingüe | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada en la información es el modelo base original, del que este repositorio es una conversión y cuantización; no se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- Es un modelo de clasificación de tokens, no generativo: no responde preguntas ni genera texto; solo asigna etiquetas de puntuación.
- La información disponible no documenta sesgos específicos ni tasas de error más allá de los punct_f1 publicados (66,43-67,88 % en fleurs-en y 64,87 % en fleurs-fr).
- Los idiomas cubiertos son inglés, alemán, francés e italiano; no hay garantía de calidad en castellano ni en otras lenguas.
- La longitud de contexto no está documentada; el límite vendrá impuesto por XLM-RoBERTa large, pero no se especifica aquí.
- En navegador, la importación simple `onnxruntime-web` usa un proveedor WebGPU antiguo en el que las capas de 8 bits (yd-q4sf16) no cargan y algunos grafos fp16 dan salidas incorrectas; es obligatorio importar `onnxruntime-web/webgpu` con versión 1.30 o posterior.
- mxfp4 no tiene kernel de cómputo FP4 en ONNX Runtime 1.29; su calidad se midió decodificando a float16 y no hay datos de velocidad ni memoria.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir la comparación de fidelidad localmente sin reconstruirlos.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base oliverguhr/fullstop-punctuation-multilang-large, de la que se hereda.
- El repositorio tiene 92 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 12 de diciembre de 2026) con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/fullstop-punctuation-multilang-large-ONNX
- Modelo base: https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large
