# OpenRAL/rskill-omdet_turbo-any-indoor-fp16

## Resumen

`OpenRAL/rskill-omdet_turbo-any-indoor-fp16` es un paquete de habilidad (rSkill) de OpenRAL que envuelve el detector de objetos de vocabulario abierto OmDet-Turbo con backbone Swin-tiny, publicado por el laboratorio OMLab. El modelo resuelve la deteccion zero-shot de objetos en imagenes RGB sin necesidad de reentrenamiento, aceptando una lista de etiquetas en texto como consulta. Este paquete concreto fija un vocabulario curado de aproximadamente 266 clases de interior (cocina, menaje, electrodomesticos, muebles, herramientas, contenedores) y lo expone como productor de percepcion en segundo plano dentro del runtime de OpenRAL.

La relevancia practica radica en que amplia el conjunto de clases detectables muy por encima de las 80 categorias de COCO sin requerir prompting de un razonador, publicando `ObjectsMetadata` en el topico `/openral/perception/objects` en cada fotograma. Al ser una arquitectura nativa de `transformers` (`AutoModelForZeroShotObjectDetection`), se ejecuta en proceso bajo `transformers>=5`, evitando sidecars y comunicacion por ZMQ. El paquete no copia pesos: referencia el checkpoint Apache-2.0 `omlab/omdet-turbo-swin-tiny-hf`, con unos 115 millones de parametros y un presupuesto de latencia declarado de 200 ms por chunk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion de objetos de vocabulario abierto (OmDet-Turbo) con backbone Swin-tiny y Efficient Fusion Head |
| Parametros totales | ~115 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 (dtype declarado en el manifiesto); el backend carga por defecto en fp32 |
| Idiomas soportados | en (etiquetas de texto en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible en el paquete (referencia `hf://omlab/omdet-turbo-swin-tiny-hf`; pesos no copiados) |

## Arquitectura y entrenamiento

OmDet-Turbo es un detector transformer de vocabulario abierto en tiempo real descrito en el paper arXiv:2403.06892, *Real-time Transformer-based Open-Vocabulary Detection with Efficient Fusion Head*. Combina un backbone Swin-tiny con una cabeza de fusion eficiente que procesa consultas de texto (etiquetas) junto con caracteristicas visuales para producir cajas delimitadoras y etiquetas con puntuacion de confianza. El paquete se integra como `DetectorTier.ZEROSHOT_HF` mediante el backend `OmDetTurboDetector`, que carga procesador y modelo en la primera llamada a `detect()`, mueve el modelo a CUDA si esta disponible (con fallback a CPU) y ejecuta `processor.post_process_grounded_object_detection` sobre el vocabulario fijo del manifiesto.

Los datos de entrenamiento del modelo upstream son Objects365, GoldG y datos de grounding segun la publicacion de OmDet-Turbo; no se detalla en la informacion disponible el numero exacto de tokens, la composicion completa del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un detector). La innovacion tecnica destacable es la Efficient Fusion Head, que permite deteccion open-vocabulary en tiempo real con un coste computacional bajo (~115 M de parametros), y el hecho de ser una arquitectura de primera clase en `transformers`, lo que habilita ejecucion en proceso sin sidecar.

## Capacidades

- Deteccion de objetos open-vocabulary zero-shot: acepta etiquetas en texto como consulta sin reentrenamiento.
- Vocabulario fijo curado de aproximadamente 266 clases de interior: cocina, menaje, electrodomesticos, muebles, herramientas y contenedores.
- Deteccion sobre escenas de interior: mesa, cocina, hogar, oficina y bano.
- Salida de detecciones 2D con etiqueta, confianza y caja `bbox_xyxy` por objeto (`ObjectDetection2D`).
- Publicacion no solicitada de `ObjectsMetadata` en `/openral/perception/objects` en cada fotograma, sin prompting del razonador.
- Independiente de la encarnacion (embodiment-agnostic): funciona con cualquier camara RGB de al menos 640x480 en formato BGR `uint8`.
- Consumo de fotogramas desde la rama camera-tee en memoria del sistema, compartida con los niveles CPU ONNX y VLM-sidecar.
- No emite chunks de accion ni controla actuadores; no tiene contrato de propiocepcion.
- Soporte de multiples etiquetas por caja: cada caja puede listar sus dos etiquetas principales mas un contador "+N" de etiquetas adicionales.

## Casos de uso

