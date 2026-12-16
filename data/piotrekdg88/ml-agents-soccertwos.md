# Piotrekdg88/ML-Agents-SoccerTwos

## Resumen

ML-Agents-SoccerTwos es un modelo de politica entrenado con aprendizaje por refuerzo para el entorno SoccerTwos de Unity ML-Agents, publicado por el usuario Piotrekdg88 en Hugging Face. Se trata de un artefacto de entrenamiento (pesos en formato ONNX) obtenido con el algoritmo MA-POCA y self-play durante 2.000.000 de pasos, asociado al curso Deep Reinforcement Learning de Hugging Face. No es un modelo de lenguaje: es una politica neuronal que controla agentes en un entorno de simulacion de futbol 2 contra 2.

El modelo resuelve el problema de aprender comportamientos cooperativos y competitivos en un entorno multiagente, usando self-play para generar la senal de entrenamiento sin necesidad de datos etiquetados. Su relevancia es practica para desarrolladores que quieran reproducir o extender el ejemplo del curso y desplegar la politica en la escena SoccerTwos de Unity.

La informacion disponible es muy limitada: no se publican parametros, arquitectura interna, licencia ni resultados de rendimiento en juego. El propio autor indica que la comprobacion de inferencia con ONNX Runtime se hizo con entradas sinteticas y no mide el rendimiento jugando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para ML-Agents (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`SoccerTwos.onnx`) |

## Arquitectura y entrenamiento

El modelo es una politica de aprendizaje por refuerzo entrenada con MA-POCA (Multi-Agent POsthumous Credit Assignment), un algoritmo de Unity ML-Agents disenado para entornos multiagente con recompensas compartidas. El entrenamiento se realizo con self-play hasta un objetivo de 2.000.000 de pasos. La model card no detalla el numero de capas, el tamano de las capas ocultas, la funcion de activacion ni la composicion exacta de observaciones y recompensas.

El artefacto exportado es un grafo ONNX que debe emparejarse con el comportamiento correspondiente en la escena SoccerTwos de Unity ML-Agents. La configuracion publicada omite la ruta del ejecutable local, que el usuario debe sustituir por su propia compilacion de Unity antes de entrenar. El autor verifico que la politica exportada pasa una comprobacion de inferencia con ONNX Runtime usando entradas sinteticas, pero esa prueba no evalua el rendimiento en partida.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents (futbol 2 contra 2).
- Aprendizaje cooperativo y competitivo mediante self-play y MA-POCA.
- Exportacion a ONNX para inferencia con ONNX Runtime.
- Integracion con el flujo de entrenamiento de Unity ML-Agents.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision, tool calling ni capacidades multilingues: es una politica de control, no un modelo de lenguaje.

## Casos de uso

- Reproduccion del ejemplo del curso Deep Reinforcement Learning de Hugging Face: cargar `SoccerTwos.onnx` en la escena SoccerTwos y observar el comportamiento de la politica entrenada con self-play.
- Punto de partida para experimentos de self-play: reutilizar la configuracion y el modelo como baseline antes de modificar hiperparametros o el numero de pasos de entrenamiento.
- Investigacion en aprendizaje multiagente: usar el entorno y la politica como banco de pruebas para comparar MA-POCA con otros algoritmos de credit assignment.
- Docencia en refuerzo profundo: demostrar el ciclo completo de entrenamiento, exportacion a ONNX y despliegue en un motor de juego.
- Integracion en pipelines de Unity: sustituir la ruta del ejecutable local por una compilacion propia y reentrenar o afinar la politica para una escena concreta.
- Evaluacion de inferencia ONNX: validar el grafo exportado con ONNX Runtime en un entorno controlado antes de llevarlo a produccion o a un simulador mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que la politica supera una comprobacion de inferencia con ONNX Runtime usando entradas sinteticas, sin metricas de recompensa, tasa de victoria ni evaluacion en partidas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una politica pequena de ML-Agents, es previsible que quepa en cualquier GPU consumer, aunque no se publican cifras.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente si, por el tamano tipico de las politicas de ML-Agents, pero no confirmado en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime (verificado por el autor con entradas sinteticas) y Unity ML-Agents con la escena SoccerTwos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (politicas de ML-Agents para SoccerTwos) en la informacion disponible.

## Limitaciones y advertencias

- La model card no incluye licencia, por lo que el uso comercial queda sin definir y debe consultarse con el autor.
- No se publican metricas de rendimiento en juego; la unica verificacion es una prueba de inferencia con entradas sinteticas.
- La configuracion omite la ruta del ejecutable local de Unity; es necesario sustituirla por una compilacion propia antes de entrenar.
- El modelo esta acoplado a la escena SoccerTwos y al comportamiento correspondiente de ML-Agents; no es transferible a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no admite prompts, no genera texto y no tiene capacidades multilingues ni de razonamiento general.
- El repositorio tiene 0 descargas y 0 likes, y el tamano reportado es 0.0 GB, lo que sugiere que el contenido puede no estar completo o que las metricas no se han actualizado.
- No hay informacion sobre sesgos, robustez frente a cambios en el entorno ni comportamiento fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Piotrekdg88/ML-Agents-SoccerTwos
