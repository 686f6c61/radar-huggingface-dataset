# TmaKiss/ShadowDancer

## Resumen

ShadowDancer es un modelo de generación de vídeo con control por acciones desarrollado por TmaKiss (AlayaLab), publicado bajo el título "ShadowDancer: Teaching Video World Models Any Action by Learning Unified Dynamics Representations from a Video and Its Shadow". Se trata de un world model de vídeo en dos etapas: un Latent Action Model (LAM) que aprende representaciones unificadas de dinámica a partir de un vídeo y su "sombra", y un modelo generativo bidireccional condicionado por acciones que produce vídeo a resolución 480x720.

El modelo se apoya en el backbone SkyReels-V2-I2V-1.3B (aproximadamente 1.300 millones de parámetros, en precisión bfloat16), lo que lo sitúa en la categoría de modelos de generación de vídeo de tamaño compacto comparado con alternativas de decenas de miles de millones de parámetros. Su relevancia radica en que permite condicionar la generación de vídeo mediante acciones arbitrarias sin necesidad de etiquetas manuales de acción, gracias al aprendizaje auto-supervisado de representaciones de dinámica.

El repositorio ocupa 5,7 GB e incluye dos checkpoints: el LAM en float32 (1,90 GB) y el modelo de mundo bidireccional en bfloat16 (3,84 GB). La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en investigación y producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | World model de vídeo en dos etapas: Latent Action Model (LAM) + modelo difusor bidireccional condicionado por acciones, con backbone SkyReels-V2-I2V-1.3B |
| Parámetros totales | Aproximadamente 1.300 millones en el backbone del modelo de mundo (SkyReels-V2-I2V-1.3B); parámetros del LAM no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoints publicados en float32 y bfloat16) |
| Idiomas soportados | No disponible (modelo de vídeo, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ckpt` (LAM, float32) y `.pt` (modelo de mundo, bfloat16) |

## Arquitectura y entrenamiento

ShadowDancer se estructura en dos etapas. La primera es un Latent Action Model (LAM) que aprende representaciones de dinámica unificadas a partir de un vídeo y su "sombra" (shadow), una señal auto-supervisada que permite inferir acciones sin anotaciones manuales. El LAM opera a resolución 240x352 en float32 y se publica como `lam_240x360.ckpt` (1,90 GB).

La segunda etapa es un modelo de mundo bidireccional condicionado por acciones a resolución 480x720, construido sobre el backbone SkyReels-V2-I2V-1.3B y publicado en bfloat16 como `shadowdancer_480x720.pt` (3,84 GB). El modelo genera vídeo condicionado por las representaciones de acción producidas por el LAM, lo que permite "enseñar cualquier acción" al world model. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo condicionada por acciones a resolución 480x720.
- Control de acción arbitrario mediante representaciones latentes aprendidas de forma auto-supervisada (sin etiquetas manuales de acción).
- Modelado de mundo (world model) bidireccional, orientado a predecir dinámica de vídeo.
- Aprendizaje de representaciones de dinámica unificadas a partir de un vídeo y su sombra.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de vídeo, no de texto).

## Casos de uso

- Generación de vídeo controlado por acciones: el modelo permite condicionar la generación de clips a 480x720 mediante acciones representadas en el espacio latente del LAM, útil para prototipado de contenido audiovisual.
- Simulación de entornos para robótica y agentes: como world model, puede emplearse para predecir la evolución visual de un entorno ante acciones, sirviendo de base para entrenamiento de políticas en simulación.
- Investigación en representaciones de acción: el LAM permite estudiar cómo se aprenden representaciones de dinámica sin supervisión a partir de pares vídeo-sombra.
- Edición y continuación de vídeo condicionada: el modelo bidireccional puede utilizarse para generar continuaciones o variaciones de un vídeo dado bajo restricciones de acción.
- Generación de datos sintéticos para entrenamiento: los clips generados pueden servir como datos aumentados para modelos de visión o de vídeo.
- Prototipado de motores de mundo para videojuegos y experiencias interactivas: el control por acciones latentes permite explorar dinámicas de escena de forma interactiva.
- Evaluación de técnicas de acción latente: el checkpoint del LAM a 240x352 puede usarse como componente independiente en pipelines de investigación sobre control de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint del modelo de mundo en bfloat16 ocupa 3,84 GB, por lo que se estima un requisito mínimo de aproximadamente 6-8 GB de VRAM para cargar los pesos, sin contar activaciones ni buffers de difusión; el LAM en float32 ocupa 1,90 GB adicionales.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del backbone (1.3B) y la resolución 480x720, se recomienda al menos una GPU con 16-24 GB de VRAM (por ejemplo, RTX 4090, A100 o H100) para inferencia cómoda.
- Cabe en GPU de consumo: previsiblemente sí en GPUs de gama alta con 16 GB o más (RTX 4080/4090), aunque no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: no disponibles en la información proporcionada; el repositorio de código (AlayaLab/ShadowDancer) contiene las instrucciones de instalación e inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShadowDancer | ~1.3B (backbone SkyReels-V2-I2V-1.3B) | No disponible | No disponible | Apache 2.0 | Hugging Face (TmaKiss/ShadowDancer) |
| SkyReels-V2-I2V-1.3B | ~1.3B | No disponible | No disponible | No disponible en la información | Backbone base empleado por ShadowDancer |
| Otros world models de vídeo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de generación de vídeo entrenado sobre datos no especificados, puede heredar sesgos de su dataset de entrenamiento.
- Riesgo de alucinación: como modelo generativo de vídeo, puede producir dinámicas visualmente plausibles pero físicamente incorrectas; no hay evaluación publicada al respecto.
- Limitaciones de contexto o idioma: no se dispone de información sobre longitud de contexto ni sobre idiomas (el modelo no es de texto).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el backbone SkyReels-V2-I2V-1.3B podría tener condiciones adicionales que deben verificarse antes de uso comercial.
- Caveats para producción: el modelo se publica como checkpoints de investigación (`lam_240x360.ckpt` y `shadowdancer_480x720.pt`), sin pipeline de Hugging Face ni documentación de latencia/throughput; requiere el repositorio de código AlayaLab/ShadowDancer para su uso. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/TmaKiss/ShadowDancer
- Repositorio de código: https://github.com/AlayaLab/ShadowDancer
- Sitio web del proyecto: https://shadowdancer-1.github.io/
- Paper: https://arxiv.org/abs/2607.28362
