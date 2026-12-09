# themohal/saraiki-libero-smolvla-bilingual

## Resumen

Saraiki-libero-smolvla-bilingual es una política robótica de tipo vision-language-action (VLA) obtenida por ajuste fino del modelo base lerobot/smolvla_base. Lo desarrolla el usuario themohal y se distribuye a través de Hugging Face con licencia Apache 2.0. El modelo resuelve el problema de control robótico guiado por lenguaje natural: recibe dos imágenes de cámara y el estado de las articulaciones, y emite un vector de acción de siete dimensiones para un brazo robótico Panda. Su relevancia radica en que aplica SmolVLA, un VLA compacto diseñado para ejecutarse en hardware de consumo, a un conjunto de tareas domésticas descritas en saraiki, una lengua indoaria hablada principalmente en la provincia de Punyab (Pakistán).

El modelo tiene 604.934.176 parámetros (aproximadamente 605 millones) y se entrenó sobre el dataset themohal/saraiki-libero, compuesto por 1693 episodios y 273.465 fotogramas a 10 FPS. Las instrucciones de las tareas están redactadas en saraiki, lo que lo convierte en un caso poco habitual de VLA bilingüe (o monolingüe en una lengua de bajos recursos) para manipulación de objetos.

Al estar construido sobre SmolVLA, hereda la arquitectura y el enfoque de eficiencia del paper arXiv:2506.01844: un modelo pequeño que busca rendimiento competitivo con un coste computacional reducido y despliegue viable en GPUs de gama consumer. El repositorio ocupa 61,6 GB, un tamaño desproporcionado respecto al número de parámetros, lo que sugiere que incluye múltiples checkpoints o artefactos de entrenamiento además de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA; no se detalla la composición interna en la informacion disponible |
| Parametros totales | 604.934.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Instrucciones en saraiki (según las tareas del dataset); no se declaran otros idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | panda |
| Camaras | image, image2 |
| Entradas | observation.images.image (3, 256, 256), observation.images.image2 (3, 256, 256), observation.state (8,) |
| Salidas | action (7,) |
| Dataset de entrenamiento | themohal/saraiki-libero (1693 episodios, 273.465 fotogramas, 10 FPS) |
| Tamano del repositorio | 61,6 GB |
| Descargas | 83 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de lerobot/smolvla_base, la implementación de referencia de SmolVLA en la librería LeRobot de Hugging Face. SmolVLA es un modelo de visión-lenguaje-acción compacto descrito en el paper arXiv:2506.01844, pensado para lograr un rendimiento competitivo con un coste computacional reducido y poder desplegarse en hardware de consumo. La política consume dos flujos visuales de 256x256 píxeles y un vector de estado de ocho dimensiones, y produce un vector de acción de siete dimensiones, el formato típico de control de un brazo Panda.

El entrenamiento se realizó sobre el dataset themohal/saraiki-libero, con 1693 episodios y 273.465 fotogramas capturados a 10 FPS. Las tareas cubren manipulación doméstica: colocar tazas en platos o bandejas, introducir objetos en el microondas y cerrarlo, encender el fogón y colocar la cafetera moka, guardar latas en una cesta, abrir y cerrar cajones, colocar una botella de vino en una estantería o empujar un plato. Las instrucciones están redactadas en saraiki, con variantes léxicas y ortográficas para una misma tarea (por ejemplo, distintos términos para plato, bandeja o taza), lo que aporta diversidad lingüística al condicionamiento por lenguaje. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO; en el contexto de un VLA de imitación, lo habitual es el aprendizaje por imitación supervisada, pero este dato no se confirma en la model card.

## Capacidades

- Control robótico guiado por lenguaje: genera acciones de siete dimensiones para un brazo Panda a partir de instrucciones en saraiki.
- Percepción visual multimodal: procesa simultáneamente dos cámaras RGB de 256x256 píxeles.
- Fusión de estado propioceptivo: integra un vector de estado de ocho dimensiones junto con las observaciones visuales.
- Ejecución de tareas de manipulación doméstica: colocar objetos, abrir y cerrar recipientes, accionar electrodomésticos, empujar objetos.
- Condicionamiento por instrucciones con variabilidad lingüística: maneja múltiples formulaciones en saraiki para una misma tarea.
- Despliegue en hardware de consumo: hereda de SmolVLA la orientación a eficiencia computacional.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generación de texto libre, visión general, audio ni modo de pensamiento; es una política de acción, no un modelo conversacional.

