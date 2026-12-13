# North-ML1/Wind-Flame-2.0-SFT

## Resumen

Wind Flame 2.0 SFT es un checkpoint de investigación de aproximadamente 0,9 mil millones de parámetros desarrollado por North-ML (bajo la arquitectura denominada X5 / Aurora-State). A diferencia de los transformers autorregresivos convencionales, emplea un esquema de difusión enmascarada (masked diffusion) para la generación de texto, y este checkpoint concreto es un ajuste fino supervisado (SFT) orientado a chat y edición de código. Parte del checkpoint de enfriamiento del preentrenamiento en el paso 93.642 y se entrena con 656 pasos adicionales sobre una mezcla de datos conversacionales y filas de edición de código con spans enmascarados.

El modelo es relevante como artefacto de investigación para quienes estudian modelos de lenguaje basados en difusión y técnicas de edición de código mediante enmascaramiento de spans, no como asistente listo para producción. Su tokenizador es el de SmolLM2 (49.152 tokens) y su contexto es de 2.048 tokens. Se publica bajo licencia Apache-2.0 junto con el código de carga y los pesos en safetensors, aunque requiere GPU CUDA por el uso de kernels Triton.

Los resultados publicados son modestos: en tareas de conocimiento general (MMLU, ARC-Challenge, HellaSwag) ronda el azar, mientras que en edición de código con el span defectuoso marcado alcanza pass@1 de 0,555 en la tarea FIX. La escritura de funciones desde cero es muy débil (pass@1 0,034). El propio autor lo describe explícitamente como un checkpoint de investigación, no como un asistente terminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked diffusion language model (X5 / Aurora-State), construida sobre PyTorch con kernels Triton |
| Parametros totales | 936,7 M elementos tensoriales almacenados (905,2 M entrenables), en bf16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (pesos y codigo); tokenizador y embeddings de SmolLM2 bajo Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), mas codigo en `code/` y `model_args.txt` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusión enmascarada para lenguaje, identificada por el autor como X5 / Aurora-State. En lugar de predecir el siguiente token de forma autorregresiva, el modelo aprende a reconstruir tokens enmascarados dentro de una secuencia, lo que permite generar texto mediante un proceso iterativo de desenmascaramiento. La implementación depende de kernels Triton y requiere GPU CUDA; no se ha verificado la carga en CPU. El tokenizador es el de SmolLM2 (49.152 tokens) y los embeddings iniciales provienen del donante SmolLM2-360M, descargados en el primer uso.

El preentrenamiento parte del checkpoint de enfriamiento en el paso 93.642 (el repositorio base público contiene el paso 91.791). El SFT consta de 656 pasos, aproximadamente 29 minutos en 4 GPU, con una entropía cruzada de validación final de 2,2085. Los datos de entrenamiento, publicados como `North-ML1/Wind-Flame-data`, combinan un conjunto de chat y herramientas (`sft_pilot`: filas humanas derivadas de Dolly y OASST, una proporción limitada de filas generadas por GLM-5.3, y filas programáticas de matemáticas y uso de herramientas) con 51.223 filas de edición de spans enmascarados construidas a partir de soluciones de MBPP, APPS y CodeContests con bugs inyectados vía AST y verificados por tests (el 40 % de las filas de SFT son de edición de código).

## Capacidades

- Generación de texto conversacional en inglés, con calidad limitada y errores gramaticales frecuentes en formato libre.
- Edición de código con el span defectuoso marcado explícitamente: localiza y corrige el bug dentro del fragmento señalado.
- Razonamiento matemático y de uso de herramientas de forma limitada, a partir de filas programáticas del dataset de SFT.
- Soporte de tool calling entrenado de forma parcial mediante el mix `sft_pilot`, sin garantías de fiabilidad.
- Capacidad de desenmascaramiento iterativo propia de los modelos de difusión, que permite revisar y reconstruir spans de forma no estrictamente secuencial.
- No dispone de modo de razonamiento explícito, visión, audio ni capacidades multimodales.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Investigación en modelos de difusión para lenguaje: el checkpoint permite reproducir y estudiar el comportamiento de la arquitectura X5 / Aurora-State en tareas controladas, comparando el desenmascaramiento iterativo con la generación autorregresiva.
- Edición de código asistida con span marcado: integrar el modelo en un pipeline donde una herramienta externa (linter, analizador estático o test fallido) señale el fragmento defectuoso y el modelo proponga la corrección, aprovechando su pass@1 de 0,555 en la tarea FIX.
- Reproducción de experimentos de SFT: el repositorio incluye el código de carga, `model_args.txt` y los contadores de paso en los metadatos de safetensors, lo que facilita replicar el ajuste fino sobre el checkpoint base.
- Estudio de la inyección de bugs con AST: las 51.223 filas de edición verificadas por tests sirven como banco de pruebas para evaluar la capacidad de corrección de modelos pequeños.
- Evaluación comparativa de tokenizadores: al usar el tokenizador de SmolLM2 con un donante de embeddings distinto, permite analizar el impacto del tokenizador en modelos de difusión.
- Docencia y divulgación: como ejemplo didáctico de modelo de difusión enmascarada de menos de 1.000 millones de parámetros que cabe en una GPU de consumo.

