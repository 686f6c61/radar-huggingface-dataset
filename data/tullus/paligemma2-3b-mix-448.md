# TULLUS/paligemma2-3b-mix-448

## Resumen

TULLUS/paligemma2-3b-mix-448 es un adaptador LoRA de PEFT construido sobre el modelo vision-lenguaje PaliGemma 2 3B (448 px) de Google, ajustado para predecir trayectorias motoras continuas de un brazo robotico SO-100 de 6 grados de libertad. No es un modelo de lenguaje general: es una politica vision-lenguaje-accion (VLA) que recibe una imagen de camara y un prompt textual y emite una cadena de seis valores flotantes que corresponden a los angulos objetivo de cada articulacion.

El modelo resuelve el problema de mapear percepcion visual de bajo nivel a comandos de control de motores en un entorno de manipulacion (pick and place), integrandose en el ecosistema LeRobot de Hugging Face. El adaptador se entrena sobre el checkpoint preentrenado `google/paligemma2-3b-pt-448`, con 3.033.127.152 parametros totales en el repositorio (el adaptador LoRA es una fraccion de esa cifra), y un tamano de repositorio de 6,1 GB en safetensors.

Su relevancia es acotada pero concreta: demuestra el flujo completo de fine-tuning de un VLM grande para control robotico de bajo coste con hardware accesible (servos Feetech STS3215), y sirve como referencia reproducible para quien quiera replicar el pipeline con LeRobot. La ficha describe un artefacto experimental con 11 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA sobre transformer vision-lenguaje PaliGemma 2 (SigLIP + Gemma 2) |
| Parametros totales | 3.033.127.152 (modelo base completo; el adaptador LoRA es un subconjunto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (el prompt de entrenamiento es una cadena corta en ingles: "pick and place") |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Resolucion de imagen | 448 x 448 px |
| Modelo base | google/paligemma2-3b-pt-448 |
| Framework | LeRobot / Hugging Face Transformers + PEFT |
| Dataset de entrenamiento | lerobot/svla_so100_pickplace |
| Hardware objetivo | Brazo SO-100, 6 DOF, servos Feetech STS3215 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre PaliGemma 2 3B, un VLM que combina un codificador de vision SigLIP con un decodificador de lenguaje Gemma 2. La variante 448 procesa imagenes a 448x448 px, lo que permite capturar detalles finos de la escena relevantes para la estimacion de pose y la localizacion de objetos. El ajuste se realiza mediante LoRA (PEFT), es decir, se congelan los pesos del modelo base y se entrenan matrices de bajo rango en las capas seleccionadas, lo que reduce el coste de entrenamiento y el tamano del artefacto publicado.

El entrenamiento usa el dataset `lerobot/svla_so100_pickplace`, un conjunto de demostraciones de pick and place sobre el brazo SO-100. La salida del modelo es una cadena de texto con seis valores flotantes separados por espacios, que se interpretan secuencialmente como `shoulder_pan`, `shoulder_lift`, `elbow_flex`, `wrist_flex`, `wrist_roll` y `gripper`. Se trata, por tanto, de una tokenizacion textual de acciones continuas: el modelo aprende a formatear numeros con la precision necesaria para el control motor. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron etapas de RLHF o DPO (en un modelo de accion no serian el mecanismo habitual).

Una innovacion practica destacable es el uso de un suavizado EMA por articulacion (`PerJointSmoother`) antes de enviar los comandos al bus de motores, para evitar picos de par y movimientos bruscos. El autor advierte explicitamente que el adaptador se entreno sobre el checkpoint `pt` (preentrenado) y que usarlo con checkpoints `mix` o instruction-tuned degrada el formato de las coordenadas de salida.

## Capacidades

- Prediccion de acciones motoras continuas: genera seis valores de angulo articular en formato de cadena de texto a partir de una imagen y un prompt.
- Percepcion visual a 448x448 px: interpreta la escena para localizar objeto y brazo antes de emitir la trayectoria.
- Control end-to-end de brazo robotico SO-100 de 6 DOF (shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll, gripper).
- Integracion con LeRobot y Transformers/PEFT para carga, inferencia y despliegue en el stack de robotica de Hugging Face.
- Tarea especifica de pick and place: el prompt de entrenamiento es "pick and place"; no se documenta generalizacion a otras tareas.
- Sin soporte documentado de tool calling, function calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; el unico prompt documentado es una cadena corta en ingles.

## Casos de uso

- Manipulacion pick and place con brazo SO-100: el modelo recibe el frame de la camara y el prompt "pick and place" y devuelve los seis angulos objetivo; es el caso de uso para el que fue entrenado y el unico validado por el autor.
- Prototipado de politicas VLA en laboratorio: sirve como punto de partida reproducible para comparar arquitecturas vision-lenguaje-accion frente a politicas clasicas de imitacion, usando el dataset `svla_so100_pickplace` como referencia.
- Investigacion en robotica de bajo coste: permite experimentar con control por aprendizaje sobre hardware de servos Feetech STS3215, mucho mas asequible que brazos industriales, sin renunciar a un backbone VLM de 3B.
- Evaluacion de fine-tuning LoRA sobre VLM para control: util para medir cuanto conocimiento visual de un modelo preentrenado se transfiere a tareas de accion con un adaptador de bajo rango y un dataset pequeno de demostraciones.
- Pipeline de teleoperacion asistida: combinado con un suavizador EMA y limites de par, puede integrarse en un bucle de control supervisado donde el operador mantiene el boton de parada de emergencia.
- Docencia y demostraciones de VLA: el repositorio incluye codigo de carga con `PeftModel` y `AutoProcessor`, lo que facilita montar una practica completa de inferencia vision-lenguaje-accion en un curso de robotica o IA.
- Base para adaptaciones a otras tareas: tecnicamente el mismo esquema (imagen + prompt corto -> cadena de acciones) podria reentrenarse con otros datasets de LeRobot, aunque no hay evidencia publicada de que este adaptador concreto generalice fuera de pick and place.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bfloat16 ocupa aproximadamente 6,1 GB de pesos, por lo que se necesitan en torno a 7-8 GB de VRAM solo para cargar los pesos; con activaciones y procesador de imagen, un presupuesto realista es de 10-12 GB.
- GPU recomendadas: A100 o H100 para despliegue en servidor con margen; RTX 4090 (24 GB) para inferencia comoda en bfloat16.
- GPU de consumo: cabe en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080) en bfloat16; en tarjetas de 8 GB seria necesario cuantizar o usar carga en 8 bits, opcion no documentada por el autor.
- Opciones de despliegue: Transformers + PEFT (flujo documentado por el autor), con `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser una salida de texto corta y condicionada por imagen, el pipeline de Transformers es el camino natural.
- Latencia y throughput: no disponibles. La generacion esta limitada a `max_new_tokens=64` en el ejemplo del autor, lo que acota la longitud de salida, pero no se publican mediciones de latencia por paso de control.
- Nota de control en tiempo real: para operar el brazo fisico, la latencia de inferencia debe ser compatible con la frecuencia de control del bus Feetech; el autor no especifica dicha frecuencia ni el rendimiento medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TULLUS/paligemma2-3b-mix-448 | 3,03 B (base) + LoRA | no disponible | VLA pick and place SO-100 | gemma | Hugging Face, 11 descargas |
| google/paligemma2-3b-pt-448 | 3,03 B | no disponible | VLM general (image-text-to-text) | gemma | Hugging Face, modelo base publico |
| Politicas de imitacion de LeRobot (ACT, Diffusion Policy) | no disponible | no disponible | Control robotico por imitacion | no disponible | Repositorio LeRobot |
| Otros adaptadores VLA para SO-100 en LeRobot | no disponible | no disponible | Manipulacion con SO-100 | variable | Hugging Face (busqueda por tag `so-100`) |

La comparacion cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para este adaptador ni cifras de exito de tarea documentadas en la model card.

## Limitaciones y advertencias

- Tarea unica: entrenado exclusivamente para pick and place sobre SO-100; no hay evidencia de generalizacion a otros objetos, posiciones o brazos.
- Compatibilidad estricta con el checkpoint `pt`: el autor advierte que usar el adaptador sobre checkpoints `mix` o instruction-tuned degrada el formato de coordenadas necesario para el control.
- Riesgo de alucinacion en la salida numerica: al generar acciones como texto, el modelo puede producir valores fuera de rango o mal formateados; es imprescindible validar y acotar los angulos antes de enviarlos a los motores.
- Seguridad fisica: el autor declara explicitamente que no asume responsabilidad por danos al hardware, quemado de servos, desgaste mecanico, danos materiales o lesiones personales; recomienda parada de emergencia, limites de par bajos y supervision continua.
- Necesidad de suavizado: sin un filtro EMA por articulacion, las acciones predichas pueden provocar picos de par y movimientos bruscos.
- Datos de entrenamiento limitados: un unico dataset de demostraciones (`lerobot/svla_so100_pickplace`); no se documenta el numero de episodios ni la diversidad de escenas.
- Idiomas y contexto: no disponibles; no se documenta soporte multilingue ni longitud de contexto del modelo base en esta ficha.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribucion; conviene revisarlos antes de cualquier despliegue productivo.
- Madurez: 11 descargas y 0 likes en el momento de la consulta; es un artefacto experimental sin validacion externa conocida.
- Sin benchmarks: no hay metricas publicadas de tasa de exito, precision de pose ni latencia, lo que impide comparar objetivamente con alternativas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/TULLUS/paligemma2-3b-mix-448
- Modelo base: https://huggingface.co/google/paligemma2-3b-pt-448
- Paper de PaliGemma 2: https://arxiv.org/abs/2412.03555
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/svla_so100_pickplace
- LeRobot (framework): https://github.com/huggingface/lerobot
- PEFT (libreria): https://github.com/huggingface/peft
- Referencia del adaptador citada en la model card (ID alternativo): `TULLUS/paligemma2-3b-lerobot-adapter`
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
