# staccs/lecore-hrr-gpt2

## Resumen

lecore-hrr-gpt2 es un repositorio de investigación publicado por el usuario staccs en Hugging Face que contiene código de atención HRR (holographic reduced representations) aplicado a la arquitectura GPT-2, junto con checkpoints de pequeño tamaño. No es un modelo de producción: el propio autor indica explícitamente en la model card que se trata de un trabajo en progreso y que "no es un modelo funcional todavía" (el recuerdo de passkeys falla). El objetivo del proyecto es sustituir la atención softmax estándar por un operador de atención lineal basado en HRR que mantenga un estado de memoria de tamaño constante, independientemente de la longitud de contexto, eliminando la necesidad de una caché KV que crece con el número de tokens.

La propuesta técnica es relevante porque ataca uno de los cuellos de botella clásicos de los transformers: el coste de memoria O(T) de la caché KV en contextos largos. Según las mediciones del autor, un estado HRR de 139 KB en GPT-2 Large (709M) sustituiría a una caché KV de 22,5 GB a 128K tokens, con una degradación de calidad del 0,7 % en la prueba de concepto. Sin embargo, los resultados publicados corresponden a corpus de validación muy pequeños (TinyShakespeare, WikiText-2) y a modelos de hasta 709M parámetros, no a los modelos grandes que se mencionan como trabajo futuro.

El repositorio ocupa 14,7 GB y no registra descargas ni likes en el momento de la consulta. La licencia es MIT y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 con atención HRR (holographic reduced representations) lineal y compuerta, en lugar de atención softmax |
| Parametros totales | Variantes de 835K, 85M, 303M y 709M (checkpoints incluidos); 1,5B mencionado como objetivo de escalado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el estado HRR es constante a cualquier longitud; se reportan pruebas a 65K, 8K, 128K y 1M tokens en tablas de memoria) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (repo de 14,7 GB); se menciona servicio con vLLM |

## Arquitectura y entrenamiento

La arquitectura parte de GPT-2 y sustituye el operador de atención softmax por una atención HRR con compuerta. Las HRR son una técnica de representación distribuida que permite combinar y recuperar estructuras simbólicas mediante operaciones algebraicas (binding, superposition, unbinding), lo que aquí se traduce en un estado de memoria holográfico de tamaño fijo por capa. El autor describe una implementación `gated_scan v3` que reemplaza un tensor pairwise de coste O(C²) por un bucle estable de coste O(T·F), usando `torch.fft.rfft` en CUDA (con fallback a matmul DFT en MPS). Según la model card, esto reduce el pico de memoria de 40 GB (OOM en A100 con batch=8) a 1,7 GB, una reducción de 23×, y permite escalar hasta 1,5B parámetros en una A100 de 80 GB.

Los datos de entrenamiento publicados son muy limitados: TinyShakespeare (char-level, ~1 MB) y WikiText-2 (2M tokens). No se documenta un corpus de preentrenamiento a gran escala, ni fases de RLHF, DPO o ajuste por instrucciones. El autor menciona un job "from-scratch" sobre OLMo 2 con mezcla original y sustitución por HRR en 8×A100, pero aclara que es un trabajo distinto y no forma parte de este repositorio. También se menciona un experimento con GPT-2 Medium (303M) sobre FineWeb-2 `deu_Latn` comparando HRR frente a softmax, que se inició pero cuya máquina fue destruida antes de completarse; no hay checkpoint de ese run en el repo. En consecuencia, no existe evidencia publicada de entrenamiento a escala de producción.

## Capacidades

- Generación de texto autoregresiva en inglés, limitada a los checkpoints pequeños entrenados sobre TinyShakespeare y WikiText-2.
- Modelado de lenguaje a nivel de carácter (char-level) en la prueba de concepto de 835K y a nivel de subpalabras en los checkpoints GPT-2.
- Atención lineal con estado de memoria constante, que en teoría permite contextos arbitrariamente largos sin crecimiento de la caché KV.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe (solo inglés).
- No se documenta modo thinking, visión ni audio.
- El autor indica que el modelo "no es funcional todavía": el recuerdo de passkeys falla, por lo que no debe considerarse un modelo listo para uso.

