# tencent/Hy-Embodied-Apexio-1.0-m-umt5

## Resumen

Hy-Embodied-Apexio-1.0-m-umt5 es el checkpoint preentrenado de la familia Hy-Embodied-Apexio-1.0 (Hy-Apexio), desarrollada por Tencent Robotics X, Futian Laboratory y el equipo Tencent Hy. No es un modelo de lenguaje generalista: es el núcleo PerAction de un agente encarnado (embodied agent) que genera acciones motoras sobre un espacio de estado-acción de cuerpo completo de 100 dimensiones denominado pose100, compartido por todas las morfologías usadas en el preentrenamiento.

El modelo combina un Mixture-of-Transformers de 3,26 B de parámetros en el núcleo PerAction (anchura 1664, profundidad 28, 26 cabezas, con expertos de Percepción, Acción y Predicción) con un codificador UMT5-small recortado a un vocabulario de 32 000 tokens y congelado, que actúa como Cognition-Sys1 y se lee mediante un pool Perceiver de profundidad 2. Su propósito es servir de punto de partida para postentrenamiento en un robot concreto: se recortan las proyecciones de 100 dimensiones a la morfología del robot y se ajusta con demostraciones en formato LeRobot v3.

Es relevante porque propone una separación explícita entre cognición (instrucción en lenguaje) y acción motora, con latencia de acción de 28,1 ms para el tier `m`, y publica toda la familia de checkpoints (nano, s, m) con distintas configuraciones de Cognition-Sys1 bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (nucleo PerAction) + UMT5-small-trim32k congelado como Cognition-Sys1 con pool Perceiver de profundidad 2 |
| Parametros totales | 2.966.841.821 (pesos completos en el Hub); 3,26 B en el nucleo PerAction segun la model card |
| Parametros activos | no disponible (MoE por expertos de Percepcion/Accion/Prediccion; no se detalla el numero de activos) |
| Longitud de contexto | no disponible (el codificador UMT5 usa vocabulario recortado a 32k tokens; no se indica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, format_version 4) |

## Arquitectura y entrenamiento

El nucleo PerAction es un Mixture-of-Transformers de anchura 1664 y profundidad 28 con 26 cabezas de atencion, organizado en tres tipos de expertos con multiplicadores de FFN distintos: Percepcion (4), Accion (6) y Prediccion (2). El componente Cognition-Sys1 es un codificador UMT5-small con vocabulario recortado a 32 000 tokens (35 M de parametros) cuyo objetivo se lee con un Perceiver pool de profundidad 2 sobre la instruccion; en esta variante `-umt5` el codificador esta congelado y sus tokens de objetivo se cachean fuera del bucle de control, de modo que la latencia del bucle no incluye la codificacion de la instruccion.

El modelo se entrena desde cero sobre el espacio de estado-accion pose100 de 100 dimensiones, compartido por todas las morfologias del preentrenamiento, lo que permite transferir a un robot objetivo recortando las proyecciones. La model card menciona flow-matching entre las etiquetas del modelo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El checkpoint publicado es preentrenado: las cabezas de lectura arrancan sin entrenar, tal y como las inicia el postentrenamiento.

## Capacidades

