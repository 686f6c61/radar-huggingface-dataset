# Xylolabs/Llama-3.1-8B-Instruct-NVFP4

## Resumen

Llama-3.1-8B-Instruct-NVFP4 es una versión cuantizada en NVFP4 del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs. Se trata de una conversión de pesos que mantiene la arquitectura original de Llama 3.1 (transformer decoder-only denso de 8.030.261.248 parámetros) pero reduce el peso de las 224 proyecciones lineales a formato NVFP4 (4 bits, con escalas FP8), dando lugar a un repositorio de 6,0 GB frente a los aproximadamente 16 GB del checkpoint BF16 original.

El interés de esta ficha radica en que emplea una técnica de cuantización post-entrenamiento denominada Full-Hessian Block-OBS + Intra-Block GPTQ, integrada en el pipeline de ModelOpt de NVIDIA. El autor reporta métricas de divergencia KL frente a la referencia BF16 en GPU completa, lo que permite evaluar la pérdida de calidad de forma objetiva. Es relevante para quienes necesitan desplegar Llama 3.1 8B con menor huella de memoria en hardware compatible con NVFP4 (fundamentalmente GPUs Blackwell de NVIDIA), manteniendo un comportamiento conversacional cercano al modelo original.

El modelo conserva la licencia llama3.1 del modelo base y está pensado exclusivamente para generación de texto. No se han publicado datos sobre idiomas soportados más allá de los del modelo original, ni benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1), con proyecciones lineales cuantizadas en NVFP4 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1: 128.000 tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | NVFP4 (4 bits con escalas FP8) en 224 proyecciones lineales; pesos en formato ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (repo de 6,0 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atención por cabezas agrupadas (GQA) y normalización RMSNorm, tal como se distribuye en el checkpoint original de Meta (commit `0e9e39f2`). Sobre esa base, Xylolabs aplica una cuantización post-entrenamiento de 224 proyecciones lineales a NVFP4, un formato de 4 bits con escalas de bloque en FP8 pensado para aceleración en hardware NVIDIA de nueva generación. No se ha reentrenado el modelo: la model card indica explícitamente que los pesos se convierten y cuantizan a partir del modelo base.

La innovación técnica declarada es el método de cuantización Full-Hessian Block-OBS combinado con GPTQ intra-bloque, empaquetado mediante ModelOpt. El autor reporta que este método logra una reducción de MSE del 0,00 % frente a RTN (es decir, sin mejora medible en esa métrica concreta) y una KL media en W4A4 de 0,0758 sobre tres textos, frente a 0,1101 de la referencia de NVIDIA y 0,0989 de RedHatAI. No se detalla la composición del dataset de calibración ni el número de tokens empleados.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo Instruct de Llama 3.1.
- Razonamiento y respuesta a instrucciones en formato chat (se conserva el comportamiento del modelo base).
- Generación de código y matemáticas, en la medida en que lo soporta Llama 3.1 8B Instruct (no se aportan benchmarks específicos en esta versión).
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card de esta conversión, aunque el modelo base Llama 3.1 lo incluye.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio, thinking mode): no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Despliegue de un asistente conversacional en GPUs Blackwell con VRAM limitada: al ocupar 6,0 GB en NVFP4, permite servir Llama 3.1 8B Instruct en una sola GPU consumer de gama alta compatible con NVFP4, liberando memoria para el KV cache y contextos largos.
- Inferencia de bajo coste en producción: la reducción de huella frente a BF16 (aproximadamente 16 GB) permite aumentar el número de réplicas por nodo o reducir el número de GPUs necesarias para un mismo throughput.
- Prototipado e investigación sobre cuantización: el repositorio incluye métricas de KL, top-1 y gráficas comparativas, lo que lo hace útil como referencia para estudiar el impacto de NVFP4 en la calidad de un modelo de 8B.
- Evaluación comparativa de métodos de cuantización: el autor publica BENCHMARKS.md con rivales (NVIDIA, RedHatAI), lo que facilita reproducir comparaciones entre pipelines de cuantización.
- Chatbots de atención al cliente con contexto moderado: el modelo base soporta conversaciones multi-turno; esta versión cuantizada mantiene un top-1 de 93,65 % en el conjunto de chat según el autor, lo que sugiere degradación limitada.
- Generación de texto en pipelines de CI/CD o herramientas internas: al ser un checkpoint de transformers con safetensors, se integra en flujos existentes que ya consumen Llama 3.1 8B, sustituyendo únicamente el checkpoint por la versión cuantizada.

## Benchmarks y rendimiento

Métricas de fidelidad frente a la referencia BF16 en GPU completa, publicadas por el autor:

| Metrica | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (6,03 GB) | 0,032744 | 91,78 % | 0,022928 | 93,65 % | 0,031570 | 91,29 % | 6/7 |

Comparativa de KL media W4A4 reportada en la model card:

| Pipeline | KL media (3 textos) |
|---|---:|
| Xylolabs NVFP4 | 0,0758 |
| NVIDIA (referencia) | 0,1101 |
| RedHatAI | 0,0989 |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,0 GB solo para pesos; añadir KV cache y overhead del runtime. Para contexto largo conviene reservar varios GB adicionales.
- GPU recomendadas: GPUs NVIDIA con soporte nativo de NVFP4 (familia Blackwell, p. ej. B200, RTX 50xx). El formato NVFP4 puede no ser ejecutable en arquitecturas anteriores sin emulación o conversión.
- ¿Cabe en consumer GPU?: sí, en GPUs consumer compatibles con NVFP4; en GPUs sin soporte NVFP4 será necesario reconvertir los pesos o usar un runtime que lo emule.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se confirma soporte de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-NVFP4 | 8,03 B | no disponible | NVFP4 (6,0 GB) | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | no disponible | BF16 (~16 GB) | llama3.1 | Hugging Face |
| NVIDIA NVFP4 (referencia citada) | 8,03 B | no disponible | NVFP4 | llama3.1 | no disponible |
| RedHatAI (referencia citada) | 8,03 B | no disponible | NVFP4 | llama3.1 | no disponible |

Las dos últimas filas corresponden a los rivales mencionados en la model card; no se dispone de sus URLs ni de especificaciones detalladas más allá de la KL media reportada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de fidelidad respecto a BF16; el autor reporta KL no nula en todos los conjuntos evaluados y un answer check de 6/7, lo que indica fallos ocasionales.
- El formato NVFP4 requiere hardware compatible; en GPUs sin soporte nativo puede no ser desplegable directamente.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) que permitan evaluar el impacto real en calidad más allá de la KL y el top-1.
- Riesgo de alucinación inherente al modelo base Llama 3.1 8B Instruct; la cuantización puede agravarlo en contextos largos o dominios especializados.
- Idiomas soportados no documentados en esta conversión; se asume el comportamiento del modelo base, pero no está confirmado.
- Restricciones de licencia: hereda la licencia llama3.1, con las condiciones de uso comercial de Meta para Llama 3.1; es necesario revisar el archivo LICENSE del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria independiente.
- No se detalla el dataset de calibración ni el proceso de validación, lo que dificulta reproducir las métricas reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio del método de cuantización (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Gráfica de KL media: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de top-1: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4/resolve/main/accuracy-top1-dark.png
