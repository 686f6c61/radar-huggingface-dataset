# Xylolabs/SmolVLA-base-Mobilint-ARIES

## Resumen

SmolVLA-base-Mobilint-ARIES es un paquete cuantizado y empaquetado para el acelerador NPU Mobilint ARIES (chips MLA100) del modelo lerobot/smolvla_base, un modelo Vision-Language-Action (VLA) compacto orientado a robotica de bajo coste. Lo publica Xylolabs (Jiyong Youn, hletrd) como proyecto comunitario independiente, no afiliado a Mobilint, y cuantiza los pesos a 8 bits con activaciones de 16 bits (W8A16) a partir del checkpoint base con commit 5e8d12a6e2.

El modelo original de LeRobot combina un codificador de vision, un modelo de lenguaje y un "action expert" que genera acciones continuas mediante flow matching a partir de imagenes multivista, estado propioceptivo e instruccion de lenguaje opcional. SmolVLA esta disenado para entrenarse en una sola GPU y desplegarse en hardware de consumo, y este paquete concreto permite ejecutar todas las capas lineales de los tres componentes en la NPU, dejando atencion, normalizaciones, activaciones y los pasos de flow matching en la CPU host.

Su relevancia ahora es practica: demuestra que un VLA puede ejecutarse en un NPU de 18,9 W con un pack de 396 MB (385 MiB en tarjeta), produciendo un chunk de 50 acciones en 0,632 s totales y manteniendo una concordancia con PyTorch FP32 de 56/64 frames dentro de 2 grados por articulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision encoder + modelo de lenguaje + action expert) con flow matching; capas lineales en NPU MLA100, atencion y norm en CPU |
| Parametros totales | no disponible (repo de 0,5 GB; pack de 396 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en formato propietario MXQPACK |
| Idiomas soportados | no disponibles (instruccion de lenguaje opcional en el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQPACK (peso cuantizado) + safetensors de host + tokenizer.json |

## Arquitectura y entrenamiento

El modelo base lerobot/smolvla_base es un Vision-Language-Action con tres componentes: un codificador visual que procesa imagenes de varias camaras, un modelo de lenguaje que interpreta la instruccion textual y un action expert que genera secuencias de acciones continuas mediante flow matching (objetivo de entrenamiento declarado en la model card: flow matching, representacion de accion continua). Las entradas son imagenes multivista, estado propioceptivo y una instruccion opcional; la salida son acciones continuas, emitidas en bloques de 50 acciones por chunk.

El paquete Mobilint ARIES es solo una transformacion de despliegue: toma el checkpoint base (commit 5e8d12a6e2) y lo cuantiza a W8A16, de modo que la NPU ejecuta todas las capas lineales de vision, lenguaje y action expert, mientras que la atencion, las normas, las activaciones y los pasos de flow matching se ejecutan en la CPU host. No hay informacion en el repositorio sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de decodificacion; la validacion reportada es de acuerdo numerico con PyTorch FP32, no de tasa de exito robotico.

## Capacidades

- Generacion de acciones roboticas continuas: devuelve chunks de 50 acciones (cinco angulos de articulacion en grados mas posicion de pinza).
- Control multimodal: consume pares de imagenes (camara superior y de muneca en el ejemplo) mas vector de estado articular.
- Condicionamiento por lenguaje: acepta una instruccion textual tipo "Pick up the cube and place it in the box".
- Ejecucion en NPU MLA100 con runtime aries-rt y simulacion en CPU mediante la bandera --cpu-sim, que reproduce los mismos resultados numericos.
- Procesamiento de datasets LeRobot: el ejemplo usa lerobot/svla_so100_pickplace y requiere el meta/stats.json del dataset propio para normalizacion.
- No dispone de razonamiento general, generacion de codigo, matematicas ni tool calling: es un modelo de politica robotica, no un asistente conversacional.

## Casos de uso

- Manipulacion pick-and-place con brazo SO-100: ejecutar politicas de recogida y colocacion sobre camaras superior y de muneca, usando la instruccion textual para seleccionar la tarea y devolviendo acciones directas al controlador.
- Despliegue en robot de bajo coste sin GPU: por su requisito de 385 MiB de memoria en tarjeta y 18,9 W de consumo, encaja en estaciones robotizadas con NPU embebida y CPU de escritorio.
- Prototipado rapido con simulacion en CPU: la bandera --cpu-sim permite validar packs y cadenas de preprocesado en servidores sin tarjeta (en torno a un minuto por chunk en 16 nucleos), antes de pasar al hardware ARIES.
- Evaluacion de cuantizacion W8A16: el paquete sirve como referencia para medir desviaciones frente a FP32 por articulacion (error maximo 3,88 grados en shoulder pan, nRMSE medio 0,027) en pipelines de robotica.
- Integracion en cadenas de aprendizaje por imitacion: punto de partida para fine-tuning sobre datasets LeRobot propios, aunque el pack final debe construirse con una herramienta aun no publicada.
- Benchmarking energetico y de latencia: comparar coste por chunk (11,9 J) en placas MLA100 frente a baselines de GPU para aplicaciones de robotica movil donde la bateria es restrictiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (tipo evaluacion de exito en LIBERO o similares) en la informacion disponible. La model card publica medidas de acuerdo numerico con PyTorch FP32 sobre 64 frames de lerobot/svla_so100_pickplace y metricas de velocidad:

| Metrica | MLA100 frente a PyTorch FP32 |
|---|---|
| Frames que pasan (primeros 5 / 15 / todos los 50 acciones) | 64 / 64 / 56 de 64 |
| Error maximo de cualquier articulacion | 3,88 grados (shoulder pan) |
| nRMSE medio de accion (unidades normalizadas) | 0,027 |

| Chunk de 50 acciones, 2 camaras, 10 pasos | MLA100 |
|---|---|
| Total, CPU host incluida | 0,632 s |
| Vision / lenguaje / action expert | 0,423 / 0,052 / 0,157 s |
| Potencia de tarjeta, energia por chunk | 18,9 W, 11,9 J |

Las medidas son medianas de 378 chunks con host Ryzen 5 9600X. El pack ocupa 396 MB y 385 MiB en memoria de tarjeta con buffers incluidos.

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES (MLA100) con runtime aries-rt 0.5.0 o superior y driver aries-open-driver.
- Memoria en tarjeta: 385 MiB con buffers incluidos; el pack en disco es de 396 MB.
- CPU host: el ejemplo mide con Ryzen 5 9600X; la opcion --cpu-sim rinde en torno a un minuto por chunk en 16 nucleos de servidor.
- GPU: no es necesaria para este paquete; no se proporcionan datos de VRAM ni de GPU recomendada para la version PyTorch del modelo base.
- Opciones de despliegue: aries-rt para la tarjeta MLA100 y reproduccion en CPU con --cpu-sim; para el modelo original, lerobot[smolvla] con SmolVLAPolicy de LeRobot.
- Latencia y throughput conocidos: 0,632 s por chunk de 50 acciones (mediana de 378 chunks, 10 pasos de flow matching); consumo de 18,9 W y 11,9 J por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/SmolVLA-base-Mobilint-ARIES | no disponible (pack 396 MB, W8A16) | no disponible | Acuerdo FP32: 56/64 frames; 0,632 s por chunk de 50 acciones | Apache 2.0 | Hugging Face, runtime aries-rt |
| lerobot/smolvla_base | no disponible | no disponible | No publicado en la informacion disponible | Apache 2.0 | Hugging Face, lerobot |
| Otros VLA del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El pack contiene el checkpoint base: cualquier politica afinada necesita su propio paquete y la herramienta de construccion no esta publicada.
- La validacion reportada mide acuerdo con PyTorch FP32, no tasa de exito robotico real; 8 de 64 frames fallan el criterio de tolerancia en el tramo completo de 50 acciones.
- Error maximo de 3,88 grados en la articulacion shoulder pan, potencialmente relevante en tareas de precision.
- Requiere el meta/stats.json del dataset LeRobot con el que se grabo el robot; usar estadisticas de otro dataset introduce sesgo de normalizacion.
- Proyecto comunitario independiente, sin afiliacion ni respaldo de Mobilint; Mobilint y ARIES son marcas registradas de Mobilint, Inc.
- Dependencia de formatos y runtime propietarios (MXQPACK, aries-rt) que limitan la portabilidad fuera del hardware MLA100.
- Licencia Apache 2.0 heredada del modelo base; revisar NOTICE para atribuciones.
- No hay informacion sobre idiomas, sesgos ni contexto; no es adecuado para tareas de lenguaje general.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolVLA-base-Mobilint-ARIES
- Modelo base: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- Dataset de evaluacion: https://huggingface.co/datasets/lerobot/svla_so100_pickplace
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- Implementacion de referencia: https://github.com/huggingface/lerobot
- Runtime aries-rt: https://github.com/XylolabsInc/mblt-open-runtime#quickstart-for-agents
- Driver ARIES: https://github.com/XylolabsInc/aries-open-driver
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/installation
