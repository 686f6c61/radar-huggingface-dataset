# Younicorn/punctuation_fullstop_truecase_english-ONNX

## Resumen

`punctuation_fullstop_truecase_english-ONNX` es una conversión a formato ONNX del modelo `1-800-BAD-CODE/punctuation_fullstop_truecase_english`, publicado por el usuario Younicorn. Se trata de un modelo de token classification orientado a la restauración de puntuación (incluido el punto final), la mayúscula verdadera (*true-casing*) y la detección de fronteras de frase en texto en inglés. El modelo base no se detalla en la información disponible, pero el pipeline declarado es `token-classification` y el idioma objetivo es únicamente el inglés.

La relevancia de este repositorio está en que empaqueta el modelo base en múltiples precisiones (fp32, fp16, yd-q10f16, fp8, int16, q8 y mxfp4) dentro de un mismo conjunto de grafos ONNX, de modo que cualquier runtime compatible con ONNX Runtime puede cargarlos directamente, desde Python o C++ hasta navegadores con WebGPU/WASM. El repositorio ocupa 0,9 GB en total y el autor documenta métricas de calidad, fidelidad, velocidad y memoria para cada precisión sobre una RTX 4070 Ti de 12 GB y un Intel i7-8700K.

El modelo resuelve un problema clásico de posprocesado de ASR (reconocimiento automático del habla) y de normalización de texto: reconstruir puntuación, mayúsculas y finales de frase en transcripciones sin puntuar. Al estar cuantizado en varias precisiones y disponible en ONNX, es adecuado tanto para servidores como para despliegue en navegador o dispositivos con NPU. Fue creado el 12 de diciembre de 2026 y actualizado el 31 de diciembre de 2026; cuenta con 284 descargas y 0 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: `1-800-BAD-CODE/punctuation_fullstop_truecase_english`) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp32, fp16, yd-q10f16 (10 bits dinámicos Youni), fp8 (E4M3 W8A8), int16 (A16W8), q8 (int8 dinámico W8A8), mxfp4 (4 bits en bloques de 32, OCP Microscaling) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indica si es un transformer estándar (BERT-like, RoBERTa, DeBERTa, etc.), el número de parámetros, la longitud de contexto ni los datos de entrenamiento. Lo único documentado es el pipeline declarado (`token-classification`), el idioma (`en`) y las etiquetas asociadas a la tarea: `punctuation`, `true-casing` y `sentence-boundary-detection`.

La innovación técnica destacable de este repositorio no está en el modelo base, sino en el empaquetado multi-precisión: un mismo grafo ONNX exportado a siete precisiones distintas, con pesos externos adyacentes (`*.onnx_data`), de forma que un mismo programa ONNX Runtime puede cargar la variante óptima según el hardware. Las precisiones documentadas, con sus tamaños, calidad (punct_f1 sobre fleurs-en), fidelidad respecto a float32, velocidad y memoria, son:

| Precisión | Tamaño | Plataformas | Calidad (punct_f1, %) | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 210 MB | GPU, CPU, WebGPU, WASM | 80,34 | referencia | 2890,7 textos/s (GPU) | 457 MB |
| fp16 | 105 MB | GPU, CPU, WebGPU, WASM | 80,16 | 1,000 | 3100,7 textos/s (GPU) | 365 MB |
| yd-q10f16 | 68 MB | GPU, CPU, WASM | 80,29 | 1,000 | 3410,8 textos/s (GPU) | 329 MB |
| fp8 | 53 MB | TensorRT, CUDA | 80,53 | 0,993 | 2954,6 textos/s | 300 MB |
| int16 | 152 MB | NPU, CPU, WebNN, WASM | 80,43 | 0,998 | no dispon. | no dispon. |
| q8 | 53 MB | CPU, WASM | 80,09 | 0,995 | 218,2 textos/s (CPU) | 106 MB |
| mxfp4 | 77 MB | TensorRT, CPU | 81,41 | 0,986 | no dispon. | no dispon. |

Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas del repositorio. La fidelidad se mide como similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = idéntico). Para fp8, la velocidad y memoria indicadas son su ganancia frente a fp16 en TensorRT aplicada a la fila de fp16. Para mxfp4 no se reportan velocidad ni memoria porque ONNX Runtime 1.29 no contiene kernels capaces de computar 4 bits en la máquina de pruebas; la calidad se midió decodificando los mismos pesos a float16.

