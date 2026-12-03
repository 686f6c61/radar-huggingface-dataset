# sari-abdan/vial-sort-pi05-ws100-canon-10000

## Resumen

`vial-sort-pi05-ws100-canon-10000` es un checkpoint de politica robotica obtenido mediante ajuste fino completo del modelo base `lerobot/pi05_base` (familia pi0.5 de Physical Intelligence) sobre 100 demostraciones de una tarea concreta de manipulacion: clasificar viales con un brazo robotico SO-101. Lo publica el usuario `sari-abdan` como copia de seguridad de solo pesos ("weights-only backup"), no como producto ni como modelo de proposito general. El checkpoint corresponde al paso 10.000 de una ejecucion de 12.000 pasos con batch 16, entrenada entre el 19 y el 20 de octubre de 2026.

El modelo resuelve una tarea muy acotada: dada una instruccion en lenguaje natural y las observaciones de cinco camaras, predice acciones motoras para que el brazo SO-101 coja un vial de una ranura de origen y lo deposite en un destino. Segun la model card, lee la ranura de origen del prompt pero toma el destino de la escena, porque cada sesion de grabacion uso un unico destino. Es relevante unicamente como referencia reproducible para quien trabaje con el stack LeRobot y quiera inspeccionar o reanudar un ajuste fino de pi0.5 sobre datos propios.

Arquitectura: politica visomotora tipo vision-language-action (VLA) heredada de pi0.5, con 4.143.404.816 parametros totales (unos 4,14 mil millones) y pesos en formato safetensors. El repositorio ocupa 9,4 GB y no incluye el estado de entrenamiento (optimizador, scheduler, RNG), por lo que sirve para inferencia o para iniciar un nuevo ajuste fino, pero no para reanudar el entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica visomotora VLA pi0.5 (vision-language-action), ajuste fino completo de `lerobot/pi05_base` |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones se dan en lenguaje natural; la model card no documenta idiomas) |
| Licencia | gemma |
| Formato de pesos | safetensors (repositorio LeRobot; raiz = `pretrained_model/` con config, pesos, procesadores y `train_config`) |

Datos adicionales: modelo base `lerobot/pi05_base`; libreria `lerobot`; pipeline `robotics`; tamano del repositorio 9,4 GB; creado el 2026-12-03; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

Se trata de un ajuste fino completo (no LoRA ni adaptadores) del checkpoint `lerobot/pi05_base`, que implementa la politica pi0.5 de Physical Intelligence para control robotico. La politica combina un backbone de vision-lenguaje con un cabezal de acciones que genera comandos motores condicionados por la instruccion textual y por las imagenes de camara. El entrenamiento se realizo sobre el dataset `vial-sort-ws100_trim_canon` (identificador local; en Hugging Face aparece como `sari-abdan/vial-sort-slots-100_canon`), compuesto por 100 demostraciones teleoperadas con el brazo SO-101, con inicio y fin de inactividad recortados y una unica formulacion por movimiento.

La ejecucion se denomino `pi05_full_vial-sort-ws100_canon_base12k`, con batch 16 y 12.000 pasos previstos; este repositorio contiene el paso 10.000 (guardado el 2026-10-20 a las 04:45). El paso 12.000 de la misma ejecucion se publica por separado como `sari-abdan/vial-sort-pi05-ws100-canon-12000`. Se usaron las cinco camaras del montaje. No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset mas alla de las 100 demostraciones, ni el uso de RLHF o DPO; al ser un ajuste fino supervisado de imitacion sobre demostraciones, no se espera una fase de alineamiento por preferencias.

## Capacidades

- Prediccion de acciones motoras para el brazo SO-101 a partir de observaciones de cinco camaras y una instruccion en lenguaje natural.
- Comprension de instrucciones que especifican la ranura de origen del vial; el destino se infiere de la escena.
- Manipulacion de objetos: agarre y deposito de viales en ranuras (tarea de clasificacion).
- Ejecucion en bucle cerrado con el stack LeRobot (`rollout.sh`), con un modo de ejecucion sincrono recomendado.
- Punto de partida valido para un nuevo ajuste fino (los procesadores incluyen estadisticas de normalizacion).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento general, codigo, matematicas, vision general, audio ni modo de pensamiento. Es una politica robotica especializada, no un modelo de lenguaje de proposito general.

## Casos de uso

