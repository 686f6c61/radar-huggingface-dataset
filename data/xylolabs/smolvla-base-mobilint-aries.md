# Xylolabs/SmolVLA-base-Mobilint-ARIES

## Resumen

SmolVLA-base-Mobilint-ARIES es un paquete cuantizado del modelo lerobot/smolvla_base, un modelo Vision-Language-Action (VLA) compacto desarrollado por Hugging Face dentro del ecosistema LeRobot para robotica asequible. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Mobilint, Inc., y esta empaquetado para ejecutarse sobre la tarjeta NPU Mobilint ARIES (MLA100).

El modelo recibe imagenes multi-vista, el estado propioceptivo del robot y, opcionalmente, una instruccion en lenguaje natural, y devuelve acciones continuas (cinco angulos de articulacion en grados y posicion del gripper) en bloques de 50 acciones generadas mediante flow matching. El paquete usa pesos de 8 bits y activaciones de 16 bits (W8A16) en formato propietario mxqpack: la NPU ejecuta todas las capas lineales del codificador visual, del modelo de lenguaje y del experto de acciones, mientras que la atencion, las normalizaciones, las activaciones y los pasos de flow matching se ejecutan en la CPU del host.

Su relevancia actual radica en que permite desplegar inferencia de un VLA en hardware NPU de bajo consumo: un bloque de 50 acciones con dos camaras y 10 pasos de flow matching tarda 0,632 s en total con una potencia de tarjeta de 18,9 W, y el paquete ocupa 396 MB en disco y 385 MiB en memoria de tarjeta. El checkpoin base esta pensado para fine-tuning sobre casos de uso concretos, no como politica lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con codificador visual, modelo de lenguaje y experto de acciones; objetivo de entrenamiento por flow matching |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (pesos de 8 bits, activaciones de 16 bits); formato mxqpack |
| Idiomas soportados | no disponibles (el modelo admite instruccion opcional en lenguaje natural, sin lista de idiomas publicada) |
| Licencia | xylolabs-proprietary-1.0 para los archivos compilados y textos; Apache 2.0 para el modelo original |
| Formato de pesos | mxqpack (pesos compilados para NPU) mas safetensors en el host (smolvla_host.safetensors) y tokenizer.json |

## Arquitectura y entrenamiento

El padre del modelo, SmolVLA (paper arXiv:2506.01844), es una arquitectura VLA compacta disenada para robotica asequible, entrenable en una sola GPU y desplegable en hardware de consumo. Combina tres componentes: un codificador visual que procesa imagenes de varias camaras, un modelo de lenguaje que condiciona la tarea mediante instrucciones opcionales y un experto de acciones que genera trayectorias continuas mediante flow matching. Las entradas son imagenes multi-vista, estado propioceptivo y lenguaje opcional; la salida son acciones continuas. El modelo base se distribuye como punto de partida para fine-tuning sobre el caso de uso concreto de cada robot.

En esta variante de Xylolabs, el modelo original se compila a W8A16 para la NPU MLA100 de Mobilint ARIES. La NPU ejecuta todas las capas lineales de los tres componentes, mientras que la atencion, las normalizaciones, las activaciones y los pasos de flow matching se ejecutan en la CPU del host. El paquete usa el checkpoint lerobot/smolvla_base con revision 5e8d12a6e2. No se han publicado detalles sobre el dataset de entrenamiento del modelo original ni sobre el proceso de cuantizacion mas alla de la precision indicada.

## Capacidades

