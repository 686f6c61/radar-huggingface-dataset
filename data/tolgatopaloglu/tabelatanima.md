# TolgaTopaloglu/TabelaTanima

## Resumen

TabelaTanima es un modelo de deteccion de objetos basado en YOLO11s, fine-tuneado por TolgaTopaloglu para detectar senales de trafico y viarias en 26 clases, incluyendo semaforos (rojo, amarillo, verde), stop, parada de autobus, aparcamiento, paso de peatones, tunel y senales de direccion y giro. Se trata de un modelo de vision por computador puro, no de un modelo de lenguaje: no genera texto ni razona, sino que localiza y clasifica senales en imagenes.

El modelo parte de los pesos preentrenados `yolo11s.pt` de Ultralytics y se ha entrenado sobre un dataset de 9.794 imagenes con 26 clases obtenido de Roboflow Universe. La nomenclatura de las clases es mixta (turco e ingles), lo que refleja un dataset orientado principalmente a la senalizacion viaria turca. Es relevante como ejemplo de fine-tuning ligero de YOLO11 para una tarea vertical concreta y como punto de partida reutilizable para sistemas de asistencia a la conduccion o analisis de imagenes de trafico.

El repositorio tiene un tamano de 0.0 GB, sin descargas ni likes en el momento de la consulta, y se distribuye bajo licencia AGPL-3.0. No dispone de informacion sobre idiomas porque no es un modelo linguistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible (variante "s" de YOLO11; no se especifica el conteo exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no aplica (modelo de vision; clases en turco e ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, cargable con Ultralytics) |

## Arquitectura y entrenamiento

YOLO11s es un detector de objetos de una etapa de la familia YOLO de Ultralytics, con backbone y cabeza de deteccion optimizados para equilibrio entre precision y coste computacional. El modelo se fine-tuneo desde `yolo11s.pt` en Google Colab con Ultralytics 8.4.92. La configuracion de entrenamiento uso `imgsz=1024`, `epochs=100` con `patience=20`, `batch=32` y `seed=42`. De forma deliberada se desactivaron los volteos horizontal y vertical y las rotaciones (`fliplr`, `flipud`, `degrees` a 0.0) porque alteran el significado de una senal de trafico.

El entrenamiento se detuvo en la epoca 44 de las 100 previstas; los pesos publicados corresponden a esa epoca, la de mejor mAP50-95 en validacion. Se elimino el estado del optimizador para reducir el tamano del fichero. El dataset de entrenamiento (TabelaTanima, version 1, 12.07.2026) procede de Roboflow Universe y contiene 9.794 imagenes con 26 clases, bajo licencia CC BY 4.0. No se documentan tecnicas adicionales como aumento de datos mas alla de las transformaciones por defecto de Ultralytics, ni destilacion o decodificacion especulativa.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica senales de trafico y viarias en 26 clases.
- Clasificacion de semaforos en tres estados: rojo (`kirmizi`), amarillo (`sari`) y verde (`yesil`).
- Deteccion de senales de prohibicion y obligacion: `dur` (stop), `girilmez` (prohibido el paso), `parkyasak` (prohibido aparcar), `ileri_sag_mecburi`, `ileri_sol_mecburi`.
- Deteccion de senales de direccion y giro: `turnleft`, `turnright`, `sagadonulmez`, `soladonulmez`, `sagdangidiniz`, `soldangidiniz`, `forward`.
- Deteccion de infraestructura viaria: `Tunel`, `YayaGecidi` (paso de peatones), `kavsak` (cruce), `park`, `durak` (parada).
- Deteccion de incorporaciones: `saga_birlesim`, `sola_birlesim`, `iki_yonlu_trafik`.
- Inferencia a resolucion 1024 px (`imgsz=1024`), adecuada para senales pequenas en escenas amplias.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente vision por computador.

## Casos de uso

- Asistencia a la conduccion (ADAS): el modelo puede integrarse en un pipeline de camara a bordo para detectar semaforos y senales de prohibicion en tiempo real; su naturaleza de detector de una etapa permite inferencia de baja latencia en GPU de gama media.
- Analisis de imagenes de trafico urbano: procesar lotes de imagenes o fotogramas de camaras de vigilancia para inventariar senalizacion, detectar senales deterioradas o faltantes y generar informes de mantenimiento viario.
- Navegacion autonoma en entornos controlados: como modulo de percepcion de senales para vehiculos o robots de reparto en recintos cerrados, combinado con otros detectores (peatones, vehiculos).
- Etiquetado asistido y control de calidad de datasets: usar el modelo para pre-anotar nuevas imagenes de senalizacion y reducir el coste de anotacion manual en proyectos de vision.
- Sistemas de alerta para conductores: aviso de exceso de velocidad proximo a senales de prohibicion o de paso de peatones, integrado en apps moviles o dashcams.
- Investigacion en vision por computador: baseline reproducible para experimentos de deteccion de senales de trafico, con hiperparametros y resultados de validacion documentados.
- Analisis de cumplimiento y auditoria: verificar que la senalizacion de una via cumple la normativa a partir de imagenes geoetiquetadas.

## Benchmarks y rendimiento

Resultados en el conjunto de validacion segun la model card:

| Metrica | Valor |
|---|---|
| Precision | 0.907 |
| Recall | 0.926 |
| mAP50 | 0.943 |
| mAP50-95 | 0.740 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser YOLO11s con entrada de 1024 px, la huella es moderada y cabe en GPUs de consumo, aunque el valor exacto no se documenta.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3060/4060 en adelante) es suficiente para inferencia; A100/H100 no son necesarias para este tamano de modelo.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 6-8 GB de VRAM o superiores; no confirmado en la model card.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX/TensorRT/OpenVINO mediante las utilidades de Ultralytics; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabelaTanima | YOLO11s fine-tuneado | 26 | 1024 px | AGPL-3.0 | Hugging Face |
| YOLO11s (base Ultralytics) | YOLO11s | 80 (COCO) | configurable | AGPL-3.0 | Ultralytics |
| YOLOv8s (Ultralytics) | YOLOv8s | 80 (COCO) | configurable | AGPL-3.0 | Ultralytics |

