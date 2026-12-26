# nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF

## Resumen

Contour C1-95B-A7B es una recuantización GGUF de precisión mixta, no oficial, del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI, desarrollada por Nived Rajendran (@nivhypyr) como proyecto de investigación independiente. El modelo base es un transformer MoE (mixture of experts) de 98.492.739.295 parámetros almacenados con 6.760 millones de parámetros activos por token, resultado de un preentrenamiento conjunto de Mistral AI y NVIDIA en el marco de la Nemotron Coalition.

El objetivo de esta variante es reducir el peso en disco de 75 GB a 37,5 GB mediante una cuantización guiada por sensibilidad, medida sobre las propias activaciones del modelo: los expertos enrutados se comprimen de forma agresiva (2,7 bits por peso en media, con bloques Q2_K y MXFP4), mientras que atención, expertos compartidos, embeddings, router y capas densas se mantienen en Q8_0 o F32. El resultado cabe íntegramente en un Mac Apple Silicon de 64 GB sin streaming desde SSD ni crecimiento de swap, y el modelo reporta 66,3 tokens/s de generación en un Apple M5 Max.

Es relevante porque demuestra que un MoE de casi 100.000 millones de parámetros puede ejecutarse localmente en hardware de consumo de gama alta con una pérdida de fidelidad medida y pequeña, y porque incluye la capa de predicción multi-token (MTP) dentro del mismo archivo GGUF, evitando descargas adicionales. Se trata de una versión Research Preview v0.1, no afiliada ni respaldada por Mistral AI ni por NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa MTP y atención lineal; 28 capas de expertos enrutados más 4 capas densas |
| Parametros totales | 98.492.739.295 (98,49B) |
| Parametros activos | 6,76B (6.760 millones) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de arranque usa `-c 32768`) |
| Tipos de cuantizacion | Q2_K (28,54 GB, 92,9 % de los expertos), MXFP4 (3,42 GB, 7,1 % de los expertos), Q8_0 (5,34 GB), F32 (0,19 GB); media global de 3,05 bits/peso, 2,74 bits/peso en expertos enrutados |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta `license: other` en el Hub) |
| Formato de pesos | GGUF, en dos variantes de layout: `Contour-C1-95B-A7B-llamacpp.gguf` y `Contour-C1-95B-A7B-ds4.gguf` |
| Tamano del archivo | 37,5 GB por archivo (37.516.114.496 bytes en llama.cpp; 37.502.508.224 bytes en ds4) |
| Modelo base | `mistralai/NemoChonk-Nano-95B-A7B-Preview` (revisión `9cd610c3`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 28 capas de expertos enrutados y 4 capas densas, con 98,49B de parámetros almacenados y 6,76B activos por token. Incorpora atención lineal junto a la atención estándar, expertos compartidos y una capa de predicción multi-token (MTP) que permite decodificación especulativa. El modelo procede de un preentrenamiento conjunto de Mistral AI y NVIDIA dentro de la Nemotron Coalition; no se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La contribución técnica de esta ficha es la cuantización: Contour C1 aplica una requantización de precisión mixta guiada por sensibilidad e informada por activaciones. La precisión se reparte de forma desigual: los pesos grandes de los expertos enrutados se comprimen agresivamente usando información de importancia medida sobre las activaciones del propio modelo, y los componentes más sensibles conservan más precisión. Todo lo que queda fuera de los expertos enrutados mantiene el formato de la cuantización de origen. En concreto, las proyecciones up y down de los expertos usan Q2_K en las 28 capas MoE y en la capa MTP, salvo las proyecciones down de las capas 10, 12, 13 y 14 (numeración ds4: 12, 14, 15 y 16), que conservan MXFP4, el formato nativo del modelo. Atención, atención lineal, expertos compartidos, FFN densas, routers, embeddings y cabeza de salida permanecen en Q8_0 o F32. Los dos archivos GGUF comparten bloques de pesos cuantizados byte a byte idénticos; solo difieren nombres, numeración de capas y algunos parámetros float32 pequeños, con una divergencia KL de 0,0075 (wiki) y 0,0026 (código) y coincidencia top-1 del 98,7 % y 99,7 % en 1.024 posiciones reservadas.

## Capacidades

- Generación de texto autoregresiva con el modelo base NemoChonk-Nano-95B-A7B-Preview.
- Razonamiento y matemáticas: capacidades heredadas del modelo base; no hay evaluación específica publicada en la información disponible.
- Generación de código: la divergencia KL entre los dos layouts GGUF se midió sobre un conjunto de código, lo que indica que la cuantización preserva el comportamiento en ese dominio.
- Decodificación especulativa mediante la capa MTP incluida en el mismo archivo GGUF.
- Atención lineal combinada con atención estándar, según la arquitectura del modelo base.
- No hay información disponible sobre soporte de tool calling, function calling, uso como agente, capacidades multilingües ni modos de pensamiento con etiquetas think.

## Casos de uso

- Inferencia local en Mac Apple Silicon de 64 GB: el archivo de 37,5 GB se carga completo en memoria con `llama-server -m ... -ngl 999`, sin streaming desde SSD ni swap, lo que permite ejecutar un MoE de 98,49B en un portátil o sobremesa de gama alta.
- Servidor de generación de texto autoalojado: `llama-server` expone una API compatible con endpoints, y el modelo reporta 66,3 tokens/s en un Apple M5 Max, adecuado para aplicaciones interactivas de un solo usuario o pocos usuarios concurrentes.
- Aceleración de generación con MTP: al estar la capa de predicción multi-token dentro del mismo GGUF, se puede activar la decodificación especulativa sin descargar ni gestionar un archivo adicional.
- Evaluación de técnicas de compresión: el paquete incluye un paper técnico y los archivos con SHA-256 verificable, por lo que sirve como caso de estudio reproducible de cuantización guiada por sensibilidad en MoE.
- Despliegue en entornos con memoria limitada: la reducción de 75 GB a 37,5 GB permite alojar el modelo en máquinas que no podrían cargar la versión de origen, manteniendo atención y expertos compartidos en Q8_0.
- Investigación comparativa de layouts: los dos GGUF (llama.cpp y ds4) permiten medir el efecto del layout de tensores en la fidelidad de salida con métricas ya publicadas (KL y coincidencia top-1).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad de generación | 66,3 tokens/s en Apple M5 Max |
| Divergencia KL entre layouts GGUF (wiki) | 0,0075 |
| Divergencia KL entre layouts GGUF (código) | 0,0026 |
| Coincidencia top-1 entre layouts (wiki) | 98,7 % |
| Coincidencia top-1 entre layouts (código) | 99,7 % |
| Posiciones evaluadas | 1.024 posiciones reservadas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que los resultados son preliminares, proceden de una sola máquina y de conjuntos de evaluación pequeños o ejecuciones únicas de benchmarks completos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 37,5 GB de pesos más overhead de contexto; el autor indica ejecución completamente residente en un Mac Apple Silicon de 64 GB sin swap.
- GPU recomendadas: Apple M5 Max (velocidad medida de 66,3 tokens/s); no hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí en equipos Apple Silicon de 64 GB de memoria unificada; no hay información sobre GPUs NVIDIA de consumo.
- Opciones de despliegue: llama.cpp (recomendado, requiere un build con soporte NemoChonk, PR #35028 merged el 2026-12-17 o posterior; probado en el commit `3ea58b1`) y ds4 (DwarfStar). No hay información sobre vLLM, Ollama o TGI.
- Latencia y throughput: 66,3 tokens/s de generación en Apple M5 Max; no se dispone de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Contour C1-95B-A7B (esta ficha) | 98,49B | 6,76B | No disponible | GGUF, 37,5 GB | mistral-5-ecosystem-open-weight-license | Hugging Face, 8.921 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 98,49B | 6,76B | No disponible | Pesos de origen, repo de 75 GB | No disponible | Hugging Face |
| Contour-C1-95B-A7B-ds4.gguf | 98,49B | 6,76B | No disponible | GGUF, 37,5 GB (layout ds4) | mistral-5-ecosystem-open-weight-license | Incluido en el mismo repo |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~100B con ~7B activos) en la información proporcionada.

## Limitaciones y advertencias

- Versión Research Preview v0.1: los resultados son preliminares, de una sola máquina y con conjuntos de evaluación pequeños o ejecuciones únicas.
- Proyecto no oficial: no está afiliado ni respaldado por Mistral AI ni por NVIDIA.
- Los expertos enrutados se comprimen a unos 2,7 bits por peso, lo que implica pérdida de precisión frente al modelo base; la fidelidad medida se limita a divergencia KL y coincidencia top-1 entre layouts, no frente al modelo original.
- El código de construcción y el texto de calibración exacto no están publicados, por lo que los archivos no se pueden reconstruir bit a bit.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar en producción.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto máxima.
- Requiere un build de llama.cpp con soporte NemoChonk (PR #35028 o posterior); versiones anteriores no cargarán el modelo.
- No hay datos de rendimiento en GPUs NVIDIA ni de despliegue en servidores con múltiples usuarios concurrentes.

## Enlaces

- Hugging Face: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paper técnico: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C1.pdf
- Fuente LaTeX del paper: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C1.tex
- Motor ds4 (DwarfStar): https://github.com/devteapot/ds4
- Perfil del autor: https://huggingface.co/nivhypyr
