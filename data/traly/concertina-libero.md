# Traly/concertina-libero

## Resumen

Concertina LIBERO es un checkpoint de politica robotica (vision-language-action) obtenido al ajustar el modelo Concertina sobre los cuatro conjuntos de tareas del benchmark LIBERO (spatial, object, goal y 10). Lo desarrolla el grupo de investigacion de Chengcheng Wang y colaboradores, y se publica bajo el paraguas del proyecto Concertina, descrito en el articulo "Concertina: Embodying Manipulation and Cognition in One Diffusion Vision-Language Model" (arXiv 2611.07513). El modelo parte del checkpoint previo `Traly/concertina-pretrain-90k` y se entrena con la libreria LeRobot.

La propuesta central es un unico modelo de difusion vision-lenguaje-accion que combina cognicion (comprension de escenas e instrucciones en lenguaje natural) y manipulacion (generacion de trayectorias de accion) en una sola red, usando como columna vertebral el backbone Bard-VL. Frente a arquitecturas que separan un VLM de un modulo de politica, Concertina integra ambas capacidades en el mismo transformer de difusion, lo que simplifica el pipeline de despliegue y permite compartir representaciones entre la parte semantica y la motora.

El checkpoint pesa 8,9 GB en bf16, con 4.447.963.669 parametros (todos entrenados, sin capas congeladas), y reporta un 98,15 % de exito en LIBERO (1.963 de 2.000 episodios). Es relevante ahora porque demuestra que un modelo unico de tamano moderado puede igualar o superar a pipelines especializados en tareas de manipulacion con lenguaje, y porque se distribuye como directorio de politica LeRobot autocontenido, listo para evaluar con un solo comando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion vision-lenguaje-accion (VLA) con backbone Bard-VL |
| Parametros totales | 4.447.963.669 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16) dentro de un directorio de politica LeRobot |

## Arquitectura y entrenamiento

Concertina es un modelo de difusion que unifica la parte de vision-lenguaje (interpretacion de la imagen de camara y de la instruccion en lenguaje natural) con la generacion de acciones motoras, apoyandose en el backbone Bard-VL cuyos ficheros de configuracion, tokenizer y procesador de imagen se incluyen en el subdirectorio `backbone/`. Todos los pesos residen en `model.safetensors`; el resto de ficheros del repositorio son configuracion y pre/post-procesadores. El checkpoint se empaqueta como politica LeRobot de tipo `concertina`, con `config.json`, procesadores guardados y la configuracion del backbone.

El ajuste fino se realizo sobre el dataset `lerobot/libero` durante 5.000 actualizaciones con 448 muestras por paso (8 GPUs con batch size 56), sin congelar ningun parametro. La evaluacion reportada en el articulo cubre 2.000 episodios (4 suites x 10 tareas x 50 episodios, semilla 1000) y alcanza un 98,15 % de exito. La configuracion de entrenamiento esta en `configs/train/libero.yaml` y la de evaluacion en `configs/eval/libero.yaml` del repositorio de codigo. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones visuales e instrucciones en lenguaje natural.
- Comprension de escenas e instrucciones (componente vision-lenguaje) integrada en el mismo modelo que genera las acciones.
- Ejecucion de tareas de manipulacion de los cuatro suites de LIBERO: spatial, object, goal y 10.
- Control de politicas de imitacion condicionadas por lenguaje, con salida de acciones continua generada por difusion.
- Integracion nativa con LeRobot: carga como politica `concertina` con pre/post-procesadores incluidos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible; el modelo esta orientado a control robotico, no a agentes de texto.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Evaluacion reproducible en LIBERO: usar el comando `concertina-eval-libero` con la configuracion `configs/eval/libero.yaml` para reproducir el 98,15 % de exito reportado y comparar con otras politicas VLA sobre el mismo benchmark.
- Investigacion en VLA unificados: servir como punto de partida para estudiar si un unico modelo de difusion puede sustituir a pipelines separados de VLM mas politica, midiendo la transferencia entre cognicion y manipulacion.
- Ajuste fino a nuevos entornos de manipulacion: al no tener capas congeladas, el checkpoint admite fine-tuning completo sobre datasets propios en formato LeRobot para tareas de pick-and-place, apilado o apertura de cajones.
- Prototipado de brazos roboticos en laboratorio: desplegar la politica en simulacion MuJoCo (con `MUJOCO_GL=egl`) para validar instrucciones en lenguaje natural antes de pasar a hardware.
- Benchmarking interno de infraestructura robotica: usar el modelo como carga de referencia para medir latencia y throughput de inferencia en GPUs de distinto tamano con el stack LeRobot.
- Docencia y divulgacion: el repositorio autocontenido y la licencia MIT permiten usar el modelo en cursos de robotica y aprendizaje por imitacion sin restricciones de uso comercial.
- Base para comparativas academicas: al estar el checkpoint y las configuraciones de evaluacion publicados, sirve como linea base frente a nuevas politicas en los cuatro suites de LIBERO.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LIBERO (4 suites x 10 tareas x 50 episodios, semilla 1000) | Tasa de exito | 98,15 % (1.963 / 2.000 episodios) |

