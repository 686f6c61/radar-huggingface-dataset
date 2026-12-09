# SccHy/microduck-sprint-hc901

## Resumen

sprint-hc901 es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario SccHy en Hugging Face. No es un modelo de lenguaje: es una política de refuerzo (reinforcement learning) empaquetada en formato ONNX que se carga directamente en el daemon del robot para ejecutar una marcha de sprint. El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, y está diseñado para funcionar de forma perpetua hasta que se le indique lo contrario.

La relevancia de esta política es concreta y medible: en la Arena oficial del proyecto ha registrado un tiempo medio de 0,901 s en la prueba de sprint de 2 metros sobre 5 semillas, lo que la sitúa aproximadamente en el puesto 69 de 249 políticas evaluadas. El robot ignora el límite de velocidad comandado de 1,2 m/s y alcanza unos 2,2 m/s con una marcha de rebote a 6,7 Hz.

Técnicamente es una variante MLP pura destilada, afinada mediante hill-climbing a partir de a1rb4Ck/microduck-sprint2m (Apache-2.0), que a su vez encadena los remixes namenu → juicenv → suraj-phanindra. El repositorio ocupa 0,0 GB y la librería declarada es `microduck`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP pura destilada (política de reinforcement learning), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye como `policy.onnx`) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política es una variante MLP pura destilada, es decir, una red neuronal de perceptrón multicapa sin componentes recurrentes ni atención, que mapea directamente el vector de observación de 61 dimensiones a las 14 acciones de control. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que la política consume observaciones en bruto sin preprocesado externo. La frecuencia de control es de 50 Hz.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `challenge-recipe-publishing`, commit `1efd853be`. El método declarado es un fine-tune por hill-climbing sobre una variante MLP destilada derivada de a1rb4Ck/microduck-sprint2m (Apache-2.0), que a su vez se apoya en la cadena de remixes namenu → juicenv → suraj-phanindra. No se especifican el número de tokens ni la composición del dataset, algo esperable en una política RL. La innovación destacable es la marcha de rebote a 6,7 Hz con contrabalanceo de cabeza, que permite superar el límite de velocidad comandado y alcanzar ~2,2 m/s.

## Capacidades

- Control locomotor de sprint en el robot microduck: marcha de rebote a 6,7 Hz con contrabalanceo de cabeza.
- Ejecución perpetua: la política corre hasta que se le indique lo contrario, sin horizonte de episodio fijo.
- Consumo de observaciones en bruto: el normalizador está integrado en el ONNX, no requiere preprocesado.
- Salida de 14 acciones de control a 50 Hz sobre un espacio de observación de 61 dimensiones.
- Carga directa en una ranura de política del daemon mediante `robotctl policy load`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Despliegue de una marcha de sprint en el microduck: cargar la política en una ranura con `sudo robotctl policy load <slot> SccHy/microduck-sprint-hc901` y ejecutar el robot a ~2,2 m/s para pruebas de velocidad en pista.
- Benchmark de referencia en la Arena del proyecto: usar el tiempo de 0,901 s en 2 m como línea base contra la que comparar políticas propias o fine-tunes.
- Investigación en locomoción de cuadrúpedos pequeños: estudiar la marcha de rebote a 6,7 Hz y el contrabalanceo de cabeza como caso concreto de política MLP destilada.
- Punto de partida para fine-tuning: al ser un fine-tune por hill-climbing de una variante destilada, sirve como inicialización para experimentos de RL en el repositorio `microduck_rl`.
- Demostraciones y divulgación: el GIF incluido en la model card (`sprint_2m_0901s.gif`) permite mostrar el comportamiento del robot sin necesidad de hardware.
- Pruebas de integración del daemon: validar el pipeline de carga de políticas y el esquema 2 de `manifest.json` en el daemon de microduck.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Sprint 2 m (Arena oficial, 5/5 semillas) | 0,901 s de media |
| Posicion en la Arena | ~69 de 249 |
| Velocidad alcanzada | ~2,2 m/s (ignora el limite comandado de 1,2 m/s) |
| Frecuencia de marcha | 6,7 Hz (gait de rebote) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, algo esperable al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política es un MLP pequeño, por lo que la inferencia es ligera.
- GPU recomendadas: no disponible; la ejecución declarada es en el propio robot mediante el daemon de microduck, no en GPU de servidor.
- Compatibilidad con GPU de consumo: no disponible como dato explícito, pero el tamaño del artefacto sugiere que no requiere hardware de gama alta.
- Opciones de despliegue: daemon de microduck con `robotctl policy load`; formato ONNX apto para runtimes ONNX estándar.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por ciclo de política); no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SccHy/microduck-sprint-hc901 | MLP destilada + hill-climbing | 61-D obs, 14 acciones, 50 Hz | 0,901 s en 2 m (~69/249) | no disponible | Hugging Face |
| a1rb4Ck/microduck-sprint2m | Política base (origen del fine-tune) | misma interfaz microduck | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Cadena namenu → juicenv → suraj-phanindra | Remixes previos | misma interfaz microduck | no disponible en la informacion | no disponible | Hugging Face |

No se dispone de datos de benchmarks de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento queda limitada al resultado de la Arena de hc901.

## Limitaciones y advertencias

- Es una política específica para el robot microduck: no es reutilizable en otros robots ni como modelo de lenguaje.
- Licencia no disponible: antes de uso comercial es imprescindible aclarar los términos, aunque el modelo base declarado es Apache-2.0.
- El rendimiento de 0,901 s corresponde a la media de 5 semillas en la Arena; la varianza entre ejecuciones no se detalla.
- La política ignora deliberadamente el límite de velocidad comandado de 1,2 m/s, lo que puede ser inseguro en entornos con restricciones de velocidad o personas cerca.
- El resultado de la Arena (~69 de 249) indica que existen políticas más rápidas publicadas.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a este tipo de artefacto.
- Depende del esquema 2 de `manifest.json` y de la versión del daemon de microduck; cambios de esquema pueden romper la carga.
- El repositorio es de tamaño 0,0 GB y tiene 13 descargas y 0 likes, por lo que la validación por la comunidad es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SccHy/microduck-sprint-hc901
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-sprint2m
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `challenge-recipe-publishing`, commit `1efd853be`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
