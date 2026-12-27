# SuLvXiangXin/MotionPlanner-G1-v1.0

## Resumen

MotionPlanner-G1-v1.0 es un modelo de planificacion de movimiento para el robot humanoide Unitree G1, distribuido en formato ONNX por el usuario SuLvXiangXin. El modelo recibe poses recientes del robot junto con comandos de velocidad y genera poses de cuerpo completo (whole-body motion) que posteriormente sigue un controlador independiente encargado del tracking.

El repositorio se presenta como un artefacto auxiliar dentro de un flujo mayor denominado Sim2real Workbench: el archivo `planner.onnx` debe copiarse a `checkpoints/planner/motionplanner/` antes de compilar dicho entorno. La ficha del modelo en Hugging Face registra 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 0,0 GB, lo que sugiere que los pesos no estan subidos o que el tamano es inferior a la precision de medida de la plataforma.

La relevancia de este artefacto es acotada y experimental: no es un modelo de lenguaje ni un planificador generalista, sino un componente de inferencia especifico para locomocion de un robot concreto. La model card no aporta informacion sobre arquitectura interna, tamano de parametros, datos de entrenamiento ni metricas, por lo que gran parte de las especificaciones queda como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de red neuronal para planificacion de movimiento; estructura interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de poses e historial no documentada) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en formato ONNX |
| Idiomas soportados | no disponibles (no es un modelo lingüistico; la tarea es control robotico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`planner.onnx`) |

## Arquitectura y entrenamiento

La informacion publicada no detalla la arquitectura. Se trata de un modulo de planificacion que, segun la model card, consume poses recientes y comandos de velocidad para producir trayectorias de cuerpo completo sobre el Unitree G1. La inferencia se ejecuta mediante ONNX, lo que facilita el despliegue en entornos de control con tiempos de respuesta acotados y sin dependencia de frameworks de entrenamiento como PyTorch en produccion.

No se describen datos de entrenamiento, numero de tokens o pasos, tecnicas de refuerzo como RLHF o DPO, ni innovaciones como decodificacion especulativa o mecanismos de atencion. Tampoco se indica si el entrenamiento se realizo en simulacion, en el robot real o mediante aprendizaje por imitacion. El repositorio no incluye articulos, papers ni configuraciones que aclaren estos puntos.

## Capacidades

- Generacion de poses de cuerpo completo para el robot humanoide Unitree G1 a partir de poses recientes y comandos de velocidad.
- Planificacion de locomocion orientada a tareas de movimiento continuo (locomotion).
- Interfaz de inferencia en ONNX, apta para despliegue en tiempo real.
- Separacion de responsabilidades: el modelo solo genera poses; un controlador externo se encarga del tracking de las mismas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Control de locomocion en simulacion y transferencia sim2real: el modelo se integra en el Sim2real Workbench, copiando `planner.onnx` en `checkpoints/planner/motionplanner/`, para generar poses de referencia durante las pruebas antes de pasar al robot fisico.
- Investigacion en locomocion robótica: permite evaluar planificadores de cuerpo completo sobre el Unitree G1 sin reentrenar, sustituyendo o comparando el modulo de planificacion con otras alternativas.
- Generacion de trayectorias de marcha: dados los comandos de velocidad y el historial de poses, el modelo produce secuencias de poses que un controlador de bajo nivel puede seguir en tareas como caminar en linea recta o cambiar de direccion.
- Prototipado rapido con ONNX Runtime: el formato ONNX permite probar el planificador en distintos backends (CPU o GPU) y medir latencias de inferencia antes de integrarlo en un controlador completo.
- Integracion en pipelines de aprendizaje por refuerzo o imitacion como generador de referencias: el planificador puede actuar como politica de referencia a la que el agente aprendido debe aproximarse.
- Estudio comparativo de arquitecturas de planificacion para humanoides: al ser un artefacto aislado y ligero en formato ONNX, se puede incorporar en evaluaciones reproducibles de planificadores de movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se dispone de datos sobre el numero de parametros, por lo que la VRAM estimada para inferencia no puede calcularse con precision.
- Al ejecutarse en formato ONNX, el modelo puede correr en CPU con ONNX Runtime o en GPU mediante backends compatibles como ONNX Runtime GPU o TensorRT; no se especifica cual es la opcion recomendada.
- Por el tipo de tarea (planificacion de movimiento para un robot fisico), se espera que quepa en GPUs de consumo y en hardware embebido, pero no hay confirmacion oficial en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (planificadores de movimiento para Unitree G1) ni datos de rendimiento de terceros.

## Limitaciones y advertencias

- La licencia no esta indicada, por lo que no se puede confirmar si su uso comercial o su redistribucion estan permitidos; se recomienda contactar con el autor antes de usarlo en productos.
- El repositorio tiene 0 descargas y 0 likes, y no hay documentacion sobre su origen, datos de entrenamiento o validacion; es un artefacto experimental.
- No se especifica la version de ONNX ni las dimensiones de entrada y salida, por lo que la integracion con el Sim2real Workbench requiere inspeccionar el archivo `planner.onnx`.
- El modelo depende de un controlador externo para el tracking; un fallo en la generacion de poses o en la sincronizacion con el controlador puede provocar inestabilidad en el robot.
- No se han medido sesgos ni comportamiento en escenarios fuera de los comandos de velocidad documentados.
- Al tratarse de un planificador de movimiento y no de un modelo de lenguaje, no aplican cuestiones de alucinacion textual, si bien si existe riesgo de trayectorias no fisicamente viables que no se han evaluado en la informacion disponible.
- El tamano de repo indicado es 0,0 GB, lo que sugiere que el archivo de pesos puede no estar presente o ser muy pequeno; conviene verificar la disponibilidad de `planner.onnx` al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/SuLvXiangXin/MotionPlanner-G1-v1.0
- Archivo de pesos referenciado en la model card: `planner.onnx` (ruta dentro del repositorio de Hugging Face)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
