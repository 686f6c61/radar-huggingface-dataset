# quynhphuong1209/RehabMotion-Fusion-3D

## Resumen
RehabMotion Fusion 3D es un adaptador de clasificación de vídeo para análisis de movimiento de hombro orientado a rehabilitación física. Desarrollado por el usuario quynhphuong1209 sobre el modelo base walterzhu/MotionBERT, fusiona dos redes preentrenadas de estimación de pose y reconocimiento de acciones esqueléticas: MotionBERT-Lite (esqueleto H36M-17, vía DSTformer) y ST-GCN++ de PYSKL (esqueleto COCO-17, entrenado en NTU60). El modelo clasifica ventanas de 16 poses en referencias de ejercicio con cuatro etiquetas posibles —PASS, NEAR, FAIL y ABSTAIN— y aplica un mecanismo de predicción selectiva que se abstiene cuando los dos clasificadores discrepan o la incertidumbre supera el umbral calibrado de 0,2784.

El modelo ocupa un repositorio de 0,1 GB en safetensors y no declara número de parámetros ni longitud de contexto (no es un modelo de lenguaje, sino una red de clasificación de secuencias de poses). Su relevancia radica en que combina dos arquitecturas complementarias con una regla de abstención medida empíricamente, lo que permite desplegarlo como segunda opinión en tele-rehabilitación de hombro sin sobreconfianza en ventanas ambiguas. La arquitectura es un ensemble de dos clasificadores 2D alimentado por ventanas de 16 poses; un estimador 3D separado calcula ángulos articulares solo para visualización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de MotionBERT-Lite (DSTformer) y PYSKL ST-GCN++, ambos sobre secuencias de 16 poses 2D |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de 16 poses) |
| Tipos de cuantizacion | no disponible (safetensors original; ONNX para navegador) |
| Idiomas soportados | en (etiquetas y documentación) |
| Licencia | other (mixed-see-model-card), etiquetada como research-only |
| Formato de pesos | safetensors (model.safetensors), .pth para checkpoints base, ONNX para integración web |

## Arquitectura y entrenamiento
El modelo es un clasificador de vídeo basado en dos ramas esqueléticas en paralelo: MotionBERT-Lite (variante DSTformer de walterzhu/MotionBERT), que consume 17 puntos clave en formato H36M-17, y ST-GCN++ del toolkit PYSKL, entrenado con HRNet sobre NTU60 X-Sub y que consume 17 puntos clave en formato COCO-17. Cada rama procesa ventanas de 16 poses; las probabilidades por clase se combinan con una regla de fusión dinámica y una capa final reentrenable. Sobre la fusión se aplica selección de predicción: la salida es ABSTAIN cuando la incertidumbre supera 0,2784 o cuando la fiabilidad de la fusión es cero. Los ángulos articulares 3D se estiman con un estimador de pose separado y se usan solo para la visualización.

Los pesos combinados de ambos clasificadores se almacenan en el adaptador; su carga requiere descargar por separado MB_lite.bin de walterzhu/MotionBERT y stgcnpp_ntu60_hrnet_j.pth de OpenMMLab. La documentación no detalla el dataset de entrenamiento de la capa de clasificación final, salvo la cohorte de evaluación descrita en benchmarks (4 participantes, 8 vídeos, 631 ventanas, validación leave-one-participant-out con seed 0). Existen pesos ONNX independientes para ejecución en navegador y un flujo de reentrenamiento de la última capa accesible desde el Playground.

## Capacidades
- Clasificación de ventanas de poses 2D en cuatro etiquetas: PASS, NEAR, FAIL y ABSTAIN.
- Predicción selectiva con umbral calibrado de incertidumbre (0,2784) para evitar predicciones sobreconfiadas.
- Fusión dinámica de dos vistas del mismo movimiento: una esquelética H36M-17 (MotionBERT-Lite) y otra COCO-17 (ST-GCN++).
- Estimación opcional de ángulos articulares 3D del hombro y el codo mediante un modelo de pose separado, para visualización.
- Ejecución en navegador vía ONNX, sin subida de datos a servidor.
- Reentrenamiento de la última capa con vídeos o frames propios desde el Playground o mediante finetune.py.
- Joints disponibles en dos formatos simultáneos (H36M-17 y COCO-17) para facilitar integración con pipelines existentes.
- No dispone de generación de texto, tool calling ni capacidades de agentes.

