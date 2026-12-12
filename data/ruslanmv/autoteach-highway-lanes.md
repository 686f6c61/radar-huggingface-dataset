# ruslanmv/autoteach-highway-lanes

## Resumen

`autoteach-highway-lanes` es un clasificador de imágenes entrenado para identificar en qué de los cuatro carriles de la carretera se encuentra el vehículo del jugador en el entorno de simulación `highway-env`. Lo desarrolla ruslanmv como demostración del pipeline de entrenamiento automático "Premium AutoTeach" integrado en su proyecto BOT-MMORPG-AI, una herramienta orientada a la creación de bots para videojuegos. El modelo resuelve una tarea acotada: dada una captura cenital (top-down) del simulador, devuelve una etiqueta entre `lane_1` (superior) y `lane_4` (inferior).

Se trata de un modelo de visión muy ligero basado en MobileNetV3, con entrada RGB de 320×80 píxeles y una cabeza de clasificación de 4 clases. No es un modelo de lenguaje ni un agente de conducción autónoma: es un componente perceptivo que podría alimentar un bucle de control externo. Su relevancia es fundamentalmente metodológica, ya que demuestra que el pipeline de AutoTeach es reutilizable en un tercer juego distinto de los originales.

El autor reconoce explícitamente que la tarea es sencilla (los carriles son líneas claras y bien definidas en la vista cenital), por lo que los resultados deben interpretarse como validación del pipeline y no como un avance en percepción para conducción. El repositorio ocupa 0,0 GB, no registra descargas ni likes, y se publicó con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (red neuronal convolucional para clasificación de imágenes) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible (pesos PyTorch, sin variantes GGUF/ONNX documentadas) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True`, hash verificado) |
| Entrada | imagen RGB 320×80 píxeles |
| Clases de salida | 4 (`lane_1`, `lane_2`, `lane_3`, `lane_4`) |
| Pipeline declarado | image-classification |
| Librería | PyTorch |

## Arquitectura y entrenamiento

El modelo emplea una MobileNetV3, una CNN compacta diseñada originalmente para clasificación de imágenes eficiente en dispositivos con recursos limitados. La entrada se redimensiona a 320×80 píxeles en RGB, una relación de aspecto panorámica coherente con la vista cenital de `highway-env`, y la salida es una distribución sobre 4 clases correspondientes a los carriles.

El conjunto de entrenamiento consta de 800 imágenes cenitales extraídas de `highway-env` 1.12, con una configuración de 4 carriles y 30 coches, generadas por un conductor que cambia de carril de forma aleatoria. Las etiquetas provienen directamente del simulador (el número de carril real del vehículo), lo que garantiza supervisión exacta sin anotación manual. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador de visión. Tampoco se especifican el número de épocas, la función de pérdida, el optimizador ni si se aplicó aumento de datos; esos datos figuran como no disponibles en la información proporcionada. El autor indica que los pesos se cargan de forma segura mediante `torch.load(weights_only=True)` y con verificación de hash.

## Capacidades

- Clasificación de carril: identifica el carril ocupado por el vehículo del jugador entre cuatro posibles a partir de una captura cenital.
- Percepción visual de baja latencia: aproximadamente 5 ms por imagen en CPU, según el autor.
- Integración con el pipeline AutoTeach: se invoca mediante la CLI de BOT-MMORPG-AI (`predict --bundle autoteach-highway-lanes`).
- Entrada de imagen RGB con resolución fija 320×80.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente por sí mismo (solo percepción).
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la clasificación de imágenes.

## Casos de uso

- Investigación en `highway-env`: servir como bloque perceptivo para experimentos de aprendizaje por refuerzo o imitación, donde el agente necesita conocer su carril actual antes de decidir un cambio.
- Prototipado de bots de conducción: combinado con un controlador externo, el modelo puede alimentar una política que decida cuándo cambiar de carril en función de la posición actual.
- Validación de pipelines de entrenamiento automático: usar el modelo como prueba de que AutoTeach genera clasificadores funcionales en nuevos entornos, comparando su precisión con la línea base de "adivinar siempre el carril más frecuente".
- Docencia y tutoriales: ejemplo didáctico de clasificación de imágenes con supervisión automática desde un simulador, útil para explicar el flujo datos-etiquetas-modelo.
- Pruebas de integración de BOT-MMORPG-AI: verificar el correcto funcionamiento de la CLI de predicción y de la carga segura de pesos en un entorno controlado.
- Generación de datasets sintéticos etiquetados: el mismo esquema (capturas del simulador + etiquetas del propio simulador) puede replicarse para otras tareas de percepción dentro de `highway-env`.

## Benchmarks y rendimiento

| Prueba | Aciertos |
|---|---|
| Imágenes reservadas de las partidas de entrenamiento | 150 / 150 |
| Partidas nuevas, grabadas después con otras semillas | 300 / 300 |
| Línea base (adivinar siempre el carril más común) | 107 / 300 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet, etc.) en la información disponible. Las cifras anteriores son las reportadas por el autor en la model card y corresponden a la tarea específica de clasificación de carril.

## Requisitos de hardware

- VRAM estimada: muy baja; una MobileNetV3 con entrada 320×80 y 4 clases cabe holgadamente en cualquier GPU consumer (menos de 1 GB en la práctica, aunque el dato exacto no está disponible).
- GPU recomendadas: no es necesario GPU; el autor reporta unos 5 ms por imagen en CPU. Cualquier GPU moderna (RTX 3060 o superior) aceleraría aún más la inferencia, pero no es un requisito.
- Cabe en GPU consumer: sí, en cualquier modelo actual e incluso en hardware integrado.
- Opciones de despliegue: PyTorch nativo y la CLI de BOT-MMORPG-AI (`python -m bot_mmorpg.plugins.ai_training.cli predict`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de imágenes de este tamaño.
- Latencia y throughput: aproximadamente 5 ms por imagen en CPU según el autor; el throughput exacto en GPU no está disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autoteach-highway-lanes | Clasificación de carril en highway-env | MobileNetV3 | 320×80 RGB | MIT | Hugging Face |
| MobileNetV3 (ImageNet) | Clasificación de imágenes general | MobileNetV3 | 224×224 RGB | Apache 2.0 / BSD según variante | torchvision, Hugging Face |
| ResNet-18 | Clasificación de imágenes general | CNN residual | 224×224 RGB | BSD-3 | torchvision |
| Políticas RL específicas de highway-env | Control de conducción | Varía (DQN, PPO) | Estado del simulador | MIT (entorno) | Repositorios de investigación |

La comparación directa con clasificadores genéricos no es del todo significativa, ya que este modelo está especializado en una tarea concreta y no se han publicado métricas en benchmarks estándar. No se dispone de datos de rendimiento comparativo con alternativas especializadas en la misma tarea.

## Limitaciones y advertencias

- Tarea trivial por diseño: el propio autor advierte que la clasificación de carriles es sencilla y que los resultados validan el pipeline, no la robustez del modelo.
- Dominio muy restringido: solo funciona con capturas cenitales de `highway-env` 1.12 con la configuración descrita (4 carriles, 30 coches); no generaliza a otros simuladores, resoluciones o vistas.
- Sin datos sobre sesgos: no se documenta ningún análisis de sesgo, aunque al tratarse de imágenes sintéticas el riesgo es menor que en datos reales.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir clasificaciones erróneas fuera de distribución.
- Idiomas: no aplica; el modelo no procesa texto.
- Licencia: MIT, permisiva para uso comercial, pero el autor restringe el uso previsto a investigación y aprendizaje en `highway-env`.
- Sin mantenimiento aparente: 0 descargas, 0 likes y repositorio de 0,0 GB; no hay evidencia de soporte continuo.
- No incluye archivos del juego; requiere instalar `highway-env` y BOT-MMORPG-AI por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-highway-lanes
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Repositorio oficial de highway-env: https://github.com/Farama-Foundation/HighwayEnv
