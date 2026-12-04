# orseliyas/qpick-fast-qwen3-1.7b-mlx-8bit

## Resumen

qpick-fast es un modelo especializado en selección de opciones múltiples (multiple-choice) construido a partir de Qwen/Qwen3-1.7B mediante un ajuste LoRA y posterior fusión y cuantización a 8 bits para Apple MLX. Lo desarrolla el usuario orseliyas y resuelve un problema muy concreto: dada una pregunta, un contexto opcional y entre 2 y 26 opciones, devuelve la etiqueta de la mejor opción en un único forward pass, con una probabilidad asociada por opción. Frente a un modelo generativo general, evita la decodificación autorregresiva y por tanto reduce la latencia drásticamente.

El modelo tiene 1.720.574.976 parámetros (aproximadamente 1,7 mil millones), un tamaño de repositorio de 1,8 GB y está publicado bajo licencia Apache 2.0. Su relevancia actual reside en que ofrece una alternativa ligera y rápida para tareas de clasificación entre opciones (agentes web, preguntas de sentido común, decisiones cotidianas) que pueden ejecutarse en hardware Apple Silicon sin necesidad de GPUs dedicadas.

La limitación principal es que, al no razonar antes de responder, rinde mal en sumas de varios pasos y en búsqueda de datos (en torno al 30-40 % de acierto según el autor). Está pensado como un componente de selección rápida dentro de pipelines mayores, no como un modelo de razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (MLX), unica version publicada en este repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de aproximadamente 1,7 mil millones de parámetros. Sobre esa base se aplicó un ajuste LoRA de rango 16 con tasa de aprendizaje 1e-4, una época y unas 12.000 filas de entrenamiento. Posteriormente el adaptador se fusionó con los pesos base y el conjunto se cuantizó a 8 bits para su uso con la librería MLX de Apple.

Los datos de entrenamiento combinan ARC (split de train), OpenBookQA, CommonsenseQA (split de train) y pasos de entrenamiento de Mind2Web. Las opciones se reordenan aleatoriamente en cada ejemplo para evitar sesgos posicionales. El autor indica que no se incluyeron elementos de test ni salidas de otros modelos en el conjunto de entrenamiento. No se menciona el uso de RLHF o DPO; el ajuste parece ser supervisado (SFT) sobre la tarea de selección.

La innovación técnica clave es el formato de respuesta: en lugar de generar texto, se leen los logits de los tokens de etiqueta en la siguiente posición, lo que permite obtener una distribución de probabilidad sobre todas las opciones en un solo forward pass. Para probabilidades calibradas, el autor indica dividir los logits por una temperatura T = 1,054. El prompt debe aplicarse con la plantilla de chat y `enable_thinking=False`.

## Capacidades

- Selección de la mejor opción entre 2 y 26 alternativas dada una pregunta y un contexto opcional.
- Respuesta con una única etiqueta (dígito para opciones 1-9, letra para 10-26) en un solo forward pass.
- Producción de una probabilidad por opción a partir de los logits de los tokens de etiqueta.
- Soporte de contexto opcional en el prompt, útil para incorporar información adicional a la decisión.
- Capacidad de clasificación en dominios de sentido común y preguntas de conocimiento (ARC, OpenBookQA, CommonsenseQA).
- Capacidad de selección de acciones en entornos web (pasos de Mind2Web), orientada a agentes.
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni modo thinking (se desactiva explícitamente).
- No soporta visión ni audio.
- Multilingüismo limitado al inglés.

## Casos de uso

