# ThakiCloud/FleetWorker-E4B

## Resumen

FleetWorker-E4B es un ajuste fino (fine-tune) de tipo adaptador PEFT sobre el checkpoint NVIDIA Nemotron-3.5-Bolt-E4B-BF16, publicado por ThakiCloud bajo la licencia OpenMDW-1.1. Su proposito es concreto y acotado: clasificar elementos de un tablero de tareas a partir de su titulo, asignandoles una etiqueta de flujo de trabajo (proyecto) dentro de una taxonomia cerrada de 25 etiquetas genericas, y devolver el resultado como un unico objeto JSON compacto. El modelo base tiene 8.000 millones de parametros (segun el autor del checkpoint original), de los que 7.520 millones se almacenan en los ficheros GGUF publicados con el texto; la model card no especifica parametros activos ni datos de arquitectura mas alla del linaje "gemma4" y "nemotron" en sus etiquetas.

La relevancia practica viene del despliegue en dispositivo (on-device): el autor publica el adaptador PEFT, el modelo fusionado en BF16 y tres ficheros GGUF con cuantizacion mixta (Q4_K_M de 5.34 GB y Q4_K_M-NV de 6.18 GB), lo que lo hace ejecutable en hardware modesto. El caso de uso declarado es sugerir una etiqueta de proyecto con revision humana, no automatizar decisiones: la salida de prioridad no es fiable y el propio autor advierte explicitamente de que no debe usarse. A diferencia de un asistente generalista, es un clasificador especializado que solo puede emitir etiquetas de la lista que recibe en el prompt.

