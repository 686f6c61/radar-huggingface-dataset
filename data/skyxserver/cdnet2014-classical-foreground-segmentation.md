# skyxserver/cdnet2014-classical-foreground-segmentation

## Resumen

Este repositorio no contiene un modelo de aprendizaje profundo con pesos entrenados, sino un paquete de reproducibilidad para un estudio empirico sobre segmentacion de primer plano con metodos clasicos de vision por computador. El autor, skyxserver, evalua cuatro tecnicas tradicionales (diferencia de fotogramas, MOG2, KNN y flujo optico de Farneback) sobre el benchmark CDnet 2014, utilizando umbrales congelados ajustados en unas categorias y transferidos sin modificacion a otras no vistas durante el ajuste.

El "modelo" es, por tanto, un pipeline fijo implementado con OpenCV que aplica desenfoque gaussiano, calculo de una puntuacion de primer plano especifica del metodo, umbralizacion con un valor congelado, restriccion a la region de interes de CDnet y operaciones morfologicas de apertura y cierre. No requiere GPU ni inferencia neuronal: todo el procesamiento es CPU y determinista.

Su relevancia reside en el caracter metodologico del estudio: cuestiona la estabilidad de los rankings de metodos clasicos entre categorias, reporta intervalos de confianza por bootstrap estratificado y documenta que los umbrales ajustados no superan de forma consistente a los valores por defecto de la libreria en categorias no vistas. Es material util para investigadores que necesiten una linea base clasica reproducible antes de comparar con enfoques deep learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico de vision por computador (diferencia de fotogramas, MOG2, KNN, flujo optico de Farneback) sobre OpenCV |
| Parametros totales | No aplica (sin pesos neuronales entrenados) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (procesamiento fotograma a fotograma) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | en, id (segun metadatos del repositorio; el contenido tecnico esta en ingles) |
| Licencia | other (license_name: to-be-confirmed-by-authors) |
| Formato de pesos | No aplica; el paquete incluye codigo Python y ficheros JSON de parametros congelados (`protocol/frozen_v2_params.json`) |

## Arquitectura y entrenamiento

Cada metodo comparte un envoltorio comun (`final_studies/core.py`, clase `FrozenMotion`) que aplica un desenfoque gaussiano 5x5, calcula una puntuacion de primer plano especifica del metodo, la umbraliza con un valor fijo, restringe el resultado a la region de interes de CDnet y aplica una apertura morfologica con elipse 3x3 seguida de un cierre con elipse 7x7. La resolucion de trabajo del estudio principal es de 320 px de ancho.

No existe entrenamiento en el sentido de ajuste de pesos: los umbrales se ajustan sobre categorias de desarrollo y se congelan en `protocol/frozen_v2_params.json`. Los valores congelados son: diferencia de fotogramas `fixed_thr` = 5 (por defecto 25); MOG2 `var_threshold` = 25 con historial 500 y sombras detectadas y descartadas (por defecto 16); KNN `dist2_threshold` = 600 con historial 500 y sombras descartadas (por defecto 400); Farneback `flow_thr` = 1.0 px con escala de magnitud 32 (igual al valor por defecto). Los umbrales estan ligados a 320 px de ancho y no se asume su transferencia a otras resoluciones, como documenta el estudio de resolucion en `working/final-resolution`.

## Capacidades

- Segmentacion de primer plano en video mediante cuatro metodos clasicos seleccionables: diferencia de fotogramas, MOG2, KNN y flujo optico de Farneback.
- Deteccion de cambios y sustraccion de fondo en secuencias de video con region de interes configurable.
- Procesamiento determinista en CPU sin necesidad de GPU.
- Reproducibilidad completa: parametros congelados, protocolo preinscrito, auditoria de metricas (`FINAL_AUDIT.json`) y sumas de verificacion (`PACKAGE_SHA256SUMS.txt`).
- Evaluacion con metricas pixel a pixel (precision, recall, F1, PWC) e intervalos de confianza por bootstrap estratificado.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multilingues en el sentido de un LLM.
- No incluye vision semantica ni reconocimiento de objetos: solo separacion binaria primer plano/fondo.

## Casos de uso

- Linea base reproducible para investigacion en deteccion de cambios: permite comparar nuevos metodos deep learning contra un pipeline clasico con umbrales documentados y metricas con intervalos de confianza, evitando reimplementaciones ad hoc.
- Vigilancia con camaras estaticas: MOG2 o KNN con historial 500 ofrecen F1 en torno a 0,6-0,7 en categorias como cameraJitter y turbulence, adecuado para deteccion de intrusion en escenas con fondo mayoritariamente estable.
- Analisis de trafico y aforo: la diferencia de fotogramas con umbral bajo (5) alcanza el mejor F1 en la categoria PTZ (0,316), util en camaras con movimiento de cabezal donde los modelos de fondo global fallan.
- Preprocesado en pipelines de video de bajo coste: con 403-2546 FPS en CPU segun metodo, sirve para filtrar fotogramas candidatos antes de un modelo mas costoso.
- Docencia y formacion en vision clasica: el paquete incluye tests unitarios y de integracion, protocolo y resultados de fases de desarrollo y confirmacion, lo que facilita reproducir el experimento en un curso.
- Monitorizacion termica: KNN obtiene F1 de 0,573 en la categoria thermal, aplicable a deteccion de presencia en imagenes infrarrojas con fondo estable.
- Auditoria metodologica de estudios propios: el paquete sirve como plantilla para congelar hiperparametros, preinscribir hipotesis y reportar intervalos de confianza en experimentos de vision.

