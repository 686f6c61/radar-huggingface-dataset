# Younicorn/nitrofusion2-ONNX

## Resumen

NitroFusion2-ONNX es la conversión a formato ONNX del modelo ChenDY/NitroFusion2, publicada por el usuario Younicorn. Se trata de un repositorio que empaqueta los grafos ONNX del modelo original en dos precisiones cuantizadas (`q4f16` y `q8f16`), junto con los pesos externos en ficheros `*.onnx_data`. El objetivo es facilitar la ejecución del modelo en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js), incluyendo despliegue en WebGPU y wasm.

La model card indica que el modelo está orientado a generación de imágenes, con una métrica de calidad expresada como "agreement" sobre prompts en inglés (80,26 para `q4f16` y 80,31 para `q8f16`). El repositorio ocupa 10,0 GB y no incluye los grafos en float32, que el autor describe como referencia interna no publicada.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión y cuantización, no de un modelo nuevo. La información pública sobre arquitectura, datos de entrenamiento y benchmarks es muy limitada, y buena parte de los datos técnicos del modelo base no están disponibles en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ChenDY/NitroFusion2; orientado a generación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q4f16` (pesos 4 bits, cómputo float16), `q8f16` (pesos 8 bits, cómputo float16) |
| Idiomas soportados | no disponible (la métrica de calidad se mide sobre prompts en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base ChenDY/NitroFusion2 en la documentación proporcionada. La model card del repositorio ONNX no describe el tipo de red (transformer, difusión, híbrida u otra), el número de parámetros ni la composición del dataset de entrenamiento. La única referencia técnica es que el artefacto publicado consiste en grafos ONNX derivados de un modelo en float32 no publicado, y que las variantes con pérdida de calidad fueron descartadas y no se listan.

Respecto al proceso de cuantización, el autor indica que las precisiones publicadas son `q4f16` y `q8f16`, con pesos de 4 y 8 bits respectivamente y cómputo en float16. Menciona también variantes `mxfp4`, `fp8` e `int16` orientadas a hardware FP4/FP8 y NPUs, pero no proporciona medidas de velocidad ni VRAM para ellas. No hay información sobre RLHF, DPO ni sobre innovaciones de entrenamiento.

## Capacidades

- Generación de imágenes: la métrica de calidad reportada se define como "image generation prompts-en: agreement", lo que sitúa la tarea principal en síntesis de imágenes a partir de prompts en inglés.
- Ejecución multiplataforma mediante ONNX Runtime: la model card afirma compatibilidad con programas ONNX Runtime en Python, C++, C# y transformers.js.
- Despliegue en GPU y WebGPU para `q4f16`, y en GPU y wasm para `q8f16`.
- No se documentan capacidades de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.
- No se documentan modos especiales como thinking mode, visión o audio más allá de la generación de imágenes.

## Casos de uso

- Generación de imágenes en aplicaciones web: el grafo `q4f16` puede ejecutarse en WebGPU desde el navegador mediante ONNX Runtime Web o transformers.js, lo que permite incorporar síntesis de imágenes sin backend dedicado.
- Prototipado rápido en Python: cargar los grafos `q4f16` o `q8f16` con ONNX Runtime permite validar pipelines de generación de imágenes antes de invertir en infraestructura propia.
- Despliegue en estaciones de trabajo con GPU de consumo: con 8.259 MB de VRAM para `q4f16` y 10.087 MB para `q8f16` sobre una RTX 4070 Ti, el modelo cabe en tarjetas de 12 GB, lo que facilita entornos de desarrollo locales.
- Integración en aplicaciones .NET o C++: al ser grafos ONNX estándar, pueden embeberse en servicios nativos sin depender de frameworks de Python.
- Evaluación comparativa de precisiones: el repositorio permite medir el compromiso entre calidad (agreement 80,26 frente a 80,31) y consumo de VRAM (8.259 MB frente a 10.087 MB) para elegir la variante adecuada.
- Procesamiento por lotes en servidor con GPU: la variante `q8f16` ofrece una fidelidad ligeramente superior y puede usarse en pipelines de generación masiva donde la VRAM no sea el cuello de botella.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son medidas de la propia conversión, no benchmarks estándar del modelo base:

| Precision | Tamano | Ejecuta en | Calidad (agreement, prompts-en) | Velocidad | VRAM |
|---|---|---|---|---|---|
| `q4f16` | 3.464 MB | GPU, WebGPU | 80,26 | 0,3 items/s | 8.259 MB |
| `q8f16` | 6.541 MB | GPU, wasm | 80,31 | 0,2 items/s | 10.087 MB |

Las medidas se tomaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8.259 MB para `q4f16` y 10.087 MB para `q8f16`, medidas sobre una RTX 4070 Ti de 12 GB.
- GPU recomendadas: cualquier GPU con al menos 12 GB de VRAM para `q8f16`; para `q4f16` el margen es algo mayor. La model card solo cita la RTX 4070 Ti como plataforma de medida.
- GPU de consumo: sí, cabe en tarjetas de 12 GB como la RTX 4070 Ti; no se confirma su viabilidad en GPUs de 8 GB.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; WebGPU para `q4f16` y wasm para `q8f16`.
- Latencia y throughput: 0,3 items/s para `q4f16` y 0,2 items/s para `q8f16` en la configuración medida. No se aportan datos de latencia por elemento.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento del modelo base que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La documentación pública es muy escasa: no hay datos de arquitectura, parámetros, contexto ni dataset de entrenamiento del modelo base.
- Los grafos en float32, que sirven de referencia, no están publicados, lo que dificulta reproducir las métricas de fidelidad.
- Las variantes `mxfp4`, `fp8` e `int16` se mencionan sin medidas de velocidad ni VRAM, por lo que su rendimiento real es desconocido.
- La calidad se mide únicamente sobre prompts en inglés ("prompts-en"); no hay evidencia de comportamiento en castellano u otros idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base ChenDY/NitroFusion2; conviene verificar las condiciones de dicho modelo antes de un despliegue en producción.
- No se documentan sesgos, riesgo de alucinación ni limitaciones específicas de la generación de imágenes.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/nitrofusion2-ONNX
- Modelo base: https://huggingface.co/ChenDY/NitroFusion2