## Capacidades

- Restauración de puntuación en inglés: añade comas, puntos, signos de interrogación y exclamación sobre texto sin puntuar.
- Inserción del punto final (*fullstop*) en transcripciones que carecen de él.
- *True-casing*: convierte texto en minúsculas a la capitalización correcta de nombres propios y inicios de frase.
- Detección de fronteras de frase en el flujo de tokens de entrada.
- Token classification: el modelo devuelve etiquetas por token, adecuado para pipelines de posprocesado secuencial.
- Compatible con ONNX Runtime en Python, C++, C# y `transformers.js`.
- Ejecución en navegador mediante `onnxruntime-web` 1.30 o superior (WebGPU y WASM); WASM funciona desde cualquiera de los imports, pero WebGPU correcto exige `onnxruntime-web/webgpu`.
- No se documentan capacidades de tool calling, generación de código, razonamiento multi-paso ni multimodalidad, y no corresponden al tipo de modelo (clasificación de tokens en una sola pasada).

## Casos de uso

- Posprocesado de transcripciones de ASR en inglés: dado un flujo de tokens sin puntuación generado por un motor de reconocimiento de voz, el modelo inserta puntos, comas, mayúsculas y fronteras de frase; con ~219 textos/s sobre CPU en q8 es viable en servicios de transcripción de bajo coste.
- Despliegue en navegador de herramientas de accesibilidad: usando Wasm o WebGPU con `onnxruntime-web` 1.30+, se puede puntuar texto escrito sin puntuación en el cliente sin enviar el contenido a un servidor, útil en editores web o asistentes de escritura.
- Normalización de corpus para entrenamiento de modelos de lenguaje: añadir puntuación y casing a texto minúsculo o sin puntuar antes de la tokenización, mejorando la calidad de datos a bajo coste computacional.
- Subtitulado automático: los subtítulos generados por ASR suelen carecer de puntuación; el modelo los convierte en frases legibles con finales de frase, ejecutándose en GPU con fp16 a más de 3000 textos/s en una RTX 4070 Ti.
- Limpieza de texto extraído de PDFs, OCR o formularios: reconstruye puntuación perdida en flujos documentales, con la variante int16 orientada a NPU si la plataforma de inferencia es un edge device.
- Transcripción en tiempo real en dispositivos sin GPU dedicada: la variante q8 (53 MB, 106 MB de memoria, 218 textos/s en CPU) permite integrar el modelo en un portátil o un contenedor de CPU modesto junto a un motor ASR.
- Evaluación de calidad de pipelines ASR: dado que el autor publica calidad (punct_f1) por precisión sobre fleurs-en, sirve como referencia para comparar configuraciones de despliegue y comprobar la degradación introducida por cuantización.

## Benchmarks y rendimiento

Los únicos datos de benchmark publicados en la información disponible son los de la tabla de precisiones: calidad medida como `punct_f1` sobre `fleurs-en` (un rango de 80,09 % a 81,41 % según la precisión), fidelidad coseno frente a float32 (0,986 en mxfp4 hasta 1,000 en fp16 y yd-q10f16), velocidad en textos/s y memoria del proceso. Medidos sobre una NVIDIA RTX 4070 Ti de 12 GB con CUDA y un Intel i7-8700K, con ONNX Runtime 1.29 (CPU para las precisiones diseñadas para ella).

