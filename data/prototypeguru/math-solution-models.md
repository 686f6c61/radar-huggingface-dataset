# prototypeguru/math-solution-models

## Resumen

`prototypeguru/math-solution-models` no es un modelo único, sino un repositorio agregador de cuatro artefactos de inferencia que consume la aplicación Android Math Solution App para resolver problemas matemáticos íntegramente en el dispositivo (offline). Los pesos reales corresponden a modelos de terceros, empaquetados sin modificar o convertidos por el autor: Pix2Text MFD 1.5 (detección de fórmulas), UniMERNet-small en ONNX INT8 (reconocimiento de fórmulas), DeepSeek-R1-Distill-Qwen-1.5B en GGUF Q4_K_M (solver medio) y Qwen3-4B en GGUF Q4_K_M (solver avanzado).

El interés del repositorio es práctico: ofrece un pipeline completo de OCR matemático más razonamiento, con formatos listos para ONNX Runtime y llama.cpp, checksums SHA-256 publicados y tamaños que caben en un móvil de gama media. El total declarado de parámetros safetensors es de 1.777.088.000, correspondiente a los componentes neuronales reempaquetados.

La relevancia actual radica en que demuestra un patrón de despliegue on-device reproducible (modelos fijados por commit, cuantización INT8 y Q4_K_M, verificación de salida frente al original), útil para quien quiera replicar el flujo fuera de la app. Conviene tratarlo como bundle de despliegue y no como un modelo entrenado por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline heterogéneo: detector de fórmulas (Pix2Text MFD), encoder-decoder de reconocimiento (UniMERNet-small, ONNX), transformers causales (DeepSeek-R1-Distill-Qwen-1.5B y Qwen3-4B) |
| Parametros totales | 1.777.088.000 (safetensors, agregado del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de cada componente; no declarada en la model card) |
| Tipos de cuantizacion | INT8 (UniMERNet-small), Q4_K_M (los dos GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Mixta: MIT (Pix2Text MFD, DeepSeek-R1-Distill-Qwen-1.5B), Apache-2.0 (UniMERNet-small, Qwen3-4B); licencia agregada `mixed-mit-apache-2.0` |
| Formato de pesos | ONNX (INT8), GGUF (Q4_K_M); repo de 3,8 GB |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: ensambla cuatro componentes. Pix2Text MFD 1.5 es un detector de fórmulas matemáticas en imágenes. UniMERNet-small es un modelo de reconocimiento de expresiones matemáticas (encoder más decoder con caché KV) convertido de PyTorch a ONNX y cuantizado a INT8, con verificación de que la salida coincide con el original. Sobre esa base, DeepSeek-R1-Distill-Qwen-1.5B (destilación de razonamiento de DeepSeek-R1 sobre Qwen) actúa como solver medio y Qwen3-4B como solver avanzado, ambos en GGUF Q4_K_M.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO para los componentes. La innovación relevante es de ingeniería de despliegue: conversión ONNX con decoder cacheado, cuantización INT8 y Q4_K_M, fijación por commit y verificación SHA-256 de cada pack, más dos ficheros de manifiesto (`models.json` y `models_v2.json`) que describen ficheros, tamaños y checksums.

## Capacidades

- Detección de fórmulas matemáticas en imágenes (Pix2Text MFD 1.5).
- Reconocimiento de fórmulas a notación matemática (UniMERNet-small, salida verificada frente al modelo original).
- Razonamiento matemático paso a paso con DeepSeek-R1-Distill-Qwen-1.5B (solver medio).
- Razonamiento matemático de mayor capacidad con Qwen3-4B (solver avanzado, app 1.1+).
- Ejecución totalmente offline en Android mediante ONNX Runtime y llama.cpp.
- Interfaz conversacional (tag `conversational` en el repo).
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan tool calling, visión general, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Resolución de deberes sin conexión: la app captura una foto del enunciado, el detector localiza la fórmula, UniMERNet la transcribe y el solver GGUF genera la resolución paso a paso, todo en el teléfono.
- Digitalización de apuntes manuscritos: el pipeline MFD más UniMERNet convierte fórmulas de un cuaderno en notación reutilizable (LaTeX o similar) sin enviar imágenes a la nube.
- Tutor de matemáticas en entornos con conectividad limitada: aulas o zonas rurales donde el solver de 1,5 B en Q4_K_M (1117 MB) ofrece respuestas con latencia aceptable en gama media.
- Verificación de ejercicios en apps educativas de terceros: reutilizar los GGUF con llama.cpp embebido para comprobar resultados de un alumno y señalar el error de paso.
- Prototipado de pipelines OCR matemático: usar los ficheros ONNX INT8 como referencia para construir un servicio de extracción de fórmulas en servidor con ONNX Runtime.
- Distribución empaquetada y auditable: integrar los manifiestos `models.json` y `models_v2.json` con checksums SHA-256 para garantizar la integridad de los pesos en despliegues móviles.
- Evaluación comparativa de solvers pequeños: contrastar DeepSeek-R1-Distill-Qwen-1.5B frente a Qwen3-4B en el mismo dominio (matemáticas) con el mismo formato GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Solver medio: DeepSeek-R1-Distill-Qwen-1.5B en Q4_K_M ocupa 1117 MB en disco; en RAM/VRAM se sitúa en torno a 1,2-1,5 GB con overhead de llama.cpp.
- Solver avanzado: Qwen3-4B en Q4_K_M ocupa 2497 MB; estimación de 2,8-3,5 GB de memoria al cargar.
- OCR: UniMERNet-small INT8 requiere 209 MB; el detector de fórmulas, 80 MB.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, e incluso en iGPU con suficiente memoria unificada; ambos GGUF caben simultáneamente en 8 GB de VRAM.
- Despliegue: llama.cpp y Ollama para los GGUF; ONNX Runtime para los componentes de OCR; vLLM y TGI no admiten GGUF Q4_K_M de forma directa sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| math-solution-models (bundle) | 1,77 B agregados | no disponible | ONNX, GGUF | MIT + Apache-2.0 | OCR matemático + solver on-device |
| DeepSeek-R1-Distill-Qwen-1.5B (componente) | 1,5 B | no disponible | GGUF Q4_K_M | MIT | Razonamiento matemático |
| Qwen3-4B (componente) | 4 B | no disponible | GGUF Q4_K_M | Apache-2.0 | Razonamiento general y matemáticas |
| UniMERNet-small (componente) | no disponible | no disponible | ONNX INT8 | Apache-2.0 | Reconocimiento de fórmulas |

La comparativa con alternativas externas no está disponible en la información proporcionada; los componentes del propio bundle son los referentes directos.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: los pesos son de terceros y el valor añadido es el empaquetado y la verificación.
- La licencia es mixta; el uso comercial exige revisar por separado MIT (Pix2Text, DeepSeek) y Apache-2.0 (UniMERNet, Qwen3) y los textos en `licenses/`.
- El campo de licencia del repo figura como `other` con nombre `mixed-mit-apache-2.0`; conviene validarlo legalmente antes de redistribuir.
- Riesgo de alucinación inherente a los solvers generativos, especialmente en problemas con varios pasos o notación ambigua.
- El reconocimiento de fórmulas puede fallar con manuscritos, baja resolución o símbolos poco frecuentes; no se documenta tasa de error.
- Idiomas soportados no declarados; el comportamiento multilingüe no está garantizado.
- Longitud de contexto no publicada; los problemas largos pueden truncarse.
- Uso previsto ligado a la app Android; fuera de ese contexto no hay garantías de soporte.
- Repositorio con 96 descargas y 0 likes: madurez y mantenimiento no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/prototypeguru/math-solution-models
- Licencias del repo: https://huggingface.co/prototypeguru/math-solution-models/tree/main/licenses
- Pix2Text MFD 1.5: https://huggingface.co/breezedeus/pix2text-mfd-1.5
- UniMERNet (OpenDataLab): https://github.com/opendatalab/unimernet
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
