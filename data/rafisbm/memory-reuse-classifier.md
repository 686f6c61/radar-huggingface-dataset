# rafisbm/memory-reuse-classifier

## Resumen

`rafisbm/memory-reuse-classifier` es un clasificador de pares de frases (sentence-pair) afinado sobre DeBERTa-v3-base (125 millones de parámetros) que decide si una memoria o experiencia previa de un agente puede reutilizarse en una situación actual. Devuelve una de tres etiquetas: `accept` (los pasos encajan tal cual), `adapt` (encajan pero hay que cambiar un valor como un nombre, una ruta o un límite) o `reject` (no deben reutilizarse porque ha cambiado una condición, el objetivo es distinto o el resultado previo fue malo).

El modelo está pensado para sistemas de memoria de agentes (agent memory) y para detectar transferencia negativa: evitar que un agente replique una experiencia antigua cuando las condiciones actuales no son equivalentes. Es un modelo pequeño y desplegable en navegador mediante ONNX y transformers.js, con licencia Apache 2.0 y entrenado sobre un dataset sintético propio (`rafisbm/memory-reuse-bench`).

Su relevancia es doble: por un lado cubre una tarea poco cubierta en la literatura de agentes (decidir el grado de reutilización de una memoria, no solo recuperarla); por otro, la model card documenta con honestidad un problema metodológico grave de selección de modelo que limita su uso en producción con texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer encoder, sentence-pair para clasificación de secuencias) |
| Parametros totales | 124.569.603 (~125 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado y evaluado con hasta 256 tokens para ambos textos juntos |
| Tipos de cuantizacion | no disponible (repo incluye variante ONNX de ~128 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (tags del Hub: transformers, onnx, safetensors, transformers.js) |

## Arquitectura y entrenamiento

El modelo parte de `tasksource/deberta-base-long-nli`, un checkpoint DeBERTa-v3-base ajustado a NLI de frases largas, y se afina como clasificador de pares (secuencia de memoria + situación actual) con tres clases de salida. La longitud máxima de entrada empleada durante entrenamiento y evaluación es de 256 tokens para el par completo.

Los datos provienen del dataset sintético `rafisbm/memory-reuse-bench`, generado con modelos Claude. La model card describe un proceso de selección con tres mezclas de datos de entrenamiento y tres semillas cada una, con un criterio fijado de antemano: 75 % de precisión en validación y 25 % en 62 casos escritos a mano (tuning). El criterio eligió la mezcla "everyday", que incluía 270 filas de texto libre del mismo autor que los casos de tuning, frente a la mezcla "plain" (misma receta sin esas filas). En validación aislada, la mezcla "plain" era superior (0,888 frente a 0,859), lo que según la propia model card indica que la elección se basó en la parte defectuosa del criterio. La ganancia de las 270 filas en los 62 casos del mismo autor fue de +26 puntos, mientras que en 42 casos escritos por otro autor fue de −3 puntos (de 40 % a 37 %). El autor comprobó que no había copia literal: ninguna memoria de entrenamiento comparte más del 21 % de sus palabras de contenido con la memoria de un caso evaluado.

## Capacidades

- Clasificación de pares de frases en tres clases: `accept`, `adapt`, `reject`, con probabilidades por clase.
- Detección de la necesidad de adaptación de valores concretos (nombres, rutas, límites) en una memoria previa.
- Rechazo de memorias que acabaron mal, con objetivo distinto o con condiciones cambiadas.
- Despliegue ligero en navegador vía ONNX y transformers.js, y en servidores con text-embeddings-inference (tags `endpoints_compatible` y `text-embeddings-inference`).
- Integración directa con la API de transformers (`AutoModelForSequenceClassification`).
- Idiomas: únicamente inglés.
- No soporta tool calling, ni razonamiento multi-paso, ni generación de texto, ni visión, ni audio; es exclusivamente un clasificador.

## Casos de uso

- Control de seguridad previo a la reutilización de memoria en un agente: antes de que un agente replique un plan guardado, pasar el par (memoria, situación) por este clasificador y solo ejecutar en caso de `accept` o `adapt`; el rechazo puede enviar el caso a un modelo mayor o a revisión humana.
- Enrutado de memorias hacia un agente adaptativo: si la salida es `adapt`, marcar la memoria como candidata a reescritura por un LLM que sustituya los valores concretos señalados.
- Filtro en pipelines de recuperación (RAG de memoria): combinar búsqueda semántica con este clasificador para reducir falsos positivos de memoria no aplicable a la tarea actual.
- Evaluación de datasets de agentes: puntuar automáticamente pares generados sintéticamente en dominios no vistos y medir hasta qué punto los datos nuevos se parecen al formato de entrenamiento.
- Automatización en navegador: con la variante ONNX y transformers.js, ejecutar la clasificación en cliente (la model card indica ~1,5 GB de memoria y ~0,6 s por respuesta en Apple M1) para aplicaciones web de demostración o asistentes locales.
- Investigación sobre transferencia negativa: herramienta de referencia para estudios sobre cuándo las experiencias previas de un agente perjudican en lugar de ayudar.
- Análisis de auditoría: clasificar memorias históricas de un agente para detectar cuáles son reutilizables y cuáles deberían purgarse, si el formato de las memorias se ajusta al estilo del benchmark.

## Benchmarks y rendimiento

Resultados declarados por el autor (`model-index`, sin verificar):

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| Memory Reuse Bench (sintético, dominios no entrenados), split test | accuracy | 0,8796 |
| Memory Reuse Bench (sintético, dominios no entrenados), split test | macro F1 | 0,8806 |

Evaluaciones adicionales citadas en la model card (datos del autor, no en `model-index`):

| Conjunto de evaluación | Resultado |
|---|---|
| 42 casos de texto libre escritos por otro autor | 15/42 correctos (36 %, intervalo 95 % 23 %–51 %); adivinar da 33 % |
| Subconjunto de 32 casos con etiqueta confirmada por un segundo lector | 11/32 correctos |
| Confianza media en esos casos | 70 % |
| Memoras que debían rechazarse y fueron aceptadas | 5 de 14 |
| Comparativa de mezclas: "plain" frente a "everyday" en validación | 0,888 frente a 0,859 |
| Mezcla "plain" en los 42 casos de texto libre (responde "reject" el 90 % de las veces) | 40 % |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB (125 M de parámetros); en FP16 o cuantizado, del orden de 0,25–0,3 GB. No son cifras publicadas por el autor, sino estimaciones a partir del tamaño del modelo.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre; A100, H100 o RTX 4090 no son necesarias y el modelo las infrautiliza. Cabe en cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) y en CPU.
- En navegador: la model card cita una copia de 128 MB (ONNX) que necesita hasta 1,5 GB de memoria y ~0,6 s por respuesta en un Apple M1.
- Despliegue: soportado por transformers (PyTorch y ONNX), transformers.js y text-embeddings-inference (tags del Hub). vLLM, llama.cpp, Ollama y TGI no aplican a un clasificador de este tipo, aunque TGI/transformers pueden servirlo como modelo de clasificación de secuencia.
- Latencia y throughput: no hay más datos que los del navegador citados; en GPU dedicada se espera del orden de milisegundos por par, dado el tamaño del modelo (estimación, no dato del autor).
- Cabe holgadamente en consumer GPU y en equipos sin GPU.

## Comparativa con modelos similares

No se han publicado comparativas formales con otros modelos. Como referencia de categoría, se pueden considerar los siguientes modelos y su relación con este:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rafisbm/memory-reuse-classifier` | ~125 M | 256 tokens (entrenado/evaluado) | Clasificación de pares (accept/adapt/reject) | Apache 2.0 | Hugging Face |
| `tasksource/deberta-base-long-nli` (modelo base) | ~139 M (DeBERTa-v3-base) | Hasta 512 tokens | NLI de frases largas (entailment/neutral/contradiction) | no disponible | Hugging Face |
| NLI DeBERTa-v3-base genéricos (p. ej. moritzlaurer/deberta-v3-base-mnli) | ~139 M | 512 tokens | NLI genérico | no disponible | Hugging Face |

El modelo base y los NLI genéricos resuelven la relación entre dos frases, pero no distinguen entre "reutilizar tal cual" y "reutilizar cambiando un valor", que es la aportación específica de este checkpoint. La comparativa de rendimiento con estos modelos no está disponible.

## Limitaciones y advertencias

- El propio autor advierte: funciona con textos escritos como su benchmark y no funciona con lenguaje cotidiano. En 42 casos libres de otro autor obtiene el 36 %, apenas por encima del azar (33 %).
- Los errores no son conservadores: de 14 memorias que debían rechazarse, aceptó 5.
- La calibración es mala: con un 36 % de acierto en texto libre, su confianza media es del 70 %.
- El proceso de selección del modelo se basó en casos de ajuste escritos por el mismo autor que las filas de texto libre añadidas, lo que infló la estimación en +26 puntos; en datos de otro autor el efecto fue negativo (−3 puntos).
- Todas las muestras de evaluación fueron escritas por modelos Claude, incluidos los 42 casos independientes; los sesgos compartidos por esos modelos no aparecerían en la comparación.
- Los conjuntos de evaluación son pequeños: con 42 casos, la incertidumbre es de unos ±15 puntos.
- Longitud máxima de usuario: entrenado y evaluado con 256 tokens para el par completo; los textos más largos se truncarán.
- Idioma: solo inglés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las condiciones del dataset sintético deberían verificarse antes de producción.
- El modelo no genera texto ni ejecuta acciones: solo asigna una etiqueta y un vector de probabilidades; cualquier mecanismo de adaptación posterior debe implementarlo otro componente.
- Riesgo de uso indebido: no colocarlo como filtro automático de las memorias de un agente en producción sin antes evaluarlo sobre registros propios del dominio.
- El dataset de evaluación (`rafisbm/memory-reuse-bench`) es sintético, no verificado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/rafisbm/memory-reuse-classifier
- Dataset Memory Reuse Bench: https://huggingface.co/datasets/rafisbm/memory-reuse-bench
- Modelo base: https://huggingface.co/tasksource/deberta-base-long-nli
- transformers.js: https://huggingface.co/docs/transformers.js
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
