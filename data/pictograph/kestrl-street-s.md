# pictograph/kestrl-street-s

## Resumen

KESTRL-Street-S es un modelo de deteccion de objetos para imagenes de escenas urbanas, desarrollado por el autor `pictograph` y publicado a traves de la plataforma Pictograph. Se apoya en la arquitectura KESTRL Small y esta especializado en siete clases: persona, bicicleta, coche, motocicleta, autobus, camion y semaforo. El modelo procesa entradas de 512x512 en precision FP32 y se distribuye en formato ONNX, con inferencia ejecutable mediante ONNX Runtime o el SDK de Pictograph.

Su relevancia practica es acotada pero clara: se trata de un detector ligero y de ejecucion sencilla, pensado para entornos de prototipado, edge computing o vision urbana de proposito general, no para aplicaciones de alta precision. La ventana de entrada de 512x512 y el formato ONNX lo hacen compatible con despliegues en CPU sin GPU dedicada.

El modelo fue entrenado sobre el dataset `pictograph/street-scenes`, compuesto por 300 imagenes. Su rendimiento declarado es de 46,6% mAP global y 72,9% mAP@50, lo que lo sitúa en un rango moderado para deteccion en escena de calle, adecuado para tareas de bajo riesgo pero insuficiente para produccion con requisitos estrictos de recall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KESTRL Small (detector de objetos, inferencia ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 512x512 pixeles) |
| Tipos de cuantizacion | FP32 (unico formato publicado) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Custom License (`license: other`, `license_name: custom-license`) |
| Formato de pesos | ONNX (`kestrl-street-s.onnx`) + `config.json` |

## Arquitectura y entrenamiento

La arquitectura es KESTRL Small, una variante pequeña de la familia KESTRL orientada a deteccion de objetos. El modelo se exporta en formato ONNX con entrada NCHW float32 y una resolucion fija de 512x512; los detalles internos de backbone, neck y head no estan documentados en la informacion disponible. El preprocesado y postprocesado exactos viven en el `config.json` del repositorio y el SDK de Pictograph los aplica automaticamente.

El entrenamiento se realizo sobre el dataset `pictograph/street-scenes`, con 300 imagenes, 12 epochs, batch size 16 y learning rate 0.0002, en precision FP32. La version publicada es 1.0.0. No se documentan tecnicas como data augmentation, RLHF, DPO ni procesos de destilacion. Tampoco consta informacion sobre el origen de los pesos base de KESTRL Small ni sobre cuantas anotaciones totales contiene el dataset.

## Capacidades

- Deteccion de objetos en imagenes con siete clases: `person`, `bicycle`, `car`, `motorcycle`, `bus`, `truck`, `traffic light`.
- Salida con cajas delimitadoras en pixeles de la imagen original y puntuacion de confianza por prediccion.
- Inferencia en CPU sin necesidad de aceleracion dedicada, gracias al formato ONNX.
- Ejecucion en entrenamientos ligeros y prototipado rapido; el SDK devuelve un `DetectionResult` con cajas ya decodificadas.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues: es exclusivamente un modelo de vision.
- No hay vision más allá de la deteccion (sin segmentacion, OCR, estimacion de pose ni profundidad).

## Casos de uso

- Monitorizacion de trafico en camaras urbanas: el detector identifica coches, autobuses, camiones, bicicletas y motocicletas en fotogramas 512x512, lo que permite contar vehiculos en tiempo casi real desde un dispositivo con CPU.
- Analisis de seguridad peatonal: la clase `person` junto al recall de 64,9% permite señalar areas con presencia peatonal en imagenes de calle para auditorias o estudios agregados, no para alertas criticas.
- Deteccion de semaforos en imagenes de escena: la clase `traffic light` resulta util en pipelines de vision que necesitan localizar semaforos antes de un paso posterior de clasificacion del estado.
- Prototipado de aplicaciones de movilidad compartida: bicicletas, motocicletas y personas en un mismo fotograma permiten validar rapidamente ideas de producto antes de invertir en un detector de mayor calidad.
- Analisis de imagenes historicas o de archivo: el modelo funciona bien como extractor rapido de objetos en lotes pequeños y medianos, integrable en un script ONNX sin GPU.
- Educacion y demostraciones: por su tamaño reducido y su ejecucion en CPU, es adecuado para talleres y proyectos de aprendizaje donde se quiera recorrer el ciclo completo de inferencia ONNX.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el dataset `pictograph/street-scenes` (tarea: deteccion de objetos). No estan verificados por un tercero (`verified: false`).

