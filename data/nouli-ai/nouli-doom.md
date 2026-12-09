# nouli-ai/nouli-doom

## Resumen

Nouli Doom es una politica de decision entrenada con PPO para el escenario Deadly Corridor de ViZDoom a dificultad 5. Lo desarrolla Nouli AI y no es un modelo de lenguaje: se trata de una red actor de tipo perceptron multicapa con tan solo 23.435 parametros que mapea un estado estructurado del juego (un vector de 42 valores float) a una de 54 acciones conjuntas legales, descompuestas en las decisiones move, strafe, turn y fire.

El modelo resuelve un problema acotado de control en un simulador concreto: recoger la armadura verde y terminar vivo en Deadly Corridor. Su interes practico es mas bien demostrativo que general: sirve como ejemplo de export de inferencia ligero (ejecutable en CPU sobre macOS y Linux ARM64) y como pieza de un flujo de decision orquestado por la CLI propietaria de Nouli, que carga los pesos localmente mediante un servidor Python.

La relevancia del modelo es limitada fuera de ese nicho. No dispone de ventana de contexto, no procesa lenguaje natural ni imagenes y su validacion se restringe al escenario y al wrapper de estado/accion suministrados. La model card lo presenta junto a otros modelos de la familia Nouli (Guard, Route, Clause, Push) y lo compara en una grabacion concreta con una configuracion denominada Jev 1.14.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (actor PPO); entrada de 42 floats, salida sobre 54 acciones conjuntas legales |
| Parametros totales | 23.435 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; consume un vector de estado de 42 valores) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0, con avisos upstream y atribucion de dataset |
| Formato de pesos | no disponible (export de inferencia cargado por el servidor Python incluido; requiere Python 3.12) |

## Arquitectura y entrenamiento

La arquitectura es una red actor de PPO, un perceptron multicapa de 23.435 parametros que recibe un vector estructurado de 42 floats (estado del simulador) y emite decisiones discretas sobre move, strafe, turn y fire, con 54 acciones conjuntas legales posibles. El export de inferencia contiene unicamente la red actor, no el critico ni el resto del grafo de entrenamiento.

El entrenamiento combina imitacion y refuerzo: el profesor es el checkpoint `malecns49k_noconn` del modelo publico `fabiononato/doomfly-rl`, cuyas trayectorias aportaron las etiquetas. Sobre esa base se aplicaron DAgger y aprendizaje por refuerzo en simulador. La model card aclara que los pesos del profesor no son la inicializacion directa del estudiante. El pipeline declarado en Hugging Face es `reinforcement-learning` y el runtime probado es macOS y Linux ARM64 sobre CPU.

## Capacidades

