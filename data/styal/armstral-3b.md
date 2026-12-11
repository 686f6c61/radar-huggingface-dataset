# styal/Armstral-3B

## Resumen

Armstral-3B es un modelo vision-language-action (VLA) derivado de Ministral-3-3B-Reasoning-2512, desarrollado por el usuario styal y entrenado con el framework Halo para la competicion White Circle Halo, en la categoria `ft-mistral`. Su proposito es controlar un brazo robotico SO-101 de seis ejes a partir de una unica camara fija: el modelo observa la imagen, nombra un pixel objetivo y el controlador externo se encarga de estimar la geometria de la camara, proyectar el rayo y resolver las articulaciones. Es, por tanto, un modelo de seleccion de punto de agarre expresado en coordenadas de imagen, no un controlador de bajo nivel.

El modelo responde un objeto JSON por turno con acciones como `pick`, `push`, `place` o `done`, acompanado de un bloque de texto con etiquetas think en la primera decision de cada tarea. Con 3.849.090.048 parametros totales y pesos en safetensors de aproximadamente 7,7 GB, se distribuye bajo licencia Apache 2.0 y es compatible con la libreria transformers mediante `AutoModelForImageTextToText`.

Su relevancia es acotada pero concreta: demuestra que un modelo de 3B de parametros puede aprender a apuntar a objetos con un error medio de 12,5 pixeles en tareas held-out, frente a los 134,5 pixeles del modelo base sin ajuste. No obstante, el autor documenta limitaciones severas en la fase de agarre y advierte que todo el trabajo se ha realizado en simulacion MuJoCo, sin transferencia a hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (derivada de Mistral 3 / Ministral 3) |
| Parametros totales | 3.849.090.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor sugiere bfloat16 o float16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | mistralai/Ministral-3-3B-Reasoning-2512 |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 7,7 GB |

## Arquitectura y entrenamiento

Armstral-3B parte de la arquitectura de Ministral 3, un transformer multimodal de 3B de parametros con capacidades de razonamiento. El ajuste se ha realizado con el framework Halo para la competicion White Circle Halo, en la categoria `ft-mistral`, sobre tareas de manipulacion robotica con el brazo SO-101 en simulacion. El modelo no almacena calibracion de camara en los pesos: el controlador estima la pose de la camara a partir del propio movimiento del brazo, lanza un rayo a traves del pixel elegido por el modelo, localiza el punto en la mesa y resuelve las articulaciones.

