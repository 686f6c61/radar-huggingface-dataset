# openhairstack/follicle-fu-v0.1

## Resumen

`follicle-fu-v0.1` es un modelo de deteccion de objetos desarrollado por el proyecto openhairstack (Salik Shah) para la deteccion de unidades foliculares en imagenes de tricoscopia. Se trata de un checkpoint baseline de investigacion basado en YOLO11n y exportado tambien a ONNX, pensado como punto de partida reproducible para estudiar la deteccion de unidades foliculares y la clasificacion del numero de pelos por unidad (`fu1` a `fu5`).

El propio autor declara que se trata de un resultado negativo: en el split de validacion reportado (122 imagenes, 1.013 instancias anotadas) el modelo obtiene mAP50 de 0,001 y mAP50-95 de 0,000, con precision de 0,001 y recall de 0,050. Es decir, el checkpoint no establece una deteccion, conteo o estimacion de densidad folicular util.

Su relevancia actual es metodologica: documenta de forma transparente un fallo de entrenamiento (desbalance extremo de clases, resolucion insuficiente a 640 px, cobertura limitada del dataset) y sirve como base para iteraciones futuras (v0.2 con `imgsz=1280` y cajas orientadas `yolo11n-obb`). No debe emplearse en cribado, evaluacion clinica, diagnostico ni planificacion quirurgica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (deteccion con cajas axis-aligned) |
| Parametros totales | no disponible (variante YOLO11n de Ultralytics) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no secuencial) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt` y ONNX `.onnx` sin cuantizar) |
| Idiomas soportados | no disponible (el tag de idioma es `en`, sin relevancia para la tarea) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`model.onnx`, uso con ONNX Runtime Web) |

Datos adicionales: tarea de deteccion de objetos mas clasificacion de conteo de pelo en las clases `fu1` (1 pelo), `fu2` (2 pelos), `fu3` (3 pelos), `fu4` (4 pelos) y `fu5` (5 o mas). Entrenamiento en Google Colab con GPU Tesla T4, 60 epocas, `imgsz=640`, `batch=16`, `seed=0`. Tamano del repo en el Hub: 0,0 GB.

## Arquitectura y entrenamiento

El modelo es una instancia de YOLO11n, la variante nano de la familia YOLO11 de Ultralytics, una arquitectura de deteccion de objetos en una sola etapa basada en redes convolucionales con cabezal de prediccion densa. La salida son cajas axis-aligned etiquetadas con la clase de unidad folicular segun el numero de pelos. Se distribuyen dos artefactos con hash SHA-256 documentado: `best.pt` (PyTorch) y `model.onnx` (para inferencia en cliente con ONNX Runtime Web).

El entrenamiento se realizo sobre 688 imagenes tricoscopicas de origen, con un split de validacion reportado de 122 imagenes y 1.013 instancias anotadas. La distribucion de clases en validacion esta fuertemente sesgada hacia `fu2` (587 instancias), seguida de `fu1` (277), `fu3` (133), `fu4` (15) y `fu5` (1). No se menciona uso de RLHF, DPO ni tecnicas de ajuste por refuerzo. El registro de procedencia (`provenance.json`) documenta el identificador de la fuente original; el dataset de origen se cita como `ranaudio/hair-follicle-detection-gjgak` bajo licencia CC BY 4.0. El autor reconoce como debilidades el desbalance de clases, la resolucion insuficiente para foliculos microscopicos a 640 px y la falta de cobertura de patrones de rizo, pelo canoso y tonos de piel diversos.

## Capacidades

- Deteccion de objetos en imagenes de tricoscopia con clasificacion por numero de pelos por unidad folicular (`fu1` a `fu5`).
- Inferencia en navegador o en cliente mediante el artefacto ONNX y ONNX Runtime Web.
- Reproduccion del baseline de investigacion y analisis de errores.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, soporte de agentes ni capacidades multilingues.
- El rendimiento medido es practicamente nulo (mAP50 0,001; recall 0,050), por lo que no se le puede atribuir capacidad funcional de deteccion folicular.

## Casos de uso

- Reproduccion de experimentos academicos: el checkpoint y sus hashes permiten replicar el fallo documentado y comparar con futuras versiones (v0.2 con `imgsz=1280`, `yolo11n-obb`) en el estudio de sensibilidad a resolucion y cajas orientadas.
- Analisis de errores y depuracion de pipelines de anotacion: inspeccionar las predicciones sobre el split de 122 imagenes ayuda a identificar problemas de etiquetado, desbalance de clases y escalas en imagenes tricoscopicas.
- Estudio de tecnicas de rebalanceo de clases: comparar estrategias de sobremuestreo o perdidas ponderadas frente a este baseline con recall de 0,249 solo en `fu2`.
- Pruebas de integracion de modelos ONNX en cliente: el artefacto `model.onnx` sirve para validar el flujo de inferencia en navegador con ONNX Runtime Web antes de sustituirlo por un checkpoint funcional.
- Educacion metodologica sobre evaluacion de modelos medicos: sirve como ejemplo publico de como reportar metricas desfavorables y limitaciones de forma honesta.
- Pruebas de carga y evaluacion de infraestructura: dado su tamano nano, permite validar pipelines de despliegue (Ultralytics, ONNX Runtime) sin coste computacional relevante, aun sin uso productivo.

No se recomienda ningun caso de uso clinico, de cribado, de conteo folicular para decisiones, de estimacion de densidad o injertos, ni de planificacion quirurgica.

## Benchmarks y rendimiento

Metricas reportadas en el split de validacion (122 imagenes, 1.013 instancias):

| Metrica | Valor |
|---|---|
| mAP50 | 0,001 |
| mAP50-95 | 0,000 |
| Precision | 0,001 |
| Recall | 0,050 |

Rendimiento por clase:

| Clase | Etiqueta | mAP50-95 | Precision | Recall | Instancias en validacion |
|---|---|---|---|---|---|
| `fu1` | 1 pelo | 0,000 | 0,000 | 0,000 | 277 |
| `fu2` | 2 pelos | 0,001 | 0,004 | 0,249 | 587 |
| `fu3` | 3 pelos | 0,000 | 0,000 | 0,000 | 133 |
| `fu4` | 4 pelos | 0,000 | 0,000 | 0,000 | 15 |
| `fu5` | 5+ pelos | 0,000 | 0,000 | 0,000 | 1 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El modelo es una variante nano de YOLO11n, por lo que la inferencia cabe holgadamente en cualquier GPU consumer y en CPU.
- VRAM estimada: no disponible de forma explicita; por la arquitectura nano y la resolucion de 640 px, del orden de cientos de MB en FP32, apto para tarjetas con 4 GB o menos.
- GPU recomendadas para entrenamiento: el autor uso una Tesla T4 (Google Colab). Para inferencia, cualquier GPU consumer (por ejemplo RTX 3060 o superiores) o CPU es suficiente.
- Cabe en GPU consumer: si, cualquier GPU consumer moderna y tambien en CPU.
- Opciones de despliegue: Ultralytics (libreria nativa del checkpoint), ONNX Runtime y ONNX Runtime Web para inferencia en navegador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, propios de modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. Dado que el modelo no produce detecciones utiles, la evaluacion de latencia carece de interes practico.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. Como referencia de arquitectura, otras variantes de la familia YOLO11 (por ejemplo `yolo11n-obb` citada por el propio autor para v0.2) podrian servir de punto de partida, pero no hay datos de rendimiento publicados en esta informacion para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `follicle-fu-v0.1` | no disponible (YOLO11n) | no aplica | mAP50 0,001; mAP50-95 0,000 | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultado negativo declarado: mAP50 de 0,001 y mAP50-95 de 0,000 en el split de validacion; el modelo no realiza deteccion folicular util.
- Las metricas provienen de un split de validacion reportado, no de una validacion clinica independiente ni prospectiva.
- Desbalance extremo de clases: `fu2` domina el conjunto (587 de 1.013 instancias); `fu4` (15 instancias) y `fu5` (1 instancia) son practicamente inexistentes en entrenamiento.
- Limitacion de resolucion: a 640 px los foliculos resultan microscopicos; se planea probar `imgsz=1280` y cajas orientadas en v0.2.
- Cobertura demografica insuficiente: las 688 imagenes no cubren todo el rango de patrones de rizo, pelo canoso ni tonos de piel Fitzpatrick diversos.
- Riesgo de interpretacion erronea: el autor advierte explicitamente de que el modelo no debe usarse para cribado, evaluacion clinica, diagnostico, planificacion quirurgica, conteo de pelos o foliculos, estimacion de densidad o injertos, ni mediciones en el mundo real.
- La afirmacion de que los datos no contienen informacion identificable de pacientes requiere revision documentada de procedencia, consentimiento y privacidad; la publicacion de metadatos no constituye dicha evidencia.
- Restricciones de licencia: Apache 2.0 para el modelo; los datos de origen se citan como CC BY 4.0, con atribucion documentada en el proyecto.
- El modelo no dispone de capacidades de lenguaje, razonamiento, tool calling ni agentes, por lo que no es adecuado para tareas de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openhairstack/follicle-fu-v0.1
- Registro de procedencia del run: `provenance.json` (en el repositorio del modelo)
- Documentacion de atribucion de datasets: https://github.com/openhairstack/data-pipeline/blob/main/DATASETS.md
- Descargo medico del proyecto: `scalp-analyzer/MEDICAL_DISCLAIMER.md`
- Discusiones del proyecto: https://github.com/orgs/openhairstack/discussions
- Contacto del autor en X: https://x.com/salik
- Dataset de origen citado: `ranaudio/hair-follicle-detection-gjgak` (CC BY 4.0)
