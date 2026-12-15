# Younicorn/larger_clap_general-ONNX

## Resumen

`Younicorn/larger_clap_general-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de audio `Xenova/larger_clap_general`, una exportación del CLAP (Contrastive Language-Audio Pretraining) de mayor tamaño de LAION, orientada a la representación conjunta de audio y texto. El autor, Younicorn, publica en un único repositorio múltiples precisiones (fp16, int16, int8, mxfp4, q4f16, q8 y dos variantes propias "Youni Dynamic") junto con sus pesos externos, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) pueda cargarlos directamente.

El modelo resuelve la necesidad de ejecutar CLAP en entornos donde el stack de PyTorch no está disponible o resulta demasiado pesado: navegador, dispositivos con NPU, TensorRT o CPU sin GPU. La relevancia actual radica en que permite clasificación de eventos sonoros, búsqueda audio-texto y generación de embeddings de audio con un consumo de memoria que va de 569 MB a 1.167 MB según la precisión, y con un rendimiento medido de hasta 15,3 clips por segundo en GPU.

No se dispone de datos sobre arquitectura interna, número de parámetros, longitud de contexto ni idiomas del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base CLAP de audio-texto; detalles internos no publicados en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8 estático), mxfp4, q4f16, q8 (int8 dinámico), yd-q4mf16 (Youni Dynamic, 4,85 bits de media), yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | no disponible |
| Licencia | other (base-model-licence, heredada de Xenova/larger_clap_general) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 3,7 GB |
| Libreria | onnx |
| Modelo base | Xenova/larger_clap_general |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (número de capas, dimensión de embeddings, mecanismo de atención ni detalles del encoder de audio o del encoder de texto). Se trata de un modelo CLAP, es decir, un modelo contrastivo audio-texto que proyecta audio y texto a un espacio compartido para permitir tareas de recuperación y clasificación zero-shot. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La contribución técnica de este repositorio es la exportación y cuantización a ONNX de todas las precisiones en un mismo paquete, con pesos externos adyacentes. Las variantes "Youni Dynamic" (`yd-q4mf16` y `yd-q4sf16`) son esquemas de cuantización propios del autor con 4,85 y 4,5 bits de media respectivamente y cómputo en float16. El autor indica que las variantes que perdían calidad o no aportaban mejora fueron eliminadas, y que los grafos float32 de referencia no se publican.

## Capacidades

- Clasificación de eventos sonoros (sound event classification), evaluada en ESC-50 con precisión top-1 entre el 85,33 % y el 87,67 % según la precisión.
- Generación de embeddings de audio para tareas de recuperación y similitud.
- Coincidencia audio-texto (contrastive audio-text matching) propia de la arquitectura CLAP.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking o visión.

## Casos de uso

- Clasificación de eventos sonoros en producción: el modelo puede etiquetar clips de audio en categorías predefinidas (ESC-50) con precisión top-1 superior al 85 % en todas las precisiones publicadas, lo que permite integrarlo en pipelines de monitorización acústica o análisis de contenido.
- Búsqueda audio-texto en aplicaciones web: al ejecutarse en WebGPU y WASM mediante transformers.js, permite indexar y recuperar audio por descripción textual directamente en el navegador sin backend.
- Detección de sonidos en dispositivos con NPU: las precisiones `int16` e `int8` están diseñadas para NPU, WebNN y TensorRT, lo que habilita clasificación de audio en dispositivos de borde con 644-645 MB de peso.
- Procesamiento por lotes en CPU sin GPU: las variantes `q8` (406 MB, 6,7 clips/s) y `int8` (644 MB, 6,1 clips/s) permiten ejecutar clasificación de audio en servidores sin acelerador gráfico.
- Despliegue con máxima eficiencia en GPU: `yd-q4mf16` (280 MB, 15,3 clips/s, 587 MB de memoria) y `yd-q4sf16` (263 MB, 14,7 clips/s) ofrecen el mejor equilibrio entre tamaño, velocidad y calidad (86,67-87,67 % top-1) en tarjetas consumer.
- Integración en aplicaciones de escritorio o móviles multiplataforma: al ser grafos ONNX estándar, se cargan desde C++, C# o Python sin dependencia de PyTorch, lo que simplifica el empaquetado en aplicaciones nativas.
- Análisis de contenido audiovisual a escala: la ventana de memoria de 569-1.167 MB permite ejecutar múltiples instancias en una sola GPU para procesar flujos de audio en paralelo.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de calidad (precisión top-1 en ESC-50, similitud coseno frente al grafo float32), velocidad y memoria, realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

| Precision | Tamano | Calidad (ESC-50 top-1, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 789 MB | 86,00 | 13,4 clips/s (GPU) | 1.167 MB |
| int16 | 645 MB | 85,33 | no disponible | no disponible |
| int8 | 644 MB | 86,00 | 6,1 clips/s | 850 MB |
| mxfp4 | 335 MB | 87,33 | no disponible | no disponible |
| q4f16 | 351 MB | 86,67 | 14,6 clips/s (GPU) | 641 MB |
| q8 | 406 MB | 85,33 | 6,7 clips/s | 653 MB |
| yd-q4mf16 | 280 MB | 87,67 | 15,3 clips/s (GPU) | 587 MB |
| yd-q4sf16 | 263 MB | 86,67 | 14,7 clips/s (GPU) | 569 MB |

La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. Los campos vacíos de velocidad y memoria no fueron medidos en las condiciones propias de esa precisión. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 569 MB (`yd-q4sf16`) y 1.167 MB (`fp16`) en carga ligera; el pool de memoria por defecto de ONNX Runtime y lotes mayores incrementan el consumo.
- GPU recomendadas: RTX 4070 Ti (12 GB) fue la GPU de referencia para las mediciones; cualquier GPU con soporte CUDA y al menos 2 GB de VRAM libre debería poder ejecutar las variantes cuantizadas.
- Cabe en GPU consumer: sí, todas las precisiones caben holgadamente en tarjetas consumer con 4 GB o más de VRAM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio-texto de este tipo).
- Latencia y throughput: 13,4 clips/s (fp16), 14,6 clips/s (q4f16), 15,3 clips/s (yd-q4mf16), 14,7 clips/s (yd-q4sf16) en GPU; 6,1 clips/s (int8) y 6,7 clips/s (q8) en las condiciones medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad ESC-50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/larger_clap_general-ONNX | no disponible | no disponible | 85,33-87,67 % top-1 | other (base-model-licence) | Hugging Face, ONNX |
| Xenova/larger_clap_general | no disponible | no disponible | no disponible | base-model-licence | Hugging Face |
| Otras variantes CLAP (p. ej. laion/larger_clap_general) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría. El modelo base `Xenova/larger_clap_general` es la referencia directa, pero no se han publicado en la información disponible sus métricas de calidad ni su tamaño en parámetros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo CLAP entrenado sobre datos de audio y texto a gran escala, es previsible que herede sesgos del dataset de entrenamiento del modelo base.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero la clasificación zero-shot puede producir etiquetas incorrectas con alta confianza en clases fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no disponibles; no se especifican idiomas soportados ni longitud máxima de audio procesable.
- Restricciones de licencia: la licencia es "other" con nombre "base-model-licence" y enlace a `Xenova/larger_clap_general`; es necesario consultar la licencia del modelo base antes de cualquier uso comercial, ya que las condiciones no están detalladas en este repositorio.
- Caveats para producción: los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparación de fidelidad desde este repositorio. Las mediciones de velocidad y memoria se realizaron en un único hardware (RTX 4070 Ti + i7-8700K) y con ONNX Runtime 1.29; el rendimiento en otras configuraciones puede variar. Varias precisiones (`int16`, `mxfp4`) no tienen mediciones de velocidad ni memoria publicadas.
- El repositorio tiene 32 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/larger_clap_general-ONNX
- Modelo base: https://huggingface.co/Xenova/larger_clap_general
- Licencia del modelo base: https://huggingface.co/Xenova/larger_clap_general
