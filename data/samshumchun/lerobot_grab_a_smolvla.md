# SamShumChun/lerobot_grab_a_smolvla

## Resumen

`SamShumChun/lerobot_grab_a_smolvla` es un modelo de visión-lenguaje-acción (VLA) compacto, un fine-tuning de SmolVLA (`lerobot/smolvla_base`) entrenado con LeRobot para una tarea robótica concreta: coger una bebida y colocarla en una estantería. Lo publica el usuario SamShumChun en el Hub de Hugging Face y está pensado para controlar un robot `so_follower` equipado con tres cámaras (`front`, `side`, `top`).

SmolVLA es una arquitectura VLA eficiente que combina un modelo de lenguaje compacto con un flujo de acciones y una torre visual, con el objetivo de conseguir un rendimiento competitivo en manipulación robótica a un coste computacional reducido, de forma que pueda desplegarse en hardware de consumo. En esta ficha concreta, el checkpoint tiene 450.046.176 parámetros y un tamaño de repositorio de 28,2 GB, y se distribuye bajo licencia Apache 2.0.

Su relevancia ahora es práctica: demuestra el flujo completo de imitación robótica con LeRobot (grabación de datos, entrenamiento y despliegue en robot real) con un dataset pequeño de 20 episodios y 10.499 fotogramas a 30 FPS. Es un ejemplo reproducible de fine-tuning de políticas VLA para desarrolladores que quieren evaluar el pipeline sin infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA); detalles internos de capas no disponibles en la informacion proporcionada |
| Parametros totales | 450.046.176 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de politica robótica, no de texto generativo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no se declaran idiomas; la tarea se especifica en ingles: "Grab the drink and put it on the shelf") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Biblioteca | lerobot |
| Modelo base | lerobot/smolvla_base (fine-tune) |
| Tipo de robot | so_follower |
| Entradas | observation.state (6,), 3 imagenes (3, 256, 256) |
| Salidas | action (6,) |
| Tamano del repositorio | 28,2 GB |

## Arquitectura y entrenamiento

Se trata de un fine-tune de SmolVLA (`lerobot/smolvla_base`), un modelo de visión-lenguaje-acción compacto que procesa observaciones multimodales (estado del robot de 6 dimensiones y tres imágenes RGB de 256x256 píxeles) y produce un vector de acción de 6 dimensiones. La model card no detalla la composición interna de capas, el mecanismo de atención ni el número de tokens de contexto; solo remite al paper de SmolVLA (arXiv:2506.01844) para la descripción del método.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `SamShumChun/lerobot_grab_a_20261221_171650`, compuesto por 20 episodios y 10.499 fotogramas a 30 FPS de la tarea "Grab the drink and put it on the shelf". La configuración registrada es de 80.000 pasos de entrenamiento, batch size 2, optimizador AdamW, learning rate 5e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, ni la composición del dataset más allá de los episodios y fotogramas indicados.

## Capacidades

- Control robótico de manipulación mediante imitación: genera acciones de 6 grados de libertad a partir de estado y tres cámaras.
- Percepción visual multimodal: consume tres vistas RGB (`front`, `side`, `top`) de 256x256 píxeles.
- Condicionamiento por tarea en lenguaje natural: acepta el texto de tarea ("Grab the drink and put it on the shelf").
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- Ejecución en hardware de consumo, según la descripción de SmolVLA en la model card.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generación de texto general, visión conversacional ni modo de razonamiento explícito.

## Casos de uso

- Automatización de pick-and-place en laboratorio: ejecutar la tarea de coger una bebida y colocarla en una estantería con un robot `so_follower`, usando `lerobot-rollout` con `--strategy.type=base` y la tarea indicada. Es adecuado porque el checkpoint está entrenado específicamente para esa tarea y esa configuración de robot y cámaras.
- Prototipado de flujos de imitación robótica: servir como referencia reproducible para validar la instalación de LeRobot, la calibración de hardware y la grabación de datos antes de entrenar políticas propias.
- Base para fine-tuning adicional: partir de este checkpoint (o de `lerobot/smolvla_base`) con `lerobot-train` para adaptar la política a variantes de la tarea con nuevos objetos o posiciones.
- Evaluación comparativa de políticas VLA: usar el modelo como línea base frente a otros checkpoints de SmolVLA entrenados con distintos datasets y configuraciones.
- Docencia e investigación en aprendizaje por imitación: el dataset es pequeño (20 episodios, 10.499 fotogramas) y la configuración de entrenamiento está documentada, lo que facilita reproducir el experimento en un curso o artículo.
- Demostraciones en robot real con hardware asequible: la model card indica que SmolVLA puede desplegarse en hardware de consumo, lo que permite montar demos de manipulación sin GPUs de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación para esta política (*"No evaluation results have been provided for this policy yet."*), por lo que no hay tasas de éxito en robot real ni métricas comparativas que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 450 millones de parámetros, la inferencia en precisión nativa (fp16/bf16) ronda los ~1 GB de pesos, más el coste de las tres cámaras y del pipeline de visión de LeRobot; no se documentan cifras oficiales.
- GPU recomendadas: no disponibles en la información proporcionada. La model card afirma que SmolVLA puede desplegarse en hardware de consumo y el entrenamiento de ejemplo usa `--policy.device=cuda`.
- GPU de consumo: la documentación de SmolVLA indica despliegue en hardware de consumo, aunque no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia en robot, `lerobot-train` para entrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este pipeline de política robótica.
- Latencia y throughput: no disponibles. El control se ejecuta a la frecuencia del dataset (30 FPS), pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `SamShumChun/lerobot_grab_a_smolvla` | 450.046.176 | No disponible | Apache 2.0 | Hugging Face Hub | Fine-tune de SmolVLA para una tarea concreta |
| `lerobot/smolvla_base` | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | Hugging Face Hub | Modelo base del que deriva este checkpoint |
| Otros modelos de la familia SmolVLA | No disponible | No disponible | No disponible | No disponible | No hay datos en la información proporcionada |
| Otros modelos VLA comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de información para comparar |

La comparación cuantitativa con alternativas no es posible con los datos disponibles: no se han incluido métricas de rendimiento ni especificaciones de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Alcance muy restringido: la política está entrenada para una única tarea ("Grab the drink and put it on the shelf"), un robot concreto (`so_follower`) y tres cámaras con nombres específicos (`front`, `side`, `top`). Cualquier cambio de objeto, posición, iluminación o configuración de cámaras puede degradar el rendimiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Dataset pequeño: 20 episodios y 10.499 fotogramas (unos 5,8 minutos de datos a 30 FPS), lo que limita la generalización y aumenta el riesgo de sobreajuste a las condiciones grabadas.
- Sin datos de sesgo ni de idiomas: la model card no declara idiomas soportados ni análisis de sesgos; la tarea se especifica en inglés.
- Riesgo de fallo físico: al ser una política de control robótico, errores de acción pueden provocar colisiones o daños; se recomienda supervisión y límites de seguridad en el robot.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las licencias del modelo base (`lerobot/smolvla_base`, no especificada en la información disponible) y del dataset utilizado.
- Dependencia de LeRobot 0.7.2: la compatibilidad con versiones posteriores de la biblioteca o cambios en el formato de observaciones no está garantizada.
- Tamaño del repositorio elevado (28,2 GB) pese a los 450 millones de parámetros, probablemente por checkpoints e imágenes del dataset; conviene tenerlo en cuenta para el almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_grab_a_smolvla
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_grab_a_20261221_171650
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos (cheat-sheet): https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_grab_a_20261221_171650
