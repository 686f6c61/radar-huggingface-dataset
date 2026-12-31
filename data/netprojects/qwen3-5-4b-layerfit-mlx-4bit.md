# netprojects/Qwen3.5-4B-LayerFit-MLX-4bit

## Resumen

Qwen3.5-4B-LayerFit-MLX-4bit es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen3.5-4B de Qwen, publicada por netprojects (Paris Michalas, NetProjects) para ejecución en Apple Silicon. El modelo base es un modelo de 4.000 millones de parámetros con entrada de texto e imagen (pipeline image-text-to-text), y esta build lo adapta al ecosistema mlx-vlm para su uso en Mac con memoria unificada.

La innovación principal es LayerFit, un procedimiento de búsqueda por capas que mide cuánto degrada cada bloque del modelo (atención, bloques de atención lineal, MLP de cada capa, embeddings y head de salida) al cuantizarse a pocos bits y reparte un presupuesto fijo de bits donde más ayuda, en lugar de aplicar un 4-bit uniforme a todas las capas. Según el autor, con el mismo tamaño en disco, LayerFit 4-bit alcanza un 89,7 % de acuerdo top-1 con bf16 frente al 88,4 % de un 4-bit estándar, y una KL de 0,0500 frente a 0,0611 (un 18 % menor), con 19/20 en GSM8K (20 muestras) en ambos casos.