- Generacion de acciones continuas para control robotico: bloques de 50 acciones con cinco angulos de articulacion en grados y posicion del gripper.
- Entrada multimodal: imagenes multi-vista (por ejemplo, camara superior y camara de muneca), estado propioceptivo del robot e instruccion opcional en lenguaje natural.
- Condicionamiento por tarea mediante lenguaje: la instruccion se pasa con el flag --task en la CLI de aries-rt.
- Soporte de multiples pasos de flow matching (configurados a 10 pasos en el ejemplo publicado).
- Inferencia en NPU (MLA100) o simulacion en CPU (--cpu-sim), que reproduce los mismos resultados de NPU en unos minutos sobre 16 nucleos de servidor.
- Integracion con el ecosistema LeRobot mediante la libreria mobilint y el runtime aries-rt (v0.5.0 o posterior).
- Capacidad de fine-tuning: el checkpoint base esta disenado para adaptarse a cada robot usando las estadisticas (meta/stats.json) del dataset LeRobot propio.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision generica, audio ni otros modos de razonamiento.

## Casos de uso

- Automatizacion de pick-and-place en brazos SO-100: el modelo ha sido evaluado sobre 64 fotogramas reales del dataset lerobot/svla_so100_pickplace y genera bloques de 50 acciones a partir de dos camaras y del estado articular, lo que permite controlar el brazo con una instruccion como "Pick up the cube and place it in the box".
- Inferencia en robotica de bajo consumo: con 18,9 W de potencia de tarjeta y 11,9 J por bloque de 50 acciones, es adecuado para robots moviles o estaciones de laboratorio con restricciones energeticas donde no se puede instalar una GPU de datacenter.
- Prototipado rapido de politicas de manipulacion: el checkpoint base se puede entrenar con los datos grabados por el propio robot en formato LeRobot y despues cuantizar a mxqpack para ejecutar en la NPU, sin reentrenar desde cero.
- Investigacion academica en VLA con presupuesto limitado: al caber en 385 MiB de memoria de tarjeta y 396 MB de paquete, permite experimentar con modelos vision-language-action en universidades y laboratorios sin acceso a clusters de GPU.
- Desarrollo sin hardware: el modo --cpu-sim reproduce los resultados de NPU en CPU (en torno a un minuto sobre 16 nucleos de servidor), lo que facilita la integracion en pipelines de CI y la depuracion fuera del robot fisico.
- Control de manipuladores con multiples vistas de camara: soporta pares de imagenes (por ejemplo, camara superior y camara de muneca) como entrada, lo que encaja con configuraciones tipicas de laboratorio de dos camaras.
- Evaluacion comparativa de cuantizaciones: las metricas publicadas (nRMSE medio de 0,027, error maximo de 3,88 grados en el hombro) permiten comparar esta cuantizacion W8A16 con la inferencia en PyTorch FP32 para estudiar el impacto de la cuantizacion en acciones roboticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad numerica frente a PyTorch FP32 y de velocidad:

| Metrica (MLA100 frente a PyTorch FP32) | Valor |
|---|---|
| Fotogramas superados, primeras 5 / 15 / todas las 50 acciones | 64 / 64 / 56 de 64 |
| Error maximo de cualquier articulacion | 3,88 grados (shoulder pan) |
| nRMSE medio de accion (unidades normalizadas) | 0,027 |

Criterio de superacion de fotograma: todas las articulaciones del brazo dentro de 2 grados y el gripper dentro de 5 puntos respecto a PyTorch FP32. Las metricas miden acuerdo con PyTorch, no tasa de exito del robot.

| Velocidad: un bloque de 50 acciones, 2 camaras, 10 pasos | MLA100 |
|---|---|
| Total, CPU del host incluida | 0,632 s |
| Vision / lenguaje / experto de acciones | 0,423 / 0,052 / 0,157 s |
| Potencia de tarjeta y energia por bloque | 18,9 W, 11,9 J |

Mediana sobre 378 bloques con un host Ryzen 5 9600X.

## Requisitos de hardware

