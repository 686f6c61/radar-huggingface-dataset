# ShamelesAbyss/DeepSeek-R1-Distill-Llama-8B-QMF

## Resumen

DeepSeek-R1-Distill-Llama-8B-QMF es un artefacto de cuantización experimental publicado por el usuario ShamelesAbyss bajo la etiqueta Quantum Morph Laboratory (QML), que empaqueta el modelo upstream deepseek-ai/DeepSeek-R1-Distill-Llama-8B en un contenedor propio denominado QMF v1. No se trata de un modelo nuevo entrenado desde cero, sino de una compresión del modelo de razonamiento de DeepSeek destilado sobre la arquitectura Llama 3 de 8B parámetros, orientada a reducir el peso en VRAM hasta unos 2,61-2,84 GiB para que quepa íntegramente en una GPU de portátil de 8 GiB.

El interés del artefacto reside en su estrategia de compresión agresiva (INT3 con Hadamard y GPTQ, y una variante propietaria QMR-300 con mapeo MAP-B) y en que todo el motor de inferencia está implementado en Rust seguro, sin dependencias de Python, con backend GPU vía Vulkan. El autor reporta velocidades de decodificación de 19-27 tok/s en una RTX 4070 Laptop y una paridad casi total entre ejecución GPU completa e híbrida.

Es, sin embargo, un proyecto de nicho con cero descargas y cero likes en el momento de la ficha, con un motor propio no estándar (qml 0.12.1), lo que limita seriamente su adopción en producción frente a formatos convencionales como GGUF o safetensors cuantizados. La licencia MIT del upstream se mantiene, pero la fidelidad numérica respecto al modelo original es limitada (ratio de perplejidad de 1,19-1,21× y acuerdo top-1 del 78-84%).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only denso), 32 capas, hidden 4096, 32 cabezas de atención, 8 KV heads, head_dim 128, rope_theta 500000.0, RoPE scaling llama3 factor 8.0, vocab 128.256 |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens evaluados en las pruebas de razonamiento; contexto nativo del upstream no especificado en la información disponible |
| Tipos de cuantización | INT3 General (Hadamard + GPTQ) y QMR-300 General (CONVERGENCE MAP-B + GPTQ); KV cache INT8 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | QMF v1 (contenedor propietario de Quantum Morph Laboratory); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de tipo Llama 3 con 32 capas, dimensión oculta 4096, 32 cabezas de atención con 8 KV heads (GQA) y un vocabulario de 128.256 tokens. El upstream DeepSeek-R1-Distill-Llama-8B se obtuvo por destilación del modelo de razonamiento DeepSeek-R1 sobre esta base Llama, de modo que hereda el modo de razonamiento con etiquetas think y la generación de cadenas de pensamiento antes de la respuesta final. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del upstream en la documentación proporcionada.

La contribución del autor no es de entrenamiento sino de compresión: genera dos contenedores QMF v1 mediante cuantización INT3 con rotación de Hadamard y GPTQ, y una variante QMR-300 que aplica un esquema MAP-B propietario. La calibración se realizó sobre un corpus de 6 documentos y 199 tokens (fixtures generales de QML, disjuntos de los conjuntos de evaluación). El motor qml 0.12.1 implementa el escalado RoPE dependiente de frecuencia de llama3 y ejecuta la inferencia en Rust seguro con backend GPU Vulkan, sin fallback a CPU en las pruebas reportadas (225 operadores GPU, 0 fallbacks).

## Capacidades

- Generación de texto conversacional y de razonamiento multi-paso con cadenas de pensamiento (etiquetas think) heredadas del upstream DeepSeek-R1.
- Razonamiento matemático y resolución de problemas con formato de respuesta final y cajas boxed, aunque con tasa de acierto estricta baja en las pruebas del autor (3/12).
- Generación de código y tareas de razonamiento lógico, evaluadas en los conjuntos TITAN, CHIMERA, SCRIBE y CONVERGENCE del autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado por la ventana de contexto evaluada (8192 tokens) y por la tendencia a agotar el límite de 4096 tokens de generación.
- Capacidades multilingües: solo inglés declarado.
- Capacidad especial: modo de razonamiento con etiquetas think y decodificación GPU completa con KV cache INT8; no se reporta visión ni audio.

## Casos de uso

- Inferencia de razonamiento en hardware de consumo: el contenedor QMR-300 ocupa 2,61 GiB de VRAM, por lo que puede ejecutarse íntegramente en una GPU de portátil de 8 GiB como la RTX 4070 Laptop, permitiendo probar un modelo de razonamiento de 8B sin infraestructura de servidor.
- Prototipado de pipelines de razonamiento en local: útil para desarrolladores que quieran experimentar con cadenas de pensamiento y formato de respuesta final sin depender de APIs externas, aceptando la pérdida de fidelidad frente al modelo original.
- Evaluación de técnicas de cuantización extrema: el artefacto sirve como referencia para investigar el impacto de INT3 con Hadamard y GPTQ en la calidad de razonamiento, con métricas de perplejidad, KL y acuerdo top-1 publicadas.
- Despliegue en entornos con restricciones de memoria: al no requerir Python ni dependencias pesadas, el motor Rust puede integrarse en aplicaciones de escritorio o sistemas embebidos con GPU Vulkan.
- Generación de texto en inglés con contexto medio: tareas de resumen, redacción técnica o respuesta a preguntas en inglés donde el contexto no supere los 8192 tokens y no se requiera precisión matemática alta.
- Experimentación con motores de inferencia alternativos: comparación de latencia y throughput (19-27 tok/s) frente a llama.cpp o vLLM en el mismo hardware para estudiar el trade-off entre compresión y velocidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en su model card (backend GPU completo, KV INT8):

