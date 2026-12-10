# RhodWeo/microduck-rhod-roller

## Resumen

Rhod es una política de control por aprendizaje por refuerzo para el robot microduck de Pollen Robotics, un robot bípedo de tipo roller skater de 2 metros de altura que se desplaza sobre patines. El modelo resuelve una tarea motora concreta: ejecutar un sprint de patinaje tipo roller con desplazamiento continuo, definido como una política perpetua que se ejecuta indefinidamente hasta recibir una orden de parada. Lo desarrolla el usuario RhodWeo y se distribuye a través de Hugging Face con la librería microduck y formato ONNX.

La política parte de un entrenamiento PPO (optimización de política proximal) sobre un checkpoint concreto y se ha refinado mediante estrategias de evolución sobre semillas nuevas en tres rondas, alcanzando un tiempo de 1,244 segundos con 5/5 éxitos en el conjunto de evaluación y 20/20 en episodios no vistos. El modelo opera a 50 Hz con un espacio de observación de 61 dimensiones y 14 acciones, y se carga directamente en una ranura de política del robot mediante el comando `robotctl`.

Es relevante porque ilustra el flujo completo de entrenamiento y despliegue de políticas de locomoción para robótica de bajo coste: simulación, refinamiento evolutivo y transferencia a hardware real mediante ONNX con normalización de observaciones integrada en el propio grafo. La información pública disponible es muy escasa (15 descargas, sin licencia ni idiomas declarados), por lo que esta ficha se limita a lo documentado en la model card y en los metadatos del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (red neuronal de política; topología interna no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (se distribuye como `policy.onnx`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La política se entrenó con PPO sobre el repositorio `pollen-robotics/microduck_rl` (rama `main`, commit `f9857842d`), partiendo del commit `012b7b7` y del checkpoint 1750. Sobre esa base se aplicó un refinamiento mediante estrategias de evolución en tres rondas, utilizando exclusivamente semillas nuevas para evitar sobreajuste al conjunto de entrenamiento original. El resultado es una política perpetua: un patrón de marcha que se ejecuta de forma continua hasta que se le indica lo contrario.

El modelo consume observaciones de 61 dimensiones a 50 Hz y produce 14 acciones de control. La normalización de las observaciones está integrada dentro del propio archivo `policy.onnx`, de modo que el robot puede alimentar observaciones en bruto sin preprocesado externo. El manifiesto `manifest.json` sigue el esquema 2 del manifiesto de políticas de microduck, documentado en `docs/policy-manifest.md` del repositorio del daemon. No se dispone de información sobre el número de parámetros, la topología de la red ni el volumen de datos de entrenamiento.

## Capacidades

- Locomoción continua sobre patines: ejecuta un sprint de roller skater de forma perpetua hasta recibir una orden de parada.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones, adaptado a la cinemática del microduck.
- Despliegue directo en robot mediante `robotctl policy load <slot> RhodWeo/microduck-rhod-roller`.
- Normalización de observaciones integrada en el grafo ONNX, lo que simplifica la integración con el daemon.
- Refinamiento con estrategias de evolución orientado a generalización: 20/20 episodios no vistos correctos.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Demostración de locomoción en el microduck: cargar la política en una ranura y ejecutar un sprint continuo sobre patines para validar la cadena de control completa (observación, política, acción) en hardware real.
- Benchmark de referencia para nuevas políticas: usar el tiempo de 1,244 segundos y la tasa de éxito 5/5 como línea base contra la que comparar entrenamientos propios en el mismo robot.
- Investigación en refinamiento evolutivo: emplear esta política como punto de partida para estudiar cómo las estrategias de evolución sobre semillas nuevas mejoran la robustez de políticas PPO.
- Pruebas de integración del daemon: validar el esquema 2 del manifiesto de políticas y el comando `robotctl` en un pipeline de despliegue automatizado.
- Educación y divulgación en robótica: ilustrar el ciclo simulación-entrenamiento-refinamiento-despliegue con un robot de bajo coste y un artefacto ONNX autocontenido.
- Evaluación de transferencia sim-to-real: comprobar en el robot físico si el rendimiento de simulación (20/20 en episodios no vistos) se mantiene con las condiciones reales de fricción y superficie.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Tiempo de sprint | 1,244 s |
| Tasa de éxito en evaluación | 5/5 |
| Episodios no vistos | 20/20 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una política de control en ONNX de pequeño tamaño (repositorio de 0,0 GB), la huella de memoria es mínima y cabe en CPU.
- GPU recomendadas: no se especifican; la inferencia a 50 Hz es viable en CPU del propio robot o en una GPU de gama baja.
- Cabe en GPU de consumo: sí, con toda probabilidad, dado el tamaño del artefacto, aunque no se documenta una lista concreta.
- Opciones de despliegue: ONNX Runtime a través del daemon de microduck y el comando `robotctl policy load`; no se documentan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el requisito operativo es sostener 50 Hz de frecuencia de control.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas de locomoción para el microduck ni modelos comparables de la misma categoría con datos verificables de parámetros, contexto o licencia.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que el uso comercial queda sin marco legal explícito y requiere contactar con el autor.
- El modelo está especializado en una única tarea (sprint roller sobre patines) y no generaliza a otras habilidades motoras.
- El rendimiento documentado (5/5, 20/20) procede de la evaluación del autor; no hay validación independiente ni datos de transferencia sim-to-real publicados.
- No se documentan sesgos, pero al ser una política entrenada en simulación puede degradarse ante condiciones físicas no modeladas (superficies, desgaste, carga).
- El repositorio tiene un tamaño de 0,0 GB y solo 15 descargas, lo que sugiere un artefacto pequeño y escasa validación por la comunidad.
- Depende de la versión del daemon y del esquema 2 del manifiesto; cambios en el esquema podrían romper la carga de la política.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhodWeo/microduck-rhod-roller
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `main`, commit `f9857842d`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
