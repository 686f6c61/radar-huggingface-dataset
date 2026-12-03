# ReasoningKingdom/LITOperator

## Resumen

LITOperator (Li Tsz-kai's Typeball Operator) es un modelo de robotica y modelo del mundo para robots desarrollado por ReasoningKingdom. A diferencia de los modelos basados en transformers, no es una red neuronal: es un operador escrito en C que transforma una observacion y una instruccion en una accion exacta, y almacena el efecto de las acciones en un arbol causal persistente. El modelo se publica bajo licencia MIT y se integra en el ecosistema LeRobot.

El modelo define un contrato muy estricto: el estado es una clave de 64 slots de tipo `u64` (hashes de camara 8x8, propriocepcion en IEEE crudo y hash de instruccion); la accion es un unico `u64` empaquetado y cuantizado de forma dura a partir del minimo y maximo del dataset; y el juicio final es una unica linea de `IF`. Tanto el entrenamiento como la inferencia son de conjunto abierto (open-set): un paso abierto, una accion muestreada, sin estimacion por vecinos mas cercanos.

Es relevante ahora porque propone una alternativa radical a los modelos de robot basados en aprendizaje profundo: en lugar de una politica neuronal con millones de parametros, apuesta por un mecanismo determinista y auditable con un arbol causal persistente. Los pesos publicados son snapshots de ese arbol (635.998 nodos en el pase de datos y 666.327 tras el auto-bootstrap), no matrices de pesos neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador en C con arbol causal persistente (no transformer, no red neuronal) |
| Parametros totales | no disponible (el modelo no tiene parametros en el sentido habitual; los snapshots contienen 635.998 y 666.327 nodos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion dura de acciones a partir del minimo/maximo del dataset; no se documentan otros esquemas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (snapshots del arbol) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un SSM ni un hibrido: es un operador en C que mapea una observacion y una instruccion a una accion mediante un arbol causal persistente. El estado se codifica como 64 slots `u64` que combinan hashes duros de camara (8x8), propriocepcion IEEE cruda y un hash de instruccion. La accion se empaqueta en un unico `u64` cuantizado de forma dura segun el rango del dataset. El juicio de parada es una unica linea `IF` en el halt.

El entrenamiento consiste en una ingestion open-set sobre `lerobot/community_dataset_v3`, transmitido por HTTPS y nunca escrito a disco. Cada arista observada se empareja con una accion contrafactual muestreada, y el siguiente estado es el objetivo de la accion. Los snapshots publicados son: `LITOperator-community_open_pretrain.safetensors` (635.998 nodos, 318.269 abiertos) y `LITOperator-community_open_selfboot.safetensors` (tres minutos de auto-bootstrap open-set, 666.327 nodos, +30.329, con la misma frontera abierta de 318.269). No se documentan RLHF, DPO ni innovaciones como decodificacion especulativa o attention linear.

## Capacidades

- Control de robot exacto a partir de observacion e instruccion, con accion empaquetada en un `u64`.
- Modelado del mundo en bucle abierto mediante `lit_world.py`.
- Auto-bootstrap open-set: el modelo puede ampliar su arbol causal con nuevos datos.
- Inferencia open-set con una accion muestreada por decision, sin estimacion por vecinos mas cercanos.
- Juicio de parada determinista mediante una linea `IF`.
- Integracion con LeRobot y con el robot SO-101 / SO-100 (simulado en MuJoCo) y EarthRover.
- Inspeccion de snapshots mediante `demo/tree_io.py`.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni multilingues.

## Casos de uso

- Control de brazo robotico SO-101: el operador recibe hashes de camara 8x8 y propriocepcion, y emite una accion cuantizada; es adecuado por su contrato determinista y su bajo coste computacional.
- Modelado del mundo para planificacion: `lit_world.py` permite simular el siguiente estado dado un estado y una accion, util para evaluar trayectorias antes de ejecutarlas.
- Investigacion en robotica open-set: el auto-bootstrap permite ampliar el arbol causal con nuevos datos de comunidad sin reentrenar una red neuronal.
- Prototipado rapido en LeRobot: el host `sandbox/lerobot_host` y la interfaz `program()` de `sandbox/lit_robot.py` facilitan experimentos en simulacion MuJoCo.
- Auditoria de politicas: al ser un arbol causal persistente con juicio `IF`, el comportamiento es inspeccionable nodo a nodo, util en entornos de investigacion que requieren trazabilidad.
- Despliegue en hardware de bajos recursos: al no requerir GPU para la inferencia del operador en C, puede ejecutarse en el propio robot o en un host modesto.
- Plataforma EarthRover: control de un rover con el mismo contrato de estado y accion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el operador en C no requiere GPU para su ejecucion.
- GPU recomendadas: no aplica para el operador; el entrenamiento se ejecuta como proceso Python/C sobre CPU (no se documentan requisitos de GPU).
- Cabe en GPU consumer: no aplica; el modelo no es una red neuronal.
- Opciones de despliegue: compilacion con `make lib` y `make demo`; host LeRobot en `sandbox/lerobot_host`; interfaz `sandbox/lit_robot.py`; inspeccion con `demo/tree_io.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (operadores deterministas de robotica) ni metricas para establecer una comparacion.

## Limitaciones y advertencias

- Es un operador de investigacion, no un controlador certificado; el propio autor exige imponer limites de velocidad, fuerza, espacio de trabajo y parada de hardware en el robot.
- El estado se limita a hashes de camara 8x8, propriocepcion e instruccion; no hay vision de alta resolucion ni contexto textual largo.
- La accion se cuantiza de forma dura segun el minimo/maximo del dataset, lo que puede limitar la precision fuera de ese rango.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica; el modelo no es linguistico.
- Licencia MIT: permite uso comercial, pero el autor advierte explicitamente contra su uso como controlador certificado.
- El repo es de 0,1 GB y tiene 0 descargas en el momento de la consulta; madurez y soporte comunitario limitados.
- No se documentan garantias de seguridad funcional ni procesos de validacion en hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/ReasoningKingdom/LITOperator
- Repositorio GitHub: https://github.com/zixi-reasoning/lit-operator
- Dataset: https://huggingface.co/datasets/lerobot/community_dataset_v3