- Decision de accion en ViZDoom Deadly Corridor a dificultad 5: selecciona move, strafe, turn y fire a partir de un estado estructurado.
- Consumo de estado estructurado: acepta un vector de 42 floats y devuelve una accion conjunta entre 54 legales.
- Inferencia local en CPU: el servidor Python incluido carga los pesos y ejecuta la decision sin clave de API ni servicio alojado.
- Integracion con la CLI Nouli 0.4.2: ejecuta un workflow de decision suministrado (`nouli/example-workflow.json`) contra el servidor local.
- No soporta tool calling, agentes multi-paso, generacion de texto, codigo, matematicas, vision ni audio.
- No tiene capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de politicas de refuerzo en ViZDoom: usar el modelo como linea base reproducible en Deadly Corridor a dificultad 5, con el wrapper de estado y accion suministrado, para comparar contra otras politicas bajo el mismo protocolo.
- Docencia y demostracion de PPO e imitacion: el tamano reducido (23.435 parametros) y la ejecucion en CPU permiten ilustrar el ciclo estado-accion de un actor entrenado sin infraestructura de GPU.
- Pruebas de integracion de la CLI Nouli: el ejemplo incluido devuelve una accion para un estado dado y sirve para validar el flujo servidor Python mas workflow antes de desplegar otros modelos de la familia.
- Prototipado de wrappers de estado: el vector de 42 floats y las 54 acciones conjuntas ofrecen un contrato concreto para desarrollar adaptadores de simulador y comprobar como responde la politica.
- Comparativas grabadas de setups: el material de evaluacion (`eval/results.json`, `eval/protocol.json`) permite reproducir la comparacion registrada frente a la configuracion Jev 1.14.0 en el mismo estado inicial.
- Experimentos de destilacion: al provenir de un profesor publico (`doomfly-rl`), el modelo sirve como referencia de estudiante destilado para estudiar tecnicas de imitacion y DAgger en entornos de simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe una comparacion grabada con Jev 1.14.0 fechada el 31 de octubre de 2026, en la que Nouli Doom recoge la armadura y sobrevive mientras que la ejecucion de Jev termina antes de recogerla. El propio autor advierte que se trata de un episodio seleccionado tras puntuar y que no constituye una clasificacion general de los modelos.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo se ejecuta en CPU (`python serve.py --device cpu`) y sus 23.435 parametros ocupan del orden de decenas de kilobytes en precision estandar.
- GPU recomendadas: no disponibles ni necesarias; el runtime probado es macOS y Linux ARM64 sobre CPU.
- GPU de consumo: no aplica; no se requiere GPU.
- Opciones de despliegue: servidor Python incluido (`serve.py`), CLI Nouli 0.4.2, Hugging Face CLI para descarga del repositorio en la revision `v1.0.0`, entorno Python 3.12 con `requirements.txt`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nouli Doom | 23.435 | no aplica (vector de 42 floats) | Politica PPO en ViZDoom Deadly Corridor | Apache-2.0 | Hugging Face, inferencia local en CPU |
| Doomfly RL (`fabiononato/doomfly-rl`) | no disponible | no aplica | Politica de referencia en Doom; profesor de Nouli Doom | no disponible | Hugging Face |
| Jev 1.14.0 | no disponible | no disponible | Setup comparado en la grabacion de la model card | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto o requisitos de hardware entre estas alternativas.

## Limitaciones y advertencias

- Validacion restringida a Deadly Corridor a dificultad 5 con el wrapper de estado y accion suministrado; no se establece rendimiento con pixeles ni en Doom general.
- Depende de estado estructurado y de asistencia de objetivo; no es una politica visual.
- Solo contiene la red actor del export de inferencia; no incluye el critico ni el pipeline de entrenamiento.
- No procesa lenguaje, imagenes ni audio, por lo que no debe evaluarse como modelo generativo.
- La comparacion con Jev se basa en un episodio seleccionado tras puntuar y el autor no la presenta como ranking general.
- Licencia Apache-2.0 con avisos upstream y atribucion de dataset que deben conservarse; conviene revisar las condiciones del profesor `doomfly-rl` para uso comercial.
- Requiere Python 3.12 y la CLI Nouli 0.4.2; la ejecucion de un episodio completo exige ademas el bucle del simulador que aplique acciones y proporcione cada estado siguiente.
- Riesgo de alucinacion y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero la politica puede fallar fuera de la distribucion de estados con la que fue entrenada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nouli-ai/nouli-doom
- Sitio de Nouli AI: https://nouli.ai
- Profesor Doomfly RL: https://huggingface.co/fabiononato/doomfly-rl/tree/2e58329dcdeed64107679f0ff113b024d4d2b167
- CLI Nouli 0.4.2: https://github.com/standing-desks/nouli/releases/tag/v0.4.2
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Evaluacion registrada: `eval/results.json` en el repositorio del modelo
- Protocolo y limitaciones: `eval/protocol.json` en el repositorio del modelo
- Grabacion comparativa: `assets/comparison.mp4` en el repositorio del modelo
- Modelos relacionados: https://huggingface.co/nouli-ai/nouli-guard, https://huggingface.co/nouli-ai/nouli-route, https://huggingface.co/nouli-ai/nouli-clause, https://huggingface.co/nouli-ai/nouli-push
