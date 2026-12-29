# quynhphuong1209/3D-Computer-Vision

## Resumen

RehabMotion Fusion 3D es un sistema de análisis de movimiento de hombro para rehabilitación física, publicado por quynhphuong1209 en Hugging Face bajo el identificador `quynhphuong1209/3D-Computer-Vision`. No es un modelo de lenguaje: es una pipeline de visión por computador que combina dos redes preentrenadas de análisis de movimiento —MotionBERT-Lite y ST-GCN++— para clasificar ejercicios de hombro a partir de poses 2D extraídas de vídeo de móvil, y que devuelve `ABSTAIN` cuando ambas redes discrepan.

El problema que resuelve es la evaluación asistida de ejercicios de fisioterapia de hombro (en concreto el péndulo de Codman y el ejercicio del palo) usando una sola grabación de teléfono. Cada red lee poses 2D: MotionBERT-Lite sobre el layout H36M-17 y ST-GCN++ sobre COCO-17, con ventanas de 16 poses. Un cabezal opcional de pose 3D estima ángulos articulares para la visualización del esqueleto.

Es relevante porque incluye un mecanismo de predicción selectiva: el modelo emite `PASS`, `NEAR`, `FAIL` o `ABSTAIN`, absteniéndose cuando la incertidumbre supera 0,2784 o la fiabilidad es cero. El repo pesa 0,1 GB, la licencia es de tipo `other` orientada a investigación y la evaluación declarada es muy reducida (4 participantes, 8 vídeos, 631 ventanas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de dos modelos preentrenados: MotionBERT-Lite (DSTFormer, transformer para estimación de pose 3D) + ST-GCN++ (PySKL, grafo temporal de poses). Cabezal opcional de pose 3D para ángulos |
| Parametros totales | no disponible (el autor advierte que el recuento de parámetros no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 16 poses por muestra |
| Tipos de cuantizacion | no disponible; existen exportaciones ONNX en el Space del autor (motionbert.onnx y stgcn.onnx) para inferencia en navegador |
| Idiomas soportados | inglés (en) en etiquetas y documentación; las clases son de ejercicios de hombro |
| Licencia | other (mixed-see-model-card; etiqueta research-only en los tags) |
| Formato de pesos | safetensors (model.safetensors combinado); requiere además los checkpoints originales MB_lite.bin y stgcnpp_ntu60_hrnet_j.pth |

## Arquitectura y entrenamiento

La pipeline integra dos arquitecturas basadas en grafos de esqueleto. MotionBERT-Lite es un DSTFormer (transformer espacio-temporal) que trabaja sobre poses 2D en el layout H36M-17; ST-GCN++ es la implementación de grafo espacio-temporal de PySKL que consume el flujo de articulaciones COCO-17. Cada muestra cubre una ventana de 16 poses 2D de una única vista. El paquete `fusion_bundle.py` carga ambos modelos y aplica una regla de fusión dinámica con umbral de incertidumbre de 0,2784 y comprobación de fiabilidad.

El entrenamiento declarado consiste en reajustar la última capa de ambas redes sobre vídeos de rehabilitación de hombro. No se especifica el número de tokens, la composición del dataset ni si se usó RLHF o DPO (no aplica a este dominio). El autor menciona una comprobación sobre datos públicos en la que el reajuste separó repeticiones correctas de incorrectas con AUC de 0,73 a 0,74 sobre personas excluidas del entrenamiento, aunque no se detalla la fuente del conjunto. Existe una herramienta de entrenamiento en el navegador (pestaña Train del Playground) que reajusta la última capa de ambas redes sobre clips propios sin subir datos a ningún servidor.

## Capacidades

- Clasificación de vídeo de ejercicios de hombro con cuatro salidas: `PASS`, `NEAR`, `FAIL` y `ABSTAIN`.
- Predicción selectiva: se abstiene cuando la incertidumbre supera 0,2784 o la fiabilidad es cero.
- Fusión de dos estimadores independientes (MotionBERT-Lite y ST-GCN++) que operan sobre dos layouts distintos de pose (H36M-17 y COCO-17).
- Estimación opcional de ángulos articulares 3D (hombro derecho, codo derecho) para visualización del esqueleto, separada de la clasificación.
- Generación de una figura 3D rotatoria a partir de la grabación de una sola vista.
- Reajuste de la última capa con clips o frames propios, bien en Python (`finetune.py`, formato `.npz`) o en navegador con exportación a `model.safetensors`.
- Exportaciones ONNX para inferencia en el navegador (integración web).
- No soporta generación de texto, tool calling, razonamiento multi-step ni capacidades multilingües más allá del inglés en la documentación.

## Casos de uso

- Monitorización remota de fisioterapia: el paciente graba el péndulo de Codman o el ejercicio del palo con el móvil y la pipeline devuelve `PASS`, `NEAR`, `FAIL` o `ABSTAIN` sobre cada ventana de 16 poses, permitiendo al terapeuta filtrar solo los clips con señal dudosa.
- Triaje de sesiones domiciliarias: la salida `ABSTAIN` actúa como indicador de confianza y permite descartar automáticamente grabaciones ambiguas antes de la revisión humana, gracias a la fusión de dos redes con umbral explícito.
- Aplicación web de autocorrección en el navegador: las exportaciones ONNX (`motionbert.onnx`, `stgcn.onnx`) y `inference.js` permiten ejecutar la clasificación y la visualización del esqueleto localmente sin enviar vídeo al servidor.
- Herramienta de investigación en biomecánica: el cabezal de pose 3D y los ángulos articulares permiten medir amplitudes de movimiento del hombro y del codo sobre poses 2D H36M-17 y COCO-17, con referencia a captura de movimiento en la documentación.
- Adaptación a nuevos ejercicios de brazo: reajustando la última capa de ambas redes con clips propios (en Python o en la pestaña Train del Playground) se obtiene un `model.safetensors` para `fusion_bundle.py` sin reentrenar las redes base.
- Auditoría de calidad de datos de rehabilitación: con ventanas de 16 poses y salidas por ventana, se pueden marcar segmentos de vídeo con movimiento incorrecto o artefactos de pose antes de construir un conjunto de entrenamiento.
- Integración en pipelines de investigación basados en PySKL: ST-GCN++ consume COCO-17 y puede compartirse con otros flujos de reconocimiento de acción sobre esqueleto.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados): evaluación sobre Shoulder Rehab Cohort con 4 participantes, 8 vídeos, 631 ventanas, semilla 0, validación leave-one-participant-out (LOPO). Las métricas corresponden a fusión dinámica con cobertura del 100 %.

| Metrica | Valor | Notas |
|---|---|---|
| Balanced accuracy (media por fold) | 61,83 % | Fusión dinámica, cobertura 100 % |
| Balanced accuracy (pooled) | 57,19 % | Fusión dinámica, cobertura 100 % |
| Accuracy (pooled) | 79,87 % | Fusión dinámica, cobertura 100 % |
| Macro-F1 (pooled) | 0,5717 | Fusión dinámica, cobertura 100 % |
| AUC (datos públicos, separación correcto/incorrecto) | 0,73-0,74 | Reajuste de última capa, personas excluidas del entrenamiento |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otras métricas de modelos de lenguaje, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio pesa 0,1 GB y requiere además los checkpoints de MotionBERT-Lite y de ST-GCN++ (tamaños no indicados); al tratarse de modelos de pose sobre esqueletos, la huella de memoria debería poder ejecutarse en GPU de gama media o incluso en CPU, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. No hay recomendaciones de A100, H100 ni RTX 4090 en la información.
- Ejecución en GPU de consumo: no hay datos publicados; la existencia de exportaciones ONNX para el navegador sugiere viabilidad en hardware doméstico, sin cifras confirmadas.
- Opciones de despliegue: Python con PyTorch (`fusion_bundle.py`, `finetune.py`), ONNX (MotionBERT ONNX y ST-GCN++ ONNX del Space), inferencia en navegador vía `inference.js` y Hugging Face Space `RehabMotion-Playground`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este dominio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D | Fusión MotionBERT-Lite + ST-GCN++ para clasificación de ejercicio de hombro | no disponible | Ventana de 16 poses 2D (H36M-17 y COCO-17) | other (research-only) | Hugging Face, Space y ONNX |
| walterzhu/MotionBERT (modelo base) | DSTFormer para pose 3D | no disponible | Secuencia de poses 2D H36M-17 | no disponible | Hugging Face |
| ST-GCN++ (PySKL, checkpoint NTU60) | Grafo espacio-temporal para acción sobre esqueleto | no disponible | Poses COCO-17 | no disponible | Repo PySKL / OpenMMLab |
| Modelos de rehabilitación generales | No disponible | no disponible | No disponible | no disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Evaluación muy pequeña: 4 participantes, 8 vídeos y 631 ventanas en LOPO; la balanced accuracy pooled es de 57,19 %, lo que indica un rendimiento bajo en clases desbalanceadas pese al 79,87 % de accuracy.
- Todas las métricas del `model-index` figuran con `verified: false`: son datos declarados por el autor sin verificación independiente.
- El autor advierte explícitamente que el recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni de VRAM a partir de él.
- Licencia `other` / `mixed-see-model-card` con etiqueta `research-only`: el uso comercial está restringido o requiere consulta de la model card; no se garantiza permisividad.
- El sistema solo está validado para dos ejercicios (péndulo de Codman y ejercicio del palo); cualquier otro ejercicio requiere reajuste de la última capa.
- Trabaja con poses 2D de una sola vista: la oclusión, el ángulo de cámara y la precisión del estimador de pose 2D afectan a la clasificación.
- Los ángulos 3D provienen de un modelo de pose separado y el autor indica que la animación proviene de posiciones articulares simuladas; el error frente a captura de movimiento no se detalla en la información disponible.
- El modelo devuelve `ABSTAIN` con frecuencia cuando la incertidumbre supera 0,2784; el ejemplo incluido en la documentación produce `ABSTAIN` como salida esperada.
- La fusión dinámica con cobertura del 100 % depende de que ambos checkpoints originales (`MB_lite.bin` y `stgcnpp_ntu60_hrnet_j.pth`) estén presentes; sin ellos el paquete combinado no funciona.
- Sesgos y alucinaciones propios de modelos de lenguaje no aplican; el riesgo equivalente es de clasificación errónea o de ángulos sesgados por el estimador de pose.
- Documentación y etiquetas únicamente en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/3D-Computer-Vision
- Repositorio asociado (RehabMotion-Fusion-3D): https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D
- Demo en vivo (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Herramienta de entrenamiento en navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Pesos combinados: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- GIF de ejemplo: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/skeleton.png
- Guía técnica: GUIDE.md (en el repo del modelo)
- MotionBERT ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- ST-GCN++ ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesado y fusión: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++ NTU60: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- PySKL ST-GCN++ (configs): https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