- Inferencia principal en NPU Mobilint ARIES (MLA100) con el runtime aries-rt v0.5.0 o posterior y el driver aries-open-driver.
- Memoria de tarjeta: 385 MiB, incluidos los buffers; tamano del paquete en disco: 396 MB.
- Host de referencia en las mediciones: CPU Ryzen 5 9600X. La atencion, las normalizaciones, las activaciones y los pasos de flow matching se ejecutan en la CPU del host.
- Sin tarjeta NPU: el flag --cpu-sim reproduce los resultados de NPU en CPU en torno a un minuto sobre 16 nucleos de servidor.
- GPU dedicadas (A100, H100, RTX 4090, etc.): no aplica para este paquete mxqpack, disenado para NPU MLA100; no se dispone de requisitos de VRAM para la version original lerobot/smolvla_base en la informacion proporcionada.
- Opciones de despliegue: runtime movilint aries-rt con el modelo compilado; la libreria mobilint esta indicada como libreria del modelo. Para el modelo original, la model card del padre referencia lerobot[smolvla] sobre PyTorch.
- Latencia y throughput: 0,632 s por bloque de 50 acciones en MLA100 con host Ryzen 5 9600X; 18,9 W y 11,9 J por bloque. No se han publicado metricas de throughput en formatos GGUF, vLLM, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/SmolVLA-base-Mobilint-ARIES | no disponible | no disponible | nRMSE 0,027 y 56/64 fotogramas dentro de tolerancia frente a FP32; 0,632 s por bloque en MLA100 | xylolabs-proprietary-1.0 (compilados) y Apache 2.0 (original) | Hugging Face; runtime aries-rt y driver aries-open-driver |
| lerobot/smolvla_base | no disponible | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face y LeRobot |
| Otros VLA comparables (por ejemplo, variantes cuantizadas para hardware dedicado) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion disponible modelos comparables adicionales con datos de rendimiento publicados en la misma categoria (VLA compactos cuantizados para hardware dedicado).

## Limitaciones y advertencias

- Licencia restrictiva: los archivos compilados y textos asociados estan bajo Xylolabs Proprietary License 1.0, con restricciones para uso comercial que deben revisarse antes de integrarlo en productos; el modelo original subyacente es Apache 2.0.
- Proyecto comunitario independiente: no esta afiliado, avalado ni patrocinado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas de Mobilint, Inc.
- Dependencia de hardware especifico: el paquete mxqpack solo se ejecuta en la NPU MLA100 con aries-rt y aries-open-driver; fuera de ese entorno la inferencia en NPU no es posible y la alternativa es la simulacion en CPU.
- El checkpoint es base, no una politica lista para produccion: requiere fine-tuning con datos propios del robot y las estadisticas meta/stats.json del dataset LeRobot correspondiente.
- Fidelidad imperfecta frente a FP32: 8 de 64 fotogramas no superan la tolerancia en el conjunto completo de 50 acciones, con un error maximo de 3,88 grados en el hombro; las metricas medidas no equivalen a tasa de exito del robot.
- Idiomas y contexto: no se han publicado la lista de idiomas soportados ni la longitud de contexto del modelo.
- Riesgo de alucinacion y sesgos: no se ha publicado informacion especifica sobre sesgos o tasas de alucinacion del modelo original ni de esta cuantizacion.
- No se dispone de informacion sobre el dataset de entrenamiento del modelo original, lo que limita la evaluacion de riesgos de generalizacion fuera de la distribucion de datos roboticos vista en entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolVLA-base-Mobilint-ARIES
- Modelo original: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/smolvla-base-mobilint-aries/
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- Implementacion de referencia LeRobot: https://github.com/huggingface/lerobot
- Runtime mblt-open-runtime: https://github.com/XylolabsInc/mblt-open-runtime#quickstart-for-agents
- Driver aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/main
- Dataset de evaluacion: https://huggingface.co/datasets/lerobot/svla_so100_pickplace
- Documentacion de instalacion de LeRobot: https://huggingface.co/docs/lerobot/installation
- Benchmark detallado: BENCHMARKS.md en el repositorio del modelo
- Licencia y avisos: LICENSE, LICENSE-ORIGINAL y NOTICE en el repositorio del modelo
