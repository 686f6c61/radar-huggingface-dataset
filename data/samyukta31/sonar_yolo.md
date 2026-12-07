# Samyukta31/sonar_yolo

## Resumen

SONARINTEL es un sistema de deteccion de objetos basado en YOLO11M, desarrollado por Samyukta31, disenado especificamente para identificar objetos y anomalias en imagenes de sonar de barrido lateral (side-scan sonar, SSS). El modelo detecta cinco categorias de interes submarino: nasas de cangrejo, tuberias submarinas, pecios, redes fantasma y contactos con apariencia de mina. Resuelve el problema del analisis automatizado de imagenes de sonar, una tarea tradicionalmente manual y costosa en tiempo, con aplicaciones en deteccion de residuos marinos, inspeccion de infraestructuras submarinas y arqueologia subacuatica.

El proyecto incluye dos variantes: un modelo profesor YOLO11M entrenado sobre un dataset combinado de fuentes SSS (AI4Shipwrecks, SCTD y KLSG), y un modelo estudiante YOLO11N obtenido mediante destilacion de conocimiento para despliegue ligero. El estudiante, con solo 2.590.815 parametros, alcanza un mAP@50 de 0,8484 y un mAP@50-95 de 0,8080, con una latencia media de inferencia de 17,78 ms y un pico de VRAM de 848 MiB, lo que lo hace viable en hardware de consumo.

La relevancia actual del modelo radica en su enfoque de dominio especifico: no es un detector generico, sino un modelo afinado para las caracteristicas visuales particulares del sonar de barrido lateral, un dominio con escasez de datasets publicos y donde los modelos de vision convencionales rinden por debajo de lo esperado. El repositorio ocupa 0,3 GB e incluye pesos en PyTorch y exportaciones ONNX en FP32 y FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11M (profesor) y YOLO11N (estudiante destilado) |
| Parametros totales | Profesor: no disponible; estudiante: 2.590.815 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada 640 x 640) |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16; no se documentan otras |
| Idiomas soportados | No aplica (deteccion de imagenes) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pt), ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo profesor emplea la arquitectura YOLO11M de Ultralytics (version 8.4.142), una red de deteccion de objetos de una sola etapa con backbone y cuello convolucionales y cabecera de prediccion densa. La entrada es de 640 x 640 pixeles y la salida cubre cinco clases. El entrenamiento se realizo en una GPU NVIDIA RTX 4060 Laptop de 8 GB con batch size 4, semilla aleatoria 42, paciencia de early stopping de 15 y PyTorch 2.11.0+cu128 con CUDA 12.8. El experimento se identifica como EXP-01.

El dataset combina tres fuentes de imagenes SSS: AI4Shipwrecks como dataset principal anotado, SCTD como fuente adicional de objetivos sonar y KLSG para imagenes de barcos y aeronaves. El preprocesamiento incluye control de calidad, validacion de imagenes, normalizacion de intensidad, tiling y redimensionado, preparacion de anotaciones en formato YOLO y organizacion multi-fuente a 640 x 640. La innovacion tecnica destacable es la destilacion de conocimiento del profesor YOLO11M al estudiante YOLO11N, que transfiere el comportamiento de deteccion a un modelo mucho mas pequeno y con menores requisitos computacionales.

## Capacidades

- Deteccion de objetos en imagenes de sonar de barrido lateral con cinco clases: nasa de cangrejo, tuberia submarina, pecio, red fantasma y contacto con apariencia de mina.
- Deteccion de anomalias y contactos sonar en entornos submarinos.
- Inferencia en tiempo casi real con el modelo estudiante (17,78 ms de media por imagen).
- Exportacion a ONNX FP32 y FP16 para despliegue en entornos con ONNX Runtime.
- Ejecucion en hardware de consumo gracias al bajo consumo de VRAM del estudiante (848 MiB de pico).
- Integracion con el ecosistema Ultralytics para entrenamiento, validacion y prediccion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Deteccion de residuos marinos: el modelo identifica redes fantasma y nasas de cangrejo en imagenes SSS, permitiendo a equipos de limpieza marina priorizar zonas de recogida con base en las detecciones y sus coordenadas.
- Inspeccion de infraestructuras submarinas: la clase tuberia submarina permite automatizar la revision de oleoductos y conductos sumergidos a partir de levantamientos sonar, reduciendo el tiempo de analisis manual de horas a minutos.
- Arqueologia subacuatica: la deteccion de pecios facilita el inventariado de restos de naufragios en campanas de prospeccion sonar, sirviendo como primer filtro antes de la inspeccion con ROV.
- Deteccion de artefactos peligrosos: la clase contacto con apariencia de mina permite senalar objetos que requieren inspeccion adicional en estudios de riesgo, siempre como herramienta de triaje y no como sustituto de la evaluacion experta.
- Procesamiento a bordo de vehiculos autonomos submarinos: el estudiante YOLO11N, con 848 MiB de VRAM de pico y 17,78 ms por inferencia, puede ejecutarse en plataformas con recursos limitados para deteccion en tiempo real durante la mision.
- Analisis por lotes de levantamientos sonar historicos: el modelo profesor en formato ONNX FP16 puede procesar grandes volumenes de imagenes en servidores con GPU, permitiendo reanalizar archivos de sonar existentes en busca de objetos no catalogados.
- Investigacion en vision submarina: sirve como linea base para experimentos de destilacion, aumento de datos y adaptacion de dominio en imagenes SSS.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card para el experimento EXP-01:

