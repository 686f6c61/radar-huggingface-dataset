# Younicorn/distilbert-multilingual-toxicity-classifier-ONNX

## Resumen

`Younicorn/distilbert-multilingual-toxicity-classifier-ONNX` es una redistribución en formato ONNX de un clasificador de toxicidad multilingüe basado en DistilBERT, originalmente publicado por la comunidad `onnx-community`. El modelo resuelve la tarea de clasificación de texto (`text-classification`) para detectar contenido tóxico en 14 idiomas (en, ru, uk, de, es, am, zh, ar, hi, it, fr, he, ja, tt) y se distribuye con múltiples precisiones en un único repositorio.

Su relevancia práctica reside en que reúne en un solo lugar todas las precisiones (fp16, fp8, int16, q8, mxfp4 y dos variantes dinámicas `yd-q4mf16` y `yd-q4sf16`) con pesos y gráficos ONNX listos para cargar con ONNX Runtime en Python, C++, C#, `transformers.js` o en navegador vía WebGPU/WASM. El repositorio ocupa 1,5 GB y el autor publica tablas comparativas de tamaño, fidelidad frente al grafo float32, velocidad y memoria medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K.

La licencia es OpenRAIL++ (heredada del modelo base `onnx-community/distilbert-multilingual-toxicity-classifier-ONNX`), lo que permite uso comercial con restricciones de uso responsable. El modelo está etiquetado con `gravitee-io` y `ai-gateway`, indicando su encaje en gateways de IA y despliegues de moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) en formato ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8 E4M3), int16 (A16W8), q8 (int8 dinámico), mxfp4 (4-bit float, bloques de 32), yd-q4mf16 (4,85 bits de media, cómputo fp16), yd-q4sf16 (4,5 bits de media, cómputo fp16) |
| Idiomas soportados | en, ru, uk, de, es, am, zh, ar, hi, it, fr, he, ja, tt |
| Licencia | OpenRAIL++ |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); gráficos `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo es una destilación de tipo DistilBERT, es decir, un encoder transformer compacto entrenado para clasificación de texto. No se especifica en la documentación disponible el número de capas, dimensiones ocultas ni parámetros totales. La tarea es de clasificación binaria o multiclase de toxicidad (`toxicity`), sobre la que el autor reporta métricas de acierto en inglés y francés tras la conversión y cuantización.

El autor no documenta detalles del dataset de entrenamiento, número de tokens, composición ni si hubo RLHF/DPO. La contribución técnica destacable de este repositorio es la ingeniería de cuantización y empaquetado ONNX: se publican siete precisiones con métricas de fidelidad de coseno frente al grafo float32 de referencia (no publicado), y se descartaron las variantes que perdían calidad o no aportaban ganancia. Las variantes `yd-q4mf16` y `yd-q4sf16` son cuantizaciones dinámicas propias del autor ("Youni Dynamic") con pesos de ~4,5-4,85 bits y cómputo en float16.

## Capacidades

- Clasificación de texto para detectar toxicidad en 14 idiomas (en, ru, uk, de, es, am, zh, ar, hi, it, fr, he, ja, tt).
- Salida de etiqueta de clasificación (`pipeline_tag: text-classification`), compatible con la interfaz estándar de Hugging Face `text-classification`.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, `transformers.js`, WebGPU y WASM en navegador (requiere `onnxruntime-web` 1.30 o superior para WebGPU).
- Compatible con `text-embeddings-inference` y `endpoints_compatible` según los metadatos del repositorio.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo razonamiento.

## Casos de uso

- Moderación de comentarios en plataformas multilingües: el modelo clasifica texto en 14 idiomas, lo que permite aplicar una única política de moderación en comunidades con usuarios en inglés, ruso, ucraniano, alemán, español, amárico, chino, árabe, hindi, italiano, francés, hebreo, japonés y tártaro.
- Filtrado previo en gateways de IA: las etiquetas `gravitee-io` y `ai-gateway` indican que el modelo está pensado para integrarse como filtro de entrada/salida en un gateway de LLM, bloqueando prompts o respuestas tóxicas antes de llegar al modelo generativo.
- Moderación en el navegador sin backend: las variantes q8 (136 MB) y `yd-q4sf16` (86 MB) pueden ejecutarse en WebGPU o WASM, permitiendo clasificar texto en cliente sin enviar datos a un servidor.
- Moderación en tiempo real en chats y foros: con `fp16` en GPU se reportan 3.147,7 textos/s y con `yd-q4sf16` 2.890,6 textos/s en una RTX 4070 Ti, suficiente para moderar flujos de mensajes en directo.
- Filtrado de datasets de entrenamiento: aplicar el clasificador en pipelines de curación de datos para eliminar ejemplos tóxicos antes de entrenar modelos generativos.
- Despliegue en CPU y dispositivos de borde: la variante q8 con 181 MB de memoria de proceso y 116,3 textos/s en un i7-8700K permite ejecutar moderación en servidores sin GPU o en entornos con NPU (int16, 413 MB).
- Clasificación por lotes en pipelines de datos con ONNX Runtime: las variantes `mxfp4` (208 MB) y `int16` (413 MB) están orientadas a TensorRT, CPU o NPU para tareas batch de moderación offline.

## Benchmarks y rendimiento

El autor publica métricas de calidad de clasificación (score en los conjuntos `toxicity-en` y `toxicity-fr`) y fidelidad de coseno frente al grafo float32, además de velocidad y memoria. No se reportan benchmarks estándar tipo MMLU, GLUE o HumanEval.

| Variante | Tamano | Calidad (toxicity-en / toxicity-fr) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 271 MB | 94,00 % / 94,00 % | 1,000 | 3.147,7 textos/s (GPU) | 513 MB |
| fp8 | 136 MB | 94,00 % / 94,00 % | 1,000 | 2.926,3 textos/s | 416 MB |
| int16 | 413 MB | 94,00 % / 94,00 % | 1,000 | no disponible | no disponible |
| q8 | 136 MB | 94,67 % / 93,33 % | 0,987 | 116,3 textos/s | 181 MB |
| yd-q4mf16 | 92 MB | 94,33 % / 94,67 % | 1,000 | 2.825,3 textos/s (GPU) | 331 MB |
| yd-q4sf16 | 86 MB | 93,33 % / 94,67 % | 1,000 | 2.890,6 textos/s (GPU) | 317 MB |
| mxfp4 | 208 MB | 93,33 % / 93,67 % | 0,998 | no disponible | no disponible |

Medidas realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La velocidad y memoria de `fp8` representan la ganancia sobre `fp16` en TensorRT. La calidad de `mxfp4` se midió decodificando los pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel FP4 en la máquina de pruebas.

## Requisitos de hardware

- VRAM/memoria estimada según la tabla del autor: `yd-q4sf16` 317 MB, `yd-q4mf16` 331 MB, `q8` 181 MB (CPU/WASM), `fp8` 416 MB, `fp16` 513 MB. Son cifras de proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor valida en una RTX 4070 Ti de 12 GB; por tamaño (86-271 MB) el modelo cabe holgadamente en cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100, L40S).
- Cabe en consumer GPU y también en CPU (i7-8700K reportado), NPU y navegador (WebGPU/WASM).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, `transformers.js`, `onnxruntime-web` 1.30+ para WebGPU); TensorRT para `fp8` y `mxfp4`; `text-embeddings-inference`; compatible con endpoints estándar de Hugging Face.
- Latencia y throughput: 3.147,7 textos/s (`fp16` GPU, RTX 4070 Ti), 2.926,3 textos/s (`fp8`), 2.890,6 textos/s (`yd-q4sf16`), 2.825,3 textos/s (`yd-q4mf16`), 116,3 textos/s (`q8` en CPU i7-8700K).
- `mxfp4` está pensado para GPUs que computan FP4; no hay velocidad ni memoria reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distilbert-multilingual-toxicity-classifier-ONNX | no disponible (DistilBERT) | no disponible | 14 | OpenRAIL++ | Hugging Face, ONNX multi-precisión |
| onnx-community/distilbert-multilingual-toxicity-classifier-ONNX | no disponible | no disponible | no disponible en la información | OpenRAIL++ | Hugging Face (modelo base) |
| Otros clasificadores de toxicidad multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado en los metadatos; no se dispone de datos de benchmarks ni especificaciones de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de toxicidad: no genera texto ni razona; su salida se limita a etiquetas de clasificación.
- Riesgo de falsos positivos y negativos inherente a los clasificadores de toxicidad; la puntuación reportada (~93-95 % en `toxicity-en` y `toxicity-fr`) se midió solo en esos dos idiomas, no en los otros 12.
- La calidad en idiomas distintos de inglés y francés no está medida en la documentación disponible.
- Las variantes cuantizadas pueden degradar ligeramente la calidad (`q8` con fidelidad 0,987; `yd-q4sf16` baja a 93,33 % en `toxicity-en`).
- `mxfp4` requiere hardware con soporte de cómputo FP4; sin él se decodifica a float16 y no se garantiza aceleración.
- En navegador, la precisión `fp16` puede dar salidas incorrectas con el proveedor WebGPU antiguo de `onnxruntime-web`; se requiere la importación `onnxruntime-web/webgpu` 1.30+.
- La licencia OpenRAIL++ impone restricciones de uso responsable; conviene revisar sus cláusulas antes de uso comercial en producción.
- El repositorio pesa 1,5 GB por incluir todas las precisiones; en despliegues solo debe cargarse la variante necesaria.
- La longitud de contexto y el número de parámetros no están documentados, lo que dificulta dimensionar entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/distilbert-multilingual-toxicity-classifier-ONNX
- Modelo base: https://huggingface.co/onnx-community/distilbert-multilingual-toxicity-classifier-ONNX
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
