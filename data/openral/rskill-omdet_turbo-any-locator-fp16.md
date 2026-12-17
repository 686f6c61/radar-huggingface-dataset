# OpenRAL/rskill-omdet_turbo-any-locator-fp16

## Resumen

`rskill-omdet_turbo-any-locator-fp16` es un paquete (rSkill) publicado por OpenRAL que envuelve el checkpoint `omlab/omdet-turbo-swin-tiny-hf`, un detector de objetos open-vocabulary en tiempo real basado en OmDet-Turbo con backbone Swin-tiny. No es un modelo de lenguaje ni un VLM: es un detector de objetos de unos 115 M de parametros que responde a consultas en texto libre ("find X") sobre un fotograma RGB, devolviendo etiqueta, confianza y bounding box.

Su relevancia radica en el rol que ocupa dentro de la arquitectura OpenRAL: actua como localizador bajo demanda (`mode: on_demand`) invocado por un razonador mediante la herramienta de solo lectura `locate_in_view`. Se presenta como alternativa ligera, en proceso y en tiempo real (presupuesto de latencia de 200 ms por chunk, ~0,6 GB de VRAM minima) a un VLM de 3B como LocateAnything para consultas simples de tipo "hay un objeto X en la vista actual". El paquete no copia pesos: referencia el checkpoint Apache-2.0 upstream.

Es un componente de robotica/agentes visuales, no un modelo generativo: no emite chunks de accion ni controla actuadores, y declara compatibilidad con cualquier embodiment que disponga de camara RGB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector transformer open-vocabulary OmDet-Turbo con backbone Swin-tiny (Efficient Fusion Head) |
| Parametros totales | ~115 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen, minimo 640x480) |
| Tipos de cuantizacion | fp16 (declarado en el manifiesto); el backend carga por defecto en fp32 |
| Idiomas soportados | Ingles (consultas de texto libre en ingles) |
| Licencia | Apache-2.0 (uso comercial permitido) |
| Formato de pesos | Pesos upstream en Hugging Face (`omlab/omdet-turbo-swin-tiny-hf`); este repo no contiene pesos (tamano de repo 0.0 GB) |

## Arquitectura y entrenamiento

OmDet-Turbo es un detector transformer open-vocabulary en tiempo real disenado para `transformers` (`AutoModelForZeroShotObjectDetection`). Combina un backbone Swin-tiny con un Efficient Fusion Head que fusiona las caracteristicas visuales con las representaciones del texto de la consulta, permitiendo detectar clases no vistas durante el entrenamiento (zero-shot) a partir de una lista de clases en texto libre. La consulta se parsea en una lista multi-etiqueta separada por comas o por la etiqueta `</c>`; una frase unica se interpreta como una sola clase.

El entrenamiento es el del checkpoint upstream OmDet-Turbo (paper arXiv:2403.06892, *Real-time Transformer-based Open-Vocabulary Detection with Efficient Fusion Head*), con datos de Objects365 / GoldG y datos de grounding segun la publicacion original. Este paquete rSkill no reentrena ni modifica los pesos: solo anade un manifiesto `rskill.yaml` que lo expone como servicio `locate_in_view` (deteccion one-shot con `detect_with_query`) y como topico `detector_query` (retargeting persistente con `set_query`). El backend `OmDetTurboDetector` (`DetectorTier.ZEROSHOT_HF`) se ejecuta en proceso y comparte codigo con el hermano continuo `omdet-turbo-indoor`.

## Capacidades

- Deteccion de objetos open-vocabulary y zero-shot a partir de texto libre en ingles (cualquier clase solicitada por el razonador, no limitada a un vocabulario fijo).
- Localizacion bajo demanda sobre el fotograma actual: devuelve si el objeto esta visible y donde, con `(label, confidence, bbox_xyxy)`.
- Salida estructurada `ObjectsMetadata` como lista de `ObjectDetection2D`; no genera chunks de accion.
- Deteccion multi-etiqueta: la consulta puede incluir varias clases separadas por comas o `</c>`.
- Retargeting persistente de la consulta mediante el topico `detector_query` (`set_query`).
- Integracion como herramienta de solo lectura (`locate_in_view`) para razonadores y agentes multi-paso.
- Independiente del embodiment: funciona con cualquier camara RGB de al menos 640x480 en formato BGR `uint8`.
- Escenas declaradas: tabletop, cocina, interior, hogar y oficina.
- No soporta tool calling generativo, agentes de texto, vision-lenguaje conversacional ni thinking mode: es exclusivamente un detector.

## Casos de uso

