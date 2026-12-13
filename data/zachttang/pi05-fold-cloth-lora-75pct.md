# zachttang/pi05-fold-cloth-lora-75pct

## Resumen

pi05-fold-cloth-lora-75pct es un checkpoint de inferencia derivado del modelo base pi05 de OpenPI, especializado en la tarea robotica de doblar un mantel por la mitad. Lo publica el usuario zachttang en Hugging Face y consiste en una adaptacion LoRA entrenada sobre el checkpoint pi05_base, dentro del ecosistema OpenPI (Physical Intelligence). El modelo no es un LLM de proposito general, sino una politica visomotora (vision-language-action) que recibe instrucciones en lenguaje natural e imagenes de camaras y emite acciones de robot en el espacio articular.

La relevancia de esta publicacion es acotada: se trata de un artefacto de investigacion reutilizable para reproducir o inspeccionar un entrenamiento concreto (semilla 42, batch 128, 7,5 epocas, 10.319 pasos), no de un modelo listo para produccion. El repositorio conserva unicamente el ultimo checkpoint LoRA, con pesos en formato Orbax (JAX) y estadisticas de normalizacion, sin estado del optimizador ni resultados de evaluacion publicados.

Al estar basado en pi05, hereda la arquitectura y el conocimiento del modelo fundacional de Physical Intelligence, pero el ajuste fino esta restringido a una unica tarea y a una configuracion de robot concreta (adaptacion ALOHA de articulaciones y pinza, acciones delta y tres camaras: cam_high, cam_wrist_left, cam_wrist_right). No dispone de licencia declarada, lo que limita su uso comercial sin aclaracion previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi05 de OpenPI; adaptacion LoRA sobre el checkpoint pi05_base |
| Parametros totales | no disponible (no se detalla el tamano del adaptador LoRA ni del modelo base en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints Orbax en precision de entrenamiento; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | en (instrucciones en ingles) |
| Licencia | no disponible (el autor indica que aun no la ha especificado) |
| Formato de pesos | Orbax (JAX), directorios params/ y assets/ |
| Tamano del repositorio | 12,7 GB |
| Entradas | Imagenes de cam_high, cam_wrist_left y cam_wrist_right; instruccion textual |
| Salidas | Acciones delta en espacio articular y pinza (adaptacion ALOHA) |
| Checkpoint retenido | Paso 10319 (unico) |
| Semilla de entrenamiento | 42 |
| Batch size | 128 |
| Presupuesto de entrenamiento | 7,5 epocas |
| Configuracion OpenPI | pi05_fold_cloth_real_lora |
| Run de referencia | fold_cloth_75pct_s42_bs128_e7.5_72566 |

## Arquitectura y entrenamiento

El modelo parte de pi05, la familia de politicas visomotoras de Physical Intelligence implementada en OpenPI, que combina un backbone de vision-lenguaje con un cabezal de acciones. Sobre ese backbone se aplica un ajuste fino con LoRA (Low-Rank Adaptation), de modo que solo se entrenan matrices de bajo rango y el resto de pesos permanece congelado. El resultado es un adaptador pequeno en comparacion con el modelo base, aunque el repositorio ocupa 12,7 GB porque incluye los parametros completos necesarios para inferencia en formato Orbax, no solo las matrices LoRA.

El entrenamiento se realizo con la configuracion pi05_fold_cloth_real_lora, semilla 42, batch de 128 y 7,5 epocas, alcanzando el paso 10.319. La tarea se define con la instruccion "Fold the tablecloth in half". La configuracion usa adaptacion conjunta de articulaciones y pinza tipo ALOHA, acciones delta en espacio articular y tres camaras (alta y dos de muneca). Los assets del checkpoint incluyen estadisticas de normalizacion y los identificadores de episodios seleccionados. No se documentan en la model card detalles sobre el dataset (numero de episodios, horas de teleoperacion, composicion), ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion, ni innovaciones de decodificacion.

## Capacidades

- Ejecucion de una tarea robotica concreta: doblar un mantel por la mitad a partir de una instruccion en lenguaje natural.
- Percepcion visomotora multimodal con tres camaras simultaneas (vista alta y dos vistas de muneca).
- Generacion de acciones delta en espacio articular y control de pinza con adaptacion ALOHA.
- Condicionamiento por instruccion textual en ingles, lo que permite en principio variar la formulacion de la orden dentro del mismo dominio de tarea.
- Inferencia en el ecosistema OpenPI con JAX/Orbax.
- No se documentan capacidades de tool calling, razonamiento multi-paso general, dialogo, codigo, matematicas ni vision de proposito general; el alcance es exclusivamente la politica robotica ajustada.

## Casos de uso

- Reproduccion de experimentos: cargar el checkpoint en el codigo OpenPI con la configuracion pi05_fold_cloth_real_lora para verificar el comportamiento reportado en el run fold_cloth_75pct_s42_bs128_e7.5_72566.
- Investigacion en ajuste fino con LoRA: servir como referencia de como un adaptador de bajo rango modifica una politica VLA fundacional para una tarea de manipulacion deformable.
- Manipulacion de tejidos en laboratorio: doblar manteles o telas similares en un entorno controlado con un robot tipo ALOHA y las tres camaras previstas.
- Punto de partida para nuevas tareas de plegado: reutilizar el adaptador como inicializacion en entrenamientos con otros tejidos u otras instrucciones dentro del mismo dominio.
- Evaluacion comparativa de politicas: medir la tasa de exito frente al modelo base pi05_base sin ajuste en la misma tarea, para cuantificar la ganancia del LoRA.
- Docencia y divulgacion: ilustrar el flujo completo de OpenPI (entrenamiento, checkpoints Orbax, assets de normalizacion) con un ejemplo real y pequeno.
- Integracion en pipelines de investigacion robotica: desplegar el checkpoint en un banco de pruebas con JAX para experimentos de imitation learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de evaluacion aun no se han reportado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio de 12,7 GB sugiere que cargar los parametros en memoria requiere al menos del orden de 13 GB solo para pesos, mas memoria para activaciones y las tres camaras.
- GPU recomendadas: no especificadas por el autor; por el ecosistema JAX/Orbax se orienta a GPUs de datacenter (A100, H100) o GPUs consumer de gama alta con suficiente memoria.
- Cabe en GPU consumer: no confirmado; previsiblemente en modelos con 24 GB o mas (RTX 3090, RTX 4090) si el runtime JAX lo permite, aunque no hay datos publicados.
- Opciones de despliegue: codigo OpenPI con JAX y carga de checkpoints Orbax; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pi05-fold-cloth-lora-75pct | VLA con LoRA sobre pi05 | no disponible | no disponible | Plegado de mantel | no disponible | Hugging Face (12,7 GB) |
| pi05_base (OpenPI) | VLA fundacional | no disponible | no disponible | Manipulacion general | no disponible en esta ficha | Checkpoint referenciado en gs://openpi-assets |
| Otros adaptadores OpenPI | VLA con LoRA | no disponible | no disponible | Tareas especificas | variable | no disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto o parametros con alternativas concretas.

## Limitaciones y advertencias

- Alcance extremadamente narrow: solo se ha ajustado para doblar un mantel por la mitad; fuera de esa tarea el comportamiento no esta garantizado.
- Sin resultados de evaluacion publicados: no hay tasas de exito ni metricas que respalden su rendimiento.
- Licencia no especificada: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Dependencia del codigo y la configuracion OpenPI: los checkpoints Orbax requieren la version compatible del codigo y la configuracion pi05_fold_cloth_real_lora.
- Solo se conserva el ultimo checkpoint (paso 10319): no es posible reanudar el entrenamiento ni comparar estados intermedios, ya que se excluyen optimizador y estado de entrenamiento.
- Configuracion de hardware muy concreta: tres camaras con nombres fijos y adaptacion ALOHA; trasladarlo a otro robot exige reentrenamiento o reconfiguracion.
- Idioma de instruccion limitado al ingles.
- Riesgo de sobreajuste al entorno de recogida de datos: cambios de iluminacion, fondo o tipo de tela pueden degradar el comportamiento.
- Sin garantias de seguridad fisica: como politica robotica, requiere validacion en entorno controlado antes de operar cerca de personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zachttang/pi05-fold-cloth-lora-75pct
- Configuracion de entrenamiento del autor: https://huggingface.co/zachttang/pi05-fold-cloth-lora-75pct/tree/main/training
- OpenPI (repositorio oficial de Physical Intelligence): no disponible en la informacion proporcionada
- Checkpoint base referenciado: gs://openpi-assets/checkpoints/pi05_base/params (no es una URL web)