## Casos de uso

- Investigación sobre atención lineal y memorias holográficas: el repositorio sirve como base reproducible para estudiar si las HRR pueden sustituir a la atención softmax sin colapso de calidad, comparando curvas de pérdida y BPC frente a un baseline idéntico.
- Experimentos de eficiencia de memoria en contextos largos: permite medir el estado HRR constante (28 KB a 139 KB según tamaño) frente a una caché KV que crece O(T), útil para trabajos académicos sobre inferencia de contexto extendido.
- Pruebas de escalado de operadores de atención: el código `gated_scan v3` y el script de conversión permiten reproducir el escalado de 835K a 709M parámetros en una sola GPU, como banco de pruebas para nuevas variantes.
- Docencia y divulgación: los checkpoints pequeños y el corpus TinyShakespeare facilitan demostraciones de entrenamiento y muestreo de modelos GPT-2 modificados en entornos con recursos limitados.
- Validación de técnicas de reducción de memoria en A100/H100: el autor reporta métricas de pico de memoria (1,7 GB frente a 40 GB) que pueden reutilizarse como referencia en pruebas de OOM y optimización de kernels.
- Prototipado de arquitecturas alternativas: investigadores que quieran injertar HRR en otros transformers (Llama, Qwen) pueden partir del operador y del pipeline de conversión descritos, aunque el autor advierte que esas conversiones "no están activas".

## Benchmarks y rendimiento

Los únicos datos publicados son de modelado de lenguaje medido en bits por carácter (BPC) sobre corpus pequeños, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación tal como aparecen en la model card.

| Modelo | Parámetros | Corpus | Train loss | BPC de validación | Estado |
|---|---|---|---|---|---|
| GPT-2 Small HRR | 85M | TinyShakespeare | 0,09 | 5,21 (sobreajuste) | completado |
| GPT-2 Small HRR | 85M | WikiText-2 | 1,23 | 1,79 | completado |
| GPT-2 Medium HRR | 303M | TinyShakespeare | 1,17 | 2,17 | completado |
| GPT-2 Large HRR | 709M | TinyShakespeare | 1,38 | 2,54 | completado |
| Prueba de concepto | 835K | TinyShakespeare (char) | no disponible | 2,551 (softmax: 2,532; +0,7 %) | completado |

| Métrica (prueba de concepto, 835K, contexto 65K) | Softmax | HRR |
|---|---|---|
| BPC de test | 2,532 | 2,551 |
| Estado de contexto | 256,2 MB | 3,2 KB |
| Latencia de decodificación | 138 ms/token | 9,8 ms/token |
| Reducción de estado | — | 82.322× |

| Modelo | Estado HRR | KV @ 8K | KV @ 128K | KV @ 1M | Reducción |
|---|---|---|---|---|---|
| GPT-2 Small (85M) | 28 KB | 288 MB | 4,5 GB | 36 GB | 1,3M× |
| GPT-2 Medium (303M) | 74 KB | 768 MB | 12 GB | 96 GB | 1,3M× |
| GPT-2 Large (709M) | 139 KB | 1,4 GB | 22,5 GB | 180 GB | 1,3M× |
| GPT-2 XL (1,5B) | 232 KB | 2,3 GB | 37,5 GB | 300 GB | 1,3M× |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que las cifras de GPT-2 Large en la tarjeta corresponden a TinyShakespeare antiguo y no a FineWeb, y que las conversiones de Qwen2.5-72B y DeepSeek-V4-Pro "no están activas".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Por tamaño de pesos, los checkpoints de 85M, 303M y 709M caben holgadamente en GPUs de consumo en fp16 (del orden de 0,2 GB, 0,6 GB y 1,4 GB respectivamente, cálculo orientativo a partir del número de parámetros); el repo completo ocupa 14,7 GB.
- GPU recomendadas según los experimentos del autor: A100 (80 GB) y H100 para los runs de escalado; una RTX 3090 para el experimento de GPT-2 Medium sobre FineWeb-2.
- Cabe en GPU de consumo: sí para los checkpoints pequeños (85M–709M), aunque no hay guía oficial de despliegue ni requisitos publicados.
- Opciones de despliegue: el autor menciona `vllm serve staccs/lecore-hrr-gpt2` para servir safetensors en crudo y `uvx qwencoin run staccs/lecore-hrr-gpt2` para ejecución local con API compatible con OpenAI `/v1`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la prueba de concepto de 835K, 9,8 ms/token a contexto 65K (frente a 138 ms/token con softmax). En el run de GPT-2 Medium sobre FineWeb-2 se reportan ~4,8k tokens/s en una RTX 3090. No hay cifras de latencia para los checkpoints GPT-2 publicados.

