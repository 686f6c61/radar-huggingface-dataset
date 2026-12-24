# ThakiCloud/FleetWorker-E4B

## Resumen

FleetWorker-E4B es un ajuste fino (LoRA) de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, publicado por ThakiCloud el 27 de octubre de 2026, concebido como un clasificador pequeno para elementos de tableros de tareas. Dado el titulo de un item, el modelo devuelve un objeto JSON con dos campos: la etiqueta de proyecto (work stream) a la que pertenece y una sugerencia de prioridad. El campo util es el proyecto; el campo de prioridad no es fiable y el autor recomienda no utilizarlo.

El modelo fue entrenado con nombres genericos de work stream en lugar de los nombres internos reales del tablero, de modo que los pesos no contienen nombres internos; segun el autor, esto cuesta aproximadamente 3 puntos de exactitud frente al modelo con nombres internos. La taxonomia cubre 25 etiquetas genericas (por ejemplo `synthetic-data-pipeline`, `legal-decision-models`, `point-of-sale-app`), por lo que debe entenderse como un punto de partida para ajustar al tablero propio y no como un clasificador directo para otra taxonomia. Se publica como adaptador PEFT, checkpoint fusionado en BF16 y tres archivos GGUF, bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base Nemotron 3.5 Bolt E4B; etiquetas del repo: gemma4, nemotron) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publican tres archivos GGUF, sin detallar tipos; el repo incluye la etiqueta `imatrix`) |
| Idiomas soportados | en, ko |
| Licencia | OpenMDW-1.1 (campo `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (adaptador PEFT en `adapter/` y BF16 fusionado) y GGUF |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 |
| Pipeline | text-generation |
| Tamano del repo | 35.7 GB |
| Descargas | 2020 |

## Arquitectura y entrenamiento

FleetWorker-E4B es un fine-tune con LoRA sobre el checkpoint BF16 nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16. El uso previsto es clasificacion de elementos de tablero de tareas con generacion de JSON restringido a una lista de etiquetas proporcionada en el prompt de sistema. El prompt de sistema enumera las etiquetas de proyecto y las prioridades permitidas; el mensaje de usuario contiene el titulo del item (en coreano o ingles) y el modelo responde con exactamente un objeto JSON compacto con las claves `project` y `priority`, admitiendo tambien los valores `other` y `unknown` para el proyecto.

La plantilla de chat es la del checkpoint base, con el modo de razonamiento desactivado (`enable_thinking=False`). No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Como innovacion practica destacable, el autor entrenó el modelo con nombres descriptivos y genericos de work stream en lugar de los nombres internos del tablero, lo que evita filtrar informacion confidencial en los pesos a cambio de unos 3 puntos de exactitud.

## Capacidades

- Generacion de texto en modo JSON restringido: emite un unico objeto compacto `{"project":..., "priority":...}` sin texto adicional.
- Clasificacion de titulos de tareas en una taxonomia cerrada de 25 etiquetas genericas de work stream, con opcion de `other` y `unknown`.
- Comprension de titulos en ingles y coreano.
- Sugerencia de prioridad entre P0, P1, P2 y P3 (no fiable fuera de items explicitamente priorizados: responde P0 en 120 de 151 items sin prioridad asignada).
- No soporta tool calling, agentes multi-paso, vision ni audio segun la informacion disponible.
- El prompt de sistema es configurable, por lo que la lista de etiquetas puede sustituirse al reajustar el modelo.

## Casos de uso

- Etiquetado asistido de tableros de tareas: dado el titulo de un item nuevo, el modelo propone la etiqueta de proyecto y una persona la confirma; es adecuado por su formato de salida JSON estricto y su tamano reducido para ejecucion on-device.
- Pre-clasificacion de bandejas de entrada: ordenar un lote de items por work stream antes de la revision humana, reduciendo el tiempo de triaje manual.
- Enrutado preliminar de incidencias internas: asignar un work stream a tickets recien creados en herramientas propias de gestion de trabajo, usando solo el campo `project`.
- Base para fine-tuning propio: partir del adaptador LoRA o del modelo fusionado para entrenar una taxonomia especifica de tablero, sustituyendo la lista de etiquetas del prompt por la lista interna.
- Clasificacion por lotes en entorno local o de borde: el modelo es pequeno y se distribuye tambien en GGUF, por lo que puede ejecutarse sin GPU en portatiles o servidores modestos.
- Normalizacion de titulos de tareas en ingles y coreano: unificacion de la redaccion de items de un tablero bilingue antes de un analisis posterior.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados por terceros):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Task-board project labelling | Independent held-out set (206 items, interno, split `test_indep`) | Project accuracy | 0.5291 |
| Task-board project labelling | Larger held-out test set (594 items, interno) | Project accuracy | 0.5892 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor no publica tamanos de parametros ni cifras de VRAM. El repo ocupa 35.7 GB, pero incluye adaptador, modelo fusionado y tres GGUF, por lo que no permite inferir la VRAM de inferencia.
- GPU recomendadas: no disponibles; la ficha del autor enfatiza el uso on-device, lo que sugiere ejecucion en CPU o GPU de consumo, aunque sin datos concretos.
- Compatibilidad con GPU de consumo: no determinada en la informacion disponible.
- Opciones de despliegue: Transformers + PEFT (codigo de ejemplo incluido en la model card), llama.cpp u otros motores compatibles con GGUF (no confirmado en la fuente), endpoints compatibles (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Del mismo autor y con el mismo modelo base:

| Modelo | Funcion | Idioma | Uso recomendado |
|---|---|---|---|
| MetisRCA-E4B | Causa raiz de incidentes a partir de runbook y observaciones, o absteccion | en | Seleccion de evidencia y absteccion en bucles de diagnostico de incidentes |
| FleetWorker-E4B (este modelo) | Titulo de item de tablero -> etiqueta de work stream | en, ko | Sugerir etiqueta de proyecto para items nuevos, con confirmacion humana |
| KO-VoicePersona-E4B | Respuestas y tool calls de persona hablada en coreano (preview de investigacion) | ko | Investigacion sobre capa de persona hablada tras ASR y TTS propios |

Los tres comparten el modelo base, la licencia OpenMDW-1.1 y la misma estructura de archivos. No se han publicado comparativas con modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- El campo `priority` no es fiable: en 151 items sin prioridad asignada, el modelo responde P0 en 120 de ellos. No debe mostrarse como urgencia ni escribirse automaticamente en el tablero.
- La taxonomia es cerrada: solo emite las 25 etiquetas genericas indicadas en el prompt, `other` o `unknown`. No sirve como clasificador directo para una taxonomia de tablero distinta.
- Exactitud moderada: 0.5291 en el conjunto independiente de 206 items y 0.5892 en el conjunto de 594 items, sobre datos internos no publicados.
- El entrenamiento con nombres genericos de work stream reduce alrededor de 3 puntos la exactitud frente al modelo con nombres internos.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: acotado en el campo `project` por la lista de etiquetas permitida; puede ser mayor si el prompt de sistema no restringe las etiquetas.
- Idiomas: solo en y ko; comportamiento en castellano no documentado.
- Licencia: OpenMDW-1.1; revisar los terminos del documento antes de uso comercial.
- En produccion: usar solo el campo `project` y mantener siempre revision humana de la etiqueta sugerida.
- Datos de benchmarks declarados como no verificados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/FleetWorker-E4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Model card en coreano: https://huggingface.co/ThakiCloud/FleetWorker-E4B/blob/main/MODEL_CARD.ko.md
- Modelo hermano MetisRCA-E4B: https://huggingface.co/ThakiCloud/MetisRCA-E4B
- Modelo hermano KO-VoicePersona-E4B: https://huggingface.co/ThakiCloud/KO-VoicePersona-E4B
- Coleccion ThakiCloud Bolt E4B Specialists: https://huggingface.co/collections/ThakiCloud/thakicloud-bolt-e4b-specialists-6ade97db98b0258cb49447a0
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