| Precisión | punct_f1 (fleurs-en) | Fidelidad vs fp32 | Velocidad | Memoria |
|---|---|---|---|---|
| fp32 | 80,34 % | 1,000 (referencia) | 2890,7 textos/s (GPU) | 457 MB |
| fp16 | 80,16 % | 1,000 | 3100,7 textos/s (GPU) | 365 MB |
| yd-q10f16 | 80,29 % | 1,000 | 3410,8 textos/s (GPU) | 329 MB |
| fp8 | 80,53 % | 0,993 | 2954,6 textos/s | 300 MB |
| int16 | 80,43 % | 0,998 | no disponible | no disponible |
| q8 | 80,09 % | 0,995 | 218,2 textos/s (CPU) | 106 MB |
| mxfp4 | 81,41 % | 0,986 | no disponible | no disponible |

No se han publicado resultados de benchmarks del modelo base (MMLU, GLUE, F1 por etiqueta, etc.) en la información disponible.

## Requisitos de hardware

- Memoria del proceso según precisión (en carga ligera): 457 MB en fp32, 365 MB en fp16, 329 MB en yd-q10f16, 300 MB en fp8 y 106 MB en q8. Lotes mayores o el pool de memoria por defecto de ONNX Runtime aumentan el consumo.
- Tamaño en disco de un grafo individual entre 53 MB (fp8, q8) y 210 MB (fp32); el repositorio completo ocupa 0,9 GB porque incluye todas las variantes.
- Caben en cualquier GPU de consumo actual, incluso en tarjetas con 4 GB o menos, y en CPU. El autor probó con una RTX 4070 Ti (12 GB) e Intel i7-8700K.
- Precisión recomendada según destino: fp16 o yd-q10f16 para GPU y WebGPU; q8 para CPU y WASM; fp8 para TensorRT/CUDA; int16 para NPU, WebNN, CPU o WASM; mxfp4 para GPUs con capacidad de cómputo FP4 (TensorRT); fp32 como referencia o en entornos sin soporte de medias precisiones.
- Runtimes de despliegue: ONNX Runtime (Python, C++, C#, C), `onnxruntime-web` (1.30 o superior para WebGPU y WASM) y `transformers.js`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de clasificación de tokens.
- Throughput medido: entre 218,2 textos/s (q8 en CPU) y 3410,8 textos/s (yd-q10f16 en GPU). No se proporciona latencia por petición ni tiempo de arranque.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Younicorn/punctuation_fullstop_truecase_english-ONNX` | no disponible | no disponible | apache-2.0 | Hugging Face (ONNX) | 7 precisiones, hasta 3410,8 textos/s en GPU, punt_f1 ≈ 80,1-81,4 % |
| `1-800-BAD-CODE/punctuation_fullstop_truecase_english` (base) | no disponible | no disponible | apache-2.0 | Hugging Face | Modelo base del que procede este repositorio |
| Otros modelos de puntuación | no disponible | no disponible | no disponible | no disponible | Sin datos en la información disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al estar orientado solo al inglés, no cubre otras lenguas.
- Riesgo de alucinación: como clasificador de tokens no genera texto libre, pero puede insertar puntuación incorrecta en fronteras ambiguas; su calidad de puntuación ronda el 80 % de F1 (fleurs-en), lo que implica errores en una quinta parte de los casos evaluados.
- Restricciones de idioma y contexto: solo inglés (`en`); la longitud de contexto no está documentada, por lo que el particionado de entradas largas en segmentos queda a cargo del usuario.
- En WebGPU, el import plano `onnxruntime-web` usa el proveedor antiguo y puede devolver salidas erróneas en grafos fp16; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- La variante `mxfp4` no tiene kernels de cómputo 4 bits en ONNX Runtime 1.29: solo es utilizable de forma nativa en GPUs con capacidad FP4; calidad medida tras decodificar a fp16, sin datos de velocidad ni memoria.
- `fp8` requiere TensorRT o CUDA, no se ejecuta en CPU ni WASM.
- Licencia apache-2.0: permisiva para uso comercial, con atribución y aviso de licencia; el autor indica que hereda la del modelo base.
- En producción conviene validar la precisión elegida con datos propios: la fidelidad coseno de las variantes cuantizadas (0,986-0,998) no garantiza la misma punt_f1 que se observa en la tabla sobre fleurs-en.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/punctuation_fullstop_truecase_english-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios ni demos.