| Metric | Value |
|---|---:|
| mAP | 0.466 (46,6%) |
| mAP@50 | 0.7289 (72,9%) |
| Precision | 0.7798 (78,0%) |
| Recall | 0.6486 (64,9%) |

No se han publicado resultados de benchmarks adicionales (COCO, MMLU, HumanEval o equivalentes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos suman aproximadamente 0,1 GB en FP32; el modelo esta pensado para ejecucion en CPU).
- GPU recomendadas: no disponible. Cualquier GPU con ONNX Runtime (CUDA o DirectML) deberia poder ejecutarlo; no se publican referencias especificas como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: si, el modelo cabe en cualquier GPU moderna y tambien en CPU; el autor no reporta resultados medidos.
- Opciones de despliegue: ONNX Runtime, SDK de Pictograph (`pip install "pictograph[inference]"`), API hospedada en Pictograph, despliegue como endpoint gestionado. No se menciona vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KESTRL-Street-S | no disponible (pesos ~0,1 GB) | 512x512 | 46,6 mAP / 72,9 mAP@50 | Custom License | ONNX en Hugging Face y Pictograph |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de la misma categoría en la informacion proporcionada, por lo que no es posible construir una comparativa especifica y fiable. Habitualmente esta tarea se compara con detectores como YOLO, pero no se han aportado resultados que permitan hacer esa comparacion dentro de esta ficha.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeño (300 imagenes, 12 epochs): riesgo alto de sobreajuste y baja generalizacion a escenas fuera de la distribucion de `pictograph/street-scenes`.
- Recall de 64,9%: uno de cada tres objetos puede pasar desapercibido. No es deportivo para aplicaciones de seguridad critica.
- Precision de 78,0%: los falsos positivos son apreciables.
- mAP global de 46,6% con mAP@50 de 72,9% sugiere que la localizacion de las cajas es imprecisa en condiciones estrictas de IoU.
- Solo siete clases; no detecta peatones en bici, motos de mas tipos, ni clases frecuentes como perros o senales verticales.
- Entrada fija de 512x512: objetos pequenos o muy alejados pueden perderse por reescalado.
- Licencia personalizada (`custom-license`). El uso comercial debe revisarse con el autor; no se especifican terminos en la informacion disponible. Las imagenes del dataset conservan su licencia de Flickr (295 CC BY 2.0 y 5 sin restricciones de copyright conocidas), y los contornos/outlines proceden de COCO bajo CC BY 4.0, con cita obligada a Lin et al., Microsoft COCO: Common Objects in Context (ECCV 2014).
- No hay informacion sobre sesgos demograficos ni de escena; al proceder de un dataset reducido, los sesgos de composicion se heredan sin cuantificar.
- No existen benchmarks de terceros ni verificacion independiente de los resultados declarados (`verified: false`).
- No se documenta si el modelo realiza data augmentation, calibracion de confianza o supresion de no maximos con umbrales recomendados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pictograph/kestrl-street-s
- Pagina del modelo en Pictograph: https://pictograph.io/models/pictograph-research/kestrl-street-s
- Organizacion Pictograph Research: https://pictograph.io/org/pictograph-research
- Documentacion del SDK y guia de inferencia local: https://pictograph.io/docs/local-inference
- Documentacion del SDK: https://pictograph.io/docs
- Dataset Street Scenes: https://huggingface.co/datasets/pictograph/street-scenes
- Licencia de imagenes CC BY 2.0: https://creativecommons.org/licenses/by/2.0/
- Referencia COCO: Lin et al., Microsoft COCO: Common Objects in Context (ECCV 2014)
