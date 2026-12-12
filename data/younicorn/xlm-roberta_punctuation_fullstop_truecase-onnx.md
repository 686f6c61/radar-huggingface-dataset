# Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX

## Resumen

El modelo `Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX` es una distribucion en formato ONNX del modelo `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase`, un sistema de restauracion de puntuacion y mayusculas (truecasing) basado en XLM-RoBERTa. Lo publica el usuario Younicorn y su aportacion principal no es un modelo nuevo, sino un paquete de grafos ONNX precompilados en multiples precisiones (fp16, fp8, int16, mxfp4, q4f16, q8, q8f16) que cubren GPU, WebGPU, CUDA, TensorRT, NPU, CPU y wasm.

La tarea que resuelve es la repuntuacion de texto sin formato: dado un flujo de palabras sin puntuacion ni mayusculas (tipico de salidas ASR, transcripciones o texto normalizado), el modelo inserta comas, puntos, signos de interrogacion y exclamacion, y restaura las mayusculas. Es una pieza de preprocesado y postprocesado muy comun en pipelines de reconocimiento de voz y en la normalizacion de corpus.

La relevancia de esta version concreta esta en el empaquetado: permite cargar el modelo con cualquier programa de ONNX Runtime sin necesidad de exportar desde PyTorch, con pesos externos incluidos y con metricas de calidad y consumo medidas por precision. El repositorio pesa 3,3 GB e incluye todos los grafos y sus pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) con cabecera de clasificacion por token |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4, q4f16, q8 (dinamica), q8f16 |
| Idiomas soportados | no disponibles (el modelo base es multilingue XLM-RoBERTa; los benchmarks citados son fleurs-en y fleurs-fr) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder XLM-RoBERTa con una cabeza de clasificacion por token que predice, para cada token de entrada, la etiqueta de puntuacion y capitalizacion que le corresponde. La version publicada aqui es unicamente la exportacion a ONNX: no se aportan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico ajuste fino con RLHF o DPO, por lo que esos datos deben consultarse en la model card del modelo base.

La innovacion tecnica de este repositorio es la cobertura de precisiones: cada componente se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos al lado, de modo que un mismo artefacto sirve para GPU (fp16, q4f16, q8f16), WebGPU, CUDA/TensorRT (fp8, mxfp4), NPU (int16), CPU (q8) y wasm. Los grafos float32 de referencia no se publican; el resto se construyen a partir de ellos, y las variantes que perdian calidad se eliminaron en lugar de listarse.

## Capacidades

- Restauracion de puntuacion: insercion de comas, puntos, interrogaciones y exclamaciones en texto sin puntuar.
- Truecasing: restauracion de mayusculas al inicio de frase y en nombres propios.
- Procesamiento por tokens con salida a nivel de token, apto para alinearse con transcripciones ASR.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, wasm.
- Capacidad multilingue heredada del modelo base XLM-RoBERTa (idiomas exactos no disponibles).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Postprocesado de transcripciones ASR: se aplica sobre la salida de un sistema de reconocimiento de voz para insertar puntuacion y mayusculas antes de mostrarla al usuario; la version q8 permite ejecutarlo en CPU junto al motor ASR.
- Normalizacion de corpus para entrenamiento: repuntuar grandes volumenes de texto sin formato antes de usarlos en el preentrenamiento o ajuste de modelos de lenguaje.
- Subtitulado automatico: restaurar puntuacion en subtitulos generados por ASR para mejorar la legibilidad y el troceado por frases.
- Procesamiento en el navegador: con los grafos fp16 o q4f16 y WebGPU se puede repuntuar texto en cliente sin enviar datos a un servidor.
- Despliegue en dispositivos de borde: la precision int16 esta pensada para NPU y q8 para CPU, lo que permite integrar la repuntuacion en dispositivos con recursos limitados.
- Pipelines de alta throughput: con 2138,6 items/s en fp16 sobre una RTX 4070 Ti, es adecuado para procesar lotes masivos de documentos o historiales de chat.
- Servicios de accesibilidad: mejora de la legibilidad de texto generado por dictado o lectores de pantalla.

## Benchmarks y rendimiento

Metricas publicadas por el autor, medidas sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. La calidad se mide como `punct_f1` (mayor es mejor) en los conjuntos fleurs-en y fleurs-fr.

| Precision | Tamano | Ejecuta en | fleurs-en (punct_f1) | fleurs-fr (punct_f1) | Velocidad (items/s) | VRAM |
|---|---|---|---|---|---|---|
| fp16 | 556 MB | GPU, WebGPU | 83,26 % | 88,87 % | 2138,6 | 871 MB |
| fp8 | 279 MB | CUDA, TensorRT | 83,35 % | 88,61 % | no disponible | no disponible |
| int16 | 857 MB | NPU | 83,62 % | 88,83 % | no disponible | no disponible |
| mxfp4 | 431 MB | TensorRT (FP4), compiladores | 82,83 % | 88,29 % | no disponible | no disponible |
| q4f16 | 434 MB | GPU, WebGPU | 84,01 % | 86,34 % | 1942,2 | 682 MB |
| q8 | 279 MB | CPU | 82,82 % | 87,77 % | no disponible | no disponible |
| q8f16 | 476 MB | GPU, wasm | 83,33 % | 88,72 % | 1820,7 | 761 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos de repuntuacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 682 MB (q4f16) y 871 MB (fp16) segun las mediciones del autor en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con soporte CUDA u ONNX Runtime; el autor midio sobre RTX 4070 Ti. Para fp8 se requiere hardware con soporte FP8 y TensorRT; para mxfp4, GPU con soporte FP4.
- Cabe holgadamente en GPU de consumo: los grafos de 279-857 MB se ejecutan en tarjetas de 8 GB o menos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, wasm), WebGPU via transformers.js, TensorRT para fp8 y mxfp4, runtime de NPU para int16.
- Throughput medido: 2138,6 items/s en fp16, 1942,2 items/s en q4f16 y 1820,7 items/s en q8f16 sobre RTX 4070 Ti. No hay cifras de latencia ni de throughput en CPU publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX | no disponible | no disponible | apache-2.0 | ONNX (multiples precisiones) | Version empaquetada para ONNX Runtime |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | no disponible | no disponible | apache-2.0 | safetensors/PyTorch | Modelo base original |
| Otros modelos de repuntuacion basados en XLM-R | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un modelo discriminativo de etiquetado por token: no genera texto libre ni razona; no debe emplearse para tareas generativas.
- La calidad depende del dominio y del idioma; las metricas publicadas solo cubren fleurs-en y fleurs-fr, sin datos para castellano.
- Riesgo de errores en texto con estructura atipica (listas, codigo, tablas) donde la puntuacion convencional no aplica.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las mediciones de fidelidad del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de su comportamiento.
- Licencia apache-2.0 heredada del modelo base, permisiva para uso comercial; conviene verificar los terminos del modelo original.
- No se documentan sesgos especificos ni limitaciones de longitud de contexto en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
