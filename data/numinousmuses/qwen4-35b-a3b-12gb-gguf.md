# numinousmuses/Qwen4-35B-A3B-12GB-GGUF

## Resumen

Qwen4-35B-A3B-12GB-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario numinousmuses. Se trata de una variante Mixture-of-Experts (MoE) de 35B de parámetros totales con 3B activos por token, optimizada específicamente para ejecutarse en GPUs de 12 GB de VRAM mediante llama.cpp. El archivo principal, `qwen4-iq-c.gguf`, ocupa 25,7 GB en disco.

La relevancia de esta publicación reside en su estrategia de cuantización mixta: mantiene los expertos MoE en tipos muy agresivos (IQ2_XXS, IQ2_XS e IQ2_S, con una media de 2,17 bits por peso) mientras conserva atención, expertos compartidos, routers y capa de salida en Q6_K o F32. Según el autor, esta asignación minimiza la degradación respecto a BF16 dentro de un presupuesto de 11.800 MiB de VRAM a 32k de contexto.

El modelo incluye una tabla n-gram por capa (`per_layer_token_embd`) de aproximadamente 14 GB que llama.cpp mantiene en RAM del sistema, por lo que el autor recomienda al menos 16 GB de memoria del sistema además de la GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capa MTP (multi-token prediction) y tablas n-gram por capa |
| Parametros totales | 56.376.690.560 en el repo (35B en el modelo base segun el nombre); 32,2B en tensores de expertos segun el autor |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 32.000 tokens medidos; contexto máximo nativo no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S (expertos), Q6_K (atención, experto compartido, hyper-connection, output head), Q4_K (expertos de la capa MTP), F32 (routers), Q5_0 (tabla n-gram en RAM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye imatrix de 389 MB y scripts auxiliares |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B utiliza una arquitectura Mixture-of-Experts con 35B de parámetros totales y 3B activos, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. La arquitectura incluye tensores de "hyper-connection", una capa MTP (multi-token prediction) y una tabla n-gram por capa (`per_layer_token_embd`) que el archivo GGUF almacena en Q5_0 y que llama.cpp carga en memoria del sistema, ocupando unos 14 GB.

El proceso de cuantización empleado por el autor consistió en: 1) construir una matriz de importancia con `llama-imatrix` sobre 168.000 tokens (64 ventanas de wiki, web, código y trazas agenticas propias de Qwen4, más 96 conversaciones cortas); 2) asignar tipos a los 80 tensores de expertos (32,2B de parámetros) mediante un algoritmo greedy basado en sensibilidad medida (ganancia KL por tensor) y un presupuesto máximo; 3) fijar el resto de tensores en Q6_K tras medir experimentalmente que la mayor parte del error a 4 bits proviene de los 1,6 GB de tensores no-expertos, no de los 32B de expertos. El script del asignador (`code/alloc_iq.py`) está incluido en el repositorio.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general, según la pipeline text-generation del Hub.
- Capacidades de código demostradas en HumanEval (89-90,2) y MBPP (80-83) con el archivo cuantizado.
- Capacidades matemáticas demostradas en GSM8K (94-96) con el archivo cuantizado.
- Conocimiento general evaluado en MMLU-Pro (73,5-76,5) y ARC-Challenge (95).
- Capa MTP incluida en el GGUF (expertos en Q4_K), compatible con decodificación especulativa en llama.cpp.
- Compatible con el ecosistema llama.cpp y endpoints compatibles con OpenAI.
- Capacidades multilingües, de tool calling y de agentes: no detalladas en la información disponible; el autor menciona una suite agéntica de 100 tareas que quedó sin completar.

## Casos de uso

- Inferencia local en GPU de consumo: el archivo cabe en una GPU de 12 GB a 32k de contexto (11.776 MiB en uso) con 512 MiB libres para escritorio y driver, permitiendo ejecutar un MoE de 35B en tarjetas como RTX 3060 12GB o RTX 4070.
- Asistentes conversacionales con contexto largo: los 32k tokens de ventana medidos permiten mantener conversaciones multi-turno extensas o procesar documentos largos sin re-cuantizar ni descargar el modelo.
- Generación de código asistida: los 89-90,2 puntos en HumanEval y 80-83 en MBPP con el archivo cuantizado lo hacen viable en estaciones de trabajo con GPU de 12 GB para autocompletado y generación de funciones.
- Resolución de problemas matemáticos: 94-96 puntos en GSM8K lo sitúan como opción local razonable para pipelines de razonamiento aritmético sin acceso a API externa.
- Prototipado de agentes y pipelines de tool calling: la compatibilidad con llama-server y endpoints OpenAI permite integrarlo en entornos de desarrollo sin infraestructura cloud.
- Evaluación de técnicas de decodificación especulativa: la inclusión de la capa MTP en Q4_K permite experimentar con speculative decoding en llama.cpp.
- Entornos con presupuesto de VRAM estricto: con 16 GB de RAM del sistema adicionales para la tabla n-gram, el modelo ofrece una alternativa local a modelos densos de 7B-13B con mayor calidad de razonamiento.

## Benchmarks y rendimiento

Medidas por el autor el 2026-12-23 y 24 con llama-server, reasoning effort low, temperature 1.0, top-p 0.95, top-k 64 y 2.048 tokens de salida. Suites: ARC-Challenge (100), GSM8K (150), HumanEval (164), MBPP (100) y MMLU-Pro (200).

