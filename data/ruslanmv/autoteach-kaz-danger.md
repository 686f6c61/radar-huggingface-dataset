# ruslanmv/autoteach-kaz-danger

## Resumen

AutoTeach · Knights Archers Zombies: danger or safe? es un clasificador de imágenes binario desarrollado por ruslanmv dentro del proyecto BOT-MMORPG-AI. Su tarea es determinar, a partir de una captura completa del campo de juego de *Knights Archers Zombies* (entorno de PettingZoo), si algún zombi se encuentra cerca de la línea de defensores situada en la parte inferior de la pantalla (`danger`) o no (`safe`).

El modelo emplea una MobileNetV3 con entrada RGB de 320×180 píxeles y dos clases de salida. Se trata de un "developer test world": un banco de pruebas para ajustar y validar el pipeline de entrenamiento de BOT-MMORPG-AI, no un agente de juego completo. Su relevancia radica en que demuestra el flujo de la factoría de modelos del proyecto (`factory.py make kaz`) y sirve como referencia reproducible para clasificación de estado en juegos 2D.

El entrenamiento se realizó sobre datos generados con el entorno `knights_archers_zombies_v11` de PettingZoo, con héroes actuando de forma aleatoria y etiquetas derivadas de la propia lista de zombis del juego. El modelo reporta 1674/1687 aciertos (99 %) en partidas nuevas con otra semilla, frente a 1040/1687 (62 %) de un clasificador trivial que siempre predice "safe".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (red neuronal convolucional para clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 320×180 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (carga con `torch.load(weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo es una MobileNetV3 configurada para clasificación binaria de imágenes. La entrada es una captura RGB de 320×180 píxeles del campo completo de *Knights Archers Zombies* y la salida son dos clases (`danger` / `safe`). No se especifica en la información disponible el número de parámetros, la variante exacta de MobileNetV3 (small o large) ni la resolución de entrenamiento más allá de la entrada indicada.

Los datos provienen del entorno `knights_archers_zombies_v11` de PettingZoo (2 arqueros, 2 caballeros y hasta 10 zombis), con los héroes actuando de forma aleatoria. Las etiquetas se obtuvieron de la lista interna de zombis del propio juego, tomando el zombi más cercano a la línea de defensa; las imágenes intermedias (ambiguas) se descartaron del conjunto. El modelo se generó mediante la factoría de BOT-MMORPG-AI (`factory.py make kaz`). No se indica en la información disponible si hubo aumento de datos, número de épocas, función de pérdida o técnicas de regularización.

## Capacidades

- Clasificación binaria de estado de juego (`danger` / `safe`) a partir de una captura completa del campo.
- Detección implícita de proximidad de zombis a la línea de defensores inferior.
- Procesamiento de imágenes RGB de 320×180 píxeles.
- Carga segura de pesos con `torch.load(weights_only=True)` y verificación de hash.
- Integración con el ecosistema PettingZoo (entorno `knights_archers_zombies_v11`).
- No soporta texto, tool calling, agentes multi-paso, visión general fuera del dominio del juego ni capacidades multilingües.

## Casos de uso

- **Validación de pipelines de entrenamiento**: sirve como caso de prueba reproducible para verificar que la factoría de modelos de BOT-MMORPG-AI (`factory.py make kaz`) produce artefactos correctos y con métricas esperadas antes de entrenar agentes más complejos.
- **Clasificación de estado en juegos 2D de estrategia**: el modelo puede integrarse como módulo de percepción en un bot de *Knights Archers Zombies* para decidir si es necesario reforzar la defensa o mantener la posición actual.
- **Generación de etiquetas automáticas para datos de juego**: al clasificar capturas en `danger`/`safe`, puede usarse para preetiquetar grandes volúmenes de grabaciones y acelerar la anotación de datasets de entrenamiento para políticas de juego.
- **Investigación en game AI basada en visión**: permite estudiar cómo de bien una CNN ligera (MobileNetV3) resuelve una tarea de percepción de estado en un entorno de PettingZoo sin necesidad de acceso al estado interno del juego.
- **Benchmark de robustez a cambios de semilla**: el modelo reporta métricas en partidas nuevas con otra semilla (1674/1687), por lo que es útil como referencia para medir la generalización de clasificadores de estado en entornos procedimentales.
- **Prototipado rápido de bots de MMORPG**: dentro del proyecto BOT-MMORPG-AI, este clasificador actúa como bloque de percepción para prototipar agentes que reaccionan a amenazas antes de incorporar modelos de visión más pesados o políticas de aprendizaje por refuerzo.
- **Demostración educativa de entrenamiento supervisado con datos sintéticos**: el flujo completo (generación de datos con PettingZoo, etiquetado desde la lista de zombis, entrenamiento de MobileNetV3 y evaluación en semillas nuevas) es un ejemplo didáctico de pipeline de visión para juegos.

## Benchmarks y rendimiento

| Test | Aciertos |
|---|---|
| Imágenes reservadas de las partidas de entrenamiento | 810 / 810 (100 %) |
| Partidas nuevas, grabadas después con otra semilla | 1674 / 1687 (99 %) |
| Clasificador trivial "siempre safe" | 1040 / 1687 (62 %) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, métricas de precisión/recall por clase, latencia o comparación con otras arquitecturas) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; por tratarse de una MobileNetV3 con entrada 320×180 y dos clases, el requisito es muy bajo (del orden de cientos de MB), aunque no se confirma en la información proporcionada.
- **GPU recomendadas**: no se especifican. Por el tamaño de la arquitectura, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente; también es viable en CPU.
- **¿Cabe en consumer GPU?**: sí, previsiblemente en cualquier GPU consumer actual e incluso en CPU, aunque el dato no está confirmado en la información disponible.
- **Opciones de despliegue**: PyTorch nativo (`torch.load(weights_only=True)`). No se mencionan exportaciones a ONNX, TorchScript, vLLM, llama.cpp, Ollama ni TGI (estas dos últimas no aplican a un modelo de visión).
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma categoría (clasificadores de estado para *Knights Archers Zombies* o tareas equivalentes de percepción en juegos PettingZoo). Como referencia arquitectónica, MobileNetV3 es una CNN ligera ampliamente usada en clasificación de imágenes, pero no se dispone de métricas de otros modelos en esta tarea concreta para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto/entrada | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruslanmv/autoteach-kaz-danger | no disponible | Imagen 320×180 RGB | 1674/1687 (99 %) en semilla nueva | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Modelo de test para desarrolladores**: el propio autor indica que es un "developer test world" pensado para ajustar el entrenamiento de BOT-MMORPG-AI, no para jugar ni para uso en producción.
- **Dominio muy restringido**: solo clasifica capturas de *Knights Archers Zombies* en dos clases (`danger`/`safe`); no generaliza a otros juegos ni a otras tareas de visión.
- **Dependencia del etiquetado del juego**: las etiquetas provienen de la lista interna de zombis del entorno; cambios en la versión del juego o en la representación visual pueden degradar el rendimiento.
- **Datos de entrenamiento con héroes aleatorios**: las partidas se generaron con acciones aleatorias, por lo que la distribución de estados puede no cubrir situaciones propias de un agente entrenado.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes ambiguas o fuera de distribución; el autor excluyó las imágenes intermedias del entrenamiento, lo que puede dejar zonas grises mal cubiertas.
- **Sin métricas por clase**: no se reportan precisión/recall separados para `danger` y `safe`, lo que dificulta evaluar el comportamiento en la clase minoritaria.
- **Licencia MIT**: permite uso comercial y modificación, pero el juego *Knights Archers Zombies* pertenece a PettingZoo (Farama Foundation, MIT) y no se incluyen archivos del juego en el repositorio.
- **Cero descargas y cero likes**: el modelo no tiene adopción registrada en Hugging Face en el momento de la ficha, por lo que no hay evidencia externa de uso en producción.
- **Tamaño del repo 0.0 GB**: el repositorio aparece vacío o con pesos muy pequeños según la metadata; conviene verificar que los pesos estén realmente disponibles antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-kaz-danger
- Vídeo de demostración: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-kaz-danger.mp4
- Entorno PettingZoo Knights Archers Zombies: https://pettingzoo.farama.org/environments/butterfly/knights_archers_zombies/
- Documentación de PettingZoo Butterfly: https://pettingzoo.farama.org/environments/butterfly/
