# Onfa/microduck-hill-skater

## Resumen

`Onfa/microduck-hill-skater` es una política de control por refuerzo (reinforcement learning) para el robot cuadrúpedo Microduck de Pollen Robotics, especializada en la subida de una pendiente de 1,5 m con 8° de inclinación dentro del entorno simulado Microduck Arena. No es un modelo de lenguaje: se trata de una red neuronal pequeña que mapea 61 observaciones a 14 acciones a 50 Hz, exportada en formato ONNX y consumida mediante la librería `microduck`.

El modelo parte del checkpoint base `zhoumiaosen/microduck-running` (Apache-2.0) y se afina con el framework `pollen-robotics/microduck_rl`. Su rasgo distintivo es un patrón de locomoción tipo patinador de velocidad: las caderas empujan lateralmente además de hacia atrás, repartiendo el esfuerzo entre más motores. La model card advierte explícitamente de que solo se ha probado en simulación y de que el modelo no se detiene ante una orden de velocidad cero.

Su relevancia es acotada: es un artefacto de investigación en robótica con 0 descargas y 0 likes en el momento de redactar esta ficha, útil como referencia de transferencia de políticas de locomoción y de diseño de controladores RL para robots de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para RL (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportado en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Entrada / salida | 61 observaciones -> 14 acciones, 50 Hz, action scale 1.0, normalizador incluido |
| Modelo base | zhoumiaosen/microduck-running (finetune) |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0.0 GB (reportado por Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura concreta de la red no se detalla en la información disponible; el modelo se distribuye como grafo ONNX y se ejecuta a través de la librería `microduck`. La interfaz es fija: 61 observaciones de entrada, 14 acciones de salida a 50 Hz, con escala de acción 1.0 y un normalizador embebido. La orden de avance (comando forward entre 0,15 y 1,0 m/s) se reescala internamente a la banda de 1,45 a 2,0 m/s con la que se entrenó.

El entrenamiento parte de `zhoumiaosen/microduck-running` y aplica un ajuste fino con `pollen-robotics/microduck_rl`. Los cambios declarados por el autor son cuatro: un movimiento de patinaje diseñado e inyectado a través de la capa de salida, aproximadamente 300 rondas adicionales de entrenamiento, limitación de los comandos de yaw de cadera al recorrido real de la articulación y reescalado del comando de velocidad. No se especifican número total de tokens, episodios, composición del dataset ni uso de RLHF/DPO, que no aplican a este tipo de política.

## Capacidades

- Locomoción bípeda/cuadrúpeda simulada del Microduck en un entorno de arena con pendiente de 8° y 1,5 m de recorrido.
- Patrón de marcha tipo patinador de velocidad con empuje lateral de caderas, no entrenado específicamente en pendiente.
- Seguimiento de comandos de velocidad forward en el rango 0,15-1,0 m/s, reescalado internamente a 1,45-2,0 m/s.
- Control a 50 Hz con normalizador incluido en el propio artefacto.
- Exportación ONNX lista para inferencia en el stack `microduck`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas de locomoción en simulación: cargar el ONNX en el scorer v0.7.0 de Microduck Arena para reproducir el resultado declarado de 1,196 s con 5/5 finalizaciones y comparar contra otros checkpoints del mismo entorno.
- Estudio de transferencia de políticas RL: usar este fine-tune como caso de estudio de cómo un ajuste de ~300 rondas y una modificación de la capa de salida alteran el patrón de marcha sin reentrenar desde cero.
- Benchmark de robustez ante condiciones de arranque: emplear el dato de 85 % de finalización en 100 arranques nuevos en el extremo bajo del rango de velocidad como línea base para medir degradación con otras políticas.
- Diseño de controladores para robots de bajo coste: analizar el reparto de esfuerzo entre motores mediante el empuje lateral de caderas como inspiración para reducir carga por actuador en plataformas Microduck.
- Docencia e investigación en RL aplicado a robótica: ejemplo reproducible de interfaz observación-acción (61->14 a 50 Hz) y de gestión de límites articulares en comandos de yaw.
- Integración en pipelines de simulación: el formato ONNX permite ejecutar la política en bucles de evaluación automatizados sin depender del framework de entrenamiento original.

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| Arena scorer v0.7.0, ejecución local | 1,196 s, 5/5 finalizaciones |
| Mismo circuito, 100 arranques nuevos en el extremo bajo del rango de velocidad | 85 % de finalización |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio reporta 0.0 GB y la política es una red pequeña (61 entradas, 14 salidas), por lo que la inferencia en CPU es plausible.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de política RL, cualquier CPU moderna o GPU consumer (por ejemplo RTX 4090) sería sobrada.
- Cabe en GPU consumer: sí, con margen amplio, aunque no hay datos de consumo medidos.
- Opciones de despliegue: runtime ONNX dentro de la librería `microduck` y del entorno Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; el bucle de control opera a 50 Hz (20 ms por paso), pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Interfaz | Licencia | Disponibilidad |
|---|---|---|---|---|
| Onfa/microduck-hill-skater | Política RL ONNX para Microduck | 61 obs / 14 acciones, 50 Hz | Apache-2.0 | Hugging Face, 0 descargas |
| Onfa/microduck-speed-skater | Política RL ONNX para Microduck | Misma interfaz, otro mapeo de velocidad | no disponible | Hugging Face |
| zhoumiaosen/microduck-running | Política RL base para Microduck | Interfaz de partida del fine-tune | Apache-2.0 | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento comparado para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor advierte de que nunca se ha probado en un robot real y de que no debe cargarse en un Microduck físico.
- No se detiene: una orden de velocidad cero sigue produciendo marcha a plena velocidad, lo que lo hace inseguro para uso físico.
- No fue entrenado en pendiente: el rendimiento en la subida de 8° proviene de generalización, no de entrenamiento específico en slope.
- Tasa de finalización del 85 % en 100 arranques nuevos en el extremo bajo del rango de velocidad: existe un 15 % de fallos en esas condiciones.
- El reescalado interno de comandos (0,15-1,0 m/s -> 1,45-2,0 m/s) implica que la velocidad solicitada no coincide con la velocidad real de desplazamiento.
- Sin datos de sesgos, alucinación o multilingüismo por no ser un modelo de lenguaje.
- Licencia Apache-2.0 permite uso comercial, pero el aviso de "simulation only" limita su aplicación en producción física.
- Repositorio sin descargas ni likes en el momento de la ficha: ecosistema de soporte y mantenimiento no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Onfa/microduck-hill-skater
- Modelo base: https://huggingface.co/zhoumiaosen/microduck-running
- Modelo relacionado (speed-skater): https://huggingface.co/Onfa/microduck-speed-skater
- Entorno Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Framework de entrenamiento: https://github.com/pollen-robotics/microduck_rl