- Reproduccion de experimentos de imitacion: cargar el checkpoint en LeRobot y ejecutar `rollout.sh` para comparar el comportamiento del paso 10.000 con el del paso 12.000 y evaluar la curva de aprendizaje dentro de la misma ejecucion.
- Punto de partida para un nuevo ajuste fino: al incluir config, pesos y procesadores con estadisticas de normalizacion, permite inicializar un entrenamiento sobre un dataset distinto sin partir de `pi05_base`.
- Evaluacion de generalizacion de destino: dado que el modelo toma el destino de la escena y no del prompt, sirve para estudiar hasta que punto una politica pi0.5 infiere informacion espacial no especificada en la instruccion.
- Banco de pruebas de modos de ejecucion: util para comparar el modo sincrono con el modo `--rtc` (en el que, segun la model card, el modelo cerro sobre el vial pero no lo levanto) y documentar diferencias de comportamiento.
- Referencia para auditoria de checkpoints: al ser una copia de solo pesos, permite verificar la integridad de un checkpoint frente al estado de entrenamiento original y estudiar que se pierde al no conservar `training_state/`.
- Docencia y divulgacion sobre VLA: ejemplo concreto y pequeno (4,14 mil millones de parametros, 9,4 GB) para explicar el flujo completo de datos teleoperados, ajuste fino y despliegue en un brazo de bajo coste como el SO-101.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe una observacion cualitativa en el brazo real el 21 de octubre de 2026: con `--rtc` el modelo cerro sobre el vial pero nunca lo levanto, por lo que se recomienda ejecutarlo en modo sincrono. No hay tasas de exito, ni metricas de error de posicion, ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4,14 mil millones de parametros, en precision completa (fp32) los pesos ocuparian unos 16,6 GB; en bf16/fp16, unos 8,3 GB; una cuantizacion a 8 bits rondaria los 4,1 GB y a 4 bits unos 2,1 GB. Son estimaciones a partir del recuento de parametros, no datos publicados.
- GPU recomendadas: no disponible. Por tamano, una GPU con 16-24 GB de VRAM (RTX 4090, A5000, L4 con cuantizacion) seria suficiente en bf16; para fp32 harian falta 24 GB o mas (RTX 3090/4090, A100 40 GB).
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 16 GB o mas en bf16 y en tarjetas de 8 GB con cuantizacion, aunque no hay confirmacion del autor.
- Opciones de despliegue: stack LeRobot (`rollout.sh`, `tools/backup_model_hf.py`, `hf download`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje y no a politicas roboticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vial-sort-pi05-ws100-canon-10000` (este) | 4.143.404.816 | no disponible | Clasificacion de viales con SO-101 | gemma | Publico en Hugging Face, 0 descargas |
| `sari-abdan/vial-sort-pi05-ws100-canon-12000` | no disponible (misma ejecucion) | no disponible | Misma tarea, paso 12.000 | gemma | Publico en Hugging Face |
| `lerobot/pi05_base` | no disponible en la informacion | no disponible | Politica VLA base, proposito general | no disponible en la informacion | Publico en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos checkpoints. La unica diferencia documentada entre los dos primeros es el paso de entrenamiento (10.000 frente a 12.000) dentro de la misma ejecucion.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un producto: la propia model card lo califica como "a research checkpoint, not a product".
- Especializado en una unica tarea (clasificacion de viales) y un unico montaje de robot (SO-101 con cinco camaras); no es transferible a otras tareas sin nuevo ajuste fino.
- El destino del vial se toma de la escena, no del prompt, porque cada sesion de grabacion uso un unico destino; esto limita la generalizacion a escenarios con varios destinos.
- Comportamiento documentado en modo `--rtc`: cierra sobre el vial pero no lo levanta; se recomienda el modo sincrono.
- No incluye `training_state/` (optimizador, scheduler, RNG): no se puede reanudar el entrenamiento original, solo iniciar uno nuevo.
- Licencia `gemma`: impone las condiciones de uso de la familia Gemma; conviene revisar las restricciones de uso comercial y de redistribucion antes de cualquier despliegue. No se detallan en la informacion disponible los sesgos conocidos ni el riesgo de alucinacion, aunque en una politica de imitacion el fallo tipico es la ejecucion incorrecta de la accion, no la generacion de texto.
- Idiomas soportados no documentados; la instruccion se procesa como texto, pero no hay garantia de cobertura multilingue.
- Sin descargas ni likes en el momento de la consulta: no hay validacion externa de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sari-abdan/vial-sort-pi05-ws100-canon-10000
- Checkpoint del paso 12.000 de la misma ejecucion: https://huggingface.co/sari-abdan/vial-sort-pi05-ws100-canon-12000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset citado en la model card: https://huggingface.co/sari-abdan/vial-sort-slots-100_canon