El modelo soporta ingles y coreano y utiliza el chat template del checkpoint original con el modo de razonamiento desactivado (`enable_thinking=False`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y torres multimodales en el checkpoint base; los GGUF publicados contienen solo el modelo de texto (sin torres de audio ni vision) |
| Parametros totales | 8.000 millones en el checkpoint BF16 completo (segun el autor); 7.520 millones en los ficheros GGUF de texto |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con tipos mixtos de llama.cpp: Q4_K_M (5,68 bits por peso sobre 7,52 B parametros) y Q4_K_M-NV (6,58 bits por peso, embeddings en 8 bits y proyeccion por capa en BF16); ademas hay BF16 fusionado y adaptador PEFT |
| Idiomas soportados | ingles, coreano |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el repositorio; enlace a https://openmdw.ai/license/1-1/); el modelo base es de NVIDIA y la licencia efectiva depende de sus terminos |
| Formato de pesos | safetensors (BF16 fusionado y adaptador LoRA/PEFT en `adapter/`), GGUF (tres ficheros) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino sobre `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, del que hereda la arquitectura transformer y el chat template. Los datos publicados no detallan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO o tecnicas de alineacion; la metodologia documentada es un fine-tune mediante LoRA/TL-SFT sobre el primer turno (segun la seccion de uso de la model card). El adaptador se publica en `adapter/` y el resultado fusionado en BF16.

El entrenamiento se realizo sobre nombres descriptivos y genericos de flujos de trabajo en lugar de los nombres internos de proyecto del tablero real, lo que evita filtrar nombres internos en los pesos y cuesta, segun el autor, aproximadamente 3 puntos de accuracy de proyecto frente al modelo con nombres internos. La taxonomia final son 25 etiquetas genericas (por ejemplo `synthetic-data-pipeline`, `legal-decision-models`, `point-of-sale-app`) mas las salidas especiales `other` y `unknown`.

## Capacidades

- Clasificacion de elementos de tablero de tareas: dado un titulo, devuelve una etiqueta de flujo de trabajo (proyecto) de una taxonomia cerrada de 25 etiquetas o `other`/`unknown`.
- Salida estructurada garantizada: emite siempre un unico objeto JSON compacto `{"project":..., "priority":...}`, sin texto adicional.
- Multilingue limitado: procesa titulos en ingles y en coreano.
- Campos especiales de abstención: etiquetas `other` y `unknown` cuando el texto no permite inferir el proyecto.
- Campo de prioridad (no fiable): emite `P0`/`P1`/`P2`/`P3`, pero el autor documenta que responde `P0` en 120 de 151 elementos sin prioridad asignada.
- Modo de razonamiento desactivado: funciona con `enable_thinking=False` y el chat template del checkpoint base.
- Sin tool calling, sin memoria de conversacion multicelda y sin vision/audio en los pesos publicados.

## Casos de uso

- Sugerencia de etiqueta de proyecto en tableros de tareas: el modelo recibe el titulo de un elemento nuevo y propone un flujo de trabajo de la lista permitida, que una persona confirma antes de aplicar. Es su uso principal declarado.
- Preclasificacion de bandeja de entrada: antes de la revision humana, se envian en lote los titulos de los elementos nuevos para agruparlos por flujo de trabajo y reducir el trabajo manual de triaje.
- Base para un fine-tune propio: el adaptador PEFT y la plantilla de prompt son un punto de partida reutilizable para entrenar sobre la taxonomia real de otra organizacion, sustituyendo la lista de 25 etiquetas de referencia.
- Clasificacion local en el dispositivo: con los GGUF Q4_K_M de 5.34-6.18 GB, puede ejecutarse en estaciones de trabajo o equipos perimetrales sin enviar titulos de tareas a servicios en la nube, lo que es relevante si los titulos contienen informacion confidencial.
- Rotulado asistido en herramientas internas de gestion: integrar la salida JSON en un formulario de creacion de tareas para mostrar la etiqueta sugerida como valor por defecto editable, nunca aplicada automaticamente.
- Analisis de series temporales de tableros: clasificar historicos de titulos para medir la distribucion de trabajo por flujo de trabajo, siempre que se valide previamente la accuracy sobre la taxonomia propia.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| Etiquetado de proyecto en tablero de tareas | Conjunto held-out independiente (206 elementos, interno) | Accuracy de proyecto | 0,5291 |
| Etiquetado de proyecto en tablero de tareas | Conjunto held-out mayor (594 elementos, interno) | Accuracy de proyecto | 0,5892 |

No hay datos de MMLU, HumanEval, GSM8K ni de comparacion con modelos de la misma categoria en la informacion disponible. El autor indica ademas que el uso de nombres genericos de flujo de trabajo en lugar de los nombres internos del tablero cuesta aproximadamente 3 puntos de accuracy de proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia por tamano de fichero publicada por el autor, los GGUF ocupan 5,34 GB (Q4_K_M) y 6,18 GB (Q4_K_M-NV); el BF16 fusionado requiere sustancialmente mas memoria.
- GPU recomendadas: no disponibles. El objetivo declarado es despliegue en dispositivo (on-device), con hardware de consumo o perimetral.
- Encaje en GPU de consumo: no se documenta de forma explicita; los ficheros GGUF de 5,34-6,18 GB estan dentro del rango de memoria de tarjetas de consumo modernas con cuantizacion, pero el autor no da cifras de VRAM ni de GPU concretas.
- Opciones de despliegue: Transformers con el adaptador PEFT o el modelo fusionado, y llama.cpp para los ficheros GGUF (el autor menciona explicitamente los tipos de cuantizacion de llama.cpp).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

El autor documenta una familia de especialistas que comparte el mismo checkpoint base, la misma licencia OpenMDW-1.1 y la misma estructura de ficheros:

| Modelo | Tarea | Idiomas | Uso previsto |
|---|---|---|---|
| MetisRCA-E4B | Causa raiz de incidentes a partir de candidatos de runbook y observaciones, o abstenerse | Ingles | Seleccion de evidencia y abstención en un bucle de diagnostico de incidentes |
| FleetWorker-E4B (este modelo) | Titulo de elemento de tablero a etiqueta de flujo de trabajo (proyecto) | Ingles, coreano | Sugerir etiqueta de proyecto con confirmacion humana |
| KO-VoicePersona-E4B | Respuestas de persona hablada en coreano y llamadas a herramientas (vista previa de investigacion) | Coreano | Investigacion sobre una capa de persona hablada detras de ASR y TTS propios |

No hay comparativas publicadas frente a modelos de terceros de tamaño similar ni frente a clasificadores especificos de triaje.

## Limitaciones y advertencias

- El campo `priority` no es fiable: el modelo responde `P0` en 120 de 151 elementos cuya prioridad nunca se asigno. El autor prohibe explicitamente mostrarlo como urgencia o escribirlo de vuelta al tablero.
- La accuracy de proyecto medida es moderada (0,53 en el conjunto de 206 elementos y 0,59 en el de 594), por lo que la etiqueta debe tratarse como sugerencia y requerir confirmacion humana.
- La taxonomia es cerrada: solo puede emitir las 25 etiquetas genericas incluidas en el prompt, `other` o `unknown`; no sirve directamente para la taxonomia de otra organizacion sin un nuevo fine-tune.
- El uso original de nombres internos de proyecto no esta incluido en los pesos: se sustituyeron por nombres genericos, con una perdida de unos 3 puntos de accuracy frente al modelo con nombres internos.
- Los ficheros GGUF contienen solo el modelo de texto: las torres de audio y vision del checkpoint base no estan incluidas.
- Cobertura linguistica limitada a ingles y coreano.
- Licencia OpenMDW-1.1 sujeta a las condiciones del modelo base de NVIDIA; conviene revisar los terminos de uso comercial antes de desplegar en produccion.
- No hay datos publicados de longitud de contexto, VRAM ni latencia, lo que dificulta dimensionar un despliegue en produccion.

## Enlaces

- [Modelo en Hugging Face: ThakiCloud/FleetWorker-E4B](https://huggingface.co/ThakiCloud/FleetWorker-E4B)
- [Modelos base: nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16)
- [Licencia OpenMDW-1.1](https://openmdw.ai/license/1-1/)
- [Coleccion ThakiCloud Bolt E4B Specialists](https://huggingface.co/collections/ThakiCloud/thakicloud-bolt-e4b-specialists-6ade97db98b0258cb49447a0)
- [ThakiCloud/MetisRCA-E4B](https://huggingface.co/ThakiCloud/MetisRCA-E4B)
- [ThakiCloud/KO-VoicePersona-E4B](https://huggingface.co/ThakiCloud/KO-VoicePersona-E4B)
- Model card en coreano: `MODEL_CARD.ko.md` incluido en el repositorio del modelo.
