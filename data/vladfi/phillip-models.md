# vladfi/phillip-models

## Resumen

Phillip models es una coleccion de modelos exportados en formato ONNX para phillip, un agente de aprendizaje por refuerzo que juega a Super Smash Bros. Melee dentro del emulador Slippi Dolphin. El autor es vladfi (vladfi1 en GitHub), responsable tambien del repositorio slippi-ai, y la publicacion se distribuye bajo licencia MIT. No se trata de un modelo de lenguaje: es un conjunto de politicas entrenadas para controlar personajes en un videojuego de lucha competitivo, con una ventana de reaccion medida en fotogramas y condicionadas por el personaje y el oponente.

El repositorio incluye un indice (`index-v1.json`) que enumera los modelos publicados con sus metadatos (personajes, oponentes, retardo de reaccion, tamano y hash sha256) y los ficheros `.onnx` correspondientes, exportados con tamano de lote 1 y pesos en float16. La aplicacion phillip consume ese indice y descarga automaticamente el modelo seleccionado, de modo que el usuario no necesita bajar los ficheros manualmente. Tambien es posible evaluarlos desde linea de comandos con `scripts/eval_two.py`.

La relevancia de esta publicacion es acotada pero clara: sirve como distribucion reproducible de agentes de RL para investigacion en juegos de lucha, con artefactos listos para inferencia en ONNX y metadatos de configuracion de entrenamiento incrustados en cada fichero. El repositorio ocupa 22,1 GB, lo que refleja el peso agregado de multiples modelos mas que el de una unica red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de aprendizaje por refuerzo exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada basada en estado del juego, no en texto) |
| Tipos de cuantizacion | pesos en float16; sin otras cuantizaciones documentadas |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (tamano de lote 1, float16) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de las redes. Lo unico documentado es que se trata de modelos de aprendizaje por refuerzo entrenados para jugar a Super Smash Bros. Melee en Slippi Dolphin, exportados a ONNX con tamano de lote 1 y pesos en float16. Cada fichero `.onnx` incluye en sus metadatos la configuracion de entrenamiento, por lo que los detalles de arquitectura y hiperparametros deben consultarse ahi o en el repositorio slippi-ai.

El proceso de publicacion se realiza con `scripts/publish_models.py`, que sube los ficheros y edita el indice. Cada entrada del indice fija una URL de descarga anclada al commit que subio el modelo, lo que aporta trazabilidad entre la version publicada y el estado del repositorio en ese momento. Los modelos se identifican por nombre (por ejemplo, `diamond`), y cada entrada registra los personajes que puede usar, los oponentes para los que fue entrenado y el retardo de reaccion en fotogramas.

## Capacidades

- Jugar partidas de Super Smash Bros. Melee mediante control directo en Slippi Dolphin.
- Politicas especializadas por personaje y por conjunto de oponentes, segun los metadatos del indice.
- Retardo de reaccion configurable por modelo, expresado en fotogramas.
- Inferencia en ONNX con tamano de lote 1, adecuada para ejecucion en bucle por fotograma.
- Integracion con la aplicacion phillip, que lista y descarga los modelos automaticamente.
- Evaluacion desde linea de comandos con `scripts/eval_two.py` y el parametro `--p2.ai.model`.
- Metadatos de configuracion de entrenamiento incrustados en cada fichero ONNX.
- No dispone de generacion de texto, codigo, vision, tool calling ni capacidades multilingues.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para videojuegos: usar los modelos como linea base o como oponente de referencia al entrenar nuevas politicas en Melee, gracias a la disponibilidad de artefactos ONNX listos para evaluar.
- Evaluacion comparativa de agentes: ejecutar `eval_two.py` con distintos modelos del indice para medir win rate y comportamiento frente a un mismo oponente, aprovechando que el indice registra personajes y oponentes de cada modelo.
- Entrenamiento de agentes propios por self-play: emplear un modelo publicado como adversario fijo mientras se entrena una politica nueva, reduciendo la necesidad de construir un oponente desde cero.
- Analisis de retardo de reaccion: comparar modelos con distintos retardos en fotogramas para estudiar el efecto de la latencia de decision en el rendimiento en juegos de lucha.
- Integracion en herramientas de analisis de replays: cargar el modelo ONNX en un pipeline propio para generar trazas de decision sobre estados de juego y contrastarlas con las de jugadores humanos.
- Docencia y divulgacion sobre RL: usar la aplicacion phillip y los modelos publicados como ejemplo reproducible de agente entrenado para un entorno competitivo, con licencia MIT que facilita su reutilizacion.
- Despliegue en entornos con requisitos de portabilidad: al ser ONNX con lote 1 y float16, el modelo puede ejecutarse con runtimes ONNX estandar sin depender del framework de entrenamiento original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 22,1 GB en total, pero corresponde al conjunto de modelos, no a un unico fichero; el tamano por modelo no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. Al ser inferencia ONNX con lote 1 y float16, es previsible que quepa en GPU de consumo, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: runtime ONNX estandar; la aplicacion phillip descarga y ejecuta los modelos; evaluacion mediante `scripts/eval_two.py` del repositorio slippi-ai. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El retardo de reaccion se expresa en fotogramas del juego, no en milisegundos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phillip models (vladfi) | Politica RL para Melee en ONNX | no disponible | no aplica | MIT | Hugging Face, 0 descargas, 1 like |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a instrucciones en lenguaje natural.
- El alcance esta limitado a Super Smash Bros. Melee en Slippi Dolphin; no es transferible a otros juegos o entornos sin reentrenamiento.
- El rendimiento depende del personaje y del oponente para los que fue entrenado cada modelo, segun los metadatos del indice.
- El retardo de reaccion en fotogramas condiciona el comportamiento; no es un parametro ajustable en inferencia sin cambiar de modelo.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez en la informacion disponible.
- La licencia MIT permite uso comercial, pero no se aportan garantias sobre el comportamiento del agente en entornos de produccion.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de uso comunitario ni validacion externa.
- El peso total del repositorio (22,1 GB) desaconseja su descarga completa si solo se necesita un modelo concreto; conviene usar el indice para seleccionar el fichero.
- Los detalles de arquitectura y entrenamiento solo estan accesibles en los metadatos de cada ONNX o en el repositorio de GitHub, no en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vladfi/phillip-models
- Repositorio slippi-ai (GitHub): https://github.com/vladfi1/slippi-ai
