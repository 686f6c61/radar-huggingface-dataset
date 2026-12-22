# patrickamadeus/gemma-4-E4B-law-300-lr3e-5

## Resumen

`patrickamadeus/gemma-4-E4B-law-300-lr3e-5` es un conjunto de 20 checkpoints LoRA (PEFT) entrenados sobre el modelo base `google/gemma-4-E4B-it`. El autor lo publica como una prueba piloto de ajuste fino orientada al dominio legal, con datos ficticios en inglés e indonesio, y lo etiqueta explícitamente como "research-trial" y "not for legal use". No es un modelo final: los 20 adaptadores corresponden a 4 ejecuciones de validación cruzada por grupos de patrones de tarea, guardados tras cada una de 5 épocas.

La relevancia de esta ficha es acotada: sirve como referencia metodológica de un experimento de ajuste LoRA con validación por patrones dejados fuera (leave-one-group-out), no como un modelo listo para producción. El repositorio ocupa 8,4 GB y contiene únicamente pesos de adaptador en formato safetensors, sin el modelo base incluido.

El modelo base es multimodal (el código de ejemplo usa `AutoModelForImageTextToText`), pero la model card no documenta las capacidades del base ni su arquitectura interna; toda la información disponible se refiere al proceso de entrenamiento del adaptador y a sus métricas de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `google/gemma-4-E4B-it`; arquitectura del base no disponible |
| Parametros totales | No disponible (solo se publican los adaptadores LoRA) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el entrenamiento se hizo con el base en bfloat16 sin cuantizar; los pesos LoRA en float32) |
| Idiomas soportados | Inglés (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA, librería `peft`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16, alpha 32 y dropout 0,05 sobre las capas de atención y MLP del modelo de lenguaje del base. El entrenamiento se realizó con el modelo base en bfloat16 sin cuantizar y los pesos LoRA en float32, con AdamW sin weight decay, recorte de norma de gradiente a 1,0, tasa de aprendizaje 3e-5 con decaimiento coseno hasta 0 tras un 5 % de warmup, 5 épocas, batch size 8 y semilla 0. La pérdida se calcula únicamente sobre la respuesta (loss on the answer only) y se usa la plantilla de chat de Gemma 4 sin system prompt y con el modo de razonamiento desactivado (etiquetas think desactivadas).

Los datos de entrenamiento son 328 filas ficticias distribuidas en 24 patrones de tarea, divididos en 4 grupos por patrón. Cada ejecución deja fuera un grupo de 6 patrones y se evalúa sobre él, generando 20 checkpoints en carpetas `group<N>/epoch<N>`, cada uno con un `training_config.json` que incluye ajustes y puntuaciones. No existe un modelo final entrenado con todos los datos: las ejecuciones sirven para seleccionar hiperparámetros. No se usaron datos de clientes y el conjunto es completamente ficticio.

## Capacidades

- Generación de texto y ajuste de respuestas en el dominio legal sobre datos ficticios en inglés e indonesio.
- Adaptación mediante LoRA cargable con `peft.PeftModel.from_pretrained` sobre el base `google/gemma-4-E4B-it`.
- El código de ejemplo emplea `AutoModelForImageTextToText`, lo que sugiere que el base es multimodal, aunque la model card no detalla capacidades de visión ni otras.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés e indonesio según los tags del repositorio.
- Modo de razonamiento (thinking): desactivado durante el entrenamiento según la model card.

## Casos de uso

- Estudio metodológico de ajuste LoRA: replicar el esquema de validación cruzada por patrones (leave-one-group-out) para evaluar hiperparámetros de adaptadores en dominios pequeños y especializados.
- Investigación sobre ajuste en dominio legal con datos ficticios: usar los 20 checkpoints como referencia para comparar épocas y tasas de aprendizaje en tareas de edición de texto legal en inglés e indonesio.
- Punto de partida para experimentos propios: cargar un checkpoint concreto (`group0/epoch1`, por ejemplo) y continuar el ajuste o evaluar el efecto del adaptador sobre el base antes de entrenar un modelo definitivo.
- Benchmarking de pipelines PEFT: medir el coste de carga, latencia y consumo de memoria de adaptadores LoRA sobre un modelo multimodal de 4B en entornos con `transformers` y `peft`.
- Docencia y formación técnica: ilustrar el flujo completo de entrenamiento LoRA (configuración, checkpoints por época, métricas de validación) con un caso documentado y reproducible.
- Evaluación de métricas automáticas: utilizar los resultados de exact match, chrF y "all numbers right" para estudiar sus limitaciones al comparar respuestas legales con redacción variable.

## Benchmarks y rendimiento

Los únicos resultados publicados son las métricas de validación sobre el grupo dejado fuera, por ejecución y por época. No hay benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Pérdida en el grupo dejado fuera (menor es mejor):

| | Group 0 | Group 1 | Group 2 | Group 3 | Media |
|---|---|---|---|---|---|
| Antes de entrenar | 1,409 | 1,532 | 0,650 | 0,572 | 1,041 |
| Época 1 | 0,740 | 0,797 | 0,368 | 0,356 | 0,566 |
| Época 2 | 0,823 | 0,932 | 0,457 | 0,383 | 0,649 |
| Época 3 | 1,000 | 1,132 | 0,613 | 0,549 | 0,823 |
| Época 4 | 1,064 | 1,208 | 0,676 | 0,573 | 0,880 |
| Época 5 | 1,074 | 1,215 | 0,685 | 0,583 | 0,889 |

Exact match (%):

| | Group 0 | Group 1 | Group 2 | Group 3 | Media |
|---|---|---|---|---|---|
| Antes de entrenar | 20,0 | 10,0 | 45,2 | 59,5 | 33,7 |
| Época 1 | 20,0 | 20,0 | 52,4 | 56,0 | 37,1 |
| Época 2 | 20,0 | 22,5 | 51,2 | 54,8 | 37,1 |
| Época 3 | 20,0 | 21,2 | 47,6 | 53,6 | 35,6 |
| Época 4 | 20,0 | 21,2 | 47,6 | 54,8 | 35,9 |
| Época 5 | 20,0 | 21,2 | 45,2 | 54,8 | 35,3 |

Todos los números correctos (%):

| | Group 0 | Group 1 | Group 2 | Group 3 | Media |
|---|---|---|---|---|---|
| Antes de entrenar | 67,5 | 81,2 | 83,3 | 88,2 | 80,1 |
| Época 1 | 55,0 | 78,8 | 91,7 | 92,7 | 79,5 |
| Época 2 | 60,0 | 85,0 | 85,7 | 83,8 | 78,6 |
| Época 3 | 57,5 | 92,5 | 85,7 | 82,3 | 79,5 |
| Época 4 | 57,5 | 95,0 | 90,5 | 83,8 | 81,7 |
| Época 5 | 57,5 | 96,2 | 89,3 | 83,8 | 81,7 |

Similitud chrF con la respuesta correcta (0 a 1):

| | Group 0 | Group 1 | Group 2 | Group 3 | Media |
|---|---|---|---|---|---|
| Antes de entrenar | 0,661 | 0,692 | 0,799 | 0,877 | 0,757 |
| Época 1 | 0,588 | 0,659 | 0,842 | 0,863 | 0,738 |
| Época 2 | 0,625 | 0,725 | 0,817 | 0,844 | 0,753 |
| Época 3 | 0,614 | 0,707 | 0,822 | 0,834 | 0,744 |
| Época 4 | 0,619 | 0,711 | 0,823 | 0,837 | 0,748 |
| Época 5 | 0,620 | 0,711 | 0,821 | 0,838 | 0,747 |

Lectura de los datos: la pérdida mejora de forma clara en la época 1 (media 0,566 frente a 1,041 antes de entrenar) y empeora progresivamente después, lo que sugiere sobreajuste. El exact match medio sube de 33,7 % a 37,1 % en las épocas 1 y 2, con un incremento concentrado en el Group 1 (de 10,0 % a 20,0–22,5 %). "Todos los números correctos" se mantiene plano en torno al 80 % y chrF medio baja ligeramente (de 0,757 a 0,738–0,753). El autor advierte que estas métricas son comparaciones automáticas con una única respuesta de referencia, que pueden penalizar respuestas correctas con redacción distinta, que no miden calidad legal y que se usó una sola semilla por ejecución; las 164 filas del holdout final no se emplearon.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio contiene solo adaptadores LoRA (8,4 GB en total, repartidos en 20 checkpoints), por lo que la memoria necesaria depende del modelo base `google/gemma-4-E4B-it`, cuyos requisitos no se documentan en la información proporcionada.
- GPU recomendadas: no disponible. El código de ejemplo usa `device_map="auto"` con el base en bfloat16, lo que implica una GPU con memoria suficiente para el modelo base completo; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño y la cuantización del base, no indicados.
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForImageTextToText`) y `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar este adaptador con alternativas equivalentes. Se puede comparar únicamente con su modelo base, del que la información proporcionada no incluye especificaciones detalladas.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `patrickamadeus/gemma-4-E4B-law-300-lr3e-5` | Adaptador LoRA (20 checkpoints) | No disponible (solo adaptadores) | No disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `google/gemma-4-E4B-it` | Modelo base multimodal | No disponible | No disponible | No disponible en la información | Hugging Face (referenciado como base) |
| Otros adaptadores legales LoRA | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo final: no existe un checkpoint entrenado con todos los datos; los 20 adaptadores son resultados intermedios de experimentos de selección de hiperparámetros.
- Uso legal expresamente desaconsejado: la model card indica "Not for legal use"; los datos son ficticios y no se usó información de clientes.
- Sesgos conocidos: no documentados; los datos de entrenamiento son 328 filas ficticias en inglés e indonesio, lo que limita la generalización y puede introducir sesgos de los patrones sintéticos.
- Riesgo de alucinación: no evaluado en la información disponible; las métricas publicadas son automáticas y no miden corrección legal.
- Limitaciones de idioma: solo inglés e indonesio; no hay evidencia de soporte para castellano.
- Limitaciones de contexto: no se documenta la longitud de contexto del base ni del adaptador.
- Sobreajuste: la pérdida de validación empeora a partir de la época 2 (media 0,649) y llega a 0,889 en la época 5, por encima del valor inicial de 1,041 solo en algunos grupos; el exact match medio no mejora más allá de la época 2.
- Evaluación débil: una sola semilla por ejecución, una única respuesta de referencia por ejemplo y métricas automáticas (exact match, chrF) que penalizan paráfrasis correctas; las 164 filas del holdout final no se usaron.
- Restricciones de licencia: Apache 2.0 en el adaptador; las condiciones del modelo base `google/gemma-4-E4B-it` no se detallan en la información proporcionada y deben verificarse antes de cualquier uso comercial.
- Caveat de producción: 0 descargas y 0 likes en el momento de la consulta; el repositorio no incluye pipeline declarado ni documentación de rendimiento en tareas reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/gemma-4-E4B-law-300-lr3e-5
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
