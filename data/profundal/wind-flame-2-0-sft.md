# Profundal/Wind-Flame-2.0-SFT

## Resumen

Wind-Flame-2.0-SFT es un checkpoint de investigación de un modelo de lenguaje de difusión enmascarada (masked-diffusion) de aproximadamente 0,9B de parámetros, desarrollado por North-ML y publicado en Hugging Face por Profundal. Se trata de un ajuste supervisado (SFT) sobre el checkpoint de annealing del modelo base Wind-Flame 2.0, orientado a conversación y edición de código, con una ventana de contexto de 2.048 tokens y tokenizer SmolLM2 de 49.152 tokens.

El modelo emplea una arquitectura propietaria denominada X5 / Aurora-State, que combina difusión enmascarada con decodificación no autorregresiva, una alternativa a los transformers estándar que genera tokens de forma iterativa sobre máscaras. El SFT se realizó durante 656 pasos (unos 29 minutos en 4 GPU) con datos de chat y un 40 % de filas de edición de código con spans enmascarados, alcanzando una cross-entropy de validación final de 2,2085.

Es relevante como artefacto de investigación para estudiar modelos de difusión en el ámbito del lenguaje y el ajuste SFT sobre arquitecturas no autorregresivas, pero no está pensado como asistente listo para producción: sus resultados en benchmarks de conocimiento están cerca del azar y presenta debilidades notables en generación libre y localización de errores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Masked-diffusion language model (X5 / Aurora-State), no autorregresiva |
| Parámetros totales | 936,7M elementos de tensor almacenados (905,2M entrenables) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No disponible (pesos en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carga vía `load_wind_flame.py` con PyTorch) |

## Arquitectura y entrenamiento

Wind-Flame 2.0 es un modelo de lenguaje de difusión enmascarada (masked-diffusion) entrenado desde cero por North-ML bajo la arquitectura X5 / Aurora-State. A diferencia de los transformers autorregresivos, la generación se realiza de forma iterativa sobre tokens enmascarados, lo que permite decodificación no secuencial. La arquitectura utiliza kernels Triton y requiere GPU CUDA para su carga; no se ha verificado la ejecución en CPU. El tokenizer es SmolLM2 (49.152 tokens) y los embeddings se toman prestados de SmolLM2-360M. El checkpoint SFT parte del estado de cool-down/anneal del paso 93.642 de preentrenamiento (el repositorio base público contiene el paso 91.791).

El ajuste SFT consistió en 656 pasos (aproximadamente 29 minutos en 4 GPU) sobre una mezcla de filas de chat y un 40 % de filas de edición de código con spans enmascarados. Los datos de entrenamiento, publicados como `North-ML1/Wind-Flame-data`, incluyen `sft_pilot` (filas derivadas de Dolly y OASST escritas por humanos, una proporción limitada de filas generadas por GLM-5.3, y filas programáticas de matemáticas y uso de herramientas) y 51.223 filas de edición con spans enmascarados (soluciones de MBPP, APPS y CodeContests con errores inyectados mediante AST y verificados con tests). La cross-entropy de validación final fue 2,2085. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en inglés mediante decodificación por difusión enmascarada.
- Edición de código con spans de error marcados: la tarea FIX obtiene pass@1 de 0,555 y pass@8 de 0,69 en el split de test de MBPP (`eval_fix`).
- Escritura de cuerpo de función desde cero (tarea WRITE), aunque con rendimiento muy bajo (pass@1 de 0,034).
- Soporte de chat multi-turno básico, con filas de conversación y uso de herramientas en el conjunto SFT.
- Razonamiento matemático programático limitado, presente en los datos de entrenamiento.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking) según la información disponible.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Reparación de código con span marcado: el modelo puede corregir fragmentos de código delimitados explícitamente, con pass@1 de 0,555 en MBPP `eval_fix`, lo que lo hace útil en pipelines donde otra herramienta localiza el error y Wind-Flame lo repara.
- Investigación sobre modelos de difusión en lenguaje: sirve como banco de pruebas reproducible para estudiar decodificación no autorregresiva, annealing y SFT sobre arquitecturas masked-diffusion.
- Evaluación de técnicas de edición con spans enmascarados: los 51.223 pares de edición con errores inyectados por AST permiten reproducir experimentos de reparación de código controlados.
- Generación de datos sintéticos de edición de código: el modelo puede emplearse para producir pares bug-fix en entornos de investigación, siempre con verificación posterior mediante tests.
- Experimentos de destilación o comparación de arquitecturas: al ser un checkpoint pequeño (0,9B) y con licencia Apache-2.0, es adecuado como baseline en estudios comparativos frente a transformers autorregresivos del mismo tamaño.
- Prototipado académico de asistentes de chat en inglés: con contexto de 2.048 tokens, puede usarse en demos de investigación de conversación multi-turno, asumiendo sus limitaciones gramaticales y de conocimiento.