| Modelo | Precision | Recall | F1 | mAP@50 | mAP@50-95 |
|---|---:|---:|---:|---:|---:|
| YOLO11M profesor | 0,8275 | 0,7286 | no disponible | 0,6736 | 0,5816 |
| YOLO11N estudiante destilado | 0,9020 | 0,8172 | 0,8575 | 0,8484 | 0,8080 |

Metricas de eficiencia del estudiante destilado:

| Metrica | Valor |
|---|---:|
| Parametros | 2.590.815 |
| Inferencia media | 17,78 ms |
| Inferencia P95 | 20,89 ms |
| VRAM pico | 848 MiB |

El autor advierte que las metricas de profesor y estudiante deben interpretarse segun sus respectivas ejecuciones de evaluacion y configuraciones de validacion, por lo que la comparacion directa entre ambas filas requiere cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 848 MiB de pico para el estudiante YOLO11N; el profesor YOLO11M requiere mas, aunque la cifra exacta no esta disponible.
- GPU recomendadas: para el profesor, GPU con al menos 8 GB como la RTX 4060 usada en entrenamiento; para el estudiante, cualquier GPU consumer con 2 GB o mas.
- Cabe en GPU de consumo: si, tanto el estudiante en practicamente cualquier GPU moderna como el profesor en tarjetas de 8 GB o superiores.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime para los ficheros FP32 y FP16; compatible con frameworks que acepten ONNX.
- Latencia y throughput: 17,78 ms de media y 20,89 ms en P95 por imagen para el estudiante, medidos en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP@50 | Licencia | Dominio |
|---|---|---:|---:|---|---|
| SONARINTEL YOLO11N destilado | 2.590.815 | 640 x 640 | 0,8484 | no disponible | Sonar SSS |
| SONARINTEL YOLO11M profesor | no disponible | 640 x 640 | 0,6736 | no disponible | Sonar SSS |
| YOLO11N estandar (Ultralytics) | no disponible en la informacion | 640 x 640 | no disponible | AGPL-3.0 (segun Ultralytics) | Generico COCO |
| YOLO11M estandar (Ultralytics) | no disponible en la informacion | 640 x 640 | no disponible | AGPL-3.0 (segun Ultralytics) | Generico COCO |

No se dispone de resultados de benchmarks de modelos comparables especificos de sonar en la informacion proporcionada; la comparacion con los YOLO11 estandar es cualitativa y basada en el dominio de entrenamiento.

## Limitaciones y advertencias

- La licencia no esta declarada en la model card ni en los metadatos, lo que impide confirmar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- El modelo se entrena sobre un dataset combinado de fuentes heterogeneas (AI4Shipwrecks, SCTD, KLSG) con posibles sesgos de anotacion, condiciones de captura y equipos sonar, lo que puede degradar el rendimiento en dominios no representados.
- La comparacion entre profesor y estudiante es enganosa a simple vista: el estudiante supera al profesor en todas las metricas publicadas, lo que sugiere diferencias en las configuraciones de validacion; no debe asumirse que el estudiante es objetivamente mejor.
- Riesgo de falsos positivos y negativos en clases visualmente similares, especialmente entre contactos con apariencia de mina y otros objetos metalicos.
- El modelo no sustituye la evaluacion de expertos en contextos de seguridad (deteccion de minas) ni en decisiones de intervencion submarina.
- No se documentan capacidades multilingues ni de texto; es exclusivamente un detector de imagenes.
- El rendimiento puede verse afectado por la calidad de la imagen sonar, la normalizacion de intensidad y el preprocesamiento aplicado, que debe replicar el del entrenamiento.
- No se han publicado resultados de benchmarks en la informacion disponible mas alla de las metricas de validacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Samyukta31/sonar_yolo
- Ultralytics YOLO (framework): https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios adicionales ni demos del autor.
