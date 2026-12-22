# StellarEdge/Auriga-Atom

## Resumen

Auriga-Atom es un modelo vision-language-action (VLA) desarrollado por StellarEdge para manipulacion bimanual en robotica. Predice los siguientes 32 pasos de movimiento de ambos brazos a partir de tres vistas de camara (cabeza y munecas izquierda y derecha), el estado del robot y una descripcion de la tarea. El checkpoint incluye el procesador, la configuracion del modelo y las estadisticas de normalizacion.

El modelo resuelve el problema de traducir instrucciones en lenguaje natural y observaciones visuales en trayectorias de accion continuas para robots con dos brazos. Es relevante porque integra percepcion visual, comprension de instrucciones jerarquicas (tarea global, subtarea y tarea atomica por brazo) y generacion de acciones en un unico modelo de 5.323.759.872 parametros (aproximadamente 5,3 mil millones) con pesos en safetensors de 21,3 GB.

Ademas, el autor distribuye un modulo opcional llamado JiL Judge (`judge.pt`, 32,6 MB) que estima la probabilidad de completar la subtarea actual, util para planificadores que ejecutan tareas de forma iterativa. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); transformer con atencion estandar (PyTorch SDPA) y atencion lineal en PyTorch; detalles internos no disponibles |
| Parametros totales | 5.323.759.872 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 segun requisitos de GPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 21,3 GB) y PyTorch (`judge.pt`, 32,6 MB, opcional) |

## Arquitectura y entrenamiento

La model card describe un modelo vision-language-action que combina tres vistas RGB (camara de cabeza y camaras de muneca izquierda y derecha), el estado del robot y hasta tres niveles de instruccion en lenguaje natural (`global_task`, `sub_task` y `atom_task` por brazo) para producir una salida de acciones de forma `(32, 26)`: 32 pasos temporales y 26 dimensiones de accion para manipulacion bimanual. La inferencia usa atencion estandar mediante PyTorch SDPA y atencion lineal implementada en PyTorch, sin extensiones CUDA adicionales.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. El modulo JiL Judge es un scorer independiente que devuelve una probabilidad de exito para la subtarea L2 actual y registra el digest SHA-256 de los pesos de accion exportados para verificar correspondencia.

## Capacidades

- Generacion de acciones bimanuales: predice 32 pasos de movimiento para ambos brazos con una salida de forma `(32, 26)`.
- Percepcion visual multi-camara: procesa simultaneamente vistas de cabeza, muneca izquierda y muneca derecha.
- Comprension de instrucciones jerarquicas: acepta tarea global, subtarea y tarea atomica por brazo; permite dejar un brazo inactivo pasando `None`.
- Integracion con estado del robot: incorpora el estado actual como entrada para la prediccion.
- Estimacion de confianza: el JiL Judge opcional devuelve una probabilidad de exito de la subtarea actual.
- Soporte de planificacion externa: disenado para recibir instrucciones de un planificador en Auriga o directamente desde Python.
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Manipulacion bimanual en simulacion: el modelo genera trayectorias de 32 pasos para tareas como recoger un bol, colocar digitos o depositar botellas, usando las tres vistas de camara y el estado del robot como entrada.
- Control de robots de investigacion en laboratorio: permite ejecutar instrucciones en lenguaje natural sobre plataformas bimanuales sin entrenar un policy especifico por tarea, gracias a la entrada de instrucciones jerarquicas.
- Planificacion con verificacion de subtareas: combinado con el JiL Judge, un planificador puede estimar la probabilidad de exito de cada subtarea y decidir si reintentar o pasar a la siguiente.
- Integracion en pipelines de robot learning: el modelo puede cargarse desde Python con `load_model` y usarse como policy en bucle cerrado dentro de entornos como RoboAtomic.
- Evaluacion offline de politicas: el checkpoint incluye normalizadores y estadisticas para reproducir inferencia sobre observaciones sinteticas o grabadas, util para validar integraciones antes de desplegar en hardware.
- Investigacion en VLA: sirve como base para experimentos de manipulacion bimanual con instrucciones por brazo, al permitir tareas atomicas independientes para izquierda y derecha.
- Despliegue con planificador externo: puede recibir instrucciones generadas por un planner en Auriga, separando la planificacion de alto nivel del control de bajo nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 21,3 GB, por lo que se necesita una GPU con al menos 24 GB de VRAM para cargar el modelo completo en BF16.
- GPU recomendadas: NVIDIA con soporte BF16; el autor indica Linux, Python 3.12 y GPU NVIDIA con BF16. No se especifican modelos concretos.
- Cabe en consumer GPU: no se indica; por el tamano de pesos (21,3 GB) no cabe en GPUs consumer de 16 GB o menos en BF16. No se documentan cuantizaciones alternativas.
- Opciones de despliegue: inferencia via PyTorch con el paquete `auriga_atom` y el repositorio de inferencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- El JiL Judge (`judge.pt`, 32,6 MB) anade un coste minimo de memoria y se ejecuta opcionalmente con `--judge`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La comparativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado; al ser un modelo de accion, los errores se manifiestan como trayectorias incorrectas o inestables en lugar de texto inventado.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; la entrada de instrucciones se documenta en ingles en los ejemplos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y atribucion.
- Requisitos de entorno: solo se documenta soporte para Linux, Python 3.12 y GPU NVIDIA con BF16; no hay soporte documentado para CPU ni para GPUs sin BF16.
- Verificacion de pesos: si se usa el JiL Judge exportado, el loader comprueba el digest SHA-256 de los pesos de accion; un desajuste invalida la estimacion de confianza.
- Dependencia de observaciones: el modelo requiere tres vistas RGB y estado del robot de la misma observacion; entradas desincronizadas o calibraciones incorrectas degradan la prediccion.
- Madurez del modelo: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/StellarEdge/Auriga-Atom
- Pagina del proyecto: https://auriga.stelledge.com/atom/
- Repositorio de inferencia: https://github.com/StellarEdge-AI/Auriga-Atom
- Repositorio Auriga (planificador): https://github.com/StellarEdge-AI/Auriga
- Repositorio RoboAtomic (simulacion): https://github.com/StellarEdge-AI/RoboAtomic
- Ejemplo de inferencia: https://github.com/StellarEdge-AI/Auriga-Atom/blob/main/examples/infer.py
- Licencia: https://huggingface.co/StellarEdge/Auriga-Atom/blob/main/LICENSE
