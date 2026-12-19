# yrpark/openvtla-insert_USB-dagger_sense_nodrop-ftbest

## Resumen

`openvtla-insert_USB-dagger_sense_nodrop-ftbest` es un checkpoint de politica visomotora y táctil para la tarea de insercion de un conector USB, publicado por el usuario `yrpark` en Hugging Face. El modelo pertenece a la familia OpenVTLA / OpenVITAC y se construye sobre la arquitectura `pi0.5` (openpi), con una variante de mezcla de expertos (MoE) por modalidad sensorial ("per-sense MoE", segun `docs/moe.md` del repositorio `tactile_base`). El identificador indica que se ha entrenado con DAgger sobre datos de insercion de USB, sin dropout y con senales tactiles.

El checkpoint deriva de `yrpark/openvtla-insert_USB-dagger-r1` (paso 4999), ya entrenado con DAgger, y se ha afinado durante 2000 pasos adicionales hasta el paso 5000. Esto lo diferencia de los entrenamientos de 5k pasos que parten del modelo base solo con demostraciones, por lo que no es directamente comparable con ellos. Su relevancia radica en que ejemplifica el uso de MoE por modalidad para tareas de manipulacion precisa con retroalimentacion tactil, un nicho emergente en robotica de manipulacion.

El repositorio ocupa 19.5 GB e incluye parametros, estadisticas de normalizacion, estado del optimizador y registros de entrenamiento, asi como analisis de contribucion por sentido. La evaluacion en simulador figura como pendiente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi) con MoE por sentido ("per-sense MoE") |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | no disponible (carpetas `params/`, `assets/`, `train_state`) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura `pi0.5` de la libreria `openpi` y anade una capa de mezcla de expertos por modalidad sensorial ("sense"), documentada en `docs/moe.md` del repositorio `tactile_base`. Se trata de una politica visomotora que combina observaciones visuales con senales tactiles para producir acciones de manipulacion, orientada a la tarea concreta de insertar un conector USB. El sufijo `nodrop` indica que el entrenamiento se realizo sin dropout, y `sense` que se incorporan modulos especificos por sentido.

El entrenamiento sigue un esquema DAgger (recogida iterativa de datos con el propio modelo y correccion posterior). El checkpoint parte de `openvtla-insert_USB-dagger-r1` en el paso 4999 y se reanuda durante 2000 pasos adicionales con `--resume --num-train-steps 5000 --lr-schedule.decay-steps 5000`, alcanzando el paso 5000. La model card advierte de que la reanudacion no equivale a un entrenamiento continuo de 5000 pasos: la tasa de aprendizaje habia decaido a 2.5e-6 en el paso 3000 y, al reanudar con `decay-steps 5000`, volvio a subir hasta aproximadamente 1.1e-5 antes de decaer de nuevo a 2.5e-6 en el paso 5000. La carpeta `2999/` corresponde a una ejecucion de 3000 pasos con decaimiento coseno de 2.5e-5 a 2.5e-6. El repositorio incluye ademas `contribution/` (paso 3k) y `contribution_5k/`, generados con `scripts/sense_contribution.py` sobre fotogramas de entrenamiento.

## Capacidades

- Politica visomotora para manipulacion robotica: genera acciones a partir de observaciones visuales y tactiles.
- Integracion de retroalimentacion tactil mediante modulos MoE por sentido.
- Entrenamiento con DAgger, lo que implica capacidad de recuperacion ante estados fuera de la distribucion de las demostraciones.
- Analisis de contribucion por sentido incluido en el repositorio (`contribution/`, `contribution_5k/`).
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling ni agentes conversacionales.
- No se documentan capacidades multilingues ni modos de pensamiento.

## Casos de uso

- Insercion robotica de conectores USB: el modelo actua como politica de control para alinear y empujar el conector en la ranura, usando vision para la aproximacion y tacto para detectar contacto y corregir la trayectoria.
- Manipulacion de precision con tolerancias ajustadas: la combinacion de vision y tacto permite detectar atascos o desalineaciones que solo con vision serian dificiles de percibir.
- Investigacion en politicas tactiles con MoE: el repositorio incluye scripts de contribucion por sentido que permiten analizar que modalidad aporta informacion en cada fase de la tarea.
- Entrenamiento DAgger en robotica: sirve como punto de partida para experimentos de recogida iterativa de datos y correccion de errores en tareas de ensamblaje.
- Transferencia a tareas de ensamblaje similares: la arquitectura `pi0.5` con MoE por sentido puede reutilizarse como base para otras tareas de insercion (conectores, clavijas, componentes) reentrenando con datos especificos.
- Analisis de ablacion de modalidades: los checkpoints `4999/` y `2999/` y los directorios de contribucion permiten comparar el efecto de mas pasos de entrenamiento y de la reanudacion con distinto calendario de tasa de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 19.5 GB, pero incluye estado del optimizador (`train_state`) y registros, por lo que el tamano de los parametros de inferencia es menor y no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la libreria `openpi` (pipeline `openpi` en las etiquetas); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card solo menciona como referencia el checkpoint previo `yrpark/openvtla-insert_USB-dagger-r1` (paso 4999), del que deriva este modelo, y advierte de que no es directamente comparable con ejecuciones de 5k pasos desde el modelo base. No se proporcionan datos de otros modelos comparables.

## Limitaciones y advertencias

- Evaluacion en simulador pendiente: no hay evidencia publicada de rendimiento en la tarea.
- No es directamente comparable con entrenamientos de 5k pasos desde el modelo base, porque parte de un checkpoint ya entrenado con DAgger.
- La reanudacion con `decay-steps 5000` provoca un repunte de la tasa de aprendizaje en el paso 3000, por lo que `4999/` no equivale a una ejecucion continua de 5000 pasos.
- Licencia "other": no se detallan los terminos, por lo que el uso comercial requiere revisar las condiciones del autor.
- Modelo especifico de una unica tarea (insercion de USB); no se documenta generalizacion a otras tareas.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje.
- El repositorio incluye `train_state` (optimizador) y registros; para inferencia solo se necesitan `params/` y `assets/`, segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-insert_USB-dagger_sense_nodrop-ftbest
- Checkpoint base: https://huggingface.co/yrpark/openvtla-insert_USB-dagger-r1
- Repositorio `tactile_base` (documentacion MoE en `docs/moe.md`): https://github.com/YuriPark0123/tactile_base