## Casos de uso
- Segunda opinión en tele-rehabilitación de hombro: el modelo clasifica cada repetición y emite ABSTAIN en ventanas ambiguas, lo que permite al fisioterapeuta revisar solo los fragmentos inciertos en lugar de todo el vídeo.
- Ejercicio del péndulo de Codman: uso directo de los pesos lanzados para clasificar automáticamente repeticiones correctas, cercanas o fallidas a partir de una grabación de móvil.
- Ejercicio de palo (stick raise): los 16 poses sintéticos incluidos en example-poses.json sirven como referencia de integración y como prueba de humo del pipeline.
- Seguimiento longitudinal del paciente: dado que el modelo es pequeño (repo de 0,1 GB), puede ejecutarse localmente en el propio dispositivo o en un servicio ligero, evitando enviar vídeos clínicos a la nube.
- Adaptación a nuevos ejercicios de brazo: reentrenar la última capa con clip propios usando finetune.py o el Train tab del Playground; según la documentación, en datos públicos esto separa repeticiones correctas de incorrectas con AUC de 0,73–0,74 en participantes no vistos.
- Análisis biomecánico asistido: combinar la clasificación de referencia con los ángulos articulares 3D del estimador separado para generar informes de rango de movimiento de hombro y codo.
- Integración web sin backend: los ONNX de MotionBERT y ST-GCN++ y el módulo inference.js permiten montar una demo o panel clínico directamente en el navegador.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (no verificados), sobre la cohorte Shoulder Rehab Cohort (4 participantes, 8 vídeos, 631 ventanas, seed 0, validación LOPO), fusión dinámica al 100 % de cobertura:

| Metrica | Valor |
|---|---|
| Balanced accuracy medio por fold (%) | 61,83 |
| Balanced accuracy agrupada (%) | 57,19 |
| Accuracy agrupada (%) | 79,87 |
| Macro-F1 agrupado | 0,5717 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- El repositorio completo ocupa aproximadamente 0,1 GB, por lo que el almacenamiento necesario es mínimo; no se ha publicado el número de parámetros ni, en consecuencia, una estimación fiable de VRAM derivada del tamaño de los pesos.
- La inferencia es de clasificación de secuencias de 16 poses; puede ejecutarse en CPU y en GPU de gama de consumo, incluidas RTX 3060 o superiores, aunque no hay cifras oficiales de VRAM.
- Existen pesos ONNX (motionbert.onnx y stgcn.onnx) para ejecución en navegador, lo que permite prescindir de GPU dedicada.
- Opciones de despliegue documentadas: script Python con fusion_bundle.py y finetune.py; inferencia web con ONNX Runtime mediante inference.js; Hugging Face Spaces (RehabMotion-Playground).
- No se publican medidas de latencia ni throughput.
- La carga del adaptador requiere además los checkpoints MB_lite.bin y stgcnpp_ntu60_hrnet_j.pth descargados por separado.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D | Ensemble MotionBERT-Lite + ST-GCN++ | 16 poses | other / research-only | Hugging Face (adaptador + ONNX) | Balanced acc. agrupada 57,19 %; accuracy 79,87 %; macro-F1 0,5717 |
| walterzhu/MotionBERT | DSTformer 2D/3D pose | no disponible | no disponible | Hugging Face | no disponible |
| PYSKL ST-GCN++ (NTU60 X-Sub) | GCN esquelético | no disponible | no disponible | OpenMMLab / PYSKL | no disponible |

No se dispone de cifras públicas directamente comparables entre estas arquitecturas en la misma cohorte; la comparación se limita a la disponibilidad y al tipo de tarea.

## Limitaciones y advertencias
- La evaluación se realizó con 4 participantes, 8 vídeos y 631 ventanas, lo que constituye una muestra muy pequeña y limita la generalización a poblaciones y dispositivos distintos.
- La balanced accuracy agrupada es 57,19 %, apenas por encima del azar en un problema de cuatro clases; la accuracy de 79,87 % convive con un macro-F1 de 0,5717, lo que indica desequilibrio de clases.
- El modelo emite ABSTAIN con frecuencia incluso en ejemplos oficiales (el ejemplo incluido en la documentación produce ABSTAIN), por lo que el cobertura práctica puede ser reducida.
- Los clasificadores consumen poses 2D de una sola vista; la oclusión, la cámara no frontal o la ropa pueden degradar la calidad de los keypoints.
- Los ángulos 3D se calculan con un estimador de pose separado y no afectan a la clasificación; no deben interpretarse como medición biomecánica calibrada sin la validación contra captura de movimiento descrita en la model card.
- La licencia está etiquetada como research-only y "mixed-see-model-card"; no se autoriza su uso comercial sin revisar los términos detallados en la model card y en las licencias de los modelos base (MotionBERT y PYSKL ST-GCN++).
- No hay información sobre sesgos demográficos ni sobre robustez con distintos tipos de cuerpo, edad o etnia.
- El modelo no genera texto y no debe presentarse como asistente conversacional.

## Enlaces
- Hugging Face: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D
- Demo en directo: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Train en el navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Pesos: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- PYSKL ST-GCN++: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- ONNX MotionBERT: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- ONNX ST-GCN++: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesamiento y fusión: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
- GIF descriptivo: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/motion.gif
- Diagrama del esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/skeleton.png
