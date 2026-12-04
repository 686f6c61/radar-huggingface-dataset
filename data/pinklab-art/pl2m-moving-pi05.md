# pinklab-art/pl2m-moving-pi05

## Resumen

pl2m-moving-pi05 es una política vision-lenguaje-acción (VLA) obtenida por fine-tuning de `lerobot/pi05_base` (π0.5) para una tarea concreta de manipulación bimanual con un robot móvil. El autor es pinklab-art, y el modelo está pensado para el robot PL-2 M de PinkLab, equipado con dos brazos OpenArm v2 de 7 grados de libertad. La tarea consiste en coger cajas de medicamentos de una cesta, pasarlas por un escáner de códigos de barras y depositarlas en otra cesta, guiándose por una señal dibujada sobre la imagen de la cámara superior que indica la ranura de origen y la de destino.

El modelo tiene 4.143.404.816 parámetros en formato safetensors y un repositorio de 9,4 GB. No es un modelo de lenguaje general: es un policy entrenado sobre 2.026 episodios y 1.361.886 fotogramas a 30 fps, con una ventana de predicción de 50 pasos y 16 dimensiones de acción (posición articular absoluta). Su relevancia radica en que ejemplifica el flujo actual de fine-tuning de modelos VLA open source sobre hardware bimanual real, con un pipeline reproducible mediante la librería LeRobot.