Es relevante porque permite ejecutar un modelo multimodal de 4B con razonamiento activado por defecto (etiquetas think) en Macs de 8 GB de memoria unificada, con 3,0 GB en disco y sin salir del ecosistema MLX (mlx-vlm y servidor compatible con OpenAI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo Qwen3.5-4B (con bloques de atención lineal según la model card); cuantización MLX de precisión mixta por capas (LayerFit) |
| Parametros totales | 4B (según el nombre y el modelo base Qwen/Qwen3.5-4B; recuento no verificado en el repo) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit de precisión mixta (LayerFit); existe también una build de 3-bit del mismo autor |
| Idiomas soportados | no disponible (la model card menciona pasajes de evaluación en varios idiomas, sin listarlos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX); tamaño del repo 3,1 GB |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada, no un entrenamiento desde cero. Parte de Qwen/Qwen3.5-4B, un modelo de 4B parámetros con capacidad de entrada de imagen, y aplica LayerFit: un análisis por componente (atención, bloques de atención lineal, MLP de cada capa, embeddings y output head) que mide la sensibilidad a la cuantización y asigna más bits a los bloques que más sufren y menos a los que toleran mejor la reducción. El resultado es una build de 4-bit mixto que ocupa 3,0 GB en disco. La receta exacta de asignación de bits está publicada en `layerfit-recipe.json` dentro del repositorio.

La evaluación declarada por el autor se hizo comparando los pesos del modelo de lenguaje contra una conversión bf16 propia en MLX, con pasajes retenidos en varios idiomas y con GSM8K (20 muestras) con el modo de razonamiento desactivado, sobre un MacBook Pro M5 Max el 28 de noviembre de 2026. No se detallan los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible. El modelo conserva el comportamiento de razonamiento previo a la respuesta mediante etiquetas think activadas por defecto.

## Capacidades

- Generación de texto conversacional con razonamiento previo activado por defecto (etiquetas think); el autor remite a la model card original para los ajustes de muestreo recomendados.
- Entrada de imagen junto a texto (pipeline image-text-to-text), con soporte de `--image` en `mlx_vlm.generate`.
- Generación de código: el autor etiqueta la build como "coding" y propone como ejemplo una función Python para comprobar palíndromos.
- Razonamiento matemático: evaluación con GSM8K en el informe de cuantización.
- Uso de herramientas y agentes: heredado del modelo base, cuyos resultados publicados incluyen BFCL-V4 y TAU2-Bench (ver sección de benchmarks).
- Capacidades multilingües: no detalladas; la evaluación del autor usa pasajes en varios idiomas sin especificarlos.
- Despliegue como servidor compatible con OpenAI mediante `mlx_vlm.server`.

## Casos de uso

- Asistente de código local en Mac: con 3,0 GB en disco y 8 GB de memoria unificada recomendados, se puede ejecutar en un portátil Apple Silicon para autocompletar, explicar y generar funciones Python sin conexión, usando `mlx_vlm.generate` o el servidor local.
- Atención al cliente multimodal: el modelo acepta imagen y texto, por lo que puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas o fotos (por ejemplo, errores de una aplicación) y recibir una explicación textual.
- Razonamiento matemático asistido: la evaluación con GSM8K y el modo think por defecto lo hacen adecuado para resolver problemas aritméticos paso a paso en un entorno local, con la traza de razonamiento separada de la respuesta final.
- Agentes con llamada a funciones: los resultados publicados del modelo base en BFCL-V4 (50,3) y TAU2-Bench (79,9) indican soporte de tool calling; puede integrarse en flujos de agente de varios pasos servidos por el endpoint compatible con OpenAI.
- Prototipado de pipelines de visión-lenguaje en investigación: al ser una build MLX ligera, permite iterar sobre tareas image-text-to-text (descripción de imágenes, preguntas sobre capturas) en equipos de desarrollo sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: la receta LayerFit y las métricas publicadas (acuerdo top-1, KL, GSM8K) permiten reproducir el estudio y comparar 3-bit frente a 4-bit del mismo modelo base en el mismo hardware.
- Integración en LM Studio: la build está etiquetada para LM Studio, por lo que sirve para pruebas de escritorio de un modelo multimodal de 4B con razonamiento.

## Benchmarks y rendimiento

Resultados de la cuantización publicados por el autor (harness propio: pesos de lenguaje frente a conversión bf16 en MLX, pasajes retenidos en varios idiomas, GSM8K con razonamiento desactivado, MacBook Pro M5 Max):

| Build (mismo tamaño) | Acuerdo top-1 con bf16 | Error KL | GSM8K (20) |
|---|---|---|---|
| 4-bit estándar (mismos bits en todas las capas) | 88,4 % | 0,0611 | 19/20 |
| LayerFit 4-bit | 89,7 % | 0,0500 (18 % menor) | 19/20 |

Resultados publicados por Qwen para el modelo base Qwen3.5-4B en precisión completa (según la model card original):

| Benchmark | Qwen3.5-4B (precisión completa) |
|---|---|
| LiveCodeBench v6 | 55,8 |
| OJBench | 24,1 |
| BFCL-V4 | 50,3 |
| TAU2-Bench | 79,9 |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni otros benchmarks para esta build cuantizada.

## Requisitos de hardware

- Memoria: el autor recomienda 8 GB de memoria unificada en Mac para la build de 4-bit (3,0 GB en disco); la build de 3-bit ocupa 2,5 GB y también recomienda 8 GB.
- GPU: exclusivamente Apple Silicon (etiqueta apple-silicon, librería mlx); no está pensada para GPU CUDA.
- Hardware de referencia del autor: MacBook Pro M5 Max, con mlx-vlm 0.7.11.
- Despliegue: mlx-vlm (`python -m mlx_vlm.generate`), servidor compatible con OpenAI (`python -m mlx_vlm.server --port 8080`), LM Studio y mlx-lm (etiquetas del repo). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Relación |
|---|---|---|---|---|---|
| netprojects/Qwen3.5-4B-LayerFit-MLX-4bit | 4B | no disponible | MLX, 3,0 GB | Apache-2.0 | Esta build |
| netprojects/Qwen3.5-4B-LayerFit-MLX-3bit | 4B | no disponible | MLX, 2,5 GB | Apache-2.0 | Misma receta, 3-bit |
| Qwen/Qwen3.5-4B | 4B | no disponible | Pesos originales (bf16) | Apache-2.0 | Modelo base de referencia |
| Cuantización 4-bit estándar del mismo base | 4B | no disponible | MLX | Apache-2.0 | Referencia de comparación del autor (88,4 % top-1, KL 0,0611) |

No se dispone en la información proporcionada de datos de otros modelos comparables de otros autores (mismo tamaño o misma tarea) para ampliar la tabla.

## Limitaciones y advertencias

- Es una conversión cuantizada: introduce pérdida respecto a bf16 (89,7 % de acuerdo top-1 y KL 0,0500 en la evaluación del autor), que puede traducirse en degradación en tareas sensibles a precisión.
- Las métricas de LayerFit son autoinformadas por el autor con su propio harness y con solo 20 muestras de GSM8K; no son comparables directamente con los resultados de Qwen en precisión completa.
- El recuento de parámetros no está verificado en el repositorio; los 4B proceden del nombre y del modelo base.
- No se detallan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma en la información disponible; deben consultarse en la model card de Qwen/Qwen3.5-4B.
- El modo de razonamiento está activado por defecto (etiquetas think), lo que incrementa el consumo de tokens y latencia si no se desactiva.
- Compatibilidad limitada a Apple Silicon y al ecosistema MLX; no hay pesos GGUF ni soporte documentado para CUDA.
- Licencia Apache-2.0, la misma que el modelo base; el NOTICE describe la conversión. El autor declara no estar afiliado a Qwen; LayerFit es marca registrada de NetProjects.
- Descargas muy bajas (36) y actualización reciente (30 de diciembre de 2026): el ecosistema de terceros y el soporte comunitario son limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen3.5-4B-LayerFit-MLX-4bit
- Build 3-bit del mismo autor: https://huggingface.co/netprojects/Qwen3.5-4B-LayerFit-MLX-3bit
- Colección LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio del autor: https://netprojects.com
