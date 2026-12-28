# primotion-ai/Paidex

## Resumen

Paidex es una familia de modelos vision-language-action (VLA) para manipulacion diestra, desarrollada por Primotion AI y publicada en Hugging Face el 24 de diciembre de 2026. El sistema aprende a partir de videos en primera persona de demostraciones humanas emparejados con trayectorias de mano, y produce acciones motoras discretizadas y trayectorias continuas para robots con manos articuladas. El repositorio agrupa codigo de preentrenamiento y postentrenamiento, tres modelos base (2B, 4B y 9B parametros), un tokenizador RVQ de acciones, checkpoints especificos para tres benchmarks y evaluacion abierta.

La innovacion central declarada en la model card es el uso de "dense interaction captions": descripciones densas de la escena, de lo que hace cada mano y del objetivo de cada accion. Alinear estos caption con el movimiento permite al modelo distinguir acciones distintas en una misma escena y reconocer habilidades similares entre escenas diferentes. El pipeline incluye relabelado de video con Qwen3.8-27B, tokenizacion de acciones con RVQ, prediccion discreta de acciones combinada con flow matching continuo, y postentrenamiento en robots reales con aprendizaje por refuerzo guiado por un sistema llamado Yuheng.

El modelo es relevante ahora porque libera de forma abierta los pesos, el codigo de entrenamiento y los benchmarks de manipulacion diestra, un area donde la mayoria de los sistemas VLA permanecen cerrados o solo publican demos. El repositorio ocupa 117,7 GB y no declara licencia ni idiomas en sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action; prediccion discreta de acciones + flow matching continuo (detalles internos no disponibles) |
| Parametros totales | Familia de 2B, 4B y 9B (variante destacada en postentrenamiento: Paidex-4B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en metadatos; la model card esta en ingles |
| Licencia | No disponible (existe un fichero THIRD_PARTY.md de licencias de terceros) |
| Formato de pesos | safetensors (tag del repositorio), con checkpoints separados por benchmark |

## Arquitectura y entrenamiento

Paidex se presenta como un modelo multimodal de vision y lenguaje acoplado a una cabeza de accion. La entrada son observaciones visuales (por ejemplo, imagenes en primera persona) y una instruccion en lenguaje natural; la salida combina prediccion discreta de acciones, respaldada por un tokenizador RVQ (residual vector quantization) entrenado sobre ventanas de 32 fotogramas, y prediccion continua mediante flow matching. El pipeline de datos filtra demostraciones, empaqueta ventanas de accion de 32 fotogramas y relabela los videos con Qwen3.8-27B para generar los caption densos de escena, mano y objetivo, que luego se alinean y muestrean junto a las trayectorias.

El postentrenamiento adapta Paidex-4B a cada benchmark o mano mediante ficheros YAML de configuracion, y soporta fine-tuning con demostraciones en robots reales seguido de aprendizaje por refuerzo guiado por Yuheng, que puntua los rollouts exitosos para refinar la politica. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de acciones motoras para manipulacion diestra a partir de observaciones visuales e instrucciones en lenguaje.
- Interpretacion de lenguaje natural para condicionar la accion: el benchmark Paidex-Instruction Following empareja cada observacion con dos instrucciones que cambian la mano actuante o el objeto objetivo.
- Representacion de acciones tanto discreta (tokens RVQ) como continua (flow matching).
- Aprendizaje a partir de videos de demostracion humana en primera persona con trayectorias de mano, y adaptacion a distintas morfologias de mano (DexJoCo-X evalua siete disenos de mano).
- Postentrenamiento en robot real con SFT sobre demostraciones y RL guiado por puntuacion de rollouts.
- No se documentan capacidades de chat general, generacion de codigo, matematicas, tool calling ni agentes, ya que el modelo esta orientado a robtica.

## Casos de uso

- Manipulacion de objetos con brazos robticos articulados: desplegar uno de los checkpoints (2B, 4B o 9B) como politica VLA que recibe imagen e instruccion y emite trayectoria de mano, reduciendo el trabajo de diseno de controladores especificos.
- Adaptacion a una mano nueva: usar la guia de "hand adaptation" para reentrenar Paidex-4B con la configuracion YAML de la morfologia objetivo, aplicable a plataformas con dedos de distinta cinematica.
- Automatizacion de tareas de recogida y colocacion en almacen o laboratorio: entrenar con demostraciones grabadas en primera persona y refinar la politica con RL en el robot real cuando los rollouts exitosos son escasos.
- Investigacion en imitacion de habilidades humanas: el pipeline de relabelado con caption densos permite construir nuevos datasets a partir de videos de demostracion existentes y entrenar la prediccion de acciones alineada con el lenguaje.
- Evaluacion comparativa de politicas de manipulacion: usar los checkpoints Paidex-HandsOn, Paidex-DexJoCo-X y Paidex-Bench2Dex con la interfaz de inferencia comun para medir rendimiento frente a otros VLA en tres benchmarks publicos.
- Benchmarking de seguimiento de instrucciones en robotica: ejecutar Paidex-Instruction Following (1.000 observaciones de Apple EgoDex y 2.000 instrucciones emparejadas) para medir si el modelo discrimina entre cambiar la mano o el objeto con la misma imagen y pose inicial.
- Prototipado de demos de manipulacion en entornos simulados: cargar los checkpoints publicados y ejecutar la evaluacion de cada benchmark sin entrenar desde cero.

## Benchmarks y rendimiento

Resultados publicados en la model card (cada benchmark usa su propio checkpoint y configuracion):

| Benchmark | Metrica | Paidex |
|---|---|---|
| HandsOn Core-50 | Tasa de exito | 50.3% |
| DexJoCo-X Training v1 | Tasa de exito media en siete manos | 70.67% |
| Bench2Dex | Puntuacion compuesta | 72.32 |
| Bench2Dex (Full) | Tasa de exito | 61.62% |

No se han publicado resultados comparativos con otros modelos en la informacion disponible, ni cifras de Paidex-Instruction Following en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repositorio completo ocupa 117,7 GB, por lo que almacenar los tres modelos, el tokenizador RVQ y los checkpoints de benchmark exige ese espacio en disco.
- Para inferencia con las variantes de 2B, 4B y 9B en precision alta, la huella de parametros sugiere decenas de GB de VRAM en el caso de 9B y un rango menor para 2B y 4B, pero el fabricante no publica requisitos concretos ni cuantizaciones soportadas.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; la ausencia de formatos de cuantizacion documentados impide confirmarlo.
- Opciones de despliegue: no se indican soportes para vLLM, llama.cpp, Ollama o TGI; la model card menciona un "Paidex launcher" propio y guias de inferencia en los modulos de preentrenamiento y postentrenamiento.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, Paidex se situa entre los VLA abiertos de manipulacion diestra, pero no hay datos de parametros, contexto, rendimiento o licencia de alternativas en la informacion proporcionada para construir una tabla rigurosa.

## Limitaciones y advertencias

- La model card no declara licencia en los metadatos de Hugging Face; antes de cualquier uso comercial hay que consultar el fichero THIRD_PARTY.md y contactar con el autor.
- No se documentan idiomas soportados ni cobertura multilingue; la model card y las guias estan en ingles.
- No se indica la longitud de contexto ni el formato exacto de prompt, lo que limita el diseno de integraciones.
- Riesgo de alucinacion en la generacion de instrucciones o caption: la model card no reporta tasas de error en ese componente.
- Los resultados de benchmarks (50.3% en HandsOn Core-50, 61.62% en Bench2Dex Full) son tasas de exito parciales, no indicativas de fiabilidad en produccion sin refinamiento.
- El checkpoint de cada benchmark es distinto y esta entrenado para esa tarea; usar un checkpoint fuera de su dominio no esta validado.
- El postentrenamiento en robots reales depende de un sistema externo (Yuheng) para puntuar rollouts, lo que anade dependencias y costes de infraestructura.
- El tamano del repositorio (117,7 GB) y la ausencia de cuantizaciones documentadas pueden dificultar el despliegue en hardware limitado.
- El modelo se ha publicado recientemente (diciembre de 2026) con 0 descargas y 1 like, sin evidencia externa de reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/primotion-ai/Paidex
- Pagina del proyecto: https://primotion-ai.github.io/Paidex/
- Paper: https://primotion-ai.github.io/Paidex/Paidex.pdf
- Licencias de terceros: https://huggingface.co/primotion-ai/Paidex/blob/main/THIRD_PARTY.md
- Benchmarks: https://huggingface.co/primotion-ai/Paidex/tree/main/benchmark
- Pesos: https://huggingface.co/primotion-ai/Paidex/tree/main/weights
- Checkpoint HandsOn: https://huggingface.co/primotion-ai/Paidex/tree/main/weights/handson
- Checkpoint DexJoCo-X: https://huggingface.co/primotion-ai/Paidex/tree/main/weights/dexjoco-x
- Checkpoint Bench2Dex: https://huggingface.co/primotion-ai/Paidex/tree/main/weights/bench2dex
- Postentrenamiento en robots reales: https://huggingface.co/primotion-ai/Paidex/blob/main/posttrain/adapters/robot/README.md
- Descarga del benchmark Paidex-Instruction Following: https://huggingface.co/primotion-ai/Paidex/resolve/main/benchmark/Paidex-Instruction%20Following.zip
- Apple EgoDex: https://github.com/apple-aiml-research/ml-egodex
