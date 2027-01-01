# Younicorn/llmlingua-2-bert-base-multilingual-cased-meetingbank-ONNX

## Resumen

`Younicorn/llmlingua-2-bert-base-multilingual-cased-meetingbank-ONNX` es un repositorio de grafos ONNX derivados de `microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank`, el modelo de compresión de prompts de LLMLingua-2. Su tarea es token-classification: clasifica cada token de un prompt como conservable o descartable para reducir su longitud antes de enviarlo a un LLM, manteniendo el significado. La variante aquí publicada empaqueta en un único repositorio cinco precisiones distintas (`fp16`, `fp8`, `int16`, `yd-q4sf16` y `q4f16`) con pesos externos en ficheros `*.onnx_data`, de modo que cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, ONNX Runtime Web) puede cargarlas sin conversión adicional.

El modelo base procede de Microsoft, está basado en BERT base multilingual cased (aproximadamente 110 millones de parámetros en el encoder original) y se entrenó sobre datos de compresión con anotación de MeetingBank. La contribución principal de este repositorio no es el modelo en sí, sino la distribución lista para producción en formato ONNX con cuantizaciones que van desde 112 MB (`yd-q4sf16`) hasta 455 MB (`int16`), con velocidades medidas entre 109 y 182 textos por segundo en una RTX 4070 Ti. Esto lo hace adecuado para integrarse como etapa previa de pipelines de inferencia LLM, tanto en servidor con CUDA como en navegador con WebGPU o WASM.