No se han publicado en la informacion disponible resultados desglosados por suite (spatial, object, goal, 10) ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9-10 GB solo para pesos, mas el estado de activaciones y buffers de difusion; con overhead realista, entre 12 y 16 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion por lotes y entrenamiento; RTX 4090 (24 GB) para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 3090); en tarjetas de 16 GB puede requerir cuantizacion o reduccion de batch, aunque no se documentan recetas de cuantizacion.
- Opciones de despliegue: LeRobot con la politica `concertina`; evaluacion en simulacion MuJoCo con `MUJOCO_GL=egl`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a politicas de accion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concertina LIBERO | 4,45 B | no disponible | 98,15 % (2.000 episodios) | MIT | Hugging Face (LeRobot) |
| Alternativas VLA de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos numericos de modelos comparables (por ejemplo, otras politicas VLA evaluadas en LIBERO) que permitan una comparacion rigurosa de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El checkpoint esta ajustado especificamente sobre los cuatro suites de LIBERO; su generalizacion a entornos, camaras o robots distintos de los del benchmark no esta documentada.
- La tasa de exito del 98,15 % corresponde a una unica semilla (1000) y a la configuracion de evaluacion del articulo; variaciones de semilla, hardware o version de simulador pueden alterar el resultado.
- No se documentan sesgos del modelo, pero al entrenarse sobre un dataset de manipulacion acotado puede heredar sesgos de las escenas, objetos y distribucion de instrucciones de `lerobot/libero`.
- Riesgo de alucinacion en la interpretacion de instrucciones ambiguas o fuera de distribucion; en robotica esto se traduce en acciones incorrectas o inseguras, por lo que se recomienda supervision y limites de seguridad en hardware real.
- No se especifican los idiomas soportados; el entrenamiento con instrucciones en LIBERO sugiere un sesgo hacia el ingles, aunque no esta confirmado.
- Aunque la licencia es MIT y permite uso comercial, la responsabilidad de validar el modelo en entornos reales y de cumplir normativas de seguridad robotica recae en el integrador.
- No se documentan recetas de cuantizacion ni soporte en motores de inferencia de texto, lo que limita el despliegue fuera del stack LeRobot.
- El modelo requiere simulacion o controlador compatible con el formato de acciones de LeRobot; no es un modelo de texto general y no debe usarse como chatbot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Traly/concertina-libero
- Modelo base: https://huggingface.co/Traly/concertina-pretrain-90k
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/libero
- Coleccion Concertina: https://huggingface.co/collections/Traly/concertina
- Articulo arXiv: https://arxiv.org/abs/2611.07513
- Codigo y documentacion: https://github.com/lose4578/Concertina
- Pagina del proyecto: https://concertina.traly.org/