- Localizacion bajo demanda en robotica: un razonador pregunta "is the red stapler in view right now?" y el detector ejecuta una pasada unica sobre el ultimo fotograma cacheado de la camara, devolviendo bounding boxes con confianza; adecuado porque el coste (~200 ms, ~0,6 GB de VRAM) permite consultas interactivas sin cargar un VLM de 3B.
- Sustitucion ligera de un VLM de localizacion: para consultas simples de tipo "find X", este detector evita el coste de inferencia de un modelo de 3B manteniendo una licencia Apache-2.0 y ejecucion en proceso.
- Manipulacion de objetos en entornos tabletop: en simulacion LIBERO (`libero_object`) detecta clases como "can, bottle, box, basket, milk carton" sobre fotogramas de 480x480 con umbral de score 0.3, util para pipelines de evaluacion y planificacion de agarre.
- Inspeccion y logistica en interior: localizacion zero-shot de objetos no previstos en un vocabulario fijo (cajas, contenedores, herramientas) en escenas de oficina o almacen sin reentrenamiento.
- Automatizacion de tareas de hogar o cocina: un agente puede consultar la presencia y posicion de utensilios o ingredientes antes de decidir una accion, usando la salida `ObjectDetection2D` como entrada de un planificador.
- Filtrado y enrutado de percepcion: el modo `on_demand` permite consultar solo cuando el banco de detectores continuos no cubre la clase solicitada, reduciendo computo frente a un detector continuo.
- Prototipado de agentes visuales multi-paso: al exponerse como servicio `locate_in_view` y topico `detector_query`, se integra en bucles de razonamiento donde el agente decide que buscar en cada paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta datos operativos del paquete: latencia objetivo de 200 ms por chunk, VRAM minima de 0,6 GB, runtime PyTorch y dtype fp16. El paper upstream (arXiv:2403.06892) contiene las evaluaciones de OmDet-Turbo, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: ~0,6 GB minima declarada en el manifiesto (`min_vram_gb: 0.6`) para el checkpoint de ~115 M de parametros en fp16; el backend carga por defecto en fp32, lo que incrementa el consumo de memoria.
- GPU recomendadas: cualquier GPU con CUDA y al menos ~1 GB de VRAM libre; el modelo es lo bastante pequeno para GPUs de gama baja y para GPUs integradas con soporte CUDA.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, series GTX 16xx, RTX 20xx/30xx/40xx) e incluso en hardware de borde con CUDA.
- Opciones de despliegue: inferencia en proceso mediante el backend `OmDetTurboDetector` de OpenRAL (`DetectorTier.ZEROSHOT_HF`) sobre `transformers`; al ser un modelo `AutoModelForZeroShotObjectDetection` estandar, puede servirse con cualquier runtime de `transformers` (por ejemplo, TGI no aplica; si aplican frameworks de vision como TorchServe o integracion directa en Python). No se mencionan exportaciones GGUF ni llama.cpp.
- Latencia y throughput estimados: presupuesto de 200 ms por chunk (`latency_budget.per_chunk_ms: 200`); no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-omdet_turbo-any-locator-fp16 (este) | ~115 M | Imagen RGB >= 640x480; consulta de texto libre | No disponible (latencia objetivo 200 ms) | Apache-2.0 | Hugging Face (manifiesto rSkill; pesos upstream) |
| omdet-turbo-indoor (hermano continuo de OpenRAL) | ~115 M | Igual (mismo checkpoint) | No disponible | Apache-2.0 | Hugging Face (mismo checkpoint upstream) |
| NVIDIA LocateAnything (VLM de localizacion) | ~3 B | Imagen + texto | No disponible | No disponible | Mencionado en la model card como alternativa de mayor tamano |

La diferencia clave frente al hermano continuo es el modo de operacion (`on_demand` frente a productor continuo en world state), no los pesos. Frente a LocateAnything, el detector es aproximadamente 26 veces menor en parametros y se ejecuta en proceso, a cambio de limitarse a consultas simples de localizacion.

## Limitaciones y advertencias

- Es un detector, no un modelo generativo: no produce texto, razonamiento, codigo ni acciones; no debe evaluarse como LLM o VLM.
- Las consultas de texto libre estan en ingles; no se declara soporte multilingue.
- Riesgo de falsos positivos y negativos propio de la deteccion zero-shot: el ejemplo de la model card aplica un umbral de score >= 0.3, y las cajas pueden aparecer bajo varias etiquetas simultaneamente.
- Requiere una camara RGB de al menos 640x480 en formato BGR `uint8`; no se declara soporte de profundidad, RGB-D ni otras modalidades.
- El paquete no contiene pesos (tamano de repo 0.0 GB): depende de la disponibilidad del checkpoint upstream `omlab/omdet-turbo-swin-tiny-hf`.
- El backend carga por defecto en fp32 aunque el manifiesto declare fp16; conviene verificar el consumo real de VRAM en produccion.
- Estado experimental en la tabla de robots (`any`, experimental); el soporte se limita a camara.
- Licencia Apache-2.0 en los pesos upstream, con uso comercial permitido segun el manifiesto (`is_commercial_use_allowed: true`); deben respetarse las condiciones de atribucion de Apache-2.0.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay evidencia cuantitativa de precision frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-omdet_turbo-any-locator-fp16
- Checkpoint upstream: https://huggingface.co/omlab/omdet-turbo-swin-tiny-hf
- Paper OmDet-Turbo: https://arxiv.org/abs/2403.06892
- Hermano continuo (rSkill): `omdet-turbo-indoor` (referenciado en la model card, sin URL directa en la informacion disponible)
- Repositorio OpenRAL: no disponible (las rutas del codigo aparecen como rutas relativas en la model card)
