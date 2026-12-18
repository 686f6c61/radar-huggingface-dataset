# TobiasLogic/Feather-3B-Ternary

## Resumen

Feather-3B-Ternary es una cuantización experimental en ternario del modelo Nanbeige4.3-3B, publicada por TobiasLogic. El objetivo del proyecto es comprimir un modelo de 3B parámetros en un GGUF de menos de 1 GB (concretamente 917 MB), incluyendo tokenizador, embeddings y cabeza de salida, manteniendo la mayor parte posible del rendimiento del modelo original.

La relevancia de esta release radica en su enfoque de despliegue en hardware modesto: el modelo puede ejecutarse offline tanto en CPU x86-64 con AVX2 como en GPU NVIDIA, sin necesidad de Python, PyTorch ni CUDA Toolkit en el caso de la CPU. La cuantización ternaria reduce drásticamente el peso de los pesos, a costa de una pérdida de precisión medible frente al modelo base en BF16.

Se trata de un proyecto de investigación en curso, no de un modelo listo para producción: el autor indica explícitamente que futuras versiones buscarán cerrar la brecha de precisión con el original, especialmente en matemáticas, seguimiento de instrucciones y traducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Nanbeige4.3-3B; no se detalla en la model card) |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 2.048 tokens de entrada (incluyendo plantilla) y hasta 512 tokens nuevos según el runner incluido |
| Tipos de cuantizacion | Ternaria (bloques PTQ1_0 empaquetados) en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (917 MB, incluye tokenizador, embeddings y cabeza de salida) |

## Arquitectura y entrenamiento

El modelo es una cuantización de Nanbeige4.3-3B mediante pesos ternarios empaquetados en bloques PTQ1_0. La model card no detalla la arquitectura interna del modelo base ni el proceso de entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO). Tampoco se especifica el método exacto de cuantización ternaria aplicado (por ejemplo, si se usó QAT o PTQ puro), más allá de la referencia a bloques PTQ1_0.

Una innovación técnica destacable es que el runner incluido opera directamente sobre los bloques PTQ1_0 empaquetados, con un archivo `layout.json` que contiene los offsets y signos de rotación específicos de este GGUF. El modelo requiere rotaciones personalizadas y una tokenización propia que un cargador GGUF estándar puede no soportar, por lo que no es directamente compatible con llama.cpp, Ollama o vLLM sin adaptaciones. El runner CUDA incluye PTX compilado con CUDA Toolkit 12.1 (`compute_75`), y el runner CPU está optimizado para x86-64-v3 con AVX2.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a preguntas generales, con rendimiento medido en tareas como PIQA.
- Capacidad matemática limitada: el autor señala que las matemáticas son la mayor pérdida de precisión frente al modelo base.
- Traducción: el autor menciona la traducción como área a mejorar; en la demo se documenta una traducción al indonesio fallida.
- Seguimiento de instrucciones: área identificada como mejorable en futuras versiones.
- Ejecución offline en CPU o GPU NVIDIA mediante runners incluidos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Inferencia local en CPU sin GPU: el runner CPU solo requiere Bash, curl, tar, sha256sum, libstdc++ y libgomp en un x86-64-v3 con AVX2, lo que permite desplegar el modelo en servidores sin acelerador gráfico ni Python.
- Asistente conversacional offline en estaciones de trabajo: con 917 MB de pesos y prompts independientes que mantienen el modelo cargado entre consultas, es adecuado para entornos air-gapped donde no se puede usar un servicio en la nube.
- Prototipado de investigación sobre cuantización ternaria: sirve como baseline reproducible para estudiar cuánto rendimiento se conserva al comprimir un modelo de 3B por debajo de 1 GB.
- Evaluación de despliegue en GPU de gama media: el runner CUDA funciona en GPUs NVIDIA con compute capability 7.5 o superior (RTX 20 series en adelante) con unos 2 GB de VRAM libre para prompts cortos.
- Respuestas cortas de baja latencia en Windows: el launcher `Feather.cmd` permite consultas puntuales con hasta 128 tokens nuevos por defecto, útil para preguntas factuales breves.
- Benchmarking de pérdida de precisión por cuantización: la comparación documentada (459/816 frente a 601/816 del BF16) permite medir el impacto de la cuantización ternaria en tareas concretas como PIQA.

## Benchmarks y rendimiento

