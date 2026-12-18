# ruslanmv/autoteach-widelands-world

## Resumen

AutoTeach Widelands World es un modelo de clasificación de imágenes desarrollado por el usuario ruslanmv, entrenado para identificar el tipo de terreno (summer, winter, desert o wasteland) de un mapa del juego de estrategia libre Widelands a partir de una captura de pantalla. El modelo forma parte del proyecto BOT-MMORPG-AI y se distribuye como un "mundo de prueba para desarrolladores" (dev-test-world), no como un modelo recomendado para producción. El etiquetado de los datos se realizó de forma automática a partir del fichero del mapa, sin intervención humana, lo que elimina el sesgo de anotación manual.

El modelo alcanza un 54 % de acierto (197 de 364 imágenes) en mapas no vistos durante el entrenamiento, con un macro-F1 de 0,48 frente al 0,17 de una estrategia de adivinanza aleatoria. Es relevante como ejemplo de entrenamiento auto-supervisado en dominios de juego y como componente de un pipeline de agentes para juegos de estrategia, aunque sus métricas son modestas y su utilidad práctica está limitada a experimentación. La información sobre arquitectura, número de parámetros y longitud de contexto no está disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como pytorch, pipeline image-classification) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de clasificación de imágenes, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica; entrada visual) |
| Licencia | GPL-2.0 |
| Formato de pesos | No disponible (repo de 0.0 GB en Hugging Face; librería pytorch) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura concreta (backbone, capas, tamaño de entrada) ni el número de parámetros. El modelo se entrenó con la herramienta Premium AutoTeach del proyecto BOT-MMORPG-AI. Los datos de entrenamiento se generaron abriendo mapas de Widelands en el editor del juego y extrayendo la etiqueta de tipo de terreno directamente del fichero del mapa, lo que produce un conjunto de datos etiquetado automáticamente y sin anotación humana. No se especifica el número de imágenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas como aumento de datos o ajuste fino.

La innovación técnica destacable es el flujo AutoTeach: el propio juego actúa como fuente de verdad para las etiquetas, lo que permite generar datasets de clasificación visual sin coste de etiquetado manual. El modelo se evaluó sobre 364 imágenes de mapas no vistos, con los resultados de F1 por clase que se detallan en la sección de benchmarks.

## Capacidades

- Clasificación de imágenes de capturas de pantalla de Widelands en cuatro clases: summer, winter, desert y wasteland.
- Predicción de una única etiqueta de tipo de terreno por imagen.
- Integración con el ecosistema BOT-MMORPG-AI mediante la sección ModelHub → Download models → Test worlds.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni visión más allá de la clasificación de imágenes.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Clasificación automática de mapas en un pipeline de agente para Widelands: el modelo permite al agente identificar el tipo de terreno de un mapa antes de decidir la estrategia de exploración o construcción, integrándose en el bucle de percepción del bot.
- Generación de datasets etiquetados para juegos de estrategia: sirve como referencia para replicar el flujo AutoTeach en otros juegos, usando el fichero del mapa como fuente de etiquetas y evitando anotación manual.
- Validación de pipelines de visión en entornos de desarrollo: al ser un dev-test-world, permite comprobar que la integración de un modelo de clasificación de imágenes con BOT-MMORPG-AI funciona de extremo a extremo antes de entrenar modelos definitivos.
- Investigación sobre aprendizaje auto-supervisado en dominios de juego: el modelo documenta una línea base con métricas honestas (54 % de acierto, macro-F1 0,48) para comparar frente a enfoques futuros con más datos o arquitecturas mayores.
- Filtrado previo de capturas en un bot de MMORPG: el modelo puede descartar o etiquetar capturas según el tipo de terreno antes de pasarlas a un módulo de decisión más costoso, reduciendo el cómputo en la fase de percepción.
- Detección de mapas de wasteland en herramientas de análisis de mapas: aunque el F1 de wasteland es muy bajo (0,06), el modelo puede usarse como punto de partida para identificar qué mapas requieren revisión manual o más datos de entrenamiento.

## Benchmarks y rendimiento

Resultados sobre 364 imágenes de mapas no vistos durante el entrenamiento:

| Clase | F1 |
|---|---|
| Winter | 0.67 |
| Summer | 0.61 |
| Desert | 0.61 |
| Wasteland | 0.06 |
| Global | 197 / 364 aciertos (54 %), macro-F1 0.48 |
| Línea base (adivinanza) | macro-F1 0.17 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del modelo ni el formato de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el repositorio ocupa 0.0 GB en Hugging Face, lo que sugiere que los pesos no están subidos o son de tamaño despreciable, por lo que no se puede estimar.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el modelo se integra mediante la aplicación BOT-MMORPG-AI (sección ModelHub → Download models → Test worlds).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos comparables de clasificación de terrenos en juegos de estrategia ni se han encontrado alternativas en la información proporcionada.

## Limitaciones y advertencias

- El propio autor lo describe como un "developer test world" y no como un modelo recomendado para uso en producción.
- El rendimiento en la clase wasteland es muy bajo (F1 de 0,06), por lo que el modelo prácticamente no reconoce mapas de ese tipo; se necesitan más datos de wasteland para mejorarlo.
- El acierto global es del 54 %, insuficiente para aplicaciones que requieran alta fiabilidad.
- No se documentan sesgos conocidos, pero el dataset se generó automáticamente desde mapas del editor, lo que puede introducir un sesgo hacia los tipos de mapa más representados en el conjunto de entrenamiento.
- No se documenta riesgo de alucinación en el sentido de generación de texto, pero sí riesgo de clasificación errónea en imágenes ambiguas o con terrenos mixtos.
- La licencia GPL-2.0 implica obligaciones de copyleft para obras derivadas; debe revisarse su compatibilidad con el uso comercial previsto.
- El repositorio de Hugging Face ocupa 0.0 GB, por lo que los pesos pueden no estar disponibles directamente en la plataforma y requerir la descarga a través de BOT-MMORPG-AI.
- No se documentan limitaciones de idioma ni de contexto porque el modelo no procesa texto.
- El juego Widelands no se incluye en el repositorio y debe obtenerse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-widelands-world
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio oficial de Widelands: https://www.widelands.org/
- Vídeo de evidencia (evidence.mp4): referenciado en la model card, sin URL directa disponible.