- Percepcion de fondo en robots de interior: el detector publica `ObjectsMetadata` en cada fotograma sin que el razonador tenga que consultarlo, proporcionando al modelo del mundo unas 266 clases en lugar de las 80 de COCO para tareas de manipulacion domestica.
- Manipulacion de mesa (tabletop): al cubrir menaje, utensilios y contenedores, permite localizar objetos de cocina y oficina en tiempo real con un presupuesto de 200 ms por chunk, adecuado para bucles de control de brazo robotico.
- Asistencia en cocina: deteccion de electrodomesticos, vajilla y alimentos en escenas de cocina para sistemas de ayuda o inventario visual, aprovechando el vocabulario curado de interior.
- Monitorizacion de espacios de oficina: identificacion de mobiliario, herramientas y objetos de escritorio en flujos de camara continua, con salida estructurada lista para consumir por otros modulos.
- Pipelines de vision en tiempo real: al ser una arquitectura nativa de `transformers` que corre en proceso bajo `transformers>=5`, se integra en el runtime de OpenRAL sin sidecar ni ZMQ, reduciendo latencia y complejidad operativa.
- Prototipado de deteccion zero-shot en interior: util para evaluar rapidamente que clases del vocabulario fijo son detectables en un entorno concreto antes de decidir un fine-tuning, con licencia Apache-2.0 que permite uso comercial.
- Investigacion en percepcion abierta: como linea base ligera (~115 M de parametros, ~0,6 GB de VRAM minima) para comparar con detectores cerrados o VLMs pesados en tareas de deteccion indoor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta un ejemplo cualitativo de detecciones sobre el fixture `coco_sample.jpg` (640x480, CUDA, carga fp32 por defecto, umbral de score >= 0,3) y un presupuesto de latencia declarado de 200 ms por chunk, sin cifras de mAP u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: minimo 0,6 GB declarado en el manifiesto (`min_vram_gb: 0.6`), coherente con un modelo de ~115 M de parametros en fp16.
- GPU recomendadas: cualquier GPU con al menos 0,6 GB de VRAM; el backend usa CUDA cuando esta disponible y hace fallback a CPU en caso contrario.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo, series RTX 30/40 o inferiores con >= 1 GB de VRAM), dado el reducido tamano del modelo.
- Opciones de despliegue: runtime de OpenRAL con backend `OmDetTurboDetector` sobre PyTorch y `transformers>=5` en proceso; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput estimados: presupuesto declarado de 200 ms por chunk (`latency_budget.per_chunk_ms`); no se proporcionan cifras de throughput (FPS) en la informacion disponible.
- Resolucion minima de entrada: 640x480 en formato BGR `uint8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenRAL/rskill-omdet_turbo-any-indoor-fp16 (OmDet-Turbo Swin-tiny) | ~115 M | Imagen RGB >= 640x480; vocabulario fijo ~266 clases indoor | Sin benchmarks publicados; latencia declarada 200 ms/chunk | apache-2.0 | Hugging Face (paquete rSkill; pesos upstream en `omlab/omdet-turbo-swin-tiny-hf`) |
| `locateanything-3b-nf4` (mencionado en la model card) | ~3 B (VLM) | VLM pesado, requiere `transformers==4.57.1` y sidecar fuera de proceso | No disponible | No disponible | No disponible |
| Detectores cerrados tipo COCO (80 clases) | Variable | 80 categorias fijas | No disponible | Variable | No disponible |

La comparativa se limita a lo que aparece en la informacion proporcionada: el unico contraste explicito es con `locateanything-3b-nf4`, un VLM pesado que requiere un entorno sidecar con una version fijada de `transformers`, frente a OmDet-Turbo, que corre en proceso y con un coste de ~115 M de parametros. No se dispone de datos de benchmarks para comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Vocabulario fijo: el paquete no es consultable dinamicamente; el razonador no puede reorientar las clases detectadas, se comporta como un detector de vocabulario cerrado grande (~266 clases).
- Solo etiquetas en ingles: el campo `language` declara unicamente `en`, por lo que las etiquetas deben formularse en ingles.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con Objects365/GoldG y datos de grounding, hereda los sesgos de esas fuentes.
- Riesgo de alucinacion: como detector open-vocabulary, puede producir falsos positivos en clases poco representadas del vocabulario fijo; se recomienda umbral de confianza (el ejemplo usa score >= 0,3).
- Limitaciones de escena: el vocabulario esta curado para interiores (cocina, hogar, oficina, bano, mesa); su rendimiento fuera de esos dominios no esta documentado.
- Estado experimental: la tabla de robots soportados marca el estado como "experimental" y solo con camara.
- Sin actuadores: no emite acciones ni tiene contrato de propiocepcion; su uso se limita a percepcion.
- Carga por defecto en fp32: aunque el paquete declara dtype fp16, el backend carga por defecto en fp32, lo que puede aumentar el consumo de memoria respecto a la estimacion de 0,6 GB.
- Licencia Apache-2.0: permite uso comercial, pero los pesos viven upstream y no se copian en este repositorio; el uso queda sujeto a la licencia del checkpoint `omlab/omdet-turbo-swin-tiny-hf`.
- Repositorio de 0,0 GB: el paquete no incluye pesos, solo manifiesto y configuracion; requiere acceso al checkpoint upstream.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/OpenRAL/rskill-omdet_turbo-any-indoor-fp16
- Modelo base upstream: https://huggingface.co/omlab/omdet-turbo-swin-tiny-hf
- Paper OmDet-Turbo: https://arxiv.org/abs/2403.06892
- Backend en el repositorio OpenRAL: `python/runner/src/openral_runner/backends/gstreamer/omdet_turbo_detector.py` (ruta citada en la model card)
- Fixture de prueba: `tests/unit/fixtures/coco_sample.jpg` (ruta citada en la model card)
