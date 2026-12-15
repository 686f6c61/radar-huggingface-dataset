# polartown/moel-ordered-v0.1

## Resumen

`polartown/moel-ordered-v0.1` es un checkpoint de regresion experimental de 3.284 parametros publicado por el autor `polartown` bajo licencia Apache 2.0. No es un modelo de lenguaje: es un prototipo de arquitectura denominada "mixture of elastic loops" (MoEL) que combina un bloque de atencion tipo transformer, que codifica tres tokens, con tres bucles MLP recurrentes que intercambian y actualizan su estado a lo largo de tres rondas reutilizando los mismos pesos en cada ronda.

El objetivo del experimento es comprobar si un modelo muy pequeno puede aprender un computo ordenado compartiendo estado entre bucles, con enrutamiento dependiente de la entrada: los pesos de intercambio entre bucles y la mezcla final de estados se derivan de los propios datos de entrada. El checkpoint se entrena sobre datos sinteticos cuyo objetivo mezcla dos composiciones ordenadas de operadores no lineales, y se selecciona por NMSE de validacion en la fase final tras un curriculum de 8.000 actualizaciones.

Su relevancia es fundamentalmente investigadora: sirve como banco de pruebas reproducible para estudiar enrutamiento dinamico, reutilizacion de pesos y trazabilidad interna del computo (la API `trace` expone `routing`, `gates` y `contributions`). No esta pensado para tareas de produccion ni de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of elastic loops (MoEL): bloque de atencion tipo transformer + 3 bucles MLP recurrentes con intercambio de estado en 3 rondas |
| Parametros totales | 3.284 |
| Parametros activos | No aplica (no es MoE en el sentido habitual; todos los bucles se ejecutan cada ronda con pesos compartidos) |
| Longitud de contexto | 3 tokens de entrada (segun la model card); cada ejemplo contiene 8 escalares de estado + 4 escalares de contexto y devuelve 8 numeros |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numerico de regresion, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`ordered-model.json`), cargado con el loader propio del paquete `moel` |

## Arquitectura y entrenamiento

La arquitectura consta de un bloque de atencion que codifica tres tokens y de tres bucles MLP recurrentes de anchura fija que intercambian estado y lo actualizan durante tres rondas, reutilizando los mismos pesos en cada ronda. La entrada determina los pesos de intercambio entre bucles y la forma en que se mezclan los estados finales para producir la prediccion. El checkpoint usa anchuras de bucle fijas y ejecuta todos los bucles en cada ronda, a diferencia de variantes con bucles "elasticos" que podrian activarse dinamicamente.

El entrenamiento se realiza sobre un objetivo sintetico que mezcla dos composiciones ordenadas de operadores no lineales. El checkpoint se selecciona por NMSE de validacion en la fase final tras un curriculum de 8.000 actualizaciones. El runtime de referencia usa solo la biblioteca estandar de Python; el entrenamiento emplea un backend opcional de PyTorch. La model card indica que el checkpoint publicado proviene de una ejecucion de entrenamiento reproducible separada de la visualizacion mostrada en el video de entrenamiento.

## Capacidades

- Regresion numerica sobre entradas de 12 escalares (8 de estado + 4 de contexto) que devuelve 8 numeros.
- Enrutamiento dependiente de la entrada: los pesos de intercambio entre bucles y la mezcla final se calculan a partir de los datos de entrada.
- Computo recurrente con pesos compartidos entre rondas (tres rondas, tres bucles).
- Trazabilidad interna via `model.trace(...)`, que expone los campos `routing`, `gates` y `contributions` para inspeccionar donde cambian las contribuciones de atencion, mensajes y salida al variar la entrada.
- No soporta generacion de texto, codigo, matematicas simbolicas, vision, audio, tool calling ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingues ni de modo "thinking".

## Casos de uso

- Investigacion de arquitecturas recurrentes con pesos compartidos: el checkpoint permite reproducir el experimento de computo ordenado con tres bucles y comparar el NMSE frente a variantes con distinto numero de rondas o anchuras.
- Estudio de enrutamiento dinamico: variando los cuatro ultimos valores del batch de entrada y comparando los campos `routing`, `gates` y `contributions` de `trace`, se puede analizar como cambia la asignacion de mensajes entre bucles.
- Banco de pruebas de interpretabilidad: al exponer la traza interna por ronda, sirve para validar tecnicas de analisis de contribuciones en modelos recurrentes pequenos antes de escalarlas.
- Docencia y prototipado de bajo coste: con 3.284 parametros y runtime en biblioteca estandar de Python, se puede ejecutar en cualquier maquina para ilustrar mezclas de expertos ligeras y reutilizacion de pesos.
- Validacion de pipelines de entrenamiento reproducibles: el manifiesto de entrenamiento, el checksum SHA256 y el archivo de reproducibilidad en Zenodo permiten verificar la replicabilidad del checkpoint en entornos de investigacion.
- Referencia para experimentos de curriculum learning: el checkpoint documenta una seleccion por NMSE de validacion tras 8.000 actualizaciones, util como linea base para comparar estrategias de curriculum en tareas sinteticas de regresion.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son el NMSE en test retenido, con el mismo profesor sintetico que en entrenamiento y muestras separadas:

| Escala del estado en test | NMSE |
|---|---:|
| 1.0x | 0.08434 |
| 1.5x | 0.12030 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el runtime de referencia usa solo la biblioteca estandar de Python y el checkpoint es un JSON de 3.284 parametros.
- GPU recomendadas: no aplica; el modelo cabe y se ejecuta en CPU sin requisitos especiales.
- Cabe en cualquier GPU consumer (y en CPU), dado su tamano.
- Opciones de despliegue: el paquete `moel` instalado desde GitHub (`git+https://github.com/pinballsurgeon/mixture_of_elastic_loops.git@b2a64b7`) con `ElasticLoopModel.from_checkpoint("ordered-model.json")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (regresion sintetica con arquitectura de mezcla de bucles elasticos).

## Limitaciones y advertencias

- Modelo de regresion sintetica, no un modelo de lenguaje: no genera texto ni codigo y no debe usarse para tareas de NLP.
- Las mediciones cubren un unico checkpoint y una unica tarea sintetica; no hay evidencia de generalizacion fuera del profesor sintetico de entrenamiento.
- El NMSE empeora al aumentar la escala del estado en test (0.08434 a 1.0x frente a 0.12030 a 1.5x), lo que sugiere sensibilidad a la distribucion de entrada.
- Anchuras de bucle fijas y ejecucion de todos los bucles en cada ronda: no implementa enrutamiento disperso ni elasticidad real de anchura.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas porque el modelo no opera sobre lenguaje.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y aviso de cambios, pero el modelo carece de utilidad practica fuera de investigacion.
- El checkpoint publicado proviene de una ejecucion distinta a la del video de entrenamiento mostrado en la model card; hay que remitirse al informe tecnico para detalles de reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/polartown/moel-ordered-v0.1
- Repositorio de codigo y comando de entrenamiento: https://github.com/pinballsurgeon/mixture_of_elastic_loops
- Informe tecnico y archivo de reproducibilidad (Zenodo): https://doi.org/10.5281/zenodo.25202892
- Checkpoint: `ordered-model.json` (en el repositorio de Hugging Face)
- Manifiesto de entrenamiento: `ordered-model.json.manifest.json`
- Checksum: `SHA256SUMS`
- Video de entrenamiento: `media/training-film.mp4` (44,8 segundos)
