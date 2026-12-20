# xzpAM/AP2-VLA

## Resumen

AP²-VLA (Planning with Action Priors for Whole-Body Mobile Manipulation) es un modelo de vision-language-action (VLA) para robotica de manipulacion movil de cuerpo completo, publicado por el usuario xzpAM y derivado del modelo base USC-PSI-Lab/psi-model. Su funcion es traducir una observacion visual (una imagen RGB), una instruccion en lenguaje natural y un estado del robot de 32 dimensiones en una secuencia de 30 acciones de cuerpo completo, combinando percepcion, comprension del lenguaje y control motor en una unica politica.

El repositorio no contiene un unico modelo, sino dos checkpoints de inicializacion (pretrained-model/01 y 02) y seis politicas especificas por tarea (XMovePick, BendPick, Handover, Mobile, Tabletop y XMoveBendPick), cada una entrenada con su propio numero de actualizaciones. La arquitectura emplea flow matching para generar las acciones y un mecanismo de planificacion con "action priors" y cuatro consultas de planificacion en la inicializacion completa.

Su relevancia radica en que aborda la manipulacion movil de cuerpo completo (movimiento de base mas manipulacion de brazo) con un enfoque de planificacion explicita, un area donde la mayoria de politicas VLA se limitan a manipulacion de sobremesa. El tamano del repositorio es de 39,9 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action con flow matching y planificacion con action priors (arquitectura de politica de cuerpo completo personalizada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones son en lenguaje natural, pero no se detallan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, policy.json, statistics.json por tarea) |

## Arquitectura y entrenamiento

AP²-VLA es una politica de vision-language-action construida sobre el encoder del modelo USC-PSI-Lab/psi-model. La entrada combina una imagen RGB, una instruccion textual y un vector de estado del robot de 32 dimensiones; la salida es un chunk de 30 acciones de cuerpo completo. La generacion de acciones se realiza mediante flow matching, y la variante de inicializacion completa (pretrained-model/02) incorpora cuatro consultas de planificacion para inicializar la politica de cuerpo completo. La inicializacion 01 permite transferir las capas compartidas desde el modelo de 28 dimensiones.

El entrenamiento se organiza en seis ejecuciones independientes, una por tarea, con schedules propios: XMovePick (15.000 actualizaciones seleccionadas, con un historico que llego a 25.000 y una continuacion planificada hasta 40.000), BendPick (12.500, de las cuales 10.000 iniciales y 2.500 de continuacion), Handover (10.000), Mobile (22.500), Tabletop (10.000) y XMoveBendPick (20.000). No se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. El autor indica que los exports se verificaron contra los tensores almacenados y se reprodujeron sobre observaciones grabadas, pero no se infiere ninguna estimacion de exito por tarea a partir de esas comprobaciones.

## Capacidades

