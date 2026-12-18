# Younicorn/punctuate-all-ONNX

## Resumen

`punctuate-all-ONNX` es la conversión a formato ONNX del modelo `kredor/punctuate-all`, un clasificador de tokens basado en XLM-RoBERTa cuya tarea es restaurar la puntuación en texto sin puntuar. El repositorio, publicado por el usuario Younicorn, reúne en un único espacio varias precisiones de los grafos ONNX (fp16, fp8, int16 y q4f16) junto con sus pesos externos, de modo que cualquier programa compatible con ONNX Runtime pueda cargarlos directamente.

El interés de esta ficha radica en que ofrece una alternativa lista para producción y para navegador (WebGPU y WASM) de un modelo multilingüe de puntuación, con métricas de fidelidad y rendimiento medidas sobre hardware concreto. La licencia MIT del modelo base se mantiene, lo que facilita su integración en pipelines comerciales.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas soportados más allá de los datos de evaluación que mencionan inglés y francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) para clasificación de tokens |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16 (pesos 4-bit, cómputo fp16) |
| Idiomas soportados | no disponible (evaluado en inglés y francés según la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `kredor/punctuate-all` es un XLM-RoBERTa configurado como `token-classification`, es decir, un encoder transformer que asigna una etiqueta de puntuación a cada token de entrada. Esta conversión no altera la arquitectura: genera grafos ONNX equivalentes en distintas precisiones numéricas, manteniendo los pesos externos junto a cada grafo (`onnx/{componente}_{precision}.onnx`).

La model card indica que los grafos en float32 son la referencia a partir de la cual se construyen las demás precisiones y no se publican. Las variantes que perdían calidad o no aportaban ganancias fueron eliminadas. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Restauración de puntuación en texto sin puntuar mediante clasificación de tokens.
- Ejecución en múltiples backends: Python, C++, C#, transformers.js, WebGPU y WASM a través de ONNX Runtime.
- Soporte de precisión reducida (fp16, fp8, int16, q4f16) para despliegue en GPU, CPU, NPU y navegador.
- Capacidad multilingüe heredada de XLM-RoBERTa, aunque la model card solo reporta métricas en inglés y francés.
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso; la tarea es exclusivamente de etiquetado de tokens.

## Casos de uso

- Normalización de transcripciones automáticas: aplicar el modelo sobre salidas de ASR sin puntuación para insertar comas y puntos antes de mostrarlas al usuario o almacenarlas en una base de datos.
- Preprocesado para pipelines de NLP: añadir puntuación a corpus de texto plano para mejorar el rendimiento de modelos posteriores de resumen, traducción o análisis sintáctico.
- Procesamiento en navegador: usar la variante q4f16 o fp16 con `onnxruntime-web` (WebGPU o WASM) para puntuar texto localmente sin enviar datos a un servidor, útil en editores web o herramientas de accesibilidad.
- Despliegue en dispositivos con NPU: emplear la variante int16 (A16W8) en plataformas con aceleradores de inferencia para tareas de edición de texto en tiempo real.
- Servicio de alto rendimiento en GPU: usar fp8 en TensorRT o CUDA para procesar lotes grandes de textos a más de 2000 textos por segundo, según las mediciones del autor.
- Limpieza de datasets históricos: puntuar automáticamente grandes volúmenes de texto extraído de fuentes sin formato para su publicación o análisis.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad (similitud coseno frente al grafo float32) y de calidad de puntuación (punct_f1) sobre los conjuntos fleurs-en y fleurs-fr. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

| Precisión | Tamaño | punct_f1 fleurs-en | punct_f1 fleurs-fr | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 555 MB | 80,14 % | 87,81 % | 1709,3 textos/s (GPU) | 809 MB |
| fp8 | 279 MB | 80,38 % | 87,12 % | 2140,6 textos/s | 740 MB |
| int16 | 856 MB | 80,14 % | 87,81 % | no medida | no medida |
| q4f16 | 433 MB | 80,22 % | 87,25 % | 1660,0 textos/s (GPU) | 631 MB |

La velocidad y memoria de fp8 corresponden a la ganancia sobre fp16 en TensorRT aplicada a la fila de fp16. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 631 MB (q4f16) y 809 MB (fp16) en carga ligera según las mediciones del autor; el pool de memoria por defecto de ONNX Runtime o lotes mayores incrementan el consumo.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) fue el hardware de referencia; fp8 requiere TensorRT o CUDA; int16 está orientado a NPU, CPU, WebNN y WASM.
- Cabe en GPU de consumo: sí, con menos de 1 GB de memoria en las precisiones medidas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30 o superior para WebGPU y WASM, TensorRT para fp8.
- Latencia y throughput: 1709,3 textos/s en fp16 (GPU), 2140,6 textos/s en fp8 y 1660,0 textos/s en q4f16, según las mediciones del autor.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con modelos alternativos de puntuación (parámetros, contexto, rendimiento y licencia de terceros). No disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni tasas de alucinación; al ser un clasificador de tokens, el riesgo de alucinación es bajo, pero puede asignar puntuación incorrecta en dominios atípicos.
- La model card solo reporta evaluación en inglés y francés; el comportamiento en otros idiomas de XLM-RoBERTa no está verificado.
- En navegador, la precisión fp16 con el proveedor WebGPU antiguo (importación `onnxruntime-web` sin `/webgpu`) puede dar salidas incorrectas; se requiere onnxruntime-web 1.30 o superior con `executionProviders: ["webgpu"]`.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad exacta sin reconstruirlos.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `kredor/punctuate-all`.
- El repositorio ocupa 2,9 GB en total; descargar todas las precisiones puede ser innecesario si solo se necesita una.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/punctuate-all-ONNX
- Modelo base: https://huggingface.co/kredor/punctuate-all