| Variante | TITAN /12 | CHIMERA /12 | SCRIBE /16 | CONVERGENCE /24 | MICRO /10 | tok/s decodificación |
|---|---:|---:|---:|---:|---:|---:|
| int3-general | 5 | 3 | 1 | 4 | 0 (+2 no puntuados) | 22,78-26,59 |
| qmr-300-general | 5 | 3 | 1 | 3 | 0 (+2 no puntuados) | 21,40-23,58 |

Evaluación de razonamiento DeepSeek (ctx 8192, max_tokens 4096, greedy):

| Variante | Acierto estricto final | Coincidencia exacta boxed | Cierre think | Límite 4096 alcanzado |
|---|---:|---:|---:|---:|
| int3-general | 3/12 (R02, R03, R07) | 0/12 | 8/12 | no disponible |
| qmr-300-general | no disponible | no disponible | no disponible | no disponible |

Fidelidad numérica respecto a la referencia BF16 (Ref PPL = 14,562754):

| Variante | Error Frobenius relativo medio | PPL candidato | Ratio PPL | KL de logits medio | Acuerdo top-1 | Coseno capa final |
|---|---:|---:|---:|---:|---:|---:|
| int3-general | 0,2223 | 17,355482 | 1,1918× | 0,238697 | 84,12% | 0,9354 |
| qmr-300-general | 0,2302 | 17,628460 | 1,2105× | 0,352503 | 78,82% | 0,9215 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 2,84 GiB para int3-general y 2,61 GiB para qmr-300-general en ejecución GPU completa.
- VRAM de KV cache INT8: 132 MiB en contexto 2048 (138.412.032 bytes de pico).
- GPU recomendadas: RTX 4070 Laptop 8 GiB (medida por el autor); cualquier GPU Vulkan con al menos 4-5 GiB libres debería acomodar los pesos más el KV.
- Cabe en GPU de consumo: sí, según el autor, en GPUs de 8 GiB; no se reportan pruebas en GPUs de 4 o 6 GiB.
- Opciones de despliegue: exclusivamente el motor propietario qml 0.12.1 (binario Windows qml.exe con SHA-256 publicado); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 20,28 tok/s (int3-general) y 19,05 tok/s (qmr-300-general) en GPU completa; 2,57 y 2,31 tok/s en modo híbrido GPU-CPU, lo que supone una aceleración de 7,89× y 8,25× respectivamente.
- RAM de host: el autor impone un suelo de 6 GiB libres para la ruta de referencia BF16 en streaming.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| DeepSeek-R1-Distill-Llama-8B-QMF (este) | 8,03B | 8192 evaluado | QMF v1 (INT3) | MIT | HF, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B (upstream) | 8,03B | no disponible | safetensors BF16 | MIT | HF oficial |
| Llama 3 8B Instruct | 8,03B | 8192 | safetensors, GGUF | Llama 3 license | HF oficial, amplia adopción |
| Qwen2.5 7B Instruct | 7,6B | 32.768 | safetensors, GGUF, AWQ | Apache 2.0 | HF oficial, amplia adopción |

La comparación directa con los modelos de la tabla no está disponible en términos de benchmarks, ya que el autor solo publica métricas internas de sus propios conjuntos. Frente al upstream, la ventaja es la reducción de 14,96 GiB a 2,61-2,84 GiB de pesos, a costa de un ratio de perplejidad de 1,19-1,21× y una caída del acuerdo top-1 al 78-84%.

## Limitaciones y advertencias

- Fidelidad numérica degradada: el ratio de perplejidad de 1,19-1,21× y el acuerdo top-1 del 78-84% implican que las respuestas pueden diferir sustancialmente del modelo original, especialmente en razonamiento matemático (0/12 en coincidencia exacta boxed).
- Tendencia a agotar el límite de generación: en la evaluación de razonamiento con max_tokens 4096, solo 8 de 12 casos cerraron la etiqueta think, lo que indica cadenas de pensamiento que no terminan.
- Motor propietario y no estándar: el contenedor QMF v1 solo se puede ejecutar con qml 0.12.1, un binario Windows publicado por el autor; no hay soporte para ecosistemas estándar, lo que dificulta la integración en producción y la reproducibilidad.
- Idioma: solo inglés declarado; no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Contexto limitado: las pruebas se realizaron a 2048 y 8192 tokens; no se documenta el contexto nativo máximo del upstream ni el comportamiento más allá de 8192.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni de tasa de alucinación; al ser una destilación de razonamiento, el riesgo de alucinación en dominios factuales es relevante y no está cuantificado.
- Licencia: MIT heredada del upstream, lo que permite uso comercial, pero el autor no ofrece garantías sobre la calidad del artefacto ni sobre la cadena de custodia de los pesos comprimidos.
- Madurez: cero descargas y cero likes en el momento de la ficha, creado y actualizado el mismo día; es un artefacto experimental sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/DeepSeek-R1-Distill-Llama-8B-QMF
- Modelo upstream: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Repositorio GitHub del motor: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Release v0.12.1 RESONANCE: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.12.1
- Colección Quantum Morph Laboratory en Hugging Face: https://huggingface.co/collections/ShamelesAbyss/quantum-morph-laboratory-6b15f26335f8a6a66b63fa0c
