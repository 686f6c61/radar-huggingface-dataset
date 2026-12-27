# StanleyYang/so101-pi05-multitask-expertmixed-3000

## Resumen

Checkpoint de investigación de robótica denominado SO-101 shared π0.5, publicado por el usuario StanleyYang sobre el modelo base `lerobot/pi05_base`. Se trata de un ajuste fino por imitación (behavior cloning) orientado a tres tareas de manipulación con el brazo robótico SO-101: Lift, Stack y Sort. El checkpoint corresponde a la etapa "expertmixed", actualización 3.000, y se distribuye como artefacto de evaluación offline, no como política lista para hardware real.

El modelo se construye sobre la arquitectura π0.5 (visión-lenguaje-acción, VLA) de LeRobot, con un "action expert" específico para generar trayectorias de motores. La etapa expertmixed se entrenó con un 50 % de observaciones reales del TA y un 50 % de observaciones de simulación procedentes de repeticiones exitosas de los comandos de entrenamiento. El repositorio ocupa 0,9 GB e incluye el action expert completo y adaptadores congelados.

Es relevante ahora porque documenta de forma transparente métricas de validación y test en un simulador de respuesta aprendida (12/24 en validación y 10/24 en test), además de advertencias explícitas sobre sesgo de selección por validación repetida y ausencia de resultados en robot físico. Resulta útil como referencia metodológica para quienes desarrollan políticas de imitación multitaréa sobre SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) π0.5 con action expert; ajuste fino de `lerobot/pi05_base` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica BF16 para inferencia) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Gemma Terms of Use (derivado, con restricciones de la seccion 3.2 y Prohibited Use Policy) |
| Formato de pesos | safetensors (`model.safetensors`, `step_03000.safetensors`), tokenizer PaliGemma (`tokenizer.model`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/pi05_base`, una política visión-lenguaje-acción de tipo π0.5. La inferencia combina el modelo base (pesos π0.5 fijados en un commit concreto) con un action expert entrenado específicamente para las tres tareas. La entrada consiste en fotogramas RGB sin recortar de 640 × 480, articulaciones medidas en unidades normalizadas del TA y un prompt de tarea; la salida son 20 objetivos absolutos de motor despachados en grupos de ocho por llamada, con el objetivo del gripper expresado como porcentaje de apertura.

El entrenamiento de la etapa expertmixed empleó un 50 % de observaciones reales del TA y un 50 % de observaciones de simulación obtenidas de repeticiones exitosas de los comandos de entrenamiento. La generación de acciones parte de un muestreador cero y ejecuta 10 pasos; el plan previo tiene peso 0 en el solapamiento. El wrapper de política aplica límites de velocidad por tick con límites `[3, 4, 4, 3, 3, 8]` en unidades normalizadas por comando para cada brazo. No entran en inferencia el número de episodio, el estado del simulador, trayectorias programadas, coordenadas de objetos ni señales de recompensa. Se requiere Python 3.12, PyTorch con CUDA y BF16, NumPy, OpenCV, safetensors, SentencePiece y Triton; la ruta acelerada por defecto exige flash attention de PyTorch (desactivable con `SO101_MT_FAST=0`, lo que puede cambiar las salidas numéricas).

## Capacidades

- Generacion de trayectorias de accion para manipulacion robotica en las tareas Lift, Stack y Sort sobre SO-101.
- Behavior cloning multimodal a partir de imagenes RGB de 640 × 480, estado articular y prompt de tarea.
- Control de 20 motores absolutos en grupos de ocho por llamada, con objetivo de gripper como porcentaje de apertura.
- Historial de movimiento de un paso mediante la observacion articular previa.
- Aplicacion de limites de velocidad por tick en el wrapper de politica (solo para las tareas y el modo Normalized del TA v2).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas: el modelo declara unicamente ingles.

## Casos de uso

- Evaluacion offline de politicas de imitacion: el artefacto permite reproducir las metricas del simulador de respuesta aprendida (12/24 en validacion, 10/24 en test) usando `dummy_eval.py` y los ficheros `validation.csv`, `test.csv` y `test.json`.
- Investigacion en aprendizaje multitaréa sobre SO-101: sirve como referencia para comparar esquemas de mezcla real/simulacion (50/50 en este checkpoint) y su efecto en tareas Lift, Stack y Sort.
- Desarrollo de pipelines de validacion con verificacion de integridad: el repositorio incluye `SHA256SUMS` para validar los pesos y el tokenizer antes de las pruebas.
- Prototipado de wrappers de control con limites de velocidad: el codigo del wrapper define limites `[3, 4, 4, 3, 3, 8]` por comando que pueden reutilizarse en el diseño de otros controladores TA.
- Benchmarking de decodificacion de acciones: los 10 pasos del sampler con muestreador cero y peso 0 del plan previo permiten estudiar el impacto de la configuracion del flujo de acciones.
- Docencia y formacion en VLA: el checkpoint ilustra la interfaz de politica (entrada RGB, estado articular, prompt de tarea; salida de 20 objetivos de motor) y las advertencias metodologicas sobre sesgo de seleccion.

## Benchmarks y rendimiento

Resultados reportados por el autor en un simulador de respuesta aprendida (no en robot fisico):

| Evaluacion | Total | Lift | Stack | Sort | Observaciones |
|---|---|---|---|---|---|
| Validacion (layouts originales) | 12/24 | 5/5 | 6/10 | 1/9 | El autor advierte de sesgo por validacion repetida; 0/24 trials con caida de la muñeca derecha superior a 5° bajo la demostracion mas baja coincidente |
| Test (simulador separado) | 10/24 | 4/5 | 5/9 | 1/10 | El chequeo de Stack requiere agarre, liberacion y soporte estable; el chequeo de centrado de 5 mm es independiente |
| Robot fisico | no disponible | no disponible | no disponible | no disponible | Sin resultados fisicos |

No hay datos publicados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje en la informacion disponible, al tratarse de un checkpoint de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor solo indica que la memoria de GPU disponible en el ordenador del TA no esta verificada.
- Almacenamiento: aproximadamente 16 GB para los ficheros del modelo base (π0.5 y tokenizer PaliGemma) mas el espacio del entorno Python; el repositorio del checkpoint ocupa 0,9 GB.
- GPU recomendadas: no disponible; se exige una GPU con CUDA y BF16.
- Compatibilidad con GPU de consumo: no disponible; el autor no confirma que quepa en ninguna tarjeta concreta.
- Opciones de despliegue: script propio `dummy_eval.py` para la consola TA v2 en modo Normalized, con `prepare_base.sh` para verificar o descargar los pesos base fijados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Software: Python 3.12, PyTorch con CUDA y BF16, NumPy, OpenCV, safetensors, SentencePiece, Triton; flash attention por defecto (`SO101_MT_FAST=0` para atencion estandar de PyTorch).

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Resultados reportados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StanleyYang/so101-pi05-multitask-expertmixed-3000 | VLA π0.5 ajustado por imitacion | Lift, Stack, Sort | 12/24 validacion, 10/24 test (simulador); sin robot fisico | Gemma Terms of Use | Hugging Face (repo de 0,9 GB) |
| lerobot/pi05_base | VLA π0.5 base | Uso general | no disponible en esta informacion | no disponible en esta informacion | Hugging Face (referencia del modelo base) |
| Otras politicas para SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de evaluacion offline: el autor indica que no hay resultado en robot fisico y que el comportamiento en hardware esta sin verificar.
- Evaluacion solo en simulador de respuesta aprendida; las metricas (12/24 y 10/24) no equivalen a precision de colocacion real.
- El sesgo de seleccion por validacion repetida puede inflar o sesgar los resultados; el propio autor lo advierte.
- Requiere descargar por separado el modelo base `lerobot/pi05_base` y el tokenizer PaliGemma; los pesos no son autocontenidos.
- La tarea Sort es especialmente debil (1/9 en validacion, 1/10 en test) y usa orden izquierda luego derecha.
- El chequeo de Stack no verifica centrado de 5 mm (es un chequeo historico separado), por lo que los conteos pueden no reflejar precision de colocacion.
- Inferencia restringida al modo Normalized de la consola TA v2 y a episodios que comienzan con reinicio; no entran estado de simulador, coordenadas de objetos ni recompensas.
- Dependencia de flash attention (o de su desactivacion) puede modificar las salidas numericas.
- Licencia derivada de Gemma: aplican la seccion 3.2 de Gemma Terms of Use y la Prohibited Use Policy, con restricciones de uso y distribucion para uso comercial.
- Solo ingles declarado; no se documenta soporte multilingue.
- No hay datos de parametros, contexto, cuantizaciones ni latencias.

## Enlaces

- Hugging Face: https://huggingface.co/StanleyYang/so101-pi05-multitask-expertmixed-3000
- Modelo base π0.5 fijado: https://huggingface.co/lerobot/pi05_base/tree/22c30e5b34f9e7ab738b1b34fc2fc5ecfe2d28f0
- Tokenizer PaliGemma: https://storage.googleapis.com/big_vision/paligemma_tokenizer.model
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