## Benchmarks y rendimiento

Resultados pixel a pixel sobre 27 secuencias de 6 categorias no usadas para el ajuste. La metrica F1 se calcula por secuencia, se promedia por categoria y luego globalmente; CI95 por bootstrap estratificado. FPS de procesamiento en CPU (mediana, solo procesamiento).

| Metodo | Precision | Recall | F1 [CI95] | PWC | FPS |
|---|---:|---:|---|---:|---:|
| Diferencia de fotogramas | 0,350 | 0,627 | 0,230 [0,172, 0,287] | 15,13 | 2546 |
| MOG2 | 0,672 | 0,453 | 0,471 [0,405, 0,545] | 3,50 | 598 |
| KNN | 0,666 | 0,496 | 0,483 [0,404, 0,562] | 3,79 | 403 |
| Farneback | 0,231 | 0,555 | 0,203 [0,151, 0,253] | 17,55 | 86 |
| Siempre primer plano (trivial) | 0,038 | 1,000 | 0,070 [0,049, 0,095] | 96,19 | - |

F1 por categoria con umbrales congelados:

| Categoria | n | Frame diff | MOG2 | KNN | Farneback |
|---|---:|---:|---:|---:|---:|
| PTZ | 4 | 0,316 | 0,215 | 0,203 | 0,204 |
| cameraJitter | 4 | 0,154 | 0,667 | 0,709 | 0,128 |
| intermittentObjectMotion | 6 | 0,259 | 0,317 | 0,372 | 0,171 |
| lowFramerate | 4 | 0,279 | 0,486 | 0,474 | 0,220 |
| thermal | 5 | 0,339 | 0,517 | 0,573 | 0,394 |
| turbulence | 4 | 0,032 | 0,626 | 0,569 | 0,098 |

Conclusiones reportadas por el estudio: el ranking no es estable entre categorias (MOG2 gana en turbulence, la diferencia de fotogramas gana en PTZ, KNN gana en varias); KNN tiene el mejor F1 medio, pero las diferencias MOG2 > diferencia de fotogramas y KNN > diferencia de fotogramas no son significativas tras correccion de Holm (p = 0,062); los umbrales ajustados no superaron de forma consistente a los valores por defecto en categorias no vistas (KNN: F1 por defecto 0,489 frente a 0,483 ajustado).

## Requisitos de hardware

- No requiere GPU: todo el procesamiento es CPU.
- VRAM estimada: 0 GB.
- GPU recomendadas: no aplica.
- Cabe en cualquier CPU de consumo; el estudio reporta 403-2546 FPS en CPU segun metodo a 320 px de ancho.
- Despliegue mediante Python 3.11 con `pip install -r requirements.txt`; depende de OpenCV y NumPy.
- No hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo neuronal.
- Latencia y throughput: Farneback es el mas lento (86 FPS) y la diferencia de fotogramas el mas rapido (2546 FPS); MOG2 y KNN se situan en 598 y 403 FPS respectivamente.

## Comparativa con modelos similares

No disponible. No se proporcionan en la informacion modelos comparables de la misma categoria con parametros, contexto y licencia equiparables; el propio estudio indica que no se reportan lineas base de deep learning por falta de checkpoints o predicciones con exposicion de entrenamiento controlada.

## Limitaciones y advertencias

- El repositorio no incluye los videos ni las mascaras de ground truth de CDnet2014; deben descargarse de la fuente oficial y respetar sus terminos.
- Las 27 secuencias de evaluacion son independientes de la fase de ajuste, pero el conjunto completo de 53 secuencias no constituye 53 pruebas independientes.
- Los estudios de seguimiento temporal y de resolucion cubren solo tres secuencias seleccionadas manualmente y son descriptivos; los fotogramas no son unidades estadisticas independientes.
- Los umbrales estan ligados a 320 px de ancho y a las condiciones de CDnet2014; no se asume su transferencia a otras resoluciones o dominios.
- La licencia figura como "other" con nombre "to-be-confirmed-by-authors": no hay confirmacion de licencia para uso comercial.
- No hay evidencia con marca temporal independiente de que las hipotesis se preinscribieran antes de inspeccionar las categorias de evaluacion (ver `PROTOCOL.md`).
- El rendimiento absoluto es modesto (F1 maximo de 0,483 en KNN) y la varianza entre categorias es elevada; no es adecuado como sustituto de un modelo segmentacion semantica en produccion.
- Al ser metodos clasicos, son sensibles a cambios de iluminacion, sombras, movimiento de camara y fondos no estacionarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/skyxserver/cdnet2014-classical-foreground-segmentation
- Paper de CDnet 2014 (CVPR Workshops): https://openaccess.thecvf.com/content_cvpr_workshops_2014/W12/html/Wang_CDnet_2014_An_2014_CVPR_paper.html
- Documentacion de OpenCV sobre sustraccion de fondo: https://docs.opencv.org/4.x/d1/dc5/tutorial_background_subtraction.html
- Documentacion de OpenCV sobre flujo optico de Farneback: https://docs.opencv.org/4.x/d4/dee/tutorial_optical_flow.html
