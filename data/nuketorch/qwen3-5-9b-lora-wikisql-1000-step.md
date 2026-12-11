# NukeTorch/Qwen3.5-9B-LoRA-WikiSQL-1000-Step

## Resumen

Qwen3.5-9B-LoRA-WikiSQL-1000-Step es un paquete publicado por NukeTorch que combina dos elementos en una sola descarga: los pesos del modelo base Qwen/Qwen3.5-9B (desarrollado por Qwen, el equipo de Alibaba) y un conjunto de datos WikiSQL preprocesado (1.000 filas de entrenamiento, 100 de validación y 100 de test) listo para reproducir una receta concreta de ajuste fino LoRA de 1.000 pasos. No se trata de un modelo nuevo ni de pesos modificados: el autor indica explicitamente que ni los pesos ni las filas del dataset se han alterado respecto a sus fuentes originales.

El interes del paquete es de caracter reproducible y de infraestructura, no de modelado. Su proposito es servir como banco de pruebas para NukeTorch, un stack de entrenamiento e inferencia para Apple Silicon, comparando el rendimiento del ajuste fino LoRA sobre un MacBook Pro con chip M5 Max frente a las cifras publicadas por Apple en la sesion WWDC26 233 sobre MLX. La receta es la misma que Apple documenta: `mlx_lm.lora` con el modelo Qwen3.5-9B, dataset WikiSQL, batch 4, rank 8 en las ultimas 16 capas y FP16.

El modelo base Qwen3.5-9B es un transformer de 9.000 millones de parametros con licencia Apache-2.0. La informacion disponible no detalla la arquitectura interna, la longitud de contexto ni los datos de entrenamiento del modelo base, por lo que esos datos se marcan como no disponibles en esta ficha. El paquete tiene un tamano de repositorio de 19,3 GB y esta orientado a ejecucion en macOS sobre Apple Silicon, no a despliegue en GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.000 millones (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la receta de ajuste usa FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo y pesos); dataset WikiSQL bajo BSD-3-Clause (Salesforce) y MIT (Apple) |
| Formato de pesos | safetensors (adaptador LoRA y pesos del modelo base) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo desde cero: contiene los pesos del modelo base Qwen3.5-9B y un adaptador LoRA resultante de una receta de ajuste fino supervisado de 1.000 pasos sobre WikiSQL. La configuracion del LoRA es rank 8 aplicado a las ultimas 16 capas del transformer, en precision FP16, con batch de 4. El entrenamiento se ejecuta sobre la GPU del Mac mediante MLX y el trainer `mlx_lm.lora`, siguiendo la receta que Apple presento en la sesion WWDC26 233.

El dataset WikiSQL se distribuye en formato JSON Lines (un objeto JSON por linea) con 1.000 filas de entrenamiento, 100 de validacion y 100 de test, procesado a partir de salesforce/WikiSQL para ml-explore/mlx-examples. La perdida de entrenamiento cae de 2,72 a 0,32 a lo largo de los 1.000 pasos, y el autor afirma que las 1.000 perdidas y el adaptador final son identicos bit a bit a los de su ejecucion publicada. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion en esta receta; es ajuste fino supervisado puro sobre una tarea de text-to-SQL.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5-9B.
- Generacion de SQL a partir de lenguaje natural: capacidad objetivo del ajuste fino, orientada al esquema de WikiSQL (consultas de una sola tabla con agregaciones y filtros simples).
- Ajuste fino LoRA reproducible: el paquete incluye datos y receta para repetir el entrenamiento paso a paso.
- Ejecucion en Apple Silicon: disenado para el stack NukeTorch y MLX sobre chips M4 Max y M5 Max.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Capacidades especiales (vision, audio, modo thinking): no documentadas en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de ajuste fino: el paquete permite ejecutar la receta LoRA de 1.000 pasos con un solo comando y comparar las perdidas y el adaptador resultante con los del autor, util para validar instalaciones de NukeTorch o MLX.
- Benchmarking de hardware Apple Silicon: sirve para medir tokens de entrenamiento por segundo en un Mac concreto y contrastarlo con las cifras de referencia del autor (1.242 tokens/s en M5 Max) y de Apple (unos 180 tokens/s en M3 Ultra).
- Prototipado de text-to-SQL: el adaptador resultante puede evaluarse sobre el split de test de WikiSQL (100 filas) para comprobar la calidad de la generacion de consultas SQL simples.
- Docencia e investigacion en ajuste fino eficiente: el bundle incluye modelo, datos y receta en una sola descarga, lo que simplifica la preparacion de practicas sobre LoRA con rank bajo.
- Validacion de pipelines de entrenamiento distribuido: con NukeTorch Enterprise se puede comparar el rendimiento de una maquina frente a cuatro conectadas por pipeline parallelism (93,0 % de eficiencia reportada).
- Evaluacion comparativa de trainers: al fijar modelo, datos e hiperparametros, permite aislar diferencias de rendimiento entre implementaciones de MLX y NukeTorch.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento de entrenamiento, no de calidad del modelo en tareas estandar (MMLU, HumanEval, GSM8K no estan publicados en la informacion disponible).

