# snupilab/Rep4Act-Asymmetric-MMDiT-4B-FM-FD-Pretrained-100k-seed0

## Resumen

Rep4Act-Asymmetric-MMDiT-4B-FM-FD-Pretrained-100k-seed0 es un checkpoint preentrenado de robótica desarrollado por el grupo SnupiLab y publicado en Hugging Face el 14 de noviembre de 2026. Se trata de un modelo de difusión para acciones (*action diffusion*) basado en un DiT multimodal asimétrico, orientado a la generación de trayectorias y acciones de control en tareas de manipulación y locomoción robótica.

El nombre del repositorio indica que corresponde a la variante "4B" de la familia Rep4Act, con modo de entrenamiento *FM-FD* (probablemente *flow matching / flow diffusion* o *forward/feedback*, sin confirmación en la documentación disponible) y un presupuesto de entrenamiento de 100.000 pasos con semilla 0. El modelo forma parte de una familia de checkpoints preentrenados que la librería Rep4Act emplea como base para *fine-tuning* en tareas robóticas concretas.

Su relevancia radica en que propone una arquitectura de política robótica genérica basada en *diffusion transformers* que combina observación visual y estado propioceptivo, con pesos publicados en safetensors y un tamaño de repositorio de 19,7 GB. La información pública disponible es limitada: la model card no detalla arquitectura interna, dataset ni métricas, y el acceso está restringido a usuarios que acepten las condiciones en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action DiT multimodal asimetrico (MMDiT) con difusion de acciones; detalles internos no disponibles |
| Parametros totales | 5.840.181.793 (~5,84 B segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se indica GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (modelo de robótica, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de *action diffusion transformer*: un DiT que genera secuencias de acciones robóticas mediante un proceso de difusión o *flow matching*, condicionado por observaciones multimodales (imágenes y estado propioceptivo). La etiqueta "Asymmetric-MMDiT" sugiere un diseño multimodal asimétrico en el que las ramas de visión y estado tienen configuraciones o capacidades distintas dentro del transformer; sin embargo, ni el número de capas, ni la dimensión del modelo, ni el número de cabezas de atención están publicados.

El sufijo "Pretrained-100k-seed0" indica que el checkpoint corresponde a un preentrenamiento de 100.000 pasos con la semilla 0, probablemente sobre un corpus amplio de demostraciones robóticas sin especificar. No hay información pública sobre el número de tokens, la composición del dataset, si se aplicó RLHF/DPO ni sobre innovaciones concretas (decodificación especulativa, atención lineal, etc.). La librería asociada, Rep4Act, se presenta como el marco de referencia para cargar y ejecutar este checkpoint, pero los detalles técnicos de la misma no están disponibles en la información proporcionada.

## Capacidades

- Generación de acciones y trayectorias robóticas mediante muestreo por difusión (inferencia iterativa o *flow matching*).
- Condicionamiento multimodal: el nombre "MMDiT" indica entrada conjunta de observaciones visuales y estado del robot, aunque los detalles de las entradas y salidas no están documentados.
- Pensado para *fine-tuning* en tareas de manipulación, locomoción y control continuo en robótica.
- Compatible con el ecosistema de la librería Rep4Act ("pretraining" como tag).
- No se documenta soporte de *tool calling*, agentes multimodales, razonamiento simbólico ni capacidades multilingües.
- No se documentan capacidades de visión generativa, audio ni *thinking mode*.

## Casos de uso

- Base para *fine-tuning* en manipulación robótica: cargar el checkpoint preentrenado y ajustarlo con demostraciones específicas de una tarea (por ejemplo, apilar cubos o abrir cajones) para obtener políticas de control en un brazo robótico.
- Inicialización de políticas para robots de investigación: usar los 100.000 pasos de preentrenamiento como punto de partida en entornos como Meta-World, RoboCasa o LIBERO cuando se disponga de pocas demos por tarea.
- Control de robots móviles en trayectorias continuas: el modelo de difusión permite generar acciones suaves y multimodales adecuadas para navegación y locomoción, aprovechando su naturaleza de *action diffusion*.
- Simulación a gran escala: integrar el checkpoint en pipelines de simulación para generar políticas preliminares antes de transferir a hardware real, reduciendo el coste de ingeniería de recompensas.
- Evaluación comparativa de arquitecturas DiT multimodales: servir como referencia "seed0" para reproducir experimentos de ablación en la familia Rep4Act (variantes FM/FD, tamaño 4B).
- Investigación en políticas asimétricas de fusión visión-estado: utilizar este checkppoint como base para estudiar cómo distintas configuraciones de las ramas visual y propioceptiva afectan al rendimiento en control.
- Generación de datos sintéticos de acciones: muestrear trayectorias del modelo para aumentar datasets de entrenamiento en escenarios simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos completos suman 5,84 mil millones de parámetros en safetensors FP32/BF16 (19,7 GB en repositorio). En FP16/BF16 la inferencia requiere aproximadamente 12 GB de VRAM sólo para pesos, más activaciones y latentes del proceso de difusión.
- Una GPU A100 40 GB, H100 80 GB o A6000 48 GB permite ejecutar el modelo sin cuantizar con margen suficiente para activaciones multibatch.
- En GPU de consumo, una RTX 4090 (24 GB) es viable en FP16/BF16 si se limita el tamaño de lote; una RTX 3090 (24 GB) también puede funcionar con precaución. En tarjetas de 16 GB (RTX 4080) será necesario cargar en FP8 o aplicar *offload* a CPU.
- No se documentan cuantizaciones GGUF, GPTQ ni AWQ, por lo que el despliegue en *consumer* con cuantización no está oficialmente soportado.
- Opciones de despliegue: al ser un modelo de robótica basado en DiT, se espera carga directa desde safetensors mediante la librería Rep4Act o PyTorch. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no son backends orientados a políticas robóticas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rep4Act-Asymmetric-MMDiT-4B-FM-FD-Pretrained-100k-seed0 | ~5,84 B | no disponible | Action DiT multimodal (robótica) | no disponible | Hugging Face con acceso restringido (gated) |
| Otros modelos robóticos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se ha proporcionado información sobre modelos comparables de la misma categoría. Las alternativas habituales en robótica basada en difusión (como políticas tipo Diffusion Policy o DiT robóticos de otros laboratorios) no se han detallado en la información disponible, por lo que no se establece comparación cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio está marcado como *gated*; es necesario aceptar las condiciones en Hugging Face para descargar los pesos.
- Licencia no especificada: no se indica si el uso comercial está permitido; sin licencia explícita no debe asumirse permiso para uso en producción.
- Información técnica ausente: no se documentan arquitectura exacta, dataset de entrenamiento, longitud de contexto, número de parámetros activos ni protocolo de evaluación. Cualquier uso productivo requiere consultar el repositorio o la librería Rep4Act.
- Riesgo de sobreajuste al dominio de preentrenamiento: no hay información sobre diversidad de los datos, por lo que el modelo puede degradarse en robots con cinemáticas o sensores distintos a los usados en el entrenamiento.
- Evaluación ausente: sin benchmarks publicados no hay evidencia cuantitativa de éxito en tareas de manipulación o locomoción.
- Modelo de investigación: parece orientado a *fine-tuning* y experimentación, no a despliegue directo en producción sin ajuste y validación.
- Idioma: no es un modelo lingüístico; no debe evaluarse como un LLM ni esperar capacidades de texto o razonamiento simbólico.

## Enlaces

- Hugging Face: https://huggingface.co/snupilab/Rep4Act-Asymmetric-MMDiT-4B-FM-FD-Pretrained-100k-seed0