Es relevante ahora porque la compresión de prompts es una palanca directa para reducir coste y latencia en aplicaciones con ventanas de contexto largas, y este repositorio ofrece esas variantes cuantizadas con métricas de fidelidad y calidad explícitas, algo poco habitual en publicaciones de modelos ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base multilingual cased (encoder transformer), exportado a ONNX |
| Parametros totales | No disponible en la informacion proporcionada (modelo base BERT base: ~110 M en float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (activaciones int16, pesos int8, A16W8), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo fp16), q4f16 (pesos 4 bits, computo fp16) |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base es multilingual cased) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`onnx/{componente}_{precision}.onnx` y `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un BERT base multilingual cased reentrenado por Microsoft como clasificador de tokens para la tarea de compresión de prompts de LLMLingua-2. En lugar de generar texto, asigna a cada token una etiqueta que indica si debe conservarse o eliminarse en la versión comprimida del prompt. Este repositorio no modifica esos pesos: exporta el modelo a grafos ONNX en cinco precisiones y elimina las variantes que perdían calidad o no aportaban ganancia respecto a las publicadas. Los grafos float32 de referencia no se publican. Los detalles de composición del dataset de entrenamiento, número de tokens y si hubo ajuste con RLHF o DPO no están disponibles en la información proporcionada.

La novedad técnica del repositorio es la cuantización `yd-q4sf16` (Youni Dynamic), que promedia 4,5 bits por peso con cómputo en float16, así como la distribución de las cinco precisiones en un solo paquete con pesos externos. La model card reporta métricas de fidelidad (similitud coseno de salida frente al grafo float32), calidad medida como porcentaje de tokens conservados en una tarea de compresión tipo SQuAD en inglés, velocidad y memoria, lo que permite elegir precisión en función de la plataforma objetivo.

## Capacidades

- Clasificación de tokens orientada a compresión de prompts: identifica qué tokens de una entrada son prescindibles sin degradar el significado.
- Compatible con el pipeline `token-classification` de Transformers y con inferencia directa mediante ONNX Runtime.
- Ejecución en GPU, CPU, NPU (según precisión), y en navegador con WebGPU y WASM mediante onnxruntime-web 1.30 o posterior.
- Soporte multilingüe heredado del modelo base BERT multilingual cased, aunque los idiomas concretos no están confirmados en la información proporcionada.
- No dispone de tool calling, agentes, generación de código ni modo de razonamiento explícito: es un modelo discriminante, no generativo.

## Casos de uso

- Reducción de prompts antes de llamar a un LLM: se ejecuta el clasificador sobre el prompt original, se conservan los tokens etiquetados como importantes y se envía la versión comprimida. Es adecuado porque su coste computacional (112-455 MB por precisión) es despreciable frente al de un LLM grande.
- Atención al cliente automatizada con historiales de conversación largos: comprimir turnos previos reduce el consumo de contexto en cada nueva llamada, lo que abarata conversaciones multi-turno.
- Generación de código en producción con repositorios extensos como contexto: aplicar compresión selectiva a fragmentos de código reduce tokens sin eliminar identificadores ni líneas críticas, siempre que la calidad se valide en datos propios.
- RAG a gran escala: comprimir los documentos recuperados antes de construirlos como contexto evita llenar la ventana con pasajes redundantes.
- Inferencia en navegador: la variante `yd-q4sf16` (112 MB) permite cargar el modelo con onnxruntime-web 1.30+ para comprimir prompts en aplicaciones web sin servidor intermedio.
- Integración en pipelines de observabilidad o registros: comprimir logs y trazas antes de almacenarlas o de pasarlas a un LLM ahorra espacio y coste.
- Exportación como etapa ONNX en entornos C++ o C#: su formato facilita incrustarlo en aplicaciones de escritorio o servicios no-Python.

## Benchmarks y rendimiento

Los datos del repositorio son medidas propias de precisión, no benchmarks estándar de MMLU o HumanEval (el modelo no es generativo). Se midieron en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

| Precisión | Tamaño | Plataforma | Calidad (squad-en, % tokens conservados) | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 355 MB | GPU, CPU, WebGPU, WASM | 77,00 | 1,000 | 147,0 textos/s (GPU) | 623 MB |
| fp8 | 178 MB | TensorRT, CUDA | 77,00 | 0,997 | 182,5 textos/s | 519 MB |
| int16 | 455 MB | NPU, CPU, WebNN, WASM | 77,00 | 0,996 | No disponible | No disponible |
| yd-q4sf16 | 112 MB | GPU, CPU, WebGPU, WASM | 77,00 | 0,994 | 133,1 textos/s (GPU) | 331 MB |
| q4f16 | 233 MB | GPU, CPU, WebGPU, WASM | 76,50 | 0,992 | 109,4 textos/s (GPU) | 445 MB |

Nota: la velocidad y memoria de `fp8` son la ganancia sobre `fp16` medida en TensorRT aplicada a la fila `fp16`. La calidad se evalúa como porcentaje de tokens conservados; los datos de calidad para idiomas distintos del inglés no se publican.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 331 MB (`yd-q4sf16`) y 623 MB (`fp16`) en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime aumentan el consumo.
- GPU recomendadas: cualquier GPU con CUDA para `fp16`/`fp8`/`yd-q4sf16`/`q4f16`; TensorRT para `fp8`. El repositorio midió en RTX 4070 Ti (12 GB).
- Cabe ampliamente en GPU de consumo: cualquier tarjeta con 2 GB de VRAM en una ejecución ligera es suficiente; el factor limitante es más la CPU si se usa WASM o el NPU si se elige `int16`.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#; transformers.js en navegador; onnxruntime-web 1.30+ con proveedor WebGPU o WASM. La importación `onnxruntime-web/webgpu` es necesaria para las capas de 8 bits y algunos grafos `fp16` en WebGPU; la importación clásica `onnxruntime-web` mantiene el proveedor antiguo y no carga `yd-q4sf16`.
- Latencia y throughput: 109,4-182,5 textos/s en GPU según precisión; en CPU las medidas solo se publicaron para las precisiones sin cifra de velocidad.
- Consideración práctica: el repositorio pesa 1,5 GB en total al contener las cinco precisiones; para despliegue en un dispositivo se descarga solo el fichero y sus pesos externos correspondientes.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información proporcionada. Como referencia del modelo base, existe `microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank` en formato PyTorch, del que este repositorio es una exportación cuantizada a ONNX; no hay datos de terceros sobre su rendimiento comparado con otros compresores de prompts publicados en la información disponible.

## Limitaciones y advertencias

- Es un modelo discriminante de clasificación de tokens, no un LLM: no genera texto ni responde preguntas.
- La métrica de calidad se mide en una única tarea de compresión tipo SQuAD en inglés; el comportamiento en castellano, código o dominios técnicos no está cuantificado.
- La cuantización `fp8` depende de TensorRT y CUDA; en otras plataformas no está soportada.
- En navegador, las capas de 8 bits (`yd-q4sf16`) y algunos grafos `fp16` requieren onnxruntime-web 1.30 o posterior con el proveedor WebGPU; con la importación clásica se obtienen salidas incorrectas o el grafo no carga.
- Sesgos conocidos: hereda los del modelo base BERT multilingual de Microsoft; no se detallan en la información proporcionada.
- Rigor en producción: conviene validar la calidad de compresión sobre datos propios, porque las cifras publicadas corresponden a un solo dominio y conjunto de evaluación.
- Licencia Apache 2.0 compatible con uso comercial; conservar los avisos de licencia y atribución.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir exactamente la fidelidad declarada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/llmlingua-2-bert-base-multilingual-cased-meetingbank-ONNX
- Modelo base: https://huggingface.co/microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank
