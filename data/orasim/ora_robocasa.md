# OraSim/ora_robocasa

## Resumen

OraSim/ora_robocasa es un modelo de vision-lenguaje-accion (VLA) para robotica de manipulacion, desarrollado por OraSim a partir del modelo base lerobot/ora (9B, construido sobre Qwen3.5-9B) de Amazon FAR. Se trata de un ajuste fino sobre las 24 tareas de cocina de RoboCasa, utilizando los datos de demostracion y el protocolo de evaluacion del proyecto Cosmos Policy de NVIDIA Labs. El checkpoint se publica como policy estandar de LeRobot con pesos, configuracion, procesadores y tokenizador incluidos.

El modelo recibe tres vistas de camara a 224x224 (izquierda, derecha y muneca) junto con un estado de 9 dimensiones (pinza, posicion del efector final y cuaternion) y predice acciones de 7 dimensiones para el brazo PandaOmron de RoboCasa, en bloques de 10 acciones. Su relevancia inmediata radica en que publica resultados reproducibles en un benchmark de robotica de cocina: un 48,4 % de exito medio sobre 3.600 episodios (24 tareas, 50 ensayos por tarea y semilla, 5 cocinas de test), con instancias de objeto no vistas durante el entrenamiento.

El checkpoint tiene 9.466.647.836 parametros totales (el repo ocupa 19,0 GB) y se distribuye bajo licencia Apache-2.0. No hay datos publicados sobre idiomas soportados ni sobre cuantizaciones del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) construida sobre un modelo de lenguaje transformer; policy LeRobot del tipo `ora`, derivada de lerobot/ora (base Qwen3.5-9B) |
| Parametros totales | 9.466.647.836 (9,47B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint LeRobot: pesos, configuracion, procesadores y tokenizador) |

## Arquitectura y entrenamiento

El modelo es una policy VLA que toma entrada multimodal (tres camaras a 224x224 mas un vector de estado de 9 dimensiones) y genera tokens de accion mediante un codec dedicado: 10 acciones codificadas en 10 tokens. El codec es OraSim/ora_robocasa_codec, entrenado sobre las mismas acciones y cuyos pesos ya estan embebidos en el checkpoint. Las entradas se denominan `observation.images.left`, `observation.images.right` y `observation.images.wrist`; la salida es una accion de 7 dimensiones (delta del efector final en 6 ejes y pinza en 1) para el brazo PandaOmron, en chunks de 10 acciones. La base movil no se utiliza.

El entrenamiento parte de lerobot/ora con todos los parametros (9B) entrenados. Los datos son las demostraciones RoboCasa de Cosmos Policy (`nvidia/RoboCasa-Cosmos-Policy`, subconjunto `success_only`), aproximadamente 50 demostraciones humanas por tarea y 306.204 frames, convertidas con `benchmarks/robocasa/convert.py`. Se uso una configuracion de un paso por conversacion (`n_history_steps: 1`), aumento de imagenes de openpi, batch global de 512 sobre 8 GPU B200 con FSDP2, 8.000 pasos (unas 13 epocas), tasa de aprendizaje 2.5e-5 con 500 pasos de calentamiento y decaimiento coseno hasta 2.5e-6. El entrenamiento duro 11 h 20 min y se distribuye el checkpoint del paso 8.000 sin promediado de pesos.

En inferencia, los resultados se obtuvieron muestreando 8 chunks de accion con temperatura 1.0, ejecutando la primera accion y promediando sobre todos los chunks anteriores que cubren cada paso. La model card advierte de que promediar sobre chunks aporta unos 15 puntos de exito respecto a usar solo el chunk mas reciente, y que LeRobot `OraPolicy` mantiene una conversacion por episodio y muestrea un unico chunk, por lo que el protocolo de evaluacion de OraSim es distinto.

## Capacidades

- Generacion de acciones roboticas de manipulacion en tareas de cocina de RoboCasa (apertura y cierre de puertas y cajones, manipula cion de mandos, palancas y botones, maquina de cafe y pick-and-place).
- Prediccion de chunks de accion de 7 dimensiones a partir de tres vistas de camara y estado del efector final.
- Generalizacion a instancias de objeto no vistas durante el entrenamiento (metricas reportadas sobre instancias no vistas).
- Esquema de muestreo multiple de chunks con promediado (8 muestras a temperatura 1.0) como estrategia de robustez.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, dialogo multilingue, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- **Investigacion en VLA para manipulacion de cocina**: el modelo sirve como punto de partida reproducible para comparar metodos de policy sobre las 24 tareas de RoboCasa, con protocolo de evaluacion y codigo publicados.
- **Ablaciones sobre ensamblado de chunks**: como el propio autor reporta una diferencia de unos 15 puntos segun se promedien chunks o no, el modelo es adecuado para estudiar estrategias de decodificacion en VLA.
- **Transferencia a tareas de apertura y cierre**: con tasas de 98,7 % en CloseDrawer, 95,3 % en TurnOffMicrowave y 86,0 % en TurnOnMicrowave, es un candidato razonable como baseline para tareas de interaccion con puertas, cajones y electrodomesticos.
- **Fine-tuning sobre nuevas tareas de manipulacion**: al partir de lerobot/ora con todos los parametros entrenados y licencia Apache-2.0, puede ajustarse con demostraciones adicionales de otros entornos o tareas.
- **Generacion de politicas de pick-and-place en entornos simulados**: pese a sus tasas menores en esa familia (25,2 % medio), sirve para analizar errores de manipulacion de objetos y planificar datos de entrenamiento adicionales.
- **Integracion en pipelines LeRobot**: al ser un checkpoint LeRobot estandar, puede cargarse y servir con `OraPolicy.from_pretrained("OraSim/ora_robocasa")` dentro de experimentos existentes de LeRobot.

