# wawramos/hybrid-retrieval

## Resumen

`wawramos/hybrid-retrieval` es un repositorio experimental publicado en Hugging Face por el usuario wawramos bajo licencia Apache 2.0. No se trata de un modelo entrenado ni de un checkpoint listo para produccion, sino de un esqueleto de codigo (codebase) para experimentar con arquitecturas hibridas orientadas a tareas de retrieval (recuperacion de informacion). El autor lo describe explicitamente como un punto de partida para inspeccionar cambios de arquitectura antes de lanzar un entrenamiento completo.

El repositorio incluye un fichero Python (`finetune.py`) con la implementacion del modelo y un punto de entrada ejecutable, un `config.json` con los ajustes de arquitectura generados, un `training_args.json` con la receta de experimento por defecto y un `model.safetensors` que el propio autor califica como checkpoint de inicializacion valido solo para pruebas de humo (smoke tests), no como un modelo entrenado ni evaluado.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion temprana, con 49.600 parametros totales (un tamano minusculo, de escala "base" segun el autor) y sin resultados de benchmarks publicados. Resulta util unicamente como referencia tecnica para quienes quieran replicar o extender la propuesta de fusion tensorial aplicada a retrieval, no como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid (hibrida, con atencion flash y fusion tensorial) |
| Parametros totales | 49.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de inicializacion) |

## Arquitectura y entrenamiento

La arquitectura se etiqueta como "Hybrid" en la model card, con atencion de tipo flash, fusion mediante "tensor fusion", activacion swish y normalizacion groupnorm. No se especifica que componentes se combinan en la parte hibrida (por ejemplo, si mezcla atencion con capas recurrentes o SSM), ni se detalla el diseno de la cabeza de retrieval ni la funcion de perdida. El tamano de 49.600 parametros sugiere una implementacion de juguete o un prototipo de escala muy reducida, coherente con la descripcion de "base" y con el objetivo declarado de inspeccionar la arquitectura antes de un entrenamiento real.

En cuanto al entrenamiento, la receta por defecto usa el optimizador novograd con un schedule de warmup constante. El autor advierte de forma explicita que estos valores son puntos de partida del script y no evidencia de una ejecucion completada. No se indica numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF o DPO. El checkpoint `model.safetensors` no ha sido entrenado ni auditado, y el autor recomienda que cualquier resultado de un checkpoint futuro se documente por separado de los valores por defecto aqui incluidos.

## Capacidades

- No se declaran capacidades funcionales verificadas: el repositorio no presenta un modelo entrenado.
- El codigo esta orientado a retrieval (recuperacion de informacion), segun la etiqueta `retrieval` del repositorio.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues.
- No se declaran modos especiales (thinking, vision, audio).
- El unico uso previsto es la ejecucion de pruebas de humo y la inspeccion de la implementacion.

## Casos de uso

- Prototipado de arquitecturas de retrieval: el repositorio sirve como base para modificar la fusion tensorial y comparar variantes antes de invertir en un entrenamiento a escala.
- Pruebas de humo de pipelines de entrenamiento: `finetune.py --help` y el bloque `__main__` permiten validar que el entorno (PyTorch, dependencias) funciona antes de lanzar experimentos reales.
- Reproduccion de experimentos academicos: util para quien quiera replicar la receta novograd con warmup constante y compararla con baselines de igual capacidad, tal como sugiere el autor.
- Evaluacion controlada en Flickr30k: la model card propone usar este dataset como primera evaluacion, reportando la metrica de la tarea en al menos tres semillas y con un baseline de capacidad equivalente.
- Docencia y estudio de arquitecturas hibridas: el codigo y el `config.json` permiten examinar como se parametriza una fusion tensorial con groupnorm y swish en un contexto de retrieval.
- Integracion como plantilla interna: equipos que quieran estandarizar su esqueleto de experimentos de retrieval pueden adoptar esta estructura de ficheros (script, config, training args, checkpoint inicial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se reclama ninguna puntuacion de benchmark en el repositorio y que el checkpoint incluido no es un modelo entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 49.600 parametros, el checkpoint cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no aplica; cualquier GPU con soporte PyTorch (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el autor advierte que, al ser una implementacion personalizada, las APIs genericas de carga automatica requieren un adaptador explicito.
- Latencia y throughput estimados: no disponibles; al no ser un modelo entrenado, las mediciones carecen de sentido.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (retrieval hibrido experimental) con los que establecer una comparacion de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El checkpoint `model.safetensors` es una inicializacion sin entrenar; no produce resultados utiles en tareas reales.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, segun el propio autor.
- No se declaran sesgos conocidos, pero al no haber entrenamiento no puede evaluarse su comportamiento.
- Riesgo de alucinacion: no aplica en el sentido habitual, ya que no es un modelo generativo entrenado; el riesgo real es interpretar el repositorio como un modelo funcional.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor recomienda revisar por separado los terminos de los datos de origen si se usa con datasets externos.
- Para produccion: no apto; debe tratarse como punto de partida experimental y cualquier resultado futuro debe documentarse de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wawramos/hybrid-retrieval