- Selección de acciones en agentes web: dado el estado de una página y un conjunto de acciones candidatas, el modelo elige el siguiente paso. El autor reporta un 84,0 % de acierto en los conjuntos test_website y test_domain de Mind2Web, con una latencia mediana de 99 ms en un M4 Max.
- Enrutamiento de consultas en atención al cliente: clasificar un mensaje entrante en una de varias categorías predefinidas (por ejemplo, facturación, soporte técnico, cancelación) en un solo forward pass, con la ventaja de obtener una probabilidad por categoría para umbrales de confianza.
- Preguntas de conocimiento y sentido común: responder ítems tipo ARC-Challenge (78,7 % de acierto reportado) en aplicaciones educativas o de evaluación automática donde se dispone de opciones predefinidas.
- Moderación y etiquetado de contenido: elegir entre un conjunto de etiquetas predefinidas para clasificar textos cortos, aprovechando la baja latencia (46-48 ms) para procesar lotes grandes.
- Selección de respuesta en sistemas de retrieval-augmented generation: dado un contexto recuperado y varias respuestas candidatas generadas por otro modelo, elegir la más adecuada como paso de reranking.
- Decisiones cotidianas y asistentes personales: el autor reporta un 64,2 % en un conjunto de 400 decisiones cotidianas, lo que lo hace útil para tareas simples de elección entre alternativas donde no se requiere cálculo ni búsqueda de datos.
- Clasificación en pipelines de CI/CD o procesamiento por lotes: al ser un modelo de 1,7B en 8 bits (1,8 GB), puede ejecutarse en hardware Apple Silicon y procesar grandes volúmenes de decisiones con latencia baja.

## Benchmarks y rendimiento

Resultados publicados por el autor (cada conjunto ejecutado una vez, tras congelar el modelo; precisión top-1):

| Test | Precision | Latencia p50 |
|---|---|---|
| ARC-Challenge (600) | 78,7 % | 46 ms |
| Mind2Web web steps, test_website + test_domain (600) | 84,0 % | 99 ms |
| Fresh everyday decisions (400) | 64,2 % | 48 ms |

La latencia se midió en un Apple M4 Max con el modelo cargado. El autor indica que el modelo es débil en sumas de varios pasos y búsqueda de datos (en torno al 30-40 % en esas tareas), porque no razona antes de responder.

## Requisitos de hardware

- VRAM estimada: al estar cuantizado a 8 bits y pesar 1,8 GB en el repositorio, la inferencia requiere aproximadamente 2 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el modelo está empaquetado para MLX, por lo que está orientado a chips Apple (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se distribuye en formatos para CUDA.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon con al menos 8 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm` (carga mediante `from mlx_lm import load`). No se proporcionan pesos GGUF ni versiones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencia mediana de 46-99 ms según la tarea en un M4 Max, según los datos del autor. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qpick-fast-qwen3-1.7b-mlx-8bit | 1,7B | No disponible | Seleccion multiple-choice en un forward pass | Apache 2.0 | MLX (8 bits) |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible | Generacion de texto general | Apache 2.0 | Multiples formatos |
| Qwen3-4B (base) | 4B | No disponible | Generacion de texto general | Apache 2.0 | Multiples formatos |

La comparación directa con el modelo base Qwen3-1.7B es la más relevante: qpick-fast hereda su arquitectura pero sustituye la generación autorregresiva por una lectura de logits de etiqueta, lo que reduce la latencia y elimina la necesidad de decodificación. Frente a modelos mayores como Qwen3-4B, qpick-fast es más rápido pero no razona antes de responder, por lo que no es adecuado para tareas de cálculo o búsqueda de datos. No se dispone de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no razona antes de responder, lo que provoca un rendimiento bajo (30-40 %) en sumas de varios pasos y búsqueda de datos, según el autor.
- Solo soporta inglés; no se ha validado su comportamiento en otros idiomas.
- El prompt debe seguir el formato exacto indicado por el autor (sin mensaje de sistema, con `enable_thinking=False`); desviarse de él puede degradar los resultados.
- Las opciones se etiquetan con dígitos para 1-9 y letras para 10-26; fuera de ese rango no está soportado.
- Los benchmarks publicados se ejecutaron una sola vez sobre conjuntos fijos, sin intervalos de confianza ni validación cruzada, por lo que deben interpretarse con cautela.
- Riesgo de alucinación en la selección: al elegir siempre una etiqueta, puede forzar una respuesta aunque ninguna opción sea correcta.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo está empaquetado únicamente para MLX; no hay versiones para CUDA, GGUF u otros runtimes, lo que limita su despliegue fuera de Apple Silicon.
- No se han publicado datos sobre sesgos, robustez ante entradas adversarias ni comportamiento con contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orseliyas/qpick-fast-qwen3-1.7b-mlx-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Librería MLX: https://github.com/ml-explore/mlx
- MLX LM: https://github.com/ml-explore/mlx-lm
