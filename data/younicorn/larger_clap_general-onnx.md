# Younicorn/larger_clap_general-ONNX

## Resumen

Younicorn/larger_clap_general-ONNX es una colección de grafos ONNX cuantizados del modelo de audio CLAP (Contrastive Language-Audio Pretraining) `Xenova/larger_clap_general`, publicada por el usuario Younicorn. Reúne en un único repositorio todas las precisiones disponibles (fp16, int16, int8, q8, q4f16, mxfp4 y dos variantes propietarias "Youni Dynamic"), lo que permite cargar el modelo directamente desde cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM).

El modelo resuelve tareas de extracción de características de audio y clasificación zero-shot de audio: convierte clips de audio en embeddings comparables con texto, lo que habilita etiquetado semántico sin entrenamiento específico. Es relevante porque ofrece una ruta práctica para ejecutar un modelo de audio de gran tamaño (repositorio de 4,0 GB por las múltiples variantes) en CPU, GPU, NPU y navegador, con variantes desde 263 MB (yd-q4sf16) hasta 789 MB (fp16) por programa cargado.

La arquitectura subyacente es CLAP (codificadores de audio y texto contrastivos) en su variante "larger", con pipeline de `feature-extraction`. No se dispone de datos sobre número de parámetros, longitud de contexto ni idiomas en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP (Contrastive Language-Audio Pretraining); grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 estático (W8A8), q8 dinámico, yd-q4mf16 (4,85 bits promedio), yd-q4sf16 (4,5 bits promedio), q4f16, mxfp4 (FP4 en bloques de 32) |
| Idiomas soportados | no disponible |
| Licencia | other (base-model-licence, heredada de Xenova/larger_clap_general) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) en `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base es CLAP en versión "larger", un modelo contrastivo que empareja representaciones de audio y texto en un espacio común, lo que permite clasificación zero-shot de audio y extracción de embeddings. Este repositorio no reentrena el modelo: distribuye los grafos ONNX generados a partir de `Xenova/larger_clap_general`, organizados por componente y precisión (`onnx/{component}_{precision}.onnx`), con los pesos externos adyacentes.

Las precisiones incluidas son fp16 (pesos y cómputo float16), int16 (activaciones int16, pesos int8), int8 estático (W8A8), q8 dinámico, q4f16 (pesos de 4 bits con cómputo float16), mxfp4 (pesos FP4 en bloques de 32 con escala compartida, formato OCP Microscaling) y dos variantes propias "Youni Dynamic" (yd-q4mf16 de 4,85 bits promedio y yd-q4sf16 de 4,5 bits promedio, con cómputo float16). Según el autor, las variantes que perdían calidad o no aportaban ganancia fueron eliminadas; los grafos float32 de referencia no se publican. No se proporcionan datos sobre tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Extracción de características de audio: genera embeddings a partir de clips de audio.
- Clasificación zero-shot de audio, con etiquetas en lenguaje natural.
- Clasificación de eventos sonoros (evaluada en ESC-50 en la model card).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador con onnxruntime-web 1.30 o posterior (WebGPU y WASM).
- Ejecución en NPU, TensorRT, WebNN, CPU y GPU según la precisión elegida.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo.

## Casos de uso

- Etiquetado zero-shot de archivos de audio: el modelo permite asignar categorías descritas en texto a clips sin entrenamiento adicional, útil para organizar archivos de sonido o librerías de efectos.
- Moderación de contenido sonoro: clasificación de clips en categorías definidas por el operador para filtrar audio en plataformas de contenido generado por usuarios.
- Clasificación de eventos sonoros en dispositivos: al existir variantes int8, q8 y q4f16 aptas para CPU, NPU y WASM, se puede ejecutar en dispositivos embebidos o navegador para detección de eventos acústicos (ESC-50 es el benchmark reportado).
- Indexación y búsqueda semántica de audio: los embeddings de audio pueden almacenarse en un índice vectorial y consultarse mediante texto, habilitando búsqueda de sonido por descripción.
- Procesamiento en navegador: con onnxruntime-web 1.30 o posterior en WebGPU o WASM, permite clasificación de audio en el cliente sin enviar los datos a un servidor.
- Integración en pipelines de datos a escala: la variante q8 (406 MB, 4,1 runs/s en CPU según el autor) permite procesar lotes de audio en servidores sin GPU.
- Investigación en audio: como modelo de referencia cuantizado para trabajar con el espacio CLAP en entornos con recursos limitados.

## Benchmarks y rendimiento

Datos de calidad y rendimiento reportados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud del coseno respecto al grafo float32; la calidad en ESC-50 es top-1. Una ejecución es una llamada de todos los componentes sobre entradas grabadas.

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 789 MB | ESC-50 top1 86,00 % | 11,9 runs/s (GPU) | 1.167 MB |
| int16 | 645 MB | ESC-50 top1 85,33 % | no medido | no medido |
| int8 | 644 MB | fidelidad a float32: 0,982 | 3,6 runs/s (CPU) | 805 MB |
| q8 | 406 MB | ESC-50 top1 85,33 % | 4,1 runs/s | 653 MB |
| yd-q4mf16 | 280 MB | ESC-50 top1 87,67 % | 11,7 runs/s (GPU) | 587 MB |
| yd-q4sf16 | 263 MB | ESC-50 top1 86,67 % | 11,6 runs/s (GPU) | 569 MB |
| q4f16 | 351 MB | ESC-50 top1 86,67 % | 11,7 runs/s (GPU) | 641 MB |
| mxfp4 | 335 MB | ESC-50 top1 87,33 % | no medido | no medido |

Notas del autor: mxfp4 no tiene kernels de cómputo FP4 en ONNX Runtime 1.29 en la máquina de pruebas, por lo que su calidad se midió decodificando los pesos a float16; está pensado para GPU con cómputo FP4. Los tamaños corresponden a lo que carga un programa (un decodificador fusionado o su par dividido, no ambos).

## Requisitos de hardware

- Memoria del proceso en carga ligera: entre 569 MB (yd-q4sf16) y 1.167 MB (fp16) según el autor; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- Variantes ejecutables en GPU, CPU y WASM: fp16, yd-q4mf16, yd-q4sf16 y q4f16.
- Variantes para CPU y WASM: q8. Variantes para NPU, CPU, WebNN y WASM: int16. int8 apta para NPU, TensorRT, CPU, WebNN y WASM. mxfp4 orientada a TensorRT y CPU (y GPU con kernels FP4).
- Cabe holgadamente en cualquier GPU de consumo: la variante fp16 requiere menos de 1,2 GB de memoria del proceso, por debajo de GPUs como RTX 4070 Ti (12 GB, usada en las pruebas), y las variantes cuantizadas bajan de 600 MB.
- Despliegue: ONNX Runtime 1.29 en Python, C++, C#; transformers.js en navegador; onnxruntime-web 1.30 o posterior con WebGPU o WASM.
- Rendimiento medido: 11,9 runs/s en GPU con fp16, 11,7 runs/s con q4f16 y yd-q4mf16, 3,6 runs/s en CPU con int8 y 4,1 runs/s con q8. Throughput en GPU para int16, int8, q8 y mxfp4 no disponible.
- No se reportan opciones ni rendimientos para vLLM, llama.cpp, Ollama o TGI; el modelo no es de texto y no se documenta su ejecución con esos frameworks.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño de carga | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/larger_clap_general-ONNX | ONNX cuantizado (8 precisiones) | 263–789 MB | ESC-50 top1 85,33–87,67 % | other (base-model-licence) | Hugging Face, 108 descargas |
| Xenova/larger_clap_general | Modelo base | no disponible | no disponible | other (base-model-licence) | Hugging Face |
| Otra alternativa CLAP (laion/larger_clap_general u otros) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de números de parámetros ni de benchmarks de otras alternativas para una comparación cuantitativa más allá del modelo base.

## Limitaciones y advertencias

- La licencia es "other" con nombre `base-model-licence` y enlace al modelo base `Xenova/larger_clap_general`; las condiciones para uso comercial no están detalladas en la información disponible y deben consultarse en el repositorio del modelo base.
- No se indican sesgos conocidos ni idiomas soportados en la información disponible.
- La calidad evaluada se limita a ESC-50 (clasificación de eventos sonoros) y a la fidelidad respecto a float32 en el caso de int8; no hay datos de rendimiento en otras tareas de audio.
- mxfp4 no tiene la velocidad ni la memoria medidas en las condiciones de prueba; su uso en producción depende de disponer de kernels FP4 en el runtime y el hardware.
- Las variantes "Youni Dynamic" (yd-q4mf16, yd-q4sf16) son esquemas propietarios del autor, no estándar de cuantización; su reproducibilidad con otras herramientas no está documentada.
- Los grafos float32 de referencia no se publican, por lo que no es posible recalcular la fidelidad a partir del repositorio.
- La ejecución en navegador requiere onnxruntime-web 1.30 o posterior; versiones anteriores no están garantizadas.
- El consumo de memoria indicado es el de carga ligera; en producción con batch mayor o pool por defecto debe preverse margen adicional.
- No se documentan capacidades de razonamiento, generación de texto ni agentes; el uso debe limitarse a extracción de características y clasificación de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/larger_clap_general-ONNX
- Modelo base: https://huggingface.co/Xenova/larger_clap_general
- Enlace de licencia: https://huggingface.co/Xenova/larger_clap_general