- Generacion de chunks de 30 acciones de cuerpo completo a partir de una imagen RGB, una instruccion en lenguaje natural y un estado del robot de 32 dimensiones.
- Planificacion con action priors mediante cuatro consultas de planificacion en la inicializacion completa.
- Generacion de acciones basada en flow matching.
- Soporte de seis tareas de manipulacion movil: XMovePick, BendPick, Handover, Mobile, Tabletop y XMoveBendPick.
- Transferencia de capas compartidas desde un modelo de 28 dimensiones mediante el checkpoint de inicializacion 01.
- Normalizacion y ventana de ejecucion configurables por politica mediante los ficheros statistics.json y policy.json.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Manipulacion movil de cuerpo completo en investigacion robotica: la politica Mobile, entrenada con 22.500 actualizaciones, genera chunks de 30 acciones que combinan desplazamiento de base y manipulacion, adecuada para tareas que requieren alcanzar objetos fuera del alcance del brazo.
- Recogida de objetos con desplazamiento (XMovePick): la politica XMovePick permite al robot desplazarse hasta un objeto y recogerlo a partir de una instruccion textual y una imagen RGB, integrandose en pipelines de evaluacion en simulacion.
- Recogida agachandose (BendPick): la politica BendPick, con 12.500 actualizaciones, esta orientada a tareas que requieren flexion del cuerpo para alcanzar objetos bajos.
- Transferencia de objetos entre robot y persona (Handover): la politica Handover gestiona la entrega de un objeto a un operario, util en escenarios de asistencia en entornos controlados.
- Manipulacion de sobremesa (Tabletop): la politica Tabletop cubre tareas de picking y colocacion sobre una superficie, como caso base de validacion de la arquitectura.
- Tareas combinadas de desplazamiento y flexion (XMoveBendPick): la politica XMoveBendPick, con 20.000 actualizaciones, aborda secuencias que requieren movimiento de base y flexion para recoger objetos.
- Inicializacion de nuevas politicas: los checkpoints pretrained-model/01 y 02 permiten inicializar politicas de cuerpo completo para nuevas tareas transfiriendo capas compartidas o las cuatro consultas de planificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se infiere ninguna estimacion de exito por tarea a partir de las comprobaciones de release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 39,9 GB e incluye dos checkpoints de inicializacion y seis politicas; el tamano por politica individual no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el autor proporciona un ejemplo de descarga con huggingface_hub y describe una arquitectura de politica personalizada que requiere el orden de observacion, la normalizacion y la ventana de ejecucion correspondientes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parametros de AP²-VLA que permitan una comparativa cuantitativa fiable con otras politicas VLA. La informacion disponible solo identifica el modelo base USC-PSI-Lab/psi-model como origen del encoder.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AP²-VLA | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (xzpAM/AP2-VLA) |
| USC-PSI-Lab/psi-model | no disponible | no disponible | no disponible | no disponible | Hugging Face (USC-PSI-Lab/psi-model) |
| Otras politicas VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las politicas dependen del orden de articulaciones de referencia y de la convencion de observacion del proyecto; usarlas con otra configuracion puede producir acciones incorrectas.
- No incluyen capa de seguridad de hardware; el autor recomienda evaluar en simulacion antes de considerar un despliegue real.
- El repositorio no contiene demostraciones, logs de entrenamiento, estados de optimizador ni binarios de simulador.
- No se han publicado estimaciones de exito por tarea, por lo que no hay evidencia cuantitativa de rendimiento en la informacion disponible.
- Cada politica esta entrenada para una tarea concreta; no se documenta generalizacion a tareas no vistas.
- Los idiomas soportados para las instrucciones no estan especificados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base USC-PSI-Lab/psi-model tiene su propio registro de licencia y NOTICE que deben revisarse para la procedencia y los cambios.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xzpAM/AP2-VLA
- Checkpoint de inicializacion 01: https://huggingface.co/xzpAM/AP2-VLA/tree/main/pretrained-model/01
- Checkpoint de inicializacion 02: https://huggingface.co/xzpAM/AP2-VLA/tree/main/pretrained-model/02
- AP2-VLA-XMovePick-Best: https://huggingface.co/xzpAM/AP2-VLA/tree/main/tasks/AP2-VLA-XMovePick-Best
- AP2-VLA-BendPick-Best: https://huggingface.co/xzpAM/AP2-VLA/tree/main/tasks/AP2-VLA-BendPick-Best
- AP2-VLA-Handover-Best: https://huggingface.co/xzpAM/AP2-VLA/tree/main/tasks/AP2-VLA-Handover-Best
- AP2-VLA-Mobile-Best: https://huggingface.co/xzpAM/AP2-VLA/tree/main/tasks/AP2-VLA-Mobile-Best
- AP2-VLA-Tabletop-Best: https://huggingface.co/xzpAM/AP2-VLA/tree/main/tasks/AP2-VLA-Tabletop-Best
- AP2-VLA-XMoveBendPick-Best: https://huggingface.co/xzpAM/AP2-VLA/tree/main/tasks/AP2-VLA-XMoveBendPick-Best
- Modelo base USC-PSI-Lab/psi-model: https://huggingface.co/USC-PSI-Lab/psi-model
- Registro de licencia del modelo base: https://huggingface.co/USC-PSI-Lab/psi-model/blob/ad28a8db49cce16339b4c2ab2e9556ccd9d58d5d/README.md
- NOTICE: https://huggingface.co/xzpAM/AP2-VLA/blob/main/NOTICE
- Licencia Apache-2.0: https://huggingface.co/xzpAM/AP2-VLA/blob/main/LICENSE