| Medicion | Tokens de entrenamiento/s | Contexto |
|---|---:|---|
| NukeTorch 1.0.5, MacBook Pro M5 Max 48 GB (mejor de cinco ejecuciones) | 1.242,0 | Receta WWDC26, 1.000 pasos |
| NukeTorch 1.0.5, MacBook Pro M5 Max 48 GB (mediana de tres pasadas, informe publicado) | 1.222,2 | Receta WWDC26, 1.000 pasos |
| Rango de cinco ejecuciones golden de NukeTorch | 1.186,2 - 1.242,0 | M5 Max 48 GB |
| Apple, cuatro M3 Ultra Mac Studio | ~600 | Cifra de Apple, no medida por el autor |
| Apple, un M3 Ultra Mac Studio | ~180 | Cifra de Apple, no medida por el autor |
| NukeTorch Enterprise, cuatro MacBook Pro M5 Max 48 GB | 5.358,5 | Pipeline parallelism, 93,0 % de eficiencia |
| NukeTorch Enterprise, un MacBook Pro M5 Max 48 GB | 1.440,8 | Pipeline parallelism |

La perdida de entrenamiento desciende de 2,72 a 0,32 en los 1.000 pasos. El autor advierte que las cifras de Apple proceden de su sesion y no fueron medidas por NukeTorch, por lo que la comparacion entre maquinas distintas no es estrictamente homogenea.

## Requisitos de hardware

- VRAM/unified memory: 48 GB recomendados para el ajuste fino (27,2 GB en el pico); el modelo base de 9B en FP16 ocupa aproximadamente 18 GB, y el repositorio completo pesa 19,3 GB.
- GPU recomendadas: Apple M5 Max o M4 Max con 48 GB de memoria unificada; macOS 27.2 o superior.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon de gama alta; no se documenta soporte para GPUs NVIDIA consumer en esta informacion.
- Opciones de despliegue: NukeTorch 1.0.5 (`nuketorch-serve`), MLX (`mlx_lm.lora`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entrenamiento de unos 1.242 tokens/s en M5 Max 48 GB; el tiempo de ejecucion es de aproximadamente cinco minutos tras cargar el modelo. No se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-LoRA-WikiSQL-1000-Step (este paquete) | 9B + adaptador LoRA | no disponible | Bundle de ajuste fino reproducible para Apple Silicon | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Adaptadores LoRA WikiSQL de la comunidad (mlx-community) | 9B + LoRA | no disponible | Ajuste fino text-to-SQL sobre MLX | segun autor | Hugging Face |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del adaptador con alternativas de la misma categoria; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador esta especializado en el esquema de WikiSQL: consultas de una sola tabla con agregaciones y filtros simples; no generaliza a SQL complejo con joins multiples, subconsultas o esquemas reales.
- El paquete esta pensado para Apple Silicon y el stack NukeTorch; no se documenta su uso en GPUs NVIDIA ni en entornos de produccion convencionales.
- El modelo base Qwen3.5-9B puede presentar sesgos y alucinaciones heredados de sus datos de entrenamiento; no se documentan evaluaciones de sesgo en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial del modelo y del adaptador, pero el dataset WikiSQL esta sujeto a BSD-3-Clause (Salesforce) y MIT (Apple), con sus propias condiciones de atribucion.
- NukeTorch es gratuito para uso personal, educativo y para organizaciones de menos de 10 millones de dolares de ingresos y 250 personas, hasta 250 maquinas; el resto requiere licencia comercial tras 30 dias de evaluacion.
- El repositorio no registra descargas ni likes y no incluye resultados de calidad en benchmarks estandar; su validacion se limita a la reproducibilidad del entrenamiento.
- No se documentan la longitud de contexto, los idiomas soportados ni las capacidades de tool calling del modelo base en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NukeTorch/Qwen3.5-9B-LoRA-WikiSQL-1000-Step
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset WikiSQL preprocesado: https://huggingface.co/datasets/mlx-community/wikisql
- WikiSQL original (Salesforce): https://github.com/salesforce/WikiSQL
- MLX examples: https://github.com/ml-explore/mlx-examples
- Repositorio NukeTorch: https://github.com/NukeTorch/nuketorch
- Video demo: https://youtu.be/XG8tV_RL8OA
- Informe de benchmarks: https://nuketorch.ai/reports/qwen-9b-fine-tuning.pdf