## Benchmarks y rendimiento

Resultados zero-shot de elección múltiple, n = 500 por tarea, medidos con el almacén de recuperación adjunto (no incluido en el repositorio):

| Tarea | Precisión | Azar |
|---|---|---|
| MMLU | 27,8 % | 25 % |
| ARC-Challenge | 20,8 % | 25 % |
| ARC-Easy | 49,6 % | 25 % |
| HellaSwag | 24,2 % | 25 % |

Con n = 500, cada cifra conlleva aproximadamente ±4 puntos de ruido; solo ARC-Easy se sitúa claramente por encima del azar.

Edición de código en el split de test de MBPP (`eval_fix` / `eval_write`):

| Tarea | Resultado |
|---|---|
| FIX, span de bug proporcionado | pass@1 0,555; pass@8 0,69 |
| WRITE (escribir el cuerpo de la función) | pass@1 0,034 |

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 936,7 M de parámetros ocupan aproximadamente 1,9 GB de pesos; con overhead de activaciones y kernels Triton, se recomienda al menos 8-12 GB de VRAM.
- GPU recomendadas: cualquier GPU CUDA con soporte Triton; una RTX 4090 o A100/H100 ofrecen margen holgado, aunque el modelo es pequeño y cabe en GPUs de gama media.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; no se ha verificado la carga en CPU.
- Opciones de despliegue: carga mediante `load_wind_flame.py` con PyTorch, transformers y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que la arquitectura de difusión no es compatible directamente con los runners autorregresivos estándar.
- Latencia y throughput: no disponibles; el proceso de desenmascaramiento iterativo implica múltiples pasadas por secuencia, por lo que la latencia será superior a la de un transformer autorregresivo del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wind Flame 2.0 SFT | 936,7 M | 2.048 | Difusion enmascarada | Apache-2.0 | Hugging Face |
| SmolLM2-360M | 360 M | 8.192 (segun variante) | Transformer autorregresivo | Apache-2.0 | Hugging Face |
| Modelos de difusion para lenguaje comparables | No disponible | No disponible | Difusion enmascarada | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos directos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Errores gramaticales frecuentes en chat de formato libre, segun reconoce el propio autor.
- No localiza bugs por sí mismo en conversacion: la tarea FIX solo funciona cuando el span defectuoso esta marcado, no cuando el usuario describe un fallo.
- Escritura de funciones desde cero muy debil (pass@1 0,034).
- Precisión de conocimiento cercana al azar en MMLU, ARC-Challenge y HellaSwag a esta escala.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta ingles.
- Requiere GPU CUDA por los kernels Triton; la carga en CPU no esta verificada.
- El almacen de recuperacion usado en los benchmarks no esta incluido en el repositorio, por lo que los resultados publicados no son reproducibles sin el.
- Licencia Apache-2.0 para pesos y codigo, pero los datos de entrenamiento arrastran sus propias licencias (Dolly CC-BY-SA-3.0, OASST2 Apache-2.0, MBPP CC-BY-4.0, APPS MIT, CodeContests CC-BY-4.0, salidas de GLM-5.3 bajo su licencia), lo que conviene revisar antes de un uso comercial.
- Es un checkpoint de investigacion, no un asistente terminado; no deberia desplegarse en produccion orientada a usuarios sin una evaluacion exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/North-ML1/Wind-Flame-2.0-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/North-ML1/Wind-Flame-data
- Repositorio base (checkpoint del paso 91.791): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