## Comparativa con modelos similares

No hay una comparación oficial con modelos de la misma categoría. La referencia más directa es el propio GPT-2 original con atención softmax, que el autor usa como baseline en sus experimentos (misma arquitectura, mismo corpus, misma semilla y mismo tokenizador, cambiando solo el operador de atención).

| Modelo | Parámetros | Contexto | Calidad (BPC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lecore-hrr-gpt2 (HRR) | 85M–709M | Constante (sin límite teórico) | 1,79 (WikiText-2, 85M); 2,54 (TinyShakespeare, 709M) | MIT | Hugging Face, trabajo en progreso |
| GPT-2 con softmax (baseline del autor) | 85M–709M | Limitado por caché KV O(T) | 2,532 en la prueba de concepto (835K) | MIT (GPT-2 original) | Hugging Face |
| Alternativas de atención lineal (p. ej. Linear Attention, Performer) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos para comparar con modelos de atención lineal ampliamente conocidos; la información proporcionada no incluye esas referencias.

## Limitaciones y advertencias

- El propio autor declara que es un trabajo en progreso y que "no es un modelo funcional todavía"; el recuerdo de passkeys falla.
- Los resultados se limitan a corpus muy pequeños (TinyShakespeare, ~1 MB; WikiText-2, 2M tokens) y a modelos de hasta 709M parámetros; no hay evidencia de calidad a escala.
- El modelo GPT-2 Small de 85M sobreajusta gravemente en TinyShakespeare (BPC 5,21), lo que el autor atribuye a que el corpus es demasiado pequeño para ese tamaño.
- Las cifras de GPT-2 Large en la tarjeta son de TinyShakespeare antiguo, no de FineWeb; el autor pide no tratarlas como actuales.
- Las conversiones de Qwen2.5-72B y DeepSeek-V4-Pro no están activas y no deben considerarse disponibles.
- Riesgo de alucinación: no evaluado; al ser checkpoints pequeños entrenados en corpus limitados, la generación es de baja calidad fuera del dominio de entrenamiento.
- Limitación de idioma: solo inglés declarado.
- Licencia MIT: permite uso comercial, pero al no ser un modelo funcional no se recomienda su uso en producción.
- El repositorio incluye capas de "Qwencoin" y "Leanify/1 Lean 4 warrant circuits" (bookends de la model card) que no están descritas técnicamente en la información disponible; conviene tratarlas con cautela.
- No hay guía de cuantización ni de despliegue en producción más allá de los comandos citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/lecore-hrr-gpt2
- Product overlay para Flash: https://huggingface.co/staccs/lecore-deepseek-v4-flash-hrr
- Dashboard del proyecto: https://ai.stacc.bio
- Chat en navegador: https://aichat.fyi/?model=staccs/lecore-hrr-gpt2
- Plugin de un clic: https://aichat.fyi/buzz?model=staccs/lecore-hrr-gpt2
- Script de arranque: https://aichat.fyi/run.sh
