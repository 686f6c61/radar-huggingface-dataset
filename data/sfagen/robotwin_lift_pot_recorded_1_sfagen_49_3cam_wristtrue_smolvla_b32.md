# SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristtrue_smolvla_b32

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face que combina un codificador visual, un modelo de lenguaje pequeno y una cabeza de accion para control robotic. Esta ficha concreta corresponde a un fine-tuning publicado por el usuario SFAgen sobre el modelo base `lerobot/smolvla_base`, orientado a una tarea especifica de manipulacion bimanual: levantar una olla redonda con asas usando ambos brazos.

El modelo consume observaciones de estado articular de 6 dimensiones y tres camaras RGB de 256x256 (una vista superior y dos muñecas), y produce un vector de accion de 14 dimensiones que controla las articulaciones del robot. Pertenece al ecosistema LeRobot y se distribuye en formato safetensors con licencia Apache 2.0, lo que permite uso comercial.

Con aproximadamente 450 millones de parametros, SmolVLA busca demostrar que un VLA puede ejecutarse en hardware de consumo con costes computacionales reducidos manteniendo un rendimiento competitivo. Es relevante en el contexto del creciente interes por politicas de imitacion accesibles y reutilizables, aunque este repositorio concreto tiene 0 descargas y 0 likes, por lo que su relevancia practica es limitada y debe considerarse un experimento de fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA, con codificador visual, modelo de lenguaje y cabeza de accion; detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |
| Tamano del repositorio | 0,9 GB |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | arm (brazo) |
| Camaras | cam_high, cam_left_wrist, cam_right_wrist |
| Entrada de estado | observation.state, shape (6,) |
| Entrada de imagenes | 3 x (3, 256, 256) |
| Salida de accion | action, shape (14,) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion presentado en el articulo arXiv:2506.01844. La arquitectura combina un codificador visual que procesa las imagenes de camaras, un modelo de lenguaje que incorpora la instruccion textual de la tarea y un modulo de accion que genera el vector de control. La model card describe el modelo como compacto y eficiente, disenado para lograr rendimiento competitivo con costes computacionales reducidos y despliegue en hardware de consumo. Los detalles internos del bloque de lenguaje, el tipo de atencion y el numero de capas no estan disponibles en la informacion proporcionada.

Este repositorio es un fine-tuning de `lerobot/smolvla_base` entrenado con LeRobot 0.6.2 sobre el dataset `SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristtrue`. El dataset contiene 50 episodios, 6231 frames a 30 FPS y una unica tarea: "Raise the round kitchenpot with handles using both arms". La configuracion de entrenamiento fue de 20000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se indica en la informacion disponible si hubo RLHF, DPO u otras fases de ajuste, ni la composicion completa del dataset de preentrenamiento del modelo base.

## Capacidades

- Generacion de acciones de control robotic a partir de observaciones visuales y de estado articular.
- Procesamiento de tres flujos de imagen simultaneos (vista superior y dos muñecas) a 256x256.
- Condicionamiento por instruccion textual de tarea ("Raise the round kitchenpot with handles using both arms").
- Manipulacion bimanual: la salida de 14 dimensiones corresponde a las articulaciones de un brazo doble.
- Integracion nativa con el ecosistema LeRobot para rollout y reentrenamiento.
- No dispone de capacidades de generacion de texto general, razonamiento simbolico, codigo, matematicas, tool calling, agentes ni vision general fuera del bucle de control.
- No se documentan capacidades multilingues ni modo de razonamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Automatizacion de tareas de pick-and-place en laboratorio: el modelo permite ejecutar la tarea de levantar una olla con asas en un brazo simulado o real del tipo arm, sustituyendo la programacion manual de trayectorias por una politica aprendida.
- Investigacion en imitation learning: sirve como referencia para reproducir el flujo completo de LeRobot (grabacion de datos, entrenamiento y rollout) sobre un dataset pequeno de 50 episodios.
- Benchmark de fine-tuning de VLA: al estar construido sobre `lerobot/smolvla_base`, permite comparar el efecto de distintos datasets y semillas sobre una tarea acotada.
- Prototipado de politicas en hardware de consumo: con 450 millones de parametros y un repositorio de 0,9 GB, es viable cargar el modelo en una GPU de gama media para pruebas de laboratorio.
- Generacion de datos sinteticos y evaluacion de robustez: la politica puede ejecutarse en simuladores compatibles con el formato de observaciones de LeRobot para medir tasas de exito bajo perturbaciones de posicion o iluminacion.
- Docencia y formacion en robotica: el modelo y su dataset de 6231 frames ofrecen un ejemplo completo y de bajo coste para explicar el ciclo de vida de una politica VLA.
- Integracion en pipelines de evaluacion continua: el comando `lerobot-rollout` permite lanzar ejecuciones de duracion fija (por ejemplo 60 segundos) para medir consistencia entre checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors de 0,9 GB, se estima que la carga en precision nativa requiere del orden de 1 a 2 GB de VRAM, aunque no se confirma en la documentacion.
- GPU recomendadas: la model card afirma que SmolVLA puede desplegarse en hardware de consumo, pero no enumera modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: si, segun la descripcion generica de SmolVLA; no se especifica que tarjetas exactas.
- Opciones de despliegue: LeRobot (comando `lerobot-rollout` con `--strategy.type=base`), con soporte de `--policy.device=cuda` para entrenamiento; no se documentan vLLM, llama.cpp, Ollama ni TGI para este tipo de politica.
- Latencia y throughput: no disponibles.
- Entrenamiento: configuracion documentada de 20000 pasos con batch size 32 en dispositivo CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_lift_pot_..._smolvla_b32 | 450.046.176 | no disponible | Levantar olla bimanual (tarea unica) | apache-2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible | no disponible | Base VLA para fine-tuning | no disponible en la informacion | Hugging Face |
| Otros modelos VLA de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la informacion proporcionada como para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Politica especializada en una unica tarea ("Raise the round kitchenpot with handles using both arms") y un unico tipo de robot (arm); no generaliza a otras tareas sin reentrenamiento.
- Entrenada con solo 50 episodios y 6231 frames, lo que limita la diversidad de posiciones, iluminacion y distractores vistos durante el entrenamiento.
- No hay resultados de evaluacion publicados; se desconoce la tasa de exito real en robot fisico.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existe riesgo de acciones erroneas o inestables fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no disponibles; el modelo solo se condiciona a una instruccion de tarea fija.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de LeRobot deben verificarse por separado.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (2026-12-31), por lo que no existe validacion comunitaria ni evidencia de robustez.
- Los nombres de camaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) deben coincidir con las claves de observacion entrenadas; un desajuste en la configuracion de camaras invalida la inferencia.
- La configuracion de rollout de ejemplo muestra solo dos camaras, mientras que el modelo espera tres flujos visuales; debe revisarse la configuracion antes de ejecutar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristtrue_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristtrue
- Articulo SmolVLA (arXiv:2506.01844): https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristtrue
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