## Benchmarks y rendimiento

Evaluación zero-shot de opción múltiple, n = 500 por tarea, medida con el almacén de recuperación adjunto (no incluido en el repositorio):

| Tarea | Precisión | Azar |
|---|---|---|
| MMLU | 27,8 % | 25 % |
| ARC-Challenge | 20,8 % | 25 % |
| ARC-Easy | 49,6 % | 25 % |
| HellaSwag | 24,2 % | 25 % |

Con n = 500, cada cifra tiene aproximadamente ±4 puntos de ruido; solo ARC-Easy está claramente por encima del azar.

Edición de código en el split de test de MBPP (`eval_fix` / `eval_write`):

| Tarea | Resultado |
|---|---|
| FIX, span de error dado | pass@1 0,555; pass@8 0,69 |
| WRITE (escribir el cuerpo de la función) | pass@1 0,034 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 936,7M parámetros en bf16, el peso ocupa aproximadamente 1,9 GB, por lo que se estima un uso de VRAM de entre 2 y 4 GB según overhead de activaciones y kernels.
- GPU recomendadas: cualquier GPU CUDA con al menos ~4 GB de VRAM; el modelo se entrenó en 4 GPU (modelo concreto no especificado).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares con CUDA, aunque la carga en CPU no está verificada y la arquitectura requiere kernels Triton.
- Opciones de despliegue: carga mediante `load_wind_flame.py` con PyTorch, Transformers, safetensors y NumPy. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como referencia de categoría, el modelo comparte tokenizer y embeddings con SmolLM2-360M (Apache-2.0), pero no se dispone de datos comparativos de rendimiento entre ambos.

## Limitaciones y advertencias

- Errores gramaticales frecuentes en chat de forma libre.
- No localiza errores por sí solo: la tarea FIX funciona cuando el span defectuoso está marcado, no cuando el usuario describe un fallo.
- Escritura desde cero muy débil (pass@1 de 0,034 en WRITE).
- Precisión de conocimiento cercana al azar en MMLU, ARC-Challenge y HellaSwag a esta escala.
- Contexto limitado a 2.048 tokens, insuficiente para conversaciones o ficheros de código extensos.
- Solo soporta inglés.
- Es un checkpoint de investigación, no un asistente terminado; no debe desplegarse en producción sin validación adicional.
- Requiere GPU CUDA (kernels Triton); la carga en CPU no está verificada.
- El almacén de recuperación usado en los benchmarks no está incluido en el repositorio.
- Licencia Apache-2.0 para pesos y código, pero los datos de entrenamiento tienen licencias propias (Dolly CC-BY-SA-3.0, OASST2 Apache-2.0, MBPP CC-BY-4.0, APPS MIT, CodeContests CC-BY-4.0, salidas de GLM-5.3 bajo su licencia) que deben revisarse para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Profundal/Wind-Flame-2.0-SFT
- Dataset de entrenamiento: `North-ML1/Wind-Flame-data` (referenciado en la model card; URL no disponible)
- Repositorio base de Wind Flame 2.0 (checkpoint del paso 91.791): referenciado en la model card; URL no disponible
- Script de carga: `load_wind_flame.py` incluido en el repositorio del modelo