No se dispone de datos de rendimiento de modelos comparables especificos para deteccion de senales de trafico en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset y clases orientados a la senalizacion viaria turca; la nomenclatura mezcla turco e ingles y el rendimiento en otros paises no esta validado.
- El entrenamiento se detuvo en la epoca 44 de 100; puede existir margen de mejora con entrenamiento adicional.
- No se documentan sesgos especificos, pero al entrenar sobre un dataset unico de 9.794 imagenes el modelo puede generalizar mal a condiciones de iluminacion, clima o camaras distintas de las del dataset.
- Riesgo de falsos positivos y negativos en escenas con senales pequenas, ocluidas o en angulos poco frecuentes; la desactivacion de flips y rotaciones reduce el aumento de datos y puede limitar la robustez ante perspectivas inusuales.
- Licencia AGPL-3.0: el uso comercial en servicios en red exige cumplir las obligaciones de copyleft de la AGPL; conviene revisar el impacto antes de desplegar en produccion.
- El dataset de entrenamiento esta bajo CC BY 4.0, lo que impone obligaciones de atribucion si se redistribuye.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento; cualquier caso de uso debe plantearse como deteccion de objetos.
- Repositorio sin descargas ni validacion externa en el momento de la consulta; tratar los resultados reportados como preliminares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TolgaTopaloglu/TabelaTanima
- Codigo y detalles de entrenamiento (GitHub): https://github.com/TolgaTopaloglu/Sign-Detection
- Dataset en Roboflow Universe: https://universe.roboflow.com/deneme-o9iiw/tabelatanima-12-07-2026-4q8ys/dataset/1
- Ultralytics YOLO11 (modelo base): https://github.com/ultralytics/ultralytics
