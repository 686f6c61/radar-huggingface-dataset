# yiranwangwyn/perceiver-retrieval

## Resumen

Perceiver for Retrieval es una implementación a pequeña escala de la arquitectura Perceiver orientada a tareas de recuperación (retrieval), publicada por el usuario yiranwangwyn en Hugging Face bajo licencia MIT. No se trata de un modelo entrenado ni de una release con pesos listos para producción: el repositorio contiene principalmente el código fuente (`main.py`), una configuración de arquitectura (`config.json`), una receta de entrenamiento por defecto (`training_args.json`) y un checkpoint de inicialización (`model.safetensors`) válido únicamente para pruebas de humo (smoke tests).

El modelo emplea la arquitectura Perceiver, un transformer con mecanismo de atención cruzada sobre un conjunto latente de tamaño fijo, lo que en teoría permite procesar entradas de longitud variable con un coste computacional acotado. La variante publicada es de escala "small", con atención de tipo flash, fusión de bajo rango (low rank), activación GELU y normalización ScaleNorm. El recuento real de parámetros en el checkpoint de safetensors es de 49.600 parámetros, un tamaño extremadamente reducido que confirma su carácter de esqueleto reproducible más que de modelo funcional.

Su relevancia es, por tanto, la de un punto de partida experimental y reproducible para quien quiera implementar o adaptar un Perceiver para retrieval multimodal (por ejemplo, texto-imagen sobre Flickr30k), no la de un modelo competitivo. El autor es explícito: no se reclama ninguna puntuación de benchmark y el checkpoint no ha sido entrenado ni auditado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Perceiver (atención cruzada sobre latentes) |
| Parámetros totales | 49.600 (según safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de inicialización) |

Detalles adicionales de arquitectura declarados en la model card: atención flash, fusión de bajo rango, activación GELU y normalización ScaleNorm.

## Arquitectura y entrenamiento

La arquitectura es un Perceiver: un transformer que proyecta la entrada (de cualquier modalidad y longitud) sobre un conjunto latente de dimensión fija mediante atención cruzada, y luego procesa ese latente con auto-atención. Esto desacopla el coste computacional de la longitud de la secuencia de entrada, lo que resulta atractivo para retrieval sobre documentos largos o pares multimodal (imagen-texto). La implementación concreta usa atención flash, fusión de bajo rango, activación GELU y ScaleNorm.

No hay evidencia de entrenamiento real. La receta por defecto en `training_args.json` usa SGD con un schedule de warmup constante, valores que el propio autor describe como puntos de partida del script y no como resultado de una ejecución completada. No se documentan número de tokens, composición del dataset, ni fases de RLHF/DPO o ajuste por preferencias. El checkpoint `model.safetensors` es de inicialización, no un modelo entrenado.

## Capacidades

- No hay capacidades funcionales verificadas: el checkpoint es de inicialización y no ha sido entrenado.
- El código está orientado a tareas de retrieval (recuperación de candidatos relevantes dada una consulta), presumiblemente multimodal dado el enfoque Perceiver y la sugerencia de evaluar sobre Flickr30k.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- No se declara modo thinking, visión, audio ni ninguna capacidad especial más allá del propósito de retrieval.

## Casos de uso

- Reproducción de experimentos de retrieval: servir como base de código limpia y configurable para implementar un Perceiver de retrieval y compararlo con baselines de igual capacidad, tal como sugiere el autor.
- Evaluación texto-imagen sobre Flickr30k: el propio repositorio propone este dataset como primera evaluación útil, reportando la métrica de la tarea sobre al menos tres semillas.
- Prototipado de arquitecturas de atención latente: útil para investigadores que quieran estudiar el efecto del tamaño del latente, la fusión de bajo rango o ScaleNorm en tareas de recuperación.
- Pruebas de humo de pipelines de entrenamiento: el checkpoint de inicialización permite verificar que un script de entrenamiento carga pesos, ejecuta un forward y guarda sin errores antes de lanzar un run costoso.
- Base para adaptación multimodal: al ser un Perceiver, puede extenderse a pares imagen-texto o audio-texto con cambios mínimos en la proyección de entrada.
- Docencia y experimentación académica: su tamaño (49.600 parámetros) y licencia MIT lo hacen adecuado para cursos o trabajos fin de máster donde se necesite un esqueleto reproducible sin coste de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se reclama ninguna puntuación y que el checkpoint no ha sido entrenado; cualquier resultado futuro debería documentarse por separado de los valores por defecto del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 49.600 parámetros el checkpoint ocupa prácticamente nada y cabe en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: cualquiera; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente para pruebas de humo.
- Cabe en GPU consumer: sí, en todas las actuales y en la mayoría de generaciones anteriores.
- Opciones de despliegue: el autor advierte que, al ser una implementación personalizada, las APIs genéricas de carga automática requieren un adaptador explícito. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el uso previsto es ejecutar `main.py` directamente.
- Latencia y throughput: no disponibles; al no haber modelo entrenado, las cifras carecen de sentido práctico.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada modelos comparables de la misma categoría (Perceiver para retrieval a escala "small" con checkpoint de inicialización). Como referencia conceptual, la familia Perceiver IO de DeepMind es la arquitectura de origen, pero no se dispone de datos de rendimiento de esta implementación para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El checkpoint no está entrenado: no produce recuperaciones útiles ni representaciones significativas.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, según el propio autor.
- No se declaran sesgos conocidos, pero tampoco se han evaluado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí de resultados espurios si se usa sin entrenar.
- Restricciones de licencia: MIT permite uso comercial, pero el autor recomienda revisar por separado los términos de los datos fuente si se usa con datasets externos.
- Implementación personalizada: no es compatible con `AutoModel` genéricos sin adaptador; requiere inspeccionar el bloque `__main__` de `main.py`.
- Sin pipeline declarado en Hugging Face, sin descargas ni likes: repositorio sin validación por la comunidad.
- Cualquier resultado de un futuro checkpoint entrenado debe documentarse de forma separada de los valores por defecto aquí incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yiranwangwyn/perceiver-retrieval
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