| Metrica | Feather-3B-Ternary | Nanbeige4.3-3B (BF16) |
|---|---|---|
| Preguntas correctas (muestra de 816) | 459 (56,25 %) | 601 (73,65 %) |
| Porcentaje del score del padre | 76,37 % | 100 % (referencia) |
| PIQA | Mejor tarea relativa (sin cifra publicada) | no disponible |
| Matematicas | Mayor pérdida (sin cifra publicada) | no disponible |

El autor aclara que el 76,37 % es la proporción del score agrupado del modelo padre y no una medida de capacidad global. No se publican resultados desglosados por tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB de VRAM libre para prompts cortos en GPU NVIDIA; contextos más largos y la sobrecarga del driver pueden requerir más.
- GPU recomendadas: NVIDIA con compute capability 7.5 o superior (RTX 20 series o posterior), con driver compatible con CUDA 12.1 PTX. La demo se grabó en una RTX 3090 con Linux. No se soportan GPU AMD ni Intel.
- CPU: x86-64-v3 con AVX2 (Ubuntu 22.04 o similar), sin necesidad de GPU ni Python.
- Despliegue: runners propios incluidos en el repositorio (`Feather.cmd` para Windows, `feather.sh` para CPU Linux, `feather.py` para CUDA Linux). No es compatible con cargadores GGUF estándar como llama.cpp, Ollama, vLLM o TGI sin adaptaciones, según advierte el autor.
- Latencia y throughput: no se publican cifras concretas de latencia o throughput; los vídeos de demo están pausados para facilitar la lectura y no sirven como comparación de velocidad. El runner CPU usa 4 hilos por defecto (acepta de 1 a 32) y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Feather-3B-Ternary | 4.169.800.704 (pesos completos); 917 MB en GGUF ternario | 2.048 entrada / 512 salida (runner incluido) | 56,25 % en muestra de 816 preguntas | Apache 2.0 | Hugging Face, runners propios |
| Nanbeige4.3-3B (BF16) | ~3B (modelo base) | no disponible | 73,65 % en la misma muestra | no disponible en la información | Hugging Face |
| Otras cuantizaciones ternarias de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos ternarios comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión significativa: el modelo conserva el 76,37 % del score agrupado del padre en la muestra evaluada, con matemáticas como área más afectada.
- Traducción poco fiable: la demo documenta explícitamente una traducción al indonesio fallida.
- Seguimiento de instrucciones y matemáticas identificados por el autor como áreas a mejorar en futuras versiones.
- Compatibilidad limitada: requiere los runners propios con rotaciones personalizadas y tokenización específica; un cargador GGUF estándar puede no funcionar.
- Restricciones del runner: decodificación greedy, máximo 2.048 tokens de entrada y 512 de salida, prompts procesados secuencialmente (los prompts cortos funcionan mejor).
- Cobertura de pruebas incompleta: la inferencia CUDA completa se probó en Linux, no en Windows nativo; el instalador de primera ejecución en Windows aún necesita una prueba nativa.
- Sin soporte para GPU AMD o Intel en el launcher CUDA.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental del proyecto y la falta de pruebas nativas en Windows desaconsejan su uso en producción sin validación previa.
- Riesgo de alucinación: no se documenta evaluación específica; dado el nivel de compresión, debe asumirse un riesgo elevado en tareas factuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TobiasLogic/Feather-3B-Ternary
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Runner CUDA (Windows y Linux): https://huggingface.co/TobiasLogic/Feather-3B-Ternary/resolve/main/Feather-CUDA.zip?download=true
- Runner CPU Linux: https://huggingface.co/TobiasLogic/Feather-3B-Ternary/resolve/main/feather.sh
- Demo GPU: https://huggingface.co/TobiasLogic/Feather-3B-Ternary/resolve/main/media/Feather-CUDA.mp4
- Demo CPU: https://huggingface.co/TobiasLogic/Feather-3B-Ternary/resolve/main/media/Feather-3B-Ternary.mp4
- Transcripción GPU y tiempos: https://huggingface.co/TobiasLogic/Feather-3B-Ternary/blob/main/media/gpu-outputs.txt
- Transcripción CPU: https://huggingface.co/TobiasLogic/Feather-3B-Ternary/blob/main/media/outputs.txt
- Código CUDA y launcher: https://huggingface.co/TobiasLogic/Feather-3B-Ternary/tree/main/cuda