- Generacion de acciones motoras de cuerpo completo en el espacio pose100 (100 dimensiones) a partir de instrucciones en lenguaje.
- Nucleo de agente encarnado con expertos diferenciados de percepcion, accion y prediccion dentro de un Mixture-of-Transformers.
- Codificacion de instrucciones en lenguaje mediante UMT5-small con vocabulario recortado a 32k tokens, cacheada fuera del bucle de control.
- Adaptacion a morfologias concretas mediante recorte de proyecciones (`apexio-peraction checkpoint init --embodiment`) y postentrenamiento con demostraciones LeRobot v3.
- Latencia de accion de 28,1 ms en el tier `m` segun la tabla de la familia.
- No es un modelo de chat ni de generacion de texto libre: la model card lo etiqueta como text-only en el sentido de que su entrada cognitiva es texto, no de que sea un LLM conversacional.
- Soporte de tool calling, razonamiento multi-paso o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Manipulacion robotica de proposito general: el modelo se postentrena con demostraciones del robot objetivo para generar trayectorias de cuerpo completo en pose100, aprovechando que el preentrenamiento cubre multiples morfologias.
- Investigacion en agentes encarnados: sirve como referencia de capacidad text-only de la familia, util para aislar el efecto del codificador cognitivo (UMT5 congelado frente a HY-Embodied-0.5 o RynnBrain1.1 entrenados).
- Control en bucle cerrado con requisitos de baja latencia: los 28,1 ms de latencia de accion del tier `m` permiten frecuencias de control de decenas de hercios, y el cacheo de los tokens de objetivo saca la codificacion de la instruccion del bucle.
- Benchmarking en simulacion: la model card documenta una receta de postentrenamiento sobre RoboTwin 2.0 con la morfologia `robotwin_joint14`, replicable para comparar variantes de la familia.
- Desarrollo de pipelines de postentrenamiento: el repositorio incluye `apexio-peraction` con CLI de entrenamiento distribuido (`torchrun`), util para equipos que quieran integrar su propio dataset LeRobot v3.
- Prototipado de robots personalizados: el flujo de recorte de proyecciones a una embodiment propia (yaml de morfologia) permite adaptar el checkpoint a hardware no incluido en el preentrenamiento.
- Ablaciones de arquitectura: al estar disponibles tiers nano (0,47 B, 7,8 ms), s (1,46 B, 17,5 ms) y m (3,26 B, 28,1 ms), se puede estudiar el compromiso entre capacidad y latencia en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento proporcionada es la latencia de accion por tier en la tabla de la familia (7,8 ms para nano, 17,5 ms para s, 28,1 ms para m).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el repo ocupa 6,1 GB y los pesos estan en bf16 con 2,97 B de parametros, lo que situa la carga de pesos en torno a 6 GB en bf16; el codificador UMT5 recortado anade 35 M de parametros.
- GPU recomendadas: no disponible en la informacion proporcionada. El ejemplo de carga usa `device="cuda"` con `dtype=torch.bfloat16`.
- Cabe en GPU de consumo: no confirmado, pero el tamano de pesos en bf16 (aproximadamente 6 GB) es compatible con GPU de consumo con 8 GB o mas de VRAM; no hay datos oficiales al respecto.
- Opciones de despliegue: el paquete oficial `apexio-peraction` del repositorio de GitHub; el postentrenamiento documentado usa `torchrun --nproc_per_node 8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Dependencia adicional: el codificador DINOv3 es un repositorio con acceso restringido y requiere iniciar sesion con una cuenta autorizada por Meta (`hf auth login`).
- Latencia: 28,1 ms de latencia de accion para el tier `m`. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tier | Cognition-Sys1 | Parametros PerAction | Latencia de accion | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-m-umt5 (este) | m | UMT5-small-trim32k (congelado) | 3,26 B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | HY-Embodied-0.5 (entrenado) | 3,26 B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-umt5 | s | UMT5-small-trim32k (entrenado) | 1,46 B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-nano-umt5 | nano | UMT5-small-trim32k (congelado) | 0,47 B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin | m | HY-Embodied-0.5 (entrenado) | 3,26 B | 28,1 ms | Apache-2.0 |

La comparativa se limita a los miembros de la propia familia, que son los unicos modelos con datos en la informacion proporcionada. La diferencia clave entre variantes es el codificador cognitivo (UMT5 congelado o entrenado frente a HY-Embodied-0.5 o RynnBrain1.1) y el tier de capacidad. No hay datos de modelos de terceros comparables en la informacion disponible.

## Limitaciones y advertencias

- Es un checkpoint preentrenado, no un modelo listo para produccion: las cabezas de lectura arrancan sin entrenar y requieren postentrenamiento con demostraciones del robot objetivo.
- El espacio de accion es pose100 (100 dimensiones); usar el modelo con una morfologia distinta exige recortar las proyecciones con `apexio-peraction checkpoint init --embodiment`.
- El codificador UMT5 esta congelado en esta variante, por lo que la representacion de instrucciones no se adapta durante el postentrenamiento; las variantes `-hy05` y `-rynn1.1` usan codificadores entrenados.
- Dependencia de un repositorio con acceso restringido (DINOv3, con autorizacion de Meta) para el flujo de uso documentado.
- No se documentan idiomas soportados ni sesgos conocidos; la evaluacion de robustez linguistica no esta disponible.
- Riesgo de alucinacion en el sentido habitual de los LLM no aplica directamente, pero no hay datos publicados sobre tasas de exito en tareas de manipulacion ni sobre generalizacion fuera de las morfologias de preentrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el uso de DINOv3 puede estar sujeto a los terminos de Meta, no detallados en la informacion disponible.
- Los datos de la ficha provienen de una model card con fecha de 2026 y un arXiv asociado (2612.13810); no se han podido verificar resultados de benchmarks independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-umt5
- Coleccion de la familia: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Paper (arXiv): https://arxiv.org/abs/2612.13810
- Codigo en GitHub: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Documentacion de postentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Pagina del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Checkpoints hermanos: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05, https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05, https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05, https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1, https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-umt5, https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-umt5, https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