El entrenamiento se evaluo con teacher forcing sobre episodios held-out, alcanzando un 98,3% de coincidencia de secuencia completa frente al 77,5% del modelo base. En bucle cerrado sobre 92 tareas puntuadas, el rendimiento por accion fue del 77,2% (33/44 en `push`, 7/16 en `pick`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO especificas para este ajuste.

## Capacidades

- Generacion de acciones de manipulacion en formato JSON con coordenadas de pixel: `pick`, `push` (con direccion `toward`), `place` y `done`.
- Razonamiento de escena breve: la primera decision de cada tarea incluye un bloque con etiquetas think con una frase sobre la escena y una linea de plan.
- Planificacion multi-turno: mantiene coherencia a lo largo de episodios completos (98,3% de coincidencia de secuencia con teacher forcing).
- Percepcion visual para localizacion de objetos: apunta a objetos con un error medio de 12,5 pixeles en tareas held-out.
- Control de brazo robotico de 6 ejes (SO-101) mediante seleccion de punto en imagen.
- Integracion con LeRobot y el ecosistema SO-101.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes genericos: no disponible (el modelo esta especializado en la tarea VLA).
- Capacidades multilingues: no disponible.
- Vision: si (entrada image-text-to-text).
- Audio: no.

## Casos de uso

- **Aprendizaje e investigacion en VLA**: el modelo sirve como referencia didactica de como un LLM pequeno puede convertirse en politica de seleccion de punto de agarre; util para cursos y laboratorios que trabajen con SO-101 y MuJoCo.
- **Prototipado rapido de tareas pick-and-place en simulacion**: con una sola camara fija y el controlador del repositorio, se pueden montar demos de recogida y colocacion en entornos MuJoCo sin calibrar la camara manualmente.
- **Benchmark de competicion White Circle Halo**: sirve como baseline publico para la categoria `ft-mistral`, permitiendo comparar nuevas propuestas con metricas reproducibles (`competition/eval.py`).
- **Generacion de datos sinteticos de apuntado**: el modelo puede etiquetar pares imagen-pixel en escenas simuladas para entrenar otros modelos de deteccion o de politica.
- **Investigacion sobre razonamiento visual de bajo nivel**: el bloque con etiquetas think de la primera decision permite estudiar como un modelo de 3B describe la escena antes de actuar.
- **Integracion en pipelines LeRobot**: al seguir el formato estandar de transformers y LeRobot, puede incorporarse a flujos existentes de entrenamiento e inferencia de politicas roboticas.
- **Educacion en robotica con hardware de bajo coste**: el SO-101 es un brazo de bajo coste y el modelo cabe en GPUs consumer de 16 GB, lo que facilita montar practicas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (tarea de apuntado held-out, tres slices independientes de 20 filas):

| Metrica | Base Ministral-3-3B-Reasoning-2512 | Armstral-3B |
|---|---|---|
| Accion nombrada correctamente | 0,0% | 100,0% |
| Error de pixel, media | 134,5 px | 12,5 px |
| Error de pixel por slice | 35,7 / 144,3 / 223,6 | 11,5 / 12,1 / 13,8 |
| Respuestas utilizables | 100% | 100% |
| Coincidencia de secuencia completa (multi-turno, teacher forcing) | 77,5% | 98,3% |
| Rendimiento por accion en bucle cerrado (92 tareas) | no disponible | 77,2% (push 33/44, pick 7/16) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 7,7 GB de pesos mas overhead de activaciones y procesador de vision; el autor indica que funciona en una tarjeta de 16 GB usando `dtype="float16", low_cpu_mem_usage=True, device_map="cuda"`.
- GPU recomendadas: RTX 4090, RTX 4080, A100, H100. Cabe en GPUs consumer de 16 GB o mas.
- Opciones de despliegue: transformers (probado por el autor), compatible con endpoints; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Armstral-3B | 3,85B | no disponible | VLA para SO-101 en simulacion | Apache 2.0 | Hugging Face |
| Ministral-3-3B-Reasoning-2512 (base) | ~3B | no disponible | LLM multimodal de razonamiento | no disponible | Hugging Face |
| Modelos VLA genericos (OpenVLA, pi0) | no disponible | no disponible | Politicas roboticas generales | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks con otros modelos VLA en la informacion proporcionada.

## Limitaciones y advertencias

- **El agarre es el techo del modelo**: `pick` acierta aproximadamente la mitad de las veces; las pinzas cierran entre 13 y 78 mm del cubo. Las tareas compuestas se completaron en 0 de 4 ejecuciones registradas.
- **No percibe lo que sostiene**: dos fotogramas con la misma pose y el mismo texto, uno con un cubo entre las pinzas, obtienen la misma respuesta en el 100% de los pares (50% de acierto, azar). El estado de las pinzas proviene del controlador, no de la imagen.
- **Solo simulacion**: todo el trabajo se ha realizado en MuJoCo; no se ha probado la transferencia a hardware real.
- **Riesgo de alucinacion**: como modelo generativo, puede producir coordenadas o acciones plausibles pero incorrectas; el bucle cerrado mitiga parcialmente el problema pero no lo elimina.
- **Sin datos de sesgos**: no se documentan sesgos conocidos ni composicion del dataset de entrenamiento.
- **Idiomas no documentados**: no hay informacion sobre capacidades multilingues.
- **Uso comercial**: la licencia Apache 2.0 lo permite, pero las limitaciones tecnicas (simulacion, agarre fallido) hacen inviable un despliegue productivo real sin trabajo adicional.
- **Madurez**: 6 descargas y 0 likes en el momento de la consulta; proyecto de competicion, no un modelo consolidado.

## Enlaces

- Hugging Face: https://huggingface.co/styal/Armstral-3B
- Demo interactiva (Space): https://huggingface.co/spaces/styal/halo-arm
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512