| Modelo | VRAM 32k (MiB) | ARC-C | GSM8K | HumanEval | MBPP | MMLU-Pro | Media |
|---|---|---|---|---|---|---|---|
| Base BF16 | No cabe | 98,0 | 96,0 | 95,7 | 79,0 | 79,5 | 89,6 |
| Unsloth UD-IQ2_XXS | 12.092 | 96,0 | 94,7 | 89,0 | 82,0 | 76,0 | 87,5 |
| **iq-c (run 1)** | 11.776 | 95,0 | 94,0 | 89,0 | 83,0 | 73,5 | 86,9 |
| **iq-c (run 2)** | 11.776 | 95,0 | 96,0 | 90,2 | 80,0 | 76,5 | 87,5 |
| TernaryNet T-Qwen4 9.8 GB | No disponible | 96,0 | 94,0 | 89,0 | 74,0 | 74,0 | 85,4 |
| Unsloth UD-IQ1_M (run 1) | 11.124 | 97,0 | 92,7 | 88,4 | 75,0 | 72,0 | 85,0 |
| Unsloth UD-IQ1_M (run 2) | 11.124 | 97,0 | 92,7 | 86,0 | 73,0 | 75,0 | 84,7 |
| TernaryNet T-Qwen4 8.9 GB | No disponible | 93,0 | 94,7 | 90,2 | 70,0 | 70,5 | 83,7 |
| r5 (ternario + 2 bits) | 11.856 | 93,0 | 85,3 | 81,1 | 64,0 | 65,5 | 77,8 |

Media de iq-c: 87,2 en dos ejecuciones. Distancia al modelo original (KL divergence frente a BF16, 40 chunks de 512 tokens):

| Archivo | Wiki KL / top-1 igual | Chat KL / top-1 igual |
|---|---|---|
| Unsloth UD-IQ2_XXS | 0,244 / 80,3% | 0,185 / 85,6% |
| Unsloth UD-IQ1_M | 0,299 / 78,5% | 0,226 / 84,6% |
| TernaryNet 9.8 GB | 0,339 / 77,9% | 0,267 / 84,5% |
| r5 | 0,371 / 76,3% | 0,272 / 83,7% |
| **iq-c** | 0,432 / 76,0% | 0,322 / 82,8% |

## Requisitos de hardware

- VRAM: 11.170 MiB a 8k de contexto y 11.776 MiB a 32k de contexto, medidos en una A100 con una ranura, flash attention activado y tras generar 512 tokens. El presupuesto objetivo es de 11.800 MiB para una tarjeta de 12 GB (12.288 MiB), dejando unos 490-512 MiB para escritorio y driver.
- RAM del sistema: al menos 16 GB recomendados por el autor, para alojar la tabla n-gram por capa (~14 GB) que llama.cpp mantiene en memoria del sistema.
- GPU recomendadas: tarjetas de 12 GB (RTX 3060 12GB, RTX 4070); también compatible con GPUs de mayor VRAM (A100, H200) donde el margen es amplio.
- Cabe en GPU de consumo: sí, en cualquier GPU con 12 GB o más.
- Despliegue: llama.cpp / llama-server (requisito del autor); compatible con herramientas que consuman GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Disco: 25,7 GB para el archivo `qwen4-iq-c.gguf`, más 389 MB para la imatrix.

## Comparativa con modelos similares

| Modelo / archivo | Parámetros | Contexto | Rendimiento (media suite) | VRAM 32k | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 | 35B/3B activos | No disponible | 89,6 | No cabe en 12 GB | Apache 2.0 |
| **iq-c (este archivo)** | 35B/3B activos | 32k medidos | 87,2 (2 runs) | 11.776 MiB | Apache 2.0 |
| Unsloth UD-IQ2_XXS | 35B/3B activos | No disponible | 87,5 | 12.092 MiB | Apache 2.0 |
| Unsloth UD-IQ1_M | 35B/3B activos | No disponible | 84,85 (2 runs) | 11.124 MiB | Apache 2.0 |
| TernaryNet T-Qwen4 9.8 GB | 35B/3B activos | No disponible | 85,4 | No medido igual | No disponible |

Las comparativas disponibles son todas cuantizaciones del mismo modelo base. iq-c es la opción que, dentro del presupuesto de 12 GB con margen para escritorio, obtiene la puntuación media más alta según las mediciones del autor. Modelos comparables de otros fabricantes con la misma arquitectura MoE no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización es agresiva en los expertos (media 2,17 bits por peso); el propio autor reconoce que iq-c es el archivo con mayor distancia KL al BF16 de los comparados (0,432 en wiki y 0,322 en chat frente a 0,244 y 0,185 del IQ2_XXS de Unsloth).
- La evaluación de agente de código (100 tareas) quedó sin completar en fecha 2026-12-24, por lo que no hay datos de rendimiento agéntico.
- Requiere al menos 16 GB de RAM del sistema además de la VRAM, por la tabla n-gram de ~14 GB.
- Sesgos: no documentados en la información disponible; el modelo base Apache 2.0 hereda los sesgos propios de sus datos de entrenamiento, no detallados aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; los valores de MMLU-Pro (73,5-76,5) frente a BF16 (79,5) indican cierta pérdida de precisión en conocimiento.
- Idiomas soportados: no declarados; no se garantiza cobertura multilingüe más allá del inglés.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia y los términos del modelo base `Qwen/Qwen4-35B-A3B` antes de desplegar en producción.
- Contexto máximo nativo no declarado; las mediciones del autor solo cubren hasta 32k tokens.
- Dependencia de llama.cpp: los archivos TernaryNet comparados requieren un fork propio; este archivo está pensado para llama.cpp estándar, pero no se han publicado pruebas de compatibilidad con vLLM, TGI u otros backends.

## Enlaces

- [Hugging Face: numinousmuses/Qwen4-35B-A3B-12GB-GGUF](https://huggingface.co/numinousmuses/Qwen4-35B-A3B-12GB-GGUF)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Write-up del autor: fitting a 113 gb model (qwen4 35b) on a 12 gb gpu](https://joshuaokolo.com/small-gpu-quants)