## Casos de uso

- Automatización de tareas domésticas de recogida: el modelo puede colocar tazas y platos en posiciones designadas a partir de una instrucción en saraiki, adecuado para entornos de laboratorio que replican una cocina.
- Manipulación de electrodomésticos: introducir objetos en el microondas y cerrar la puerta, o encender el fogón y colocar la cafetera moka, usando las dos cámaras para localizar el electrodoméstico y el objeto.
- Organización de despensa: guardar latas y envases en una cesta o colocar una botella de vino en una estantería, tarea en la que el estado de ocho dimensiones ayuda a controlar la pinza.
- Apertura y cierre de cajones: abrir el cajón superior y depositar un cuenco en su interior, o guardar un cuenco negro en el cajón inferior de un armario y cerrarlo.
- Investigación en VLA para lenguas de bajos recursos: sirve como caso de estudio de ajuste fino de SmolVLA con instrucciones en saraiki, útil para grupos que investigan equidad lingüística en robótica.
- Base para ajuste fino en nuevas tareas: al estar bajo Apache 2.0 y en formato LeRobot, puede reentrenarse con datasets propios de manipulación para otros robots o tareas.
- Evaluación comparativa de políticas compactas: útil como referencia de un VLA de 605 millones de parámetros en experimentos que midan la relación entre tamaño y éxito en tareas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 604,9 millones de parámetros, los pesos en precisión completa (fp32) ocuparían aproximadamente 2,4 GB, y en fp16/bf16 unos 1,2 GB; son estimaciones derivadas del recuento de parámetros, no datos publicados.
- GPU recomendadas: no se especifican. SmolVLA está diseñado para hardware de consumo según el paper, pero la model card no detalla modelos concretos.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo y la orientación de SmolVLA, aunque no se confirma con datos oficiales.
- Opciones de despliegue: LeRobot (librería indicada en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a una política de acción.
- Latencia y throughput: no disponibles.
- Nota sobre el repositorio: el tamaño de 61,6 GB es muy superior al de los pesos del modelo, por lo que conviene revisar qué artefactos adicionales contiene antes de descargarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| themohal/saraiki-libero-smolvla-bilingual | 604.934.176 | no disponible | VLA para robot Panda, instrucciones en saraiki | apache-2.0 | Hugging Face (83 descargas) |
| lerobot/smolvla_base | no disponible en la informacion proporcionada | no disponible | VLA base de SmolVLA | no disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Otros VLA de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo base del que deriva. No se dispone de datos de otros VLA comparables (por ejemplo, de la familia OpenVLA u otros) en el material consultado, por lo que la comparativa cuantitativa queda limitada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para un robot Panda con dos cámaras y un conjunto concreto de tareas domésticas; no es un modelo generalista.
- Dependencia del idioma: las instrucciones están en saraiki y no se declaran otros idiomas soportados; su uso con instrucciones en castellano u otras lenguas no está validado.
- Riesgo de sobreajuste al entorno: el dataset proviene de un entorno de laboratorio concreto (Libero), por lo que el rendimiento puede degradarse en cocinas o configuraciones de cámara distintas.
- Alucinación en el sentido de acciones erróneas: como política de imitación, puede generar trayectorias plausibles pero incorrectas ante objetos o disposiciones no vistas; no hay métricas publicadas de tasa de éxito.
- Sesgos: no se documentan análisis de sesgo; al ser un modelo de control, los sesgos se manifestarían como fallos sistemáticos ante ciertas posiciones, iluminaciones u objetos.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de atribución y verificar las licencias del modelo base y del dataset.
- Madurez: 83 descargas y 0 likes indican un modelo reciente y poco validado por la comunidad; no se han publicado benchmarks.
- Tamaño del repositorio: 61,6 GB frente a unos 2,4 GB de pesos en fp32; es necesario comprobar el contenido antes del despliegue.
- Fecha de creación: la model card indica 2026-10-10, dato que conviene verificar en el repositorio original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themohal/saraiki-libero-smolvla-bilingual
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/themohal/saraiki-libero
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
