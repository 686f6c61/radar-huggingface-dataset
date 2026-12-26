# rajarshidattapy/Dash-new-0.8b

## Resumen

Dash(new)-0.8b es un modelo vision-language-action (VLA) orientado a computer use, es decir, a controlar interfaces graficas mediante acciones de raton (movimientos, clics y gestos). Lo desarrolla Dan Labs (la cuenta de Hugging Face rajarshidattapy) y parte del backbone Qwen/Qwen3.5-0.8B del equipo Qwen. El problema que aborda es la conversion de observaciones de pantalla en acciones discretas de raton sobre aplicaciones de escritorio.

La propuesta tecnica es un ajuste fino con LoRA sobre grabaciones publicas del dataset ServiceNow/VideoCUA, con posterior fusion de los pesos LoRA en el modelo base. El modelo tiene aproximadamente 0,8 mil millones de parametros y hereda la arquitectura, la ventana de contexto y los idiomas del backbone Qwen3.5-0.8B, aunque la model card no explicita esos valores.

Su relevancia actual es acotada pero concreta: los agentes de computer use suelen requerir modelos que generalicen bien la prediccion del puntero y del gesto. Aqui se publican metricas comparativas antes y despues del ajuste sobre 499 pasos retenidos de 112 tareas en 19 aplicaciones, y el salto en precision de puntero es de 19,2% a 54,3%, con lo que se documenta de forma verificable hasta donde llega un ajuste barato (1 h 35 min en una sola GPU L4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del backbone transfomer Qwen/Qwen3.5-0.8B; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible (el nombre del modelo indica 0.8b; no se publica un recuento exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (determinada por el backbone Qwen3.5-0.8B, no explicitada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 4,4 GB, con directorios `pretrained_model/` y `processor/`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA (adaptador de bajo rango) sobre el backbone Qwen/Qwen3.5-0.8B, con fusion posterior de los pesos LoRA en los pesos del modelo base. El ajuste se realiza sobre acciones de raton extraidas de grabaciones publicas del dataset ServiceNow/VideoCUA, que el autor describe como etiquetado debil porque los objetivos se derivan automaticamente de grabaciones de pantalla. El entrenamiento se hizo durante 3 epocas sobre 3.808 ventanas (519 de validacion), con batch 2 y 4 pasos de acumulacion, en una sola GPU L4, con una duracion total de 1 hora y 35 minutos. Se selecciono el ultimo checkpoint.

La evaluacion se realizo sobre 499 pasos retenidos de 112 tareas no usadas en entrenamiento, en las mismas 19 aplicaciones. Se miden precision del puntero (pointer hit), precision del gesto (gesture accuracy), acierto combinado y error medio de cursor en pixeles de origen. No se documenta el uso de RLHF ni DPO, ni se detalla la composicion del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Prediccion de acciones de raton sobre observaciones de pantalla: movimiento del puntero y seleccion de gesto (por ejemplo clic o clic derecho).
- Modelado de tareas guiadas por instrucciones en lenguaje natural, con el objetivo de completar tareas de computer use en aplicaciones de escritorio.
- Manejo de un estado explicito de terminacion: el modelo puede reportar `complete` o `impossible` ademas de actuar.
- Capacidades heredadas del backbone Qwen3.5-0.8B (comprension de lenguaje y vision) en la medida en que el ajuste LoRA las conserva, sin que la model card documente alcance ni metricas al respecto.
- Soporte de tool calling, function calling, agentes multi-paso y modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatizacion de tareas repetitivas de escritorio: el modelo puede predecir el clic y el gesto necesarios para completar acciones acotadas (por ejemplo rellenar un formulario o abrir un menu) en las 19 aplicaciones presentes en el dataset de entrenamiento.
- Agente de escritorio para navegacion de GUI en entornos controlados: sirve como componente de accion dentro de un bucle de agente donde la observacion es una captura de pantalla y la salida es una accion de raton, al estilo de los agentes computer use.
- Pruebas de extremo a extremo sobre interfaces de escritorio: se puede comparar el comportamiento de un agente antes y despues de integrar el modelo con el protocolo de evaluacion del autor (precision de puntero y de gesto sobre pasos retenidos).
- Asistente de accesibilidad con control de puntero: en escenarios de baja precision motora, un modelo que convierte instrucciones en acciones de raton puede delegar clics y gestos sobre una GUI, con la advertencia de que el modelo aun falla en gestos raros.
- Investigacion en VLA para GUI: el modelo y su notebook (`notebook.ipynb`) sirven como base reproducible para experimentos con LoRA (datos, modelo, perdidas, entrenamiento y evaluacion) ejecutables como Hugging Face Job en una GPU L4.
- Clasificacion de estado de tarea (accion, `complete`, `impossible`): aunque hoy el modelo marca `complete` o `impossible` en el 20% de pasos donde hay accion, la salida puede usarse como senal de parada para instrumentar flujos semi-automaticos revisados por un humano.
- Benchmarking interno de agentes GUI: al estar publicado el conjunto de metricas del autor sobre 499 pasos, se puede usar como referencia para medir la calidad de puntero de otros modelos del mismo tamano.

## Benchmarks y rendimiento

| Metrica | Antes del ajuste | Dash(new)-0.8b | Cambio (IC 95%) |
|---|---|---|---|
| Precision de puntero (pointer hit) | 19,2% | 54,3% | +35,1 pts (29,7 a 40,2) |
| Precision de gesto | 70,9% | 84,0% | +13,0 pts (9,3 a 16,7) |
| Ambos correctos | 9,0% | 45,5% | +36,5 pts (31,5 a 41,7) |
| Ambos correctos y el modelo actua | 8,0% | 37,9% | +29,9 pts (24,9 a 34,8) |
| Error medio de cursor (pixeles de origen) | 345 | 79 | no disponible |

Evaluacion sobre 499 pasos retenidos de 112 tareas no usadas en entrenamiento en 19 aplicaciones. Referencia adicional: predecir siempre el gesto mas comun obtiene un 70,7% de precision de gesto. No se publican resultados de MMLU, HumanEval, GSM8K ni de conjuntos estandar, por lo que la comparativa con modelos externos no esta disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con aproximadamente 0,8 mil millones de parametros, la estimacion orientativa de inferencia es de unos 1,6 GB en fp16, ~1 GB en 8 bits y ~0,6 GB en 4 bits; estas cifras son estimaciones generales por tamano, no datos publicados para este modelo.
- GPU recomendadas: no disponibles. El entrenamiento se hizo en una GPU NVIDIA L4 (perfil `l4x1` en Hugging Face Jobs), que marca un minimo practico para reproducir el ajuste. Para inferencia no se publican recomendaciones.
- Cabida en GPU de consumo: si, cabe con holgura en cualquier GPU de consumo moderna segun el tamano del backbone, pero no se han publicado mediciones.
- Opciones de despliegue: no se documentan despliegues en vLLM, llama.cpp o Ollama. El repositorio proporciona el pipeline en `notebook.ipynb` y el lanzador `hf_job.py` para ejecutar como Hugging Face Job. Los pesos estan en safetensors, por lo que se cargan con `transformers` siempre que el backbone Qwen3.5-0.8B sea compatible con la version instalada.
- Latencia y throughput: no disponibles. Tiempo de entrenamiento documentado: 1 h 35 min para 3 epocas sobre 3.808 ventanas con batch 2 y 4 pasos de acumulacion en una L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dash(new)-0.8b | ~0,8B (nominal; no se publica recuento exacto) | no disponible | pointer hit 54,3%; gesture accuracy 84,0%; ambos 45,5% (499 pasos, 19 apps) | apache-2.0 | Hugging Face (0 descargas, 1 like) y GitHub Dan-Labs-Agi/Dash_model |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B (nominal) | no disponible | pointer hit 19,2%; gesture accuracy 70,9%; ambos 9,0% en el mismo protocolo | no disponible en la informacion proporcionada | Hugging Face |
| Otros agentes computer use | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con otros modelos de la misma categoria (computer use o VLA para GUI) en la informacion proporcionada. La unica comparativa valida es la del propio autor frente al backbone antes del ajuste, medida en el mismo conjunto de 499 pasos.

## Limitaciones y advertencias

- Paradas falsas: en 98 de 499 pasos de test (20%) el modelo reporta `complete` o `impossible` aunque la grabacion muestra una accion; antes del ajuste lo hacia en 96 pasos. VideoCUA no tiene resultados verificados, por lo que la cabeza de estado no recibio etiquetas de entrenamiento.
- Gestos raros: el test contiene 2 dobles clics (ambos fallidos), 3 clics derechos (1 correcto) y ningun caso de desplazamiento (scroll). No hay evidencia de rendimiento en esos gestos.
- Etiquetas debiles: los objetivos se derivan automaticamente de grabaciones de pantalla y algunas pueden ser incorrectas. Las cifras sirven para comparar modelos, no como precision del mundo real.
- Alcance evaluado: no se probaron tareas completas ni aplicaciones fuera de las 19 del conjunto. Hay instrucciones duplicadas entre particiones de datos (2 en test).
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones de los datos de entrenamiento (dataset ServiceNow/VideoCUA) y del backbone Qwen3.5-0.8B, cuyas condiciones no se detallan en la model card.
- Sesgos y alucinaciones: no se han documentado sesgos; el riesgo principal en produccion es la emision de acciones incorrectas o de paradas falsas, que en un agente autonomo puede dejar la tarea incompleta o desencadenar pulsaciones no deseadas.
- Idiomas: no se especifican idiomas soportados, por lo que el comportamiento multilingue de las instrucciones no es verificable.
- Adopcion: el modelo pasa por tener 0 descargas y 1 like en el momento de la consulta, por lo que puede ser un artefacto experimental mas que un modelo validado en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rajarshidattapy/Dash-new-0.8b
- Codigo en GitHub: https://github.com/Dan-Labs-Agi/Dash_model
- Backbone: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ServiceNow/VideoCUA