La licencia es Gemma, heredada de la cadena PaliGemma → π0.5, lo que impone restricciones de uso comercial y la aceptación de los términos de Gemma. El modelo solo acepta el idioma de tarea `"v1"` y no está diseñado para generalizar fuera de su mesa, su robot y su tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (PaliGemma como columna vertebral vision-lenguaje, con cabeza de acciones) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible; la única instrucción de lenguaje aceptada es `"v1"` |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy); `predict.py` es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`, preprocesador y postprocesador en JSON y safetensors) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `lerobot/pi05_base`, la implementación de π0.5 en LeRobot. La arquitectura combina un codificador vision-lenguaje tipo PaliGemma con una cabeza que genera secuencias de acciones; la salida es un chunk de 50 × 16 posiciones articulares absolutas a 30 Hz, en el orden brazo derecho (7), pinza derecha (1), brazo izquierdo (7) y pinza izquierda (1). Las tres cámaras de entrada son `top` (960×540), `right_gripper` (960×600) y `left_gripper` (960×600), en RGB uint8; el preprocesador guardado las renombra a `base_0_rgb`, `right_wrist_0_rgb` y `left_wrist_0_rgb`. El estado de entrada son 16 posiciones articulares y la instrucción de lenguaje es una única cadena, `"v1"`.

El entrenamiento se realizó con `lerobot-train` a partir del `train_config.json` del repositorio, sobre el dataset `pinklab-art/pl2m-moving-masked`: 2.026 episodios y 1.361.886 fotogramas a 30 fps, compuestos por 1.000 demostraciones teleoperadas y 342 segmentos de toma de control humana durante rollouts de la política, repetidos tres veces. Se ejecutaron 83.000 pasos con batch 16, learning rate máximo de 2,5e-5 con decaimiento coseno hasta 2,5e-6 y 1.000 pasos de warmup, en una NVIDIA H200 durante aproximadamente 16 horas (3 a 4 de noviembre de 2026). No se documenta en la información disponible el uso de RLHF o DPO; el entrenamiento es de imitación supervisada sobre demostraciones y correcciones humanas.

Una particularidad técnica relevante es que el modelo fue entrenado sobre fotogramas preprocesados: un enmascarador de observación pinta de negro todo excepto los objetos, cestas, brazos, pinzas y escáner, y la imagen superior lleva resaltadas las ranuras de recogida y depósito. Los pesos del enmascarador (`best.pt`) y la geometría de la señal (`masker.json`, `cue.json`) están en el repositorio `pinklab-art/pl2m-moving-groot`. Alimentar el modelo con fotogramas crudos produce comportamientos incorrectos sin generar ningún error.

## Capacidades

- Generación de acciones motoras bimanuales: predice chunks de 50 pasos × 16 articulaciones a 30 Hz para dos brazos OpenArm v2 de 7 grados de libertad más dos pinzas.
- Percepción visual multi-cámara: procesa simultáneamente vista superior y vistas de ambas pinzas.
- Seguimiento de instrucción de lenguaje restringido: acepta la tarea `"v1"` como única instrucción.
- Manipulación guiada por señal visual: interpreta la marca dibujada en la imagen superior que indica ranura de origen y de destino.
- Recogida, transporte y colocación de objetos: coge cajas de medicamentos de una cesta y las deposita en otra.
- Paso por escáner: la secuencia incluye presentar cada caja ante un lector de códigos de barras.
- Corrección humana incorporada: el entrenamiento incluye segmentos de toma de control humana, lo que aporta cierta robustez ante desviaciones.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje, ni capacidades de audio o visión general fuera del dominio robótico.

## Casos de uso

- Clasificación automatizada de cajas de medicamentos en almacén o farmacia: el modelo ejecuta el ciclo completo de recogida, escaneo y depósito sobre una mesa con dos cestas, adecuado porque fue entrenado exactamente sobre esa disposición y esos objetos.
- Verificación de lectura de códigos de barras en línea de empaquetado: al pasar cada caja por el escáner dentro de la secuencia aprendida, se puede integrar con un sistema de registro que consuma las lecturas del escáner externo.
- Banco de pruebas para fine-tuning de políticas VLA: sirve como referencia reproducible de cómo adaptar π0.5 a un robot bimanual con LeRobot, con dataset, configuración de entrenamiento y script de predicción publicados.
- Evaluación de robustez ante correcciones humanas: los 342 segmentos de toma de control permiten estudiar cómo una política entrenada con intervenciones se recupera de desviaciones en producción.
- Demostración de inferencia en el borde: el autor reporta inferencia en una Jetson AGX Thor con un error medio de 0,0440 rad en brazos y 0,0021 en pinzas sobre 50 pasos, lo que lo hace utilizable en prototipos embebidos.
- Investigación en manipulación bimanual con percepción de pinza: las vistas de ambas pinzas permiten estudiar coordinación entre brazos en tareas de transferencia de objetos.
- Validación de pipelines de preprocesado visual: al requerir fotogramas enmascarados y con señal, es útil para probar que un sistema de percepción reproduce fielmente el preprocesado de entrenamiento antes de desplegar la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento reportado por el autor es la comparación entre acciones predichas y registradas en un episodio de demostración:

| Metrica | Valor |
|---|---|
| Plataforma de medida | NVIDIA Jetson AGX Thor |
| Tarea | `v1`, chunk (50, 16) |
| Error medio absoluto en brazos (50 pasos) | 0,0440 rad |
| Error medio absoluto en pinzas (50 pasos) | 0,0021 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.143 millones de parámetros en safetensors y un repositorio de 9,4 GB, la inferencia en precisión completa requiere del orden de 16 GB o más, aunque el autor no publica la cifra exacta.
- GPU recomendadas: NVIDIA H200 para entrenamiento (reportado por el autor); para inferencia se ha validado en NVIDIA Jetson AGX Thor.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de pesos y las tres cámaras de alta resolución sugieren que una GPU de consumo de gama alta podría ser insuficiente o muy justa.
- Opciones de despliegue: LeRobot (`lerobot[pi]==0.6.0`, con `transformers >=5.4,<5.6`), mediante el script `predict.py` incluido en el repositorio; no se documentan opciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles; el autor advierte que el comportamiento en robot real depende del bucle de servicio (temporización de chunks, chunking en tiempo real) y que el repositorio solo cubre la predicción.
- Requisito adicional: token de Hugging Face con acceso al tokenizador restringido `google/paligemma-3b-pt-224`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl2m-moving-pi05 | 4.143.404.816 | no disponible | Manipulación bimanual PL-2 M, tarea `v1` | Gemma | Hugging Face, 30 descargas |
| lerobot/pi05_base | no disponible en la información | no disponible | Política VLA general base para fine-tuning | Gemma | Hugging Face (modelo base) |
| pinklab-art/pl2m-moving-groot | no disponible en la información | no disponible | Misma tarea sobre el mismo dataset, arquitectura GR00T | no disponible | Hugging Face |

La comparación con `pl2m-moving-groot` es la más directa, ya que ambos se entrenan sobre el mismo dataset `pinklab-art/pl2m-moving-masked` y resuelven la misma tarea con arquitecturas distintas; sin embargo, no se dispone de métricas comparativas publicadas entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para un único robot, una única disposición de mesa y una única tarea; no es una política general y no se espera que generalize a otros objetos, mesas o robots.
- Los fotogramas de entrada deben pasar por el enmascarador de observación y llevar la señal de ranuras; con imágenes crudas el modelo actúa mal sin emitir ningún error.
- El orden de las articulaciones es brazo derecho primero; intercambiar los brazos no provoca error, sino que un brazo se mueve con el movimiento del otro.
- El comportamiento en robot real depende del bucle de servicio (temporización de chunks y chunking en tiempo real), que no está cubierto por el repositorio.
- Riesgo de alucinación y sesgos: no evaluado ni documentado en la información disponible; al ser una política de imitación, puede reproducir sesgos presentes en las demostraciones teleoperadas.
- Licencia Gemma: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, con las restricciones de uso comercial que estos imponen; `predict.py` es Apache-2.0, pero los pesos no.
- El tokenizador `google/paligemma-3b-pt-224` está restringido y requiere autenticación en Hugging Face.
- Soporte de idioma limitado a la instrucción `"v1"`; no hay capacidades multilingües ni de lenguaje general.
- Sin datos publicados de benchmarks estandar, latencia ni throughput, lo que dificulta la comparación objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pinklab-art/pl2m-moving-pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/pinklab-art/pl2m-moving-masked
- Modelo hermano con arquitectura GR00T: https://huggingface.co/pinklab-art/pl2m-moving-groot
- Código de entrenamiento: https://huggingface.co/pinklab-art/pl2m-training
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Tokenizador PaliGemma (restringido): https://huggingface.co/google/paligemma-3b-pt-224
