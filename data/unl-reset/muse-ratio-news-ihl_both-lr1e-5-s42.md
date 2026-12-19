# unl-reset/muse-ratio-news-ihl_both-lr1e-5-s42

## Resumen

`unl-reset/muse-ratio-news-ihl_both-lr1e-5-s42` es un checkpoint experimental de tipo LLaMA publicado por el usuario `unl-reset` en el marco del benchmark MUSE (Machine Unlearning Six-way Evaluation), orientado a la evaluacion de tecnicas de desaprendizaje (unlearning) sobre modelos de lenguaje. El modelo parte del checkpoint `muse-bench/MUSE-news_target` y se ha ajustado sobre el conjunto de datos `muse-bench/MUSE-News`, con un regimen de entrenamiento de 16 epocas y tasa de aprendizaje 1e-5 (semilla 42), segun indica la model card.

El checkpoint se distribuye como un "standalone merged checkpoint", es decir, pesos fusionados listos para inferencia con la libreria `transformers`, con 6.738.415.616 parametros (aproximadamente 6,7 mil millones) y un tamano de repositorio de 13,5 GB en formato safetensors. Por su naturaleza, no es un modelo de proposito general sino un artefacto de investigacion para evaluar si un modelo base retiene o "olvida" informacion especifica del dominio de noticias tras el ajuste.

Su relevancia actual es metodologica: sirve como punto de comparacion en estudios de unlearning y privacidad de datos, donde interesa medir el equilibrio entre retencion de conocimiento general y eliminacion de contenido objetivo. La model card advierte explicitamente de que el modelo no garantiza la eliminacion de ningun dato concreto y de que la seleccion se hizo retrospectivamente sobre el propio benchmark, sin particion de validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (familia `llama` en `transformers`) |
| Parametros totales | 6.738.415.616 (aproximadamente 6,7 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | muse-bench/MUSE-news_target |
| Dataset de ajuste | muse-bench/MUSE-News |
| Libreria | transformers |
| Tamano del repositorio | 13,5 GB |
| Pipeline | text-generation |
| Configuracion de entrenamiento declarada | learning rate 1e-5, epoca 16, semilla 42 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia LLaMA, con 6.738.415.616 parametros totales segun los metadatos del Hub. El checkpoint deriva de `muse-bench/MUSE-news_target` mediante un ajuste supervisado sobre `muse-bench/MUSE-News`, con tasa de aprendizaje 1e-5, 16 epocas y semilla 42. La model card lo describe como un "standalone merged checkpoint", lo que indica que los pesos resultantes del procedimiento de ajuste se han fusionado en un unico artefacto listo para cargar con `transformers`.

El entrenamiento se enmarca en el benchmark MUSE, cuyo objetivo es evaluar el desaprendizaje de conocimiento especifico en modelos de lenguaje. La model card declara que el umbral de retencion ("Retain threshold satisfied: True") se cumple, pero tambien precisa que la seleccion del checkpoint se realizo retrospectivamente sobre el benchmark y que no existe una particion de validacion independiente. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en el dominio general, heredada del modelo base `muse-bench/MUSE-news_target`.
- Ajuste especifico sobre el corpus de noticias de MUSE-News, orientado a modificar el comportamiento del modelo respecto a ese contenido.
- Capacidad de evaluacion en tareas de desaprendizaje: el checkpoint esta disenado para medirse frente a metricas de retencion y eliminacion del benchmark MUSE.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en el Hub).
- Modo de razonamiento extendido (thinking mode), vision o audio: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de unlearning en investigacion: el checkpoint se emplea como sujeto de prueba en experimentos que comparan metodos de eliminacion de datos frente a metricas de retencion del benchmark MUSE-News.
- Reproducibilidad de experimentos: al fijarse tasa de aprendizaje, epocas y semilla (1e-5, 16, 42), el modelo permite reproducir un punto concreto de una comparativa de hiperparametros en estudios de desaprendizaje.
- Analisis de privacidad de datos en modelos de lenguaje: sirve para estudiar si el ajuste sobre un corpus de noticias reduce la memorizacion de articulos o entidades concretas, midiendo el compromiso entre utilidad y olvido.
- Linea base en comparativas de checkpoints: al ser un "standalone merged checkpoint", puede cargarse directamente con `transformers` y usarse como referencia frente a otros checkpoints de la misma familia MUSE.
- Estudio de retencion de conocimiento general: permite medir cuanto conocimiento ajeno al dominio de noticias se conserva tras 16 epocas de ajuste con tasa 1e-5.
- Validacion metodologica de umbrales de retencion: util para comprobar la afirmacion de la model card sobre el cumplimiento del umbral de retencion y detectar posibles sesgos de seleccion retrospectiva sobre el benchmark.
- Docencia y formacion en IA responsable: ejemplo practico de artefacto experimental con advertencias explicitas sobre sus garantias, adecuado para ilustrar limites de los metodos de unlearning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara que se cumple el umbral de retencion del benchmark MUSE ("Retain threshold satisfied: True"), sin cifras numericas asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 13,5 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda un minimo de 16-24 GB.
- Cuantizacion a 8 bits: aproximadamente 7 GB de pesos, viable en GPU de 12-16 GB.
- Cuantizacion a 4 bits: aproximadamente 3,5-4 GB de pesos, viable en GPU consumer de 8 GB o superiores.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para inferencia en fp16 con margen; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer: si, en RTX 4090/3090 en fp16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference` presente en el Hub), endpoints compatibles (tag `endpoints_compatible`). No se documentan variantes GGUF, por lo que `llama.cpp` u Ollama requeririan conversion propia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| unl-reset/muse-ratio-news-ihl_both-lr1e-5-s42 | 6,74 mil millones | no disponible | llama2 | Checkpoint experimental de unlearning sobre MUSE-News |
| muse-bench/MUSE-news_target | no disponible | no disponible | no disponible | Modelo base del que deriva este checkpoint |
| Modelos LLaMA 2 de ~7 mil millones | ~6,7-7 mil millones | 4096 tokens (referencia de la familia) | llama2 | Modelos de proposito general |

La comparativa con modelos de la misma categoria (LLaMA 2 de ~7B) es solo estructural: este checkpoint no esta pensado para uso general sino para evaluacion de desaprendizaje. No se dispone de datos de rendimiento de `muse-bench/MUSE-news_target` en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el modelo no garantiza la eliminacion de ningun dato concreto ("does not guarantee erasure of any specific data").
- Seleccion retrospectiva sobre el benchmark: el checkpoint se eligio mirando el propio conjunto de evaluacion, sin particion de validacion independiente, lo que puede inflar las metricas reportadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo LLaMA, es previsible que herede los sesgos del modelo base, aunque no se documentan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos generativos de esta familia.
- Limitaciones de contexto e idioma: no se declaran ni la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia llama2 (Llama 2 Community License) impone condiciones de uso comercial, umbrales de usuarios mensuales y obligaciones de atribucion; debe revisarse antes de cualquier despliegue en produccion.
- Caveat de produccion: es un artefacto de investigacion con 0 descargas y 0 likes, sin validacion externa; no debe emplearse como modelo de proposito general en entornos productivos.
- El ajuste de 16 epocas con tasa 1e-5 sobre un corpus especifico puede degradar capacidades generales del modelo base; no se aportan metricas que lo descarten.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl_both-lr1e-5-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Benchmark MUSE (organizacion en el Hub): https://huggingface.co/muse-bench