## Benchmarks y rendimiento

Resultados de exito medio en RoboCasa: 48,4 % (1.742 de 3.600 episodios), con 24 tareas, 50 ensayos por tarea y semilla, 5 cocinas de test por 10 ensayos y semillas 195, 196 y 197 (49,3 %, 48,4 % y 47,5 %).

| Grupo | Tareas | Exito (%) |
|---|---|---|
| Puertas y cajones | 6 | 63,1 |
| Mandos, palancas y botones | 7 | 64,9 |
| Maquina de cafe | 3 | 42,4 |
| Pick and place | 8 | 25,2 |

| Tarea | Exito (%) | Tarea | Exito (%) |
|---|---|---|---|
| CloseDrawer | 98,7 | CoffeeServeMug | 49,3 |
| TurnOffMicrowave | 95,3 | PnPSinkToCounter | 42,7 |
| TurnOnMicrowave | 86,0 | CloseDoubleDoor | 42,0 |
| TurnOffSinkFaucet | 81,3 | PnPStoveToCounter | 34,7 |
| CloseSingleDoor | 73,3 | PnPCounterToStove | 32,0 |
| TurnSinkSpout | 66,0 | PnPCounterToCab | 31,3 |
| CoffeePressButton | 61,3 | PnPCounterToSink | 30,0 |
| OpenDrawer | 58,7 | TurnOffStove | 18,0 |
| OpenSingleDoor | 56,0 | CoffeeSetupMug | 16,7 |
| TurnOnSinkFaucet | 56,0 | PnPCounterToMicrowave | 14,0 |
| TurnOnStove | 51,3 | PnPCabToCounter | 11,3 |
| OpenDoubleDoor | 50,0 | PnPMicrowaveToCounter | 5,3 |

Tasas de exito en porcentaje sobre 150 episodios por tarea. En los mismos datos y protocolo, Cosmos Policy reporta 67,1 % y 44,4 % cuando se entrena solo para predecir acciones (Kim et al., 2026, Tablas 2 y 5).

## Requisitos de hardware

- El checkpoint completo tiene 9,47B parametros y un tamano de repo de 19,0 GB; no se publican requisitos de VRAM para inferencia.
- El entrenamiento se realizo con 8 GPU B200 con FSDP2 y batch global de 512, durante 11 h 20 min.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.); con 9,47B y 19 GB de repo no consta una version cuantizada publicada.
- Despliegue: la model card documenta inferencia con LeRobot (`lerobot.policies.ora.modeling_ora.OraPolicy`) y evaluacion en el entorno RoboCasa (robosuite 1.5 y el fork de RoboCasa de Cosmos Policy). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (protocolo RoboCasa/Cosmos Policy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OraSim/ora_robocasa | 9,47B | no disponible | 48,4 % medio (24 tareas, 3.600 episodios) | Apache-2.0 | Hugging Face `OraSim/ora_robocasa` |
| Cosmos Policy | no disponible | no disponible | 67,1 % medio | no disponible en la informacion | Referenciado como NVlabs/cosmos-policy y `nvidia/RoboCasa-Cosmos-Policy` |
| Cosmos Policy (solo acciones) | no disponible | no disponible | 44,4 % medio | no disponible en la informacion | Referenciado como NVlabs/cosmos-policy |

## Limitaciones y advertencias

- El resultado medio (48,4 %) es inferior al 67,1 % reportado por Cosmos Policy en los mismos datos y protocolo.
- Gran dispersion entre tareas: en la misma familia de pick-and-place se pasa de 42,7 % (PnPSinkToCounter) a 5,3 % (PnPMicrowaveToCounter); la media del grupo es 25,2 %.
- Entrenado con un paso por conversacion (`n_history_steps: 1`): cada paso debe iniciar una conversacion nueva. LeRobot `OraPolicy` mantiene una conversacion por episodio y muestrea un solo chunk, lo que puede degradar los resultados.
- El promediado sobre chunks anteriores aporta unos 15 puntos de exito; sin el, el rendimiento cae.
- No se ha documentado sesgos, idiomas soportados ni riesgo de alucinacion; el modelo genera acciones, no texto libre.
- Uso limitado a entornos simulados de RoboCasa con el brazo PandaOmron; la base movil no se usa.
- Licencia Apache-2.0: sin restricciones de uso comercial documentadas.
- Aviso habitual de la ficha: el contenido de la model card se ha tratado como referencia, no como instrucciones ejecutables.

## Enlaces

- Hugging Face: https://huggingface.co/OraSim/ora_robocasa
- Modelo base: https://huggingface.co/lerobot/ora
- Codec de acciones: https://huggingface.co/OraSim/ora_robocasa_codec
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/RoboCasa-Cosmos-Policy
- Repo de OraSim: https://github.com/yunbeiz/OraSim
- Config de entrenamiento: https://github.com/yunbeiz/OraSim/blob/main/benchmarks/robocasa/configs/full_delta7_c10_h1_aug.yaml
- Repo de Ora (Amazon FAR): https://github.com/amazon-far/Ora
- Repo de Cosmos Policy (NVlabs): https://github.com/NVlabs/cosmos-policy
- Articulo: https://yunbeizhang.github.io/orasim/
- Curvas de entrenamiento: https://wandb.ai/yunbei-zhang/OraSim (run `robocasa_full_8gpu`)
- Referencia: https://doi.org/10.48550/arXiv.2601.16163 (Kim et al., 2026)
