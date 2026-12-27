# Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX

## Resumen

`Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX` es una conversión a formato ONNX del modelo `pszemraj/long-t5-tglobal-base-16384-book-summary`, un LongT5 (variante de T5 con atención global eficiente) fine-tuneado para resumen de documentos largos y libros. Lo publica el usuario Younicorn en diciembre de 2026 y distribuye en un único repositorio varias precisiones (fp16, q8f16, fp8, int16, q4f16) con pesos externos en archivos `.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente.

El modelo resuelve el problema del resumen de entradas muy largas (hasta 16 384 tokens de contexto) con un encoder-decoder de tipo transformer de unos 247 millones de parámetros en su versión base, adaptado y destilado para tareas de resumen long-form. Su relevancia práctica está en que las versiones cuantizadas reducen el tamaño a entre 258 MB y 699 MB, permitiendo ejecución en GPU de consumo, CPU y navegador (WASM y WebGPU) con pérdidas de calidad medidas frente al grafo original en float32.

El repositorio ocupa 4,1 GB e incluye todas las precisiones, además de soporte declarado para Rust, 4-bit y 8-bit, y despliegues en dispositivos de borde vía NPU, WebNN y WASM. Es una ficha orientada a desarrolladores que necesitan un resumidor de documentos largos autocontenido y portable fuera de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LongT5 (encoder-decoder transformer con atención global eficiente, variante tglobal) |
| Parametros totales | no disponible en la información proporcionada (modelo base T5-base de 247 millones de parámetros activo como referencia) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16 384 tokens |
| Tipos de cuantizacion | fp16, q8f16 (8-bit peso / fp16 compute), fp8 (E4M3, W8A8), int16 (A16W8), q4f16 (4-bit peso / fp16 compute) |
| Idiomas soportados | no disponible en la información proporcionada (el modelo base es principalmente inglés) |
| Licencia | apache-2.0-and-bsd-3-clause |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), un archivo por componente y precisión (`onnx/{component}_{precision}.onnx`) |

## Arquitectura y entrenamiento

LongT5 sustituye la atención local por enteros transitorios (transient global attention) e implementa la variante "tglobal", que emula una atención global sobre un número reducido de tokens centinela con menor coste computacional, permitiendo contextos de 16 384 tokens en un modelo del tamaño aproximado de T5-base. El modelo subyacente `pszemraj/long-t5-tglobal-base-16384-book-summary` es un fine-tune del LongT5 tglobal base sobre el dataset BookSum y tareas de resumen long-form, lo que lo especializa en compendiar libros, capítulos y documentos extensos.

Esta conversión particular no reentrena el modelo: traduce los grafos de PyTorch/Transformers a ONNX y produce versiones cuantizadas. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset de fine-tuning, ni si hubo etapas de RLHF o DPO (no disponible). La model card sí documenta que se eliminaron variantes que perdían calidad o no ganaban nada, y que los grafos en float32 (referencia de construcción) no se publican; las precisiones publicadas se midieron contra ese float32 en cosine similarity o ROUGE-L sobre CNN/DailyMail.

## Capacidades

- Generación de texto con arquitectura encoder-decoder para tareas text-to-text, orientada específicamente a resumen (pipeline `summarization`).
- Resumen de documentos largos y long-form: maneja hasta 16 384 tokens de contexto, apto para libros, informes y capítulos completos.
- Resumen de artículos divulgativos y noticias: la métrica declarada en la model card (ROUGE-L entre 19,02 % y 19,96 %) se midió sobre CNN/DailyMail.
- Ejecución en múltiples runtimes: ONNX Runtime en Python, C++, C# y transformers.js; WebGPU y WASM con onnxruntime-web 1.30 o superior.
- Soporte nativo en dispositivos de borde: la precisión int16 (A16W8) está pensada para NPU, CPU, WebNN y WASM.
- No se documentan tool calling, function calling, uso de agentes, vision, audio ni modo thinking en la información disponible.

## Casos de uso

- Resumen de capítulos de libros en pipelines editoriales: el modelo acepta hasta 16 384 tokens de entrada, por lo que un capítulo completo puede resumirse en una sola pasada sin segmentar manualmente, reduciendo errores de coherencia entre fragmentos.
- Resumen automático de informes extensos en aplicaciones web en el navegador: las versiones q4f16 (258 MB) y q8f16 (369 MB) corren en WebGPU y WASM con onnxruntime-web 1.30, permitiendo procesar documentos localmente sin enviar contenido sensible a un servidor.
- Boletines y revistas por correo: automatización del resumen de artículos largos con la variante q8f16, que reporta ROUGE-L 19,96 % sobre CNN/DailyMail e imprime 0,34 artículos por segundo en una RTX 4070 Ti, suficiente para lotes de decenas de documentos.
- Servicios de resumen en dispositivos de borde: la precisión int16 (649 MB) apunta a NPU, WebNN y WASM, útil para informes en tabletas o cajas industriales con CPU/NPU sin GPU dedicada.
- Pipeline de resumen en backend Rust o C++: el repositorio expone grafos ONNX con pesos externos que cualquier programa de ONNX Runtime puede cargar (Python, C++, C#, Rust), integrándose en servicios con requisitos bajos de memoria (1,5–2 GB por proceso en carga ligera).
- Resumen jerárquico de libros completos: combinando múltiples pasadas de 16 384 tokens se puede construir un resumen de libro completo, escenario para el que el modelo base se entrenó sobre BookSum.
- Despliegue en producción con TensorRT y GPU NVIDIA: la variante fp8 (E4M3, W8A8, 356 MB) mantiene una fidelidad de 0,999 respecto a float32 y mitiga el coste de inferencia en entornos CUDA/TensorRT.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en ONNX Runtime 1.29, RTX 4070 Ti de 12 GB y CPU Intel i7-8700K):

| Precision | Tamano | Ejecucion | Calidad | Velocidad (GPU) | Memoria (carga ligera) |
|---|---|---|---|---|---|
| fp16 | 699 MB | GPU, CPU, WASM | resumen cnn-dailymail: ROUGE-L 19,02 % | 0,25 articulos/s | 2073 MB |
| q8f16 | 369 MB | GPU, CPU, WASM | resumen cnn-dailymail: ROUGE-L 19,96 % | 0,34 articulos/s | 1699 MB |
| fp8 | 356 MB | TensorRT, CUDA | fidelidad a float32: 0,999 | 0,25 articulos/s | 1808 MB |
| int16 | 649 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 0,998 | no disponible | no disponible |
| q4f16 | 258 MB | GPU, CPU, WASM | resumen cnn-dailymail: ROUGE-L 19,55 % | 0,33 articulos/s | 1553 MB |

Notas: la velocidad y memoria de `fp8` representan la ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`. No hay datos comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada por proceso en carga ligera: entre 1553 MB (q4f16) y 2073 MB (fp16), según la tabla del autor; cargas mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- Tamaño en disco por programa: 258 MB (q4f16), 356 MB (fp8), 369 MB (q8f16), 649 MB (int16) y 699 MB (fp16); el repositorio completo ocupa 4,1 GB.
- GPU recomendada: una RTX 4070 Ti de 12 GB alcanza 0,25–0,34 artículos por segundo con los grafos medidos; no se exige GPU de datacenter, por lo que cabe en cualquier GPU de consumo moderna con al menos 2 GB libres.
- CPU: la precisión int16 está pensada para CPU, WebNN y WASM; el autor midió en un Intel i7-8700K (no se publicaron velocidades de CPU).
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, Rust y transformers.js; onnxruntime-web 1.30 o posterior para WASM y WebGPU; TensorRT/CUDA para fp8; NPU y WebNN para int16.
- Latencia y throughput: 0,25–0,34 artículos por segundo en GPU según la precisión (no se indica la longitud de los artículos medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad resumen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este ONNX (Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX) | no disponible en la información proporcionada (base tipo T5-base) | 16 384 tokens | ROUGE-L 19,02–19,96 % en CNN/DailyMail según precisión | apache-2.0-and-bsd-3-clause | Hugging Face, ONNX (multi-runtime) |
| pszemraj/long-t5-tglobal-base-16384-book-summary (original) | no disponible en la información proporcionada | 16 384 tokens | no disponible (referencia float32 no publicada en este repo) | apache-2.0-and-bsd-3-clause | Hugging Face, PyTorch/Transformers |
| Otros resumidores long-form de la familia LongT5/T5-base | no disponible | no disponible | no disponible | varía | uso de los modelos originales LongT5 de Google |

No hay datos comparativos frente a modelos de otros autores en la información disponible; la única referencia directa es el modelo original `pszemraj/...`, del que esta conversión hereda arquitectura, contexto y licencia.

## Limitaciones y advertencias

- Alucinación y fidelidad del resumen: es un modelo de resumen generativo; no se documenta verificación factual de las salidas y los ROUGE-L publicados (19–19,96 %) indican calidad moderada, no estado del arte.
- Idiomas: no se declaran idiomas soportados en la información disponible; el modelo base de BookSum y CNN/DailyMail se entrenó principalmente en inglés, por lo que el uso en castellano no está validado.
- Licencia: apache-2.0-and-bsd-3-clause (licencia compuesta heredada del modelo original); conviene revisar los términos exactos antes de uso comercial, especialmente por la parte bsd-3-clause.
- Precisiones: el repositorio no incluye el grafo float32 de referencia ni el `encoder_model` en fp8 (la model card indica usar el `encoder_model` de fp16 en su lugar), lo que puede complicar comparaciones directas.
- Memoria: los valores de memoria son de carga ligera; el pool por defecto de ONNX Runtime o lotes mayores la aumentan sustancialmente.
- Variantes descartadas: el autor eliminó precisiones que perdían calidad o no aportaban ganancia; el repositorio publica solo las cinco finales.
- Rendimiento GPU: las velocidades se midieron en una única configuración (RTX 4070 Ti, ONNX Runtime 1.29) y no se indica la longitud de los artículos, por lo que la extrapolación a entradas de 16 384 tokens es incierta.
- Longitud de generación: no se documentan límites recomendados de longitud de salida ni si el modelo fue calibrado para entradas muy largas en esta conversión ONNX concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX
- Modelo base: https://huggingface.co/pszemraj/long-t5-tglobal-base-16384-book-summary
- Licencia (referencia): https://huggingface.co/pszemraj/long-t5-tglobal-base-16384-book-summary
- No se aportan papers, blogs, demos ni repositorios adicionales en la información disponible.
