# NukeTorch/Qwen3.5-9B-LoRA-WikiSQL-1000-Step

## Resumen

Qwen3.5-9B-LoRA-WikiSQL-1000-Step es un paquete publicado por NukeTorch (usuario de Hugging Face) que reúne en un único repositorio el modelo base Qwen/Qwen3.5-9B (rev. `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) junto con los datos del conjunto WikiSQL procesados para MLX (1.000 filas de entrenamiento, 100 de validación y 100 de test en formato JSON Lines). No se trata de un modelo nuevo: los pesos del modelo base se incluyen sin modificar y no se publica ningún adaptador LoRA entrenado, sino la receta y los datos para ejecutar un ajuste fino LoRA de 1.000 pasos sobre Apple Silicon.

El objetivo es reproducir un flujo de trabajo concreto: el caso de uso de fine-tuning LoRA sobre Qwen3.5-9B presentado por Apple en la sesión 233 de WWDC26 ("Explore distributed inference and training with MLX"), ejecutado con la herramienta NukeTorch 1.0.5 sobre un MacBook Pro M5 Max de 48 GB. La receta usa rango 8 en las últimas 16 capas, batch 4 y precisión FP16, con una pérdida que desciende de 2,72 a 0,32 al final de los 1.000 pasos.

Es relevante como bundle reproducible y como referencia de rendimiento de entrenamiento en Mac: NukeTorch reporta 1.242 tokens/s de entrenamiento en un M5 Max, frente a las cifras de Apple de unos 180 tokens/s en un M3 Ultra y unos 600 tokens/s en cuatro M3 Ultra. Para desarrolladores que quieran replicar el ajuste en Apple Silicon con MLX, el repositorio ahorra la gestión de datos y pesos; el tamaño del repo (19,3 GB) corresponde al modelo base en safetensors más los JSONL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (heredada de Qwen/Qwen3.5-9B) |
| Parametros totales | 9B (segun el identificador del modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el bundle; FP16 para el entrenamiento LoRA descrito |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para los pesos; datos WikiSQL en BSD-3-Clause (Salesforce) y MIT (Apple); NukeTorch con licencia propia |
| Formato de pesos | safetensors (carpeta `Qwen3.5-9B/`); datos en JSONL |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de Qwen3.5-9B; solo se indica que se incluye tal cual, sin cambios en los pesos, en la carpeta `Qwen3.5-9B/`. Todo lo relativo a configuración, dimensiones y datos de preentrenamiento del modelo base corresponde a la ficha oficial de Qwen/Qwen3.5-9B, no disponible en esta información.

El entrenamiento documentado es el ajuste LoRA de 1.000 pasos sobre datos WikiSQL: batch 4, rango 8 en las últimas 16 capas del modelo, precisión FP16, ejecutado en la GPU del Mac mediante MLX/NukeTorch. Los datos (`wikisql/train.jsonl` con 1.000 filas, `valid.jsonl` y `test.jsonl` con 100 filas cada uno) proceden del dataset `mlx-community/wikisql` en la revisión `886acf6d49be0dc2ee58fc3eb768d2dee1476da2`, procesado a partir de salesforce/WikiSQL para ml-explore/mlx-examples. No se reporta ningún adaptador LoRA final publicado en el repositorio, ni ajuste posterior con RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.5-9B, no documentadas en esta ficha.
- Ajuste fino LoRA en Apple Silicon: el bundle incluye la receta exacta (rango 8, últimas 16 capas, FP16, batch 4) y los datos para reproducir 1.000 pasos de entrenamiento.
- Traducción de preguntas en lenguaje natural a SQL: motivación del uso de WikiSQL, aunque no se publican métricas de calidad del ajuste en esta información.
- Evaluación comparativa de entrenamiento: el comando `report` de NukeTorch compara la ejecución del usuario con las ejecuciones de referencia en tokens por segundo y comprueba si las pérdidas son idénticas.
- Pipeline parallelism (solo en NukeTorch Enterprise): el material menciona reparto de un modelo entre varias máquinas por cable con 93,0 % de eficiencia de pipeline en el ajuste LoRA de Qwen3.5 9B.
- Bajada reproducible del modelo y los datos con un único `hf download`, evitando discrepancias de revisión.
- Tool calling, capacidades de agente, modo pensamiento (etiquetas think), visión y audio: no disponibles en esta información.

## Casos de uso

- Reproducción de resultados en Apple Silicon: usar los comandos documentados (`hf download`, `./nuketorch-serve bench`) para replicar los 1.000 pasos LoRA en un M5 Max o M4 Max y contrastar pérdidas y tokens/s con la referencia pública. Útil para validar instalaciones de MLX antes de lanzar experimentos propios.
- Texto a SQL sobre tablas pequeñas: ajustar Qwen3.5-9B con el subconjunto WikiSQL incluido (1.000 filas de entrenamiento) para tareas de interrogación de tablas con esquemas simples; el bundle fija datos y revisiones para que el experimento sea reproducible.
- Comparativa de hardware para entrenamiento: emplear las cifras de NukeTorch (1.242 tokens/s en un M5 Max, 5.358,5 tokens/s en cuatro M5 Max con Enterprise) frente a las de Apple (unos 180 y 600 tokens/s en M3 Ultra) para decidir entre Mac local, clúster de Macs o GPUs dedicadas.
- Benchmark transparente de rendimiento de entrenamiento: el `bench` incorpora cinco ejecuciones "golden" de referencia (1.186,2–1.242,0 tokens/s) y comprueba que las pérdidas sean idénticas, lo que permite auditar hardware, versiones de software o configuración de MLX.
- Integración en pipelines de ajuste MLX personalizados: usar la estructura del bundle (`Qwen3.5-9B/` + `wikisql/*.jsonl`) como plantilla base para experimentos LoRA con otros datasets en formato JSONL sin reescribir el proceso de descarga y versionado.
- Material formativo y demos: el repositorio enlaza un vídeo de demo y un informe de benchmarks en PDF que permiten documentar sesiones sobre ajuste fino en Mac, incluidas las cifras de eficiencia de pipeline con NukeTorch Enterprise.
- Evaluación de soluciones comerciales: el bundle sirve para probar durante 30 días NukeTorch en escenarios de empresa (entrenamiento e inferencia de modelos en Mac) antes de decidir sobre una licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son de rendimiento de entrenamiento:

| Metrica | Valor | Contexto |
|---|---|---|
| Tokens/s de entrenamiento (mejor ejecución, M5 Max 48 GB) | 1.242,0 | NukeTorch 1.0.5, 1.000 pasos LoRA |
| Tokens/s de entrenamiento (mediana de cinco "golden runs") | 1.195,4 | NukeTorch 1.0.5, M5 Max 48 GB |
| Tokens/s de entrenamiento (mediana de tres pasadas publicadas) | 1.222,2 | Informe publicado de NukeTorch |
| Tokens/s de entrenamiento (referencia Apple) | ~600 | Cuatro M3 Ultra Mac Studios, cifra de la sesión WWDC26 |
| Tokens/s de entrenamiento (referencia Apple) | ~180 | Un M3 Ultra Mac Studio |
| Tokens/s de entrenamiento (cuatro M5 Max 48 GB) | 5.358,5 | NukeTorch Enterprise, pipeline parallelism |
| Tokens/s de entrenamiento (un M5 Max 48 GB) | 1.440,8 | NukeTorch Enterprise |
| Eficiencia de pipeline | 93,0 % | Frente a cuatro máquinas individuales |
| Pérdida LoRA al inicio y al final | 2,72 → 0,32 | 1.000 pasos, batch 4, rango 8 en 16 capas |

## Requisitos de hardware

- Entrenamiento LoRA: requiere un Mac con chip M5 Max o M4 Max, macOS 27.2 o posterior y al menos 48 GB de memoria unificada; el pico observado es de 27,2 GB y la ejecución tarda unos 5 minutos tras cargar el modelo.
- Inferencia del modelo base de 9B en safetensors FP16: no se da cifra oficial en el bundle; se necesita memoria suficiente para cargar aproximadamente el peso completo del modelo, lo que encaja en Macs de 32–48 GB; no se detalla comportamiento en GPU dedicadas.
- GPUs dedicadas (A100, H100, RTX 4090): no disponible en esta información; el flujo documentado depende de Apple Silicon y MLX.
- Software de despliegue: NukeTorch 1.0.5 (servidor `nuketorch-serve` con subcomandos `bench` y `train`), MLX y ml-explore/mlx-examples (`mlx_lm.lora`, `mlx-community/wikisql`); vLLM, llama.cpp, Ollama y TGI no se mencionan en el material.
- Multi-máquina: NukeTorch Enterprise (invitación), con cuatro M5 Max de 48 GB reportando 5.358,5 tokens/s de entrenamiento.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo / bundle | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NukeTorch/Qwen3.5-9B-LoRA-WikiSQL-1000-Step | 9B (base) | No disponible | Bundle de pesos base + datos WikiSQL + receta LoRA para Mac | Apache-2.0 (pesos), BSD-3-Clause y MIT (datos), NukeTorch propio | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B | 9B | No disponible | Modelo base original | Apache-2.0 | Hugging Face |
| mlx-community/wikisql | No aplica | No aplica | Dataset WikiSQL en JSONL para MLX | MIT (Apple) / BSD-3-Clause (Salesforce) | Hugging Face |
| Otros bundles LoRA-WikiSQL de 9B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene ningún adaptador LoRA entrenado: solo incluye el modelo base sin modificar y los datos. Cualquiera que espere cargar un modelo ajustado encontrará únicamente la receta para reproducirlo.
- La receta está restringida a Apple Silicon: NukeTorch 1.0.5 exige Mac con M4 Max o M5 Max, macOS 27.2+ y 48 GB. En otras plataformas hay que recurrir a MLX por separado (`mlx_lm.lora`) o adaptar el flujo.
- NukeTorch tiene un modelo de licencia propio, distinto del Apache-2.0 de los pesos: gratuita para uso personal, centros educativos y organizaciones por debajo de 10 millones de dólares de ingresos y 250 personas, hasta 250 máquinas independientes; el resto tiene 30 días de evaluación y luego requiere licencia comercial. No se incluye evaluación para entidades gubernamentales u organizaciones internacionales.
- NukeTorch Enterprise (pipeline parallelism multi-máquina) solo se ofrece por invitación, lo que limita la replicación de sus cifras (5.358,5 tokens/s en cuatro M5 Max).
- Las cifras de Apple se citan de la sesión WWDC26 y NukeTorch indica que no las ha medido directamente; la comparativa entre Apple y NukeTorch es indirecta y depende de transcripciones.
- El bundle no documenta la arquitectura interna de Qwen3.5-9B, ni el contexto, idiomas o tipos de cuantización; hay que consultar la ficha oficial del modelo base.
- No se publican métricas de calidad de la tarea SQL (exact match, ejecución de consultas) tras el ajuste, por lo que no hay evidencia cuantitativa del rendimiento final en WikiSQL en esta información.
- El conjunto de datos WikiSQL está limitado de forma intrínseca a tablas con esquemas simples y consultas de una sola tabla; no cubre SQL complejo con múltiples joins.
- El repositorio tiene 0 descargas y 0 likes; es material reciente (creado en noviembre de 2026) sin señal de adopción.
- El modelo base puede alucinar en producción, presentar sesgos y requerir validación de las consultas SQL generadas antes de ejecutarlas; no hay datos publicados que lo cuantifiquen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NukeTorch/Qwen3.5-9B-LoRA-WikiSQL-1000-Step
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset mlx-community/wikisql: https://huggingface.co/datasets/mlx-community/wikisql
- WikiSQL (Salesforce): https://github.com/salesforce/WikiSQL
- ml-explore/mlx-examples: https://github.com/ml-explore/mlx-examples
- NukeTorch en GitHub y licencia: https://github.com/NukeTorch/nuketorch
- Instalador NukeTorch 1.0.5: https://github.com/NukeTorch/nuketorch/releases/download/1.0.5/install.sh
- Video demo: https://youtu.be/XG8tV_RL8OA
- Informe de benchmarks en PDF: https://nuketorch.ai/reports/qwen-9b-fine-tuning.pdf
- Contacto para licencia de evaluación de NukeTorch Enterprise: contact@nuketorch.ai
