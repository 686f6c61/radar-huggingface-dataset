# ruslanmv/autoteach-metadrive-traffic

## Resumen

AutoTeach · MetaDrive traffic es un clasificador de imágenes binario desarrollado por el usuario ruslanmv dentro del ecosistema del proyecto BOT-MMORPG-AI. El modelo recibe la vista frontal de la cámara de un vehículo en el simulador de conducción MetaDrive y predice si hay un coche cercano delante (`car_close`, a menos de 12 m en el mismo carril o el contiguo) o si la vía está despejada (`road_clear`, sin nada en 40 m).

Se trata de un modelo pequeño basado en MobileNetV3 que trabaja con entradas RGB de 160×90 píxeles y dos clases de salida. No es un modelo de lenguaje ni un sistema de conducción autónoma: es una herramienta de investigación y aprendizaje orientada a demostrar el flujo de entrenamiento supervisado "AutoTeach" del proyecto BOT-MMORPG-AI, que genera etiquetas a partir del estado interno del simulador.

Su relevancia es limitada y acotada al ámbito educativo y de prototipado en MetaDrive; no está pensado para conducción real ni para producción. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0.0 GB, lo que sugiere que los pesos podrían no estar publicados o ser de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (clasificación de imágenes, CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True`), hash SHA-256 verificado |
| Entrada | RGB 160×90 píxeles |
| Clases de salida | 2 (`car_close`, `road_clear`) |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo es una CNN MobileNetV3 adaptada por BOT-MMORPG-AI para clasificación binaria sobre imágenes de 160×90 píxeles y 3 canales RGB. La entrada se deriva de las capturas de la cámara montada en el coche de MetaDrive 0.4.3, que originalmente tienen 320×180 píxeles y se reescalan al tamaño de entrada del modelo.

El conjunto de entrenamiento consta de 417 imágenes capturadas en MetaDrive 0.4.3 conduciendo con el conductor basado en reglas del propio simulador. Las etiquetas se generan automáticamente a partir de las posiciones de los vehículos que reporta el simulador: `car_close` si el coche más cercano está a menos de 12 m en el mismo carril o el contiguo, `road_clear` si no hay nada en 40 m. Las imágenes con el coche más cercano entre 12 m y 40 m se descartaron deliberadamente porque a esas distancias la señal visual es ambigua (19 m y 21 m se ven igual). No se documenta el uso de RLHF, DPO ni técnicas de alineación; es entrenamiento supervisado puro con etiquetas derivadas del simulador.

El proceso de entrenamiento incluyó una fase de "AutoTeach gate" que el primer intento no superó porque el modelo colapsaba a la clase mayoritaria (`car_close`); se reequilibraron las imágenes y se reentrenó. El manifiesto `student_manifest.json` documenta clases, preprocesado, puntuaciones y el SHA-256 de los pesos.

## Capacidades

- Clasificación binaria de imágenes de la cámara frontal de un coche en MetaDrive: `car_close` frente a `road_clear`.
- Detección de proximidad de vehículos a menos de 12 m en el mismo carril o el contiguo.
- Funciona con la vista de la cámara montada en el coche; no está entrenado para la cámara de persecución en tercera persona.
- Carga segura de pesos mediante `torch.load(weights_only=True)` con verificación de hash SHA-256.
- Integración con la CLI de BOT-MMORPG-AI (`bot_mmorpg.plugins.ai_training.cli predict`).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingües.

## Casos de uso

- Demostración educativa de entrenamiento supervisado con etiquetas auto-generadas: el modelo sirve para mostrar cómo BOT-MMORPG-AI genera etiquetas a partir del estado del simulador y entrena un clasificador sin anotación manual.
- Prototipado de asistentes de aviso de colisión en MetaDrive: se puede integrar en un bucle de simulación que consulte la predicción por fotograma y emita una alerta cuando la clase sea `car_close`.
- Prueba de concepto de pipelines de visión para agentes en simuladores: sirve como bloque de percepción mínimo dentro de un agente más complejo que combine la predicción con reglas de control.
- Validación de la CLI y el manifiesto de BOT-MMORPG-AI: útil para verificar el flujo `predict --bundle` y el formato de `student_manifest.json` antes de escalar a otros modelos.
- Investigación sobre ambigüedad visual en distancias medias: el descarte de imágenes entre 12 m y 40 m documenta un caso concreto de diseño de dataset para evitar etiquetas inconsistentes.
- Docencia en cursos de IA para videojuegos: ejemplo compacto de clasificación de imágenes con MobileNetV3 y dataset pequeño (417 imágenes) que cabe en un portátil.
- No es adecuado para conducción real, ni para sistemas ADAS, ni para producción en vehículos.

## Benchmarks y rendimiento

| Test | Aciertos | Notas |
|---|---|---|
| Imágenes no vistas (held-out, dos conducciones) | 76 / 80 (95 %) | Conjunto de test pequeño |
| Baseline "clase mayoritaria" | 42 / 80 | Referencia trivial |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es un modelo de lenguaje. El autor advierte que el test es pequeño (dos conducciones reservadas) y que el primer intento falló el "AutoTeach gate" por colapso a la clase mayoritaria.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; MobileNetV3 con entrada 160×90 cabe holgadamente en cualquier GPU consumer (menos de 1 GB en FP32, previsiblemente).
- GPU recomendadas: cualquier GPU con soporte CUDA; también funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo y la CLI de BOT-MMORPG-AI (`python -m bot_mmorpg.plugins.ai_training.cli predict`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoTeach · MetaDrive traffic (ruslanmv) | Clasificación binaria de proximidad de coche en MetaDrive | no disponible (MobileNetV3) | 160×90 RGB | Apache-2.0 | Hugging Face, 0 descargas |
| MobileNetV3 (Google, original) | Clasificación ImageNet (1000 clases) | ~1.5M–5.4M según variante | 224×224 RGB | Apache-2.0 | TF/PyTorch, ampliamente disponible |
| Otros clasificadores de percepción en MetaDrive | Detección de obstáculos / carril | no disponible | variable | variable | no disponible en la información |

No se dispone de información sobre otros modelos comparables específicos para esta tarea exacta (clasificación de proximidad de vehículos en MetaDrive) en la documentación consultada.

## Limitaciones y advertencias

- El conjunto de test es muy pequeño (dos conducciones reservadas, 80 imágenes); la precisión del 95 % no es estadísticamente robusta.
- El primer entrenamiento colapsó a la clase mayoritaria; el modelo final depende de un reequilibrado manual del dataset.
- Solo funciona con la vista de la cámara montada en el coche; la cámara de persecución en tercera persona produce predicciones no fiables.
- El modelo ignora deliberadamente el rango 12–40 m, por lo que no distingue situaciones intermedias de proximidad.
- Entrenado únicamente con el conductor basado en reglas de MetaDrive 0.4.3; puede generalizar mal a otros estilos de conducción o versiones del simulador.
- No es apto para conducción real ni para sistemas de seguridad en vehículos; el propio autor lo restringe a investigación y aprendizaje en MetaDrive.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo de visión entrenado en un simulador sintético, no refleja condiciones del mundo real (iluminación, clima, tráfico real).
- Licencia Apache-2.0 permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB; conviene verificar que los pesos estén efectivamente publicados antes de intentar cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-metadrive-traffic
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- MetaDrive (repositorio oficial): https://github.com/metadriverse/metadrive
- Python 3.11: https://www.python.org/downloads/
