# tomg-group-umd/sphere2

## Resumen

Sphere Encoder 2 (Sphere2) es un autoencoder independiente para generación de imágenes desarrollado por el grupo TOMG de la Universidad de Maryland (tomg-group-umd). A diferencia de los modelos de difusión convencionales, genera imágenes decodificando puntos aleatorios muestreados de una esfera latente de alta dimensión, lo que elimina la necesidad de un proceso iterativo de eliminación de ruido y permite generación en pocos pasos.

El modelo se publica en dos escalas (Sphere2-B y Sphere2-L) y en cuatro variantes de resolución y dataset: Oxford Flowers e ImageNet, a 256 px y 512 px. Además de los checkpoints, el repositorio incluye las estadísticas de referencia FDr⁶ y los ficheros JSON de los datasets empleados por el código oficial, lo que facilita la reproducibilidad de la evaluación.

Su relevancia radica en que propone una alternativa arquitectónica a los modelos generativos dominantes: un autoencoder puro con decodificación de pocos pasos desde un espacio latente esférico. La licencia MIT y la disponibilidad de código y checkpoints lo hacen atractivo para investigación y experimentación, aunque el repositorio no documenta especificaciones técnicas detalladas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder con decodificacion desde esfera latente de alta dimension (sphere-encoder-2) |
| Parametros totales | no disponible (dos escalas: Sphere2-B y Sphere2-L) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoints en carpetas `experiments`, con `cfg.json` por modelo) |

## Arquitectura y entrenamiento

Sphere Encoder 2 se define como un autoencoder independiente que genera imágenes decodificando puntos aleatorios de una esfera latente de alta dimensión. La model card no detalla la arquitectura interna (número de capas, dimensión latente, tipo de bloques del encoder o del decoder), por lo que esa información no está disponible en la documentación proporcionada.

El entrenamiento se realizó sobre dos datasets: ILSVRC/imagenet-1k y Voxel51/OxfordFlowers102, en resoluciones de 256 px y 512 px. Existen variantes entrenadas con la pérdida FD-lite (sección B.1 del paper), identificadas con el superíndice †, disponibles solo para ImageNet a 256 px y 512 px. El repositorio incluye estadísticas de referencia FDr⁶ para ambos datasets y resoluciones, lo que sugiere que la evaluación se basa en métricas de distribución de características. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de imágenes incondicional a partir de ruido latente esférico, en resoluciones de 256 px y 512 px.
- Generación en pocos pasos (few-step generation), según la etiqueta del modelo.
- Entrenamiento y evaluación específicos para dos dominios: flores (Oxford Flowers) e imágenes naturales (ImageNet).
- Dos escalas de modelo (B y L) que permiten ajustar el equilibrio entre calidad y coste computacional.
- Variantes con pérdida FD-lite para ImageNet, orientadas a mejorar la fidelidad de la distribución generada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, texto, visión descriptiva ni audio.

## Casos de uso

- Investigación en modelos generativos no basados en difusión: sirve como referencia reproducible para comparar autoencoders con espacio latente esférico frente a modelos de difusión y flow matching, usando los checkpoints y las estadísticas FDr⁶ incluidos.
- Generación rápida de imágenes sintéticas: al decodificar directamente desde puntos aleatorios de la esfera latente, permite obtener muestras en pocos pasos, adecuado para prototipado visual y experimentos de generación masiva.
- Aumento de datos para clasificación de flores: las variantes entrenadas en Oxford Flowers a 256 px y 512 px pueden generar imágenes sintéticas de flores para ampliar datasets de entrenamiento en tareas de clasificación fine-grained.
- Evaluación de métricas de distribución: el repositorio incluye estadísticas FDr⁶ de referencia, lo que permite reproducir y auditar la evaluación de modelos generativos en ImageNet y Flowers sin recalcular las referencias.
- Reproducción de experimentos académicos: los ficheros `train.json`, `val.json` y `folder_to_id_to_label.json` facilitan replicar los pipelines de entrenamiento y evaluación del paper.
- Base para fine-tuning en dominios acotados: al ser un autoencoder con licencia MIT, puede adaptarse a otros datasets de imágenes de resolución media para experimentos de investigación aplicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 35,8 GB e incluye todos los checkpoints, estadísticas y JSON de los datasets, no el peso de un único modelo.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño de cada checkpoint (B o L) y de la resolución (256 px o 512 px), datos no desglosados en la model card.
- Opciones de despliegue: el uso oficial se realiza mediante el repositorio de código (https://github.com/kaiyuyue/sphere2), descargando los checkpoints con `hf download` a `workspace/experiments` y ejecutando los scripts de muestreo (por ejemplo, `scripts/sample_imagenet.sh`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (autoencoders generativos con espacio latente esférico).

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse en ImageNet y Oxford Flowers, es previsible que herede los sesgos de esos datasets, aunque no se cuantifican en la información disponible.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de generar imágenes poco fieles o artefactos, especialmente en dominios distintos a los de entrenamiento.
- El modelo está entrenado únicamente en dos datasets y dos resoluciones (256 px y 512 px); no se documenta soporte para otros dominios, idiomas ni tareas multimodales.
- No se detallan los parámetros totales ni los requisitos de memoria, lo que dificulta planificar el despliegue en producción.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las licencias de los datasets de entrenamiento (ImageNet y Oxford Flowers) si utiliza el modelo en contextos comerciales.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía muy limitada.
- No se documentan procesos de alineación, filtrado de seguridad ni moderación de contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/tomg-group-umd/sphere2
- Paper: https://arxiv.org/abs/2610.02208
- Código: https://github.com/kaiyuyue/sphere2
- Dataset ImageNet: https://huggingface.co/datasets/ILSVRC/imagenet-1k
- Dataset Oxford Flowers: https://huggingface.co/datasets/Voxel51/OxfordFlowers102
