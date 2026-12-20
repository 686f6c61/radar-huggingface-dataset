# ruslanmv/autoteach-gfootball-ball

## Resumen

`ruslanmv/autoteach-gfootball-ball` es un clasificador de imagenes basado en PyTorch que determina en que tercio del campo se encuentra el balon (defensa, centro del campo o ataque) a partir de una captura de pantalla del videojuego Google Research Football. Lo desarrolla el usuario de Hugging Face ruslanmv dentro del proyecto BOT-MMORPG-AI, y se presenta explicitamente como un "mundo de prueba para desarrolladores" (developer test world), no como un modelo recomendado para produccion.

El modelo resuelve una tarea concreta de percepcion visual para agentes de juego: dada una imagen del partido, devuelve una de tres etiquetas (`defence`, `midfield`, `attack`) desde la perspectiva del equipo propio. Su relevancia es metodologica: sirve como banco de pruebas para validar el pipeline de entrenamiento automatico Premium AutoTeach de BOT-MMORPG-AI, en el que las etiquetas se generan directamente desde el estado interno del juego (la posicion real del balon) sin anotacion humana.

El repositorio ocupa 0.0 GB y no contiene informacion sobre arquitectura, numero de parametros ni longitud de contexto, por lo que los datos tecnicos disponibles son muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imagenes; framework PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria declarada: PyTorch) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura concreta del modelo (backbone, numero de capas, resolucion de entrada). La model card solo indica que se trata de un clasificador de imagenes en PyTorch con pipeline `image-classification` y tres clases de salida.

El entrenamiento se realizo con el sistema Premium AutoTeach de BOT-MMORPG-AI. Las etiquetas provienen del propio juego: la posicion real del balon en el campo determina el tercio (defensa, centro del campo o ataque) y esa etiqueta se usa como supervision. No hubo etiquetado manual. La evaluacion se hizo sobre tres partidos nuevos que el modelo no habia visto durante el entrenamiento.

## Capacidades

- Clasificacion de imagenes de partidos de Google Research Football en tres clases: `defence`, `midfield` y `attack`.
- Generacion automatica de etiquetas a partir del estado del juego (AutoTeach), sin intervencion humana.
- Inferencia sobre capturas de pantalla propias del usuario mediante la interfaz de BOT-MMORPG-AI (ModelHub, seccion Test worlds).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Banco de pruebas del pipeline AutoTeach: validar que el sistema de etiquetado automatico de BOT-MMORPG-AI produce clasificadores utiles antes de aplicarlo a juegos o tareas mas complejas.
- Investigacion sobre aprendizaje por refuerzo en Google Research Football: usar la salida de tercio de balon como caracteristica de estado para un agente que decide acciones ofensivas o defensivas.
- Prototipado de bots para juegos deportivos: integrar el clasificador como modulo de percepcion que informa al bot de si el balon esta en zona propia, neutra o rival.
- Analisis de partidas grabadas: procesar capturas de video de partidos para segmentar el juego por zonas del campo y estudiar patrones de posesion.
- Docencia y demostracion de vision por computador aplicada a videojuegos: ejemplo reproducible de clasificacion de imagenes con etiquetas derivadas del entorno.
- Evaluacion de robustez de modelos de vision en entornos 3D: medir el impacto de la camara que sigue al balon y de la miniatura del campo en el rendimiento de clasificacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre tres partidos nuevos no vistos en entrenamiento:

| Clase | F1 |
|---|---|
| Midfield | 0.88 |
| Defence | 0.85 |
| Attack | 0.84 |
| Global | 744 / 863 aciertos (86%), macro-F1 0.86 |

Referencia aleatoria: 0.19. La model card senala que la mayoria de errores se concentran cerca de las lineas que separan dos tercios, y que las pistas principales para el modelo son la miniatura del campo y las marcas del cesped, ya que la camara sigue al balon.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repositorio es 0.0 GB, lo que sugiere un modelo pequeno, pero no se confirma).
- GPU recomendadas: no disponible; al ser un clasificador de imagenes pequeno es probable que funcione en CPU, aunque no hay datos publicados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card solo menciona la integracion en BOT-MMORPG-AI (ModelHub, seccion Test worlds); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. Se trata de un clasificador especifico de un unico videojuego, sin alternativas documentadas en la model card ni en los metadatos del repositorio.

## Limitaciones y advertencias

- El propio autor lo etiqueta como "developer test world": no es un modelo recomendado para uso en produccion.
- La tarea es muy restringida: solo clasifica el tercio del campo, no localiza el balon ni estima su posicion exacta.
- Los errores se concentran en las fronteras entre tercios, donde la camara que sigue al balon y la miniatura del campo son las unicas pistas fiables.
- El rendimiento se ha medido sobre solo tres partidos nuevos; la muestra es pequena y no hay validacion cruzada publicada.
- No hay informacion sobre sesgos, alucinacion, idiomas ni cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el juego Google Research Football no se incluye en el repositorio y tiene su propia licencia (Apache-2.0 segun la model card).
- No se documentan requisitos de hardware ni formatos de pesos alternativos, lo que dificulta su despliegue fuera del ecosistema BOT-MMORPG-AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-gfootball-ball
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Juego Google Research Football: https://github.com/google-research/football
