# Rajesh15phulwaria/adam-gpt

## Resumen

ADAM GPT es un modelo de lenguaje de tipo GPT construido desde cero con PyTorch por el desarrollador Rajesh15phulwaria. Se entrena sobre el dataset Tiny Shakespeare con el objetivo didáctico de reproducir el comportamiento de un transformer decoder autoregresivo y aprender a generar texto con estilo shakespeariano. No es un modelo de propósito general ni un chatbot: es un experimento educativo de arquitectura, tokenización y bucle de entrenamiento.

La arquitectura es un transformer decoder convencional con dimensión de embedding de 128, 8 cabezas de atención, 6 capas y dropout de 0,1. La tokenización se realiza con un BPE a nivel de byte propio, con vocabulario base de 256 bytes y 1.000 fusiones, lo que da un vocabulario total de 1.256 tokens. El modelo predice el siguiente token de forma autorregresiva, un token cada vez.

Su relevancia es limitada fuera del ámbito formativo: sirve como referencia mínima para entender el pipeline completo (tokenizador, dataset, entrenamiento, generación) y para experimentar con variantes de arquitectura a pequeña escala. No dispone de datos publicados de benchmarks, ni de pesos en formatos estándar de despliegue, ni de una ventana de contexto documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder GPT-style (PyTorch) |
| Parametros totales | no disponible (no publicado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo checkpoint PyTorch) |
| Idiomas soportados | no disponible (entrenado sobre texto en inglés de Tiny Shakespeare) |
| Licencia | CC BY 3.0 |
| Formato de pesos | checkpoint PyTorch (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de un transformer decoder: embeddings de token de dimensión 128, 8 cabezas de atención, 6 capas de bloques transformer y dropout de 0,1. La tokenización emplea un BPE a nivel de byte con vocabulario base de 256 bytes y 1.000 fusiones con frecuencia mínima de 2, codificación UTF-8, lo que resulta en un vocabulario de 1.256 tokens. La generación es autorregresiva token a token.

El entrenamiento se realiza sobre Tiny Shakespeare, un corpus pequeño de obras de Shakespeare ampliamente usado en tutoriales de modelado de lenguaje. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de ajuste fino con RLHF o DPO. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal: la implementación es una referencia didáctica sin optimizaciones de ese tipo.

## Capacidades

- Generación de texto autorregresiva en estilo shakespeariano, limitada al dominio y registro del corpus de entrenamiento.
- Modelado de lenguaje a nivel de token con BPE a nivel de byte, lo que permite representar cualquier secuencia UTF-8 sin tokens fuera de vocabulario.
- Aprendizaje y reproducción de patrones locales de texto (frases, estructuras dramáticas, nombres de personajes) propios de Tiny Shakespeare.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas; el corpus es en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Docencia de arquitecturas transformer: el modelo sirve para recorrer el pipeline completo (tokenizador BPE, dataset, entrenamiento, muestreo) en un entorno de recursos muy reducidos, lo que facilita explicar cada componente en clase o en un taller.
- Experimentación con tokenización: al incluir un BPE a nivel de byte con 1.000 fusiones, permite comparar el comportamiento frente a tokenización a nivel de carácter en corpus pequeños y medir el efecto en la longitud efectiva de las secuencias.
- Pruebas de generación de texto con muestreo: útil para estudiar temperatura, top-k y top-p sobre un modelo pequeño, donde los efectos del muestreo son visibles con rapidez y sin coste de GPU.
- Reproducción de experimentos educativos: sirve como base para replicar variantes de arquitectura (número de capas, cabezas, dimensión) y comparar curvas de pérdida en Tiny Shakespeare.
- Generación creativa de texto con estética isabelina: puede emplearse como generador de fragmentos con estilo de Shakespeare en demos o prototipos de bajo riesgo, siempre con revisión humana.
- Referencia base para comparativas de modelos pequeños: permite ilustrar las diferencias entre un modelo entrenado desde cero con corpus mínimo y modelos preentrenados de mayor escala en tareas de perplejidad y coherencia.
- Prototipado de interfaces de inferencia: al ser un checkpoint PyTorch pequeño, se puede integrar en scripts de demostración para probar APIs de generación antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con dimensión 128, 6 capas y vocabulario de 1.256 tokens, el checkpoint es de tamaño reducido y cabe holgadamente en cualquier GPU consumer, aunque el autor no publica cifras.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; también es viable en CPU para inferencia interactiva.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 3060, RTX 4090, etc.) e incluso en iGPU por el tamaño reducido del modelo.
- Opciones de despliegue: al ser un checkpoint PyTorch con implementación propia, el despliegue requiere el código original del autor, el vocabulario BPE y las reglas de fusión. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADAM GPT | no disponible (dim. 128, 6 capas) | no disponible | Tiny Shakespeare, desde cero | CC BY 3.0 | Hugging Face, checkpoint PyTorch |
| nanoGPT (Karpathy) | ~10M (config. por defecto) | 256 tokens (config. típica) | Tiny Shakespeare / Shakespeare char-level | MIT | Repositorio GitHub |
| GPT-2 small | 124M | 1.024 tokens | WebText | MIT | Hugging Face, safetensors/GGUF |

La comparación con nanoGPT y GPT-2 small es orientativa: no se dispone de métricas de ADAM GPT que permitan una comparación cuantitativa de rendimiento. La diferencia principal es de escala y de ecosistema de despliegue, no de arquitectura.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre Tiny Shakespeare, por lo que genera texto incoherente o repetitivo fuera de ese dominio y registro.
- No es un chatbot ni un asistente de propósito general; el propio autor lo indica explícitamente.
- No se documentan sesgos específicos, pero el corpus isabelino puede reflejar estereotipos y lenguaje de la época.
- Riesgo alto de alucinación y de continuaciones sin sentido, dado el tamaño del modelo y del corpus.
- Sin datos de longitud de contexto: no se puede garantizar el comportamiento en secuencias largas.
- Sin soporte multilingüe documentado; el corpus es en inglés.
- La licencia CC BY 3.0 permite uso comercial con atribución, pero el modelo no está pensado para producción.
- El despliegue requiere el código original del autor, el vocabulario y las reglas de fusión BPE; no hay pesos en formatos estándar de inferencia.
- Repositorio con 0 descargas y 3 likes: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rajesh15phulwaria/adam-gpt
