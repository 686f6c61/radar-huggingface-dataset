# ruslanmv/autoteach-widelands-world

## Resumen

`ruslanmv/autoteach-widelands-world` es un clasificador de imagenes basado en PyTorch que identifica el tipo de terreno de un mapa del juego de estrategia libre Widelands a partir de una captura de pantalla, devolviendo una de cuatro clases: summer, winter, desert o wasteland. Lo desarrolla el autor ruslanmv dentro del proyecto BOT-MMORPG-AI (modulo Premium AutoTeach), y esta etiquetado explicitamente como "developer test world": un entorno de prueba para validar la herramienta de autoentrenamiento, no un modelo recomendado para produccion.

El modelo resuelve un subproblema acotado de vision por computador aplicada a juegos: reconocer el bioma visual de un mapa sin etiquetado manual, aprovechando que el tipo de terreno se puede derivar del fichero del mapa abierto en el editor de Widelands. El repositorio ocupa 0.0 GB, no tiene descargas ni likes en el momento de la consulta y fue creado el 18 de diciembre de 2026.

Su relevancia es metodologica mas que de rendimiento: sirve como prueba de concepto reproducible de un pipeline de "autoetiquetado" para agentes de juego y como referencia para cualquiera que quiera clonar el flujo con un juego propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se especifica en la model card; tarea de clasificacion de imagenes con PyTorch) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo no es de texto; las etiquetas de salida son summer, winter, desert y wasteland) |
| Licencia | GPL-2.0-or-later |
| Formato de pesos | No disponible (libreria pytorch; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura concreta del clasificador: solo indica que se trata de un modelo de clasificacion de imagenes implementado con PyTorch y que la salida es una de las cuatro clases de terreno de Widelands. No se proporcionan numero de capas, dimension del embedding, resolucion de entrada ni hiperparametros de entrenamiento.

El sistema de datos si esta descrito: las imagenes se obtuvieron abriendo mapas en el editor del juego, y la etiqueta se extrajo directamente del fichero del mapa, de modo que no hubo etiquetado humano. Es un esquema de supervision automatica por construccion (weak supervision a partir de metadatos del propio juego), lo que elimina el coste de anotacion pero hereda la distribucion de mapas disponible. Se reportan 364 imagenes de evaluacion procedentes de mapas no vistos durante el entrenamiento. No se menciona el uso de RLHF, DPO ni tecnicas de ajuste alineadas con texto.

## Capacidades

- Clasificacion de imagenes en cuatro categorias de bioma: summer, winter, desert y wasteland.
- Inferencia sobre capturas de pantalla de Widelands, no sobre imagenes genericas.
- Generalizacion parcial a mapas no vistos: 197/364 aciertos (54 %) y macro-F1 de 0.48 frente a 0.17 de un clasificador aleatorio.
- Rendimiento desglosado por clase: winter F1 0.67, summer F1 0.61, desert F1 0.61, wasteland F1 0.06.
- No se documentan capacidades de texto, codigo, matematicas, tool calling, agentes, vision abierta ni multilingue.

## Casos de uso

- Validacion de pipelines de autoetiquetado: sirve para comprobar de punta a punta que BOT-MMORPG-AI captura capturas del juego, las asocia a etiquetas derivadas de ficheros del mapa y entrena un clasificador funcional.
- Prototipado de agentes de juego con vision: permite integrar un primer modulo de percepcion visual en un bot de Widelands que necesite saber en que bioma esta jugando antes de decidir estrategia.
- Analisis de mapas por lotes: dado un directorio de capturas de mapas en el editor, el modelo puede etiquetarlos en bloque y detectar automatizaciones de clasificacion de contenido comunitario.
- Prueba de regresion de herramientas de entrenamiento: al ser un "dev-test-world", el resultado (54 % de exactitud) funciona como metrica de referencia para comparar versiones de AutoTeach antes de escalar a otros juegos.
- Docencia y talleres: ejemplo completo y de bajo coste (sin anotacion humana) de un flujo de datos desde un motor de juego hasta un clasificador imagenes.
- Filtrado previo de contenido visual: descartar o agrupar capturas de Widelands por bioma antes de dedicar GPU a modelos mayores o a revision manual.
- Estudio de desbalance de clases: el contraste entre F1 0.67 en winter y 0.06 en wasteland lo convierte en un caso practico para analizar el impacto de las clases minoritarias en la supervision debil.

## Benchmarks y rendimiento

| Clase | F1 |
|---|---|
| Winter | 0.67 |
| Summer | 0.61 |
| Desert | 0.61 |
| Wasteland | 0.06 |
| Conjunto completo (macro-F1) | 0.48 |

| Metrica global | Resultado |
|---|---|
| Exactitud en mapas no vistos | 197 / 364 (54 %) |
| Baseline por azar | F1 0.17 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que la tarea no es de generacion de texto.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card no indica tamano de pesos ni resolucion de entrada, y el repo declara 0.0 GB.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; por el tipo de tarea (clasificacion de imagenes) seria esperable, pero no hay dato confirmado en la informacion proporcionada.
- Opciones de despliegue: libreria pytorch; la model card remite a la interfaz ModelHub -> Download models -> Test worlds y al boton Try it de BOT-MMORPG-AI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo de tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ruslanmv/autoteach-widelands-world | Clasificacion de imagenes (4 clases de bioma) | No disponible | No aplica | 54 % exactitud, macro-F1 0.48 | GPL-2.0-or-later | Hugging Face |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion proporcionada modelos alternativos de la misma categoria con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Rendimiento bajo en la clase wasteland (F1 0.06): el modelo practicamente no reconoce mapas de ese tipo, probablemente por escasez de ejemplos en el conjunto de entrenamiento.
- Exactitud global del 54 %: insuficiente para uso autonomo en produccion; es un modelo de primera iteracion.
- Clasificacion limitada a cuatro clases y a un unico juego: no es un clasificador general de imagenes.
- Dominio cerrado: se espera degradacion fuera de capturas de Widelands generadas desde el editor del juego.
- Etiquetado derivado de ficheros de mapa: cualquier discrepancia entre la etiqueta del fichero y lo que muestra la captura introduce ruido sistematico en el entrenamiento.
- Licencia GPL-2.0-or-later: el uso comercial es posible, pero impone obligaciones de copyleft compatibles con la GPL sobre obras derivadas; conviene revisar el impacto antes de integrarlo en productos propietarios.
- El propio autor lo marca como "developer test world" y advierte de que no es un modelo recomendado.
- No se documentan sesgos especificos, evaluaciones de robustez ni pruebas con resoluciones o composiciones distintas de las del editor.
- Widelands no se incluye en el repositorio; el usuario debe obtener el juego por su cuenta desde el sitio oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-widelands-world
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Video de evidencia: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-widelands-world.mp4
- Widelands (juego): https://www.widelands.org/
