# ruslanmv/autoteach-gfootball-ball

## Resumen

`ruslanmv/autoteach-gfootball-ball` es un clasificador de imagen desarrollado por el usuario ruslanmv dentro del proyecto BOT-MMORPG-AI, orientado al juego de fútbol 3D Google Research Football. El modelo recibe una captura del partido y determina en qué tercio del campo está el balón desde la perspectiva del equipo propio, devolviendo una de tres etiquetas: `defence`, `midfield` o `attack`.

El modelo se ha entrenado con la herramienta AutoTeach (edición Premium) del propio proyecto BOT-MMORPG-AI, generando las etiquetas automáticamente a partir de la posición real del balón en el motor del juego, sin anotación humana. Se publica como un repositorio de PyTorch con licencia Apache-2.0 y pipeline `image-classification`, pero el repositorio ocupa 0.0 GB, no registra descargas ni "likes" y no incluye información sobre arquitectura, tamaño ni contexto en la información disponible.

Su relevancia es acotada: sirve como pieza de percepción para agentes/bots que juegan a Google Research Football o para investigar entrenamiento de clasificadores de imagen con etiquetas generadas desde el simulador (aprendizaje autoetiquetado). Los resultados publicados en la model card son modestos pero verificables: 744 aciertos de 863 (86 %) y macro-F1 de 0.86 sobre tres partidos no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se indica `pytorch` como librería, pero no se especifica la red) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las salidas son etiquetas en inglés: `defence`, `midfield`, `attack`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (repositorio PyTorch, pero no se especifica safetensors, `.pt`, etc.) |

## Arquitectura y entrenamiento

No se ha publicado detalle de la arquitectura en la model card: solo se indica `library_name: pytorch` y `pipeline_tag: image-classification`. No hay información sobre número de parámetros, familia de red (CNN, ViT, híbrida) ni tamaño de entrada de imagen.

El entrenamiento se realizado con la herramienta AutoTeach (edición Premium) de BOT-MMORPG-AI. Las etiquetas proceden del propio simulador de Google Research Football, que conoce la posición real del balón en cada fotograma; de esa posición se deriva el tercio de campo (`defence`, `midfield`, `attack`) desde el punto de vista del equipo controlado. No se especifica número de pasos, tamaño del dataset, uso de augmentation ni técnicas de regularización.

## Capacidades

- Clasificación de imagen de capturas de Google Research Football en tres clases de tercio de campo: `defence`, `midfield`, `attack`.
- Percepción para agentes/bots que juegan al título, integrable en un bucle de decisión (saber dónde está el balón para elegir acción).
- Aprendizaje autoetiquetado: las etiquetas se obtienen del motor del juego, sin etiquetado manual, lo que facilita regenerate datos.
- Sin capacidades de texto, tool calling, agentes multi-paso, visión general fuera del dominio del fútbol, ni audio.
- Capacidades multilingües no disponibles (la salida son etiquetas en inglés).

## Casos de uso

- Bot de fútbol en Google Research Football: usar el clasificador sobre cada captura del partido para decidir si el equipo debe defender, mantener posesión o atacar, dentro de un agente de control.
- Dataset de percepción para entrenar una red de política: combinar la etiqueta del tercio de campo con recompensas del entorno para aprender políticas de alto nivel.
- Investigación de autoetiquetado: usar AutoTeach para generar etiquetas desde el motor del juego y medir la calidad del clasificador con F1 por clase (aquí 0.88 en medio, 0.85 en defensa, 0.84 en ataque).
- Validación de pipelines de visión en entornos 3D: probar cómo el seguimiento de cámara y el minimapa afectan a la clasificación de tercios de campo.
- Análisis post-partido: clasificar secuencias de capturas para reconstruir la distribución temporal de posesión por tercios.
- Prototipado rápido de agentes con BOT-MMORPG-AI: descargar el modelo desde ModelHub y probarlo sobre capturas propias mediante la opción "Try it".
- Benchmark de referencia para modelos similares que clasifiquen posición de balón en fútbol simulado.

## Benchmarks y rendimiento

Datos publicados en la model card sobre tres partidos nuevos no vistos durante el entrenamiento:

| Clase | F1 |
|---|---|
| Midfield | 0.88 |
| Defence | 0.85 |
| Attack | 0.84 |
| Global | 744/863 aciertos (86 %), macro-F1 0.86 |
| Baseline aleatorio | 0.19 |

Nota del autor: la mayoría de errores se concentran en las fronteras entre dos tercios, porque la cámara sigue al balón y las pistas utilizadas son sobre todo el minimapa y las líneas del campo.

No hay más benchmarks publicados (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada: no disponible (no se informa ni tamaño del modelo ni pesos).
- GPU recomendadas: no disponible.
- Inferencia en GPU de consumo: no confirmado; probablemente sí dada la naturaleza de clasificador de imagen, pero no hay datos en la información disponible.
- Opciones de despliegue: no se indican exportaciones a GGUF, ONNX ni motores como vLLM, TGI, llama.cpp u Ollama; el uso descrito es a través de BOT-MMORPG-AI (ModelHub → Download models → Try it) y con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables en Hugging Face con la misma tarea (clasificación de tercio de campo en Google Research Football). Comparativa no disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruslanmv/autoteach-gfootball-ball | No disponible | No aplica | 86 % acierto; macro-F1 0.86 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los errores se concentran en las fronteras entre tercios; la decisión depende fuertemente del minimapa y de las líneas del campo.
- Es un modelo muy específico de dominio: no debe esperarse buen rendimiento fuera de capturas de Google Research Football.
- No se especifica ni arquitectura ni tamaño: difícilmente auditable y complicado de reproducir.
- El repositorio ocupa 0.0 GB y registra 0 descargas y 0 likes en la fecha de consulta; disponibilidad y soporte comunitario limitados.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución y aviso de cambios; conviene revisar el cumplimiento de las condiciones del juego (Google Research Football es Apache-2.0, pero no se incluye en este repo).
- No se han publicado datos sobre sesgos, idioma o riesgos de alucinación; al ser un clasificador de imagen, el riesgo relevante es de mala clasificación, no de alucinación textual.
- La model card incluye etiquetas think, lo que sugiere que el proyecto BOT-MMORPG-AI puede formular peticiones en formato conversacional, sin que esto afecte a la naturaleza de clasificador de imagen del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-gfootball-ball
- Google Research Football: https://github.com/google-research/football
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Vídeo de evidencia (referenciado en la model card): evidence.mp4
- Imagen de ejemplo (referenciada en la model card): example.jpg
