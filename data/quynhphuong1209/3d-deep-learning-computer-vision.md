# quynhphuong1209/3D-Deep-Learning-Computer-Vision

## Resumen

RehabMotion Fusion 3D es un sistema de análisis de movimiento de hombro basado en visión por computador 3D, publicado por el usuario quynhphuong1209 en Hugging Face. Combina dos redes preentrenadas de reconocimiento de movimiento esquelético —MotionBERT-Lite y ST-GCN++— que operan sobre poses 2D estimadas a partir de vídeo de un único punto de vista, y añade una cabeza opcional de estimación de pose 3D para calcular ángulos articulares. El sistema está orientado a rehabilitación de hombro (fisioterapia), clasificando ventanas de movimiento como `PASS`, `NEAR`, `FAIL` o `ABSTAIN` cuando la incertidumbre supera un umbral de 0,2784 o la fiabilidad es nula.

El modelo se apoya en walterzhu/MotionBERT como modelo base (relación de tipo adapter) y en la implementación ST-GCN++ joint stream de PYSKL (COCO-17). Cada ventana cubre 16 poses. El repositorio pesa aproximadamente 0,1 GB y los pesos se distribuyen en formato safetensors, además de exportaciones ONNX para inferencia en navegador.

Su relevancia actual radica en el enfoque de predicción selectiva (*selective prediction*): en lugar de forzar una clasificación, el sistema se abstiene cuando los dos clasificadores discrepan o la incertidumbre es alta, lo que lo hace más seguro para aplicaciones clínicas de bajo riesgo y para su adaptación mediante reajuste de la última capa a nuevos ejercicios de miembro superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de MotionBERT-Lite (transformer espaciotemporal) y ST-GCN++ (grafo espacio-temporal), con cabeza adicional de estimación de pose 3D |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (ventanas de 16 poses por muestra) |
| Tipos de cuantizacion | no disponible (pesos safetensors y exportaciones ONNX en el espacio de demo) |
| Idiomas soportados | en |
| Licencia | mixed-see-model-card (other); etiqueta research-only en los tags del repositorio |
| Formato de pesos | safetensors; exportaciones ONNX para navegador; .npz para finetune.py |

## Arquitectura y entrenamiento

El sistema es una fusión dinámica de dos clasificadores preentrenados de reconocimiento de acción basado en esqueleto. MotionBERT-Lite procesa poses 2D con layout H36M-17 y ST-GCN++ (stream de articulaciones de PYSKL) procesa poses con layout COCO-17; ambos clasifican ventanas de 16 poses. La regla de fusión combina las salidas y emite `ABSTAIN` cuando la incertidumbre supera 0,2784 o la fiabilidad es cero; en caso contrario devuelve `PASS`, `NEAR` o `FAIL`. Una cabeza de pose 3D independiente estima ángulos articulares para la visualización rotatoria.

El entrenamiento y la adaptación se realizan reajustando la última capa de ambas redes. La model card describe una comprobación sobre datos públicos en la que las repeticiones correctas e incorrectas se separaron con un AUC de 0,73 a 0,74 en personas no vistas durante el entrenamiento. Los benchmarks declarados corresponden a un cohorte pequeño de rehabilitación de hombro (4 participantes, 8 vídeos, 631 ventanas, validación LOPO, *leave-one-participant-out*, semilla 0). No se detallan en la información disponible la composición del dataset de preentrenamiento, el número de tokens ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación de vídeo de ejercicios de rehabilitación de hombro (etiquetas `PASS`, `NEAR`, `FAIL`, `ABSTAIN`).
- Reconocimiento de acciones basado en esqueleto (skeleton-based action recognition).
- Estimación de pose 3D y cálculo de ángulos articulares de hombro y codo (cabeza opcional).
- Predicción selectiva con regla de abstención calibrada (umbral de incertidumbre 0,2784).
- Adaptación rápida a nuevos ejercicios de brazo mediante reajuste de la última capa (finetune), con AUC 0,73–0,74 en datos públicos en sujetos no vistos.
- Entrenamiento en el navegador a través de la pestaña Train del Playground, sin subida de datos.
- Inferencia en navegador mediante exportaciones ONNX (MotionBERT ONNX y ST-GCN++ ONNX) con el código de preprocesado y fusión en JavaScript.
- Capacidad pensada para ejercicios concretos: péndulo de Codman y ejercicio del palo (*stick raise*).
- Soporte multilingüe: no disponible (etiqueta de idioma `en`).

## Casos de uso

- **Seguimiento de ejercicios de fisioterapia en casa**: el paciente graba con el móvil desde un punto de vista fijo; el sistema clasifica cada ventana de 16 poses y marca `PASS`, `NEAR`, `FAIL` o `ABSTAIN`, permitiendo al fisioterapeuta revisar la adherencia y la calidad del movimiento sin presencia física.
- **Visor interactivo de movimiento 3D para terapeutas**: la cabeza de pose 3D estima ángulos de hombro y codo que se muestran en una figura 3D rotatoria, útil para comunicar desviaciones al paciente con una representación comprensible.
- **Investigación en predicción selectiva aplicada a clínica**: el umbral de abstención (0,2784) permite estudiar compromisos entre cobertura y precisión en cohortes pequeñas con validación LOPO, evaluando cuándo el sistema debe derivar a revisión humana.
- **Adaptación a nuevos ejercicios por reentrenamiento ligero**: investigadores y clínicos pueden reajustar la última capa de ambos clasificadores con vídeos propios y comparar frente a los pesos publicados en sujetos reservados, con una métrica de AUC de 0,73–0,74 observada en datos públicos.
- **Entrenamiento y evaluación en el navegador para equipos clínicos**: la pestaña Train del Playground permite refit y validación sin subir datos, lo que facilita entornos con restricciones de privacidad de datos de pacientes.
- **Despliegue web sin servidor**: las exportaciones ONNX y el módulo de fusión en JavaScript permiten ejecutar la inferencia íntegramente en el cliente, reduciendo costes de backend y riesgos de envío de vídeo clínico.
- **Auditoría de calidad de movimiento en rehabilitación de hombro**: con vídeos de referencia de múltiples sujetos, el sistema puede señalizar ejercicios mal ejecutados y activar `ABSTAIN` para revisiones manuales cuando la confianza es baja.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Shoulder exercise reference agreement | Shoulder Rehab Cohort (4 participantes, 8 vídeos, 631 ventanas, seed 0, LOPO) | Balanced accuracy media por fold, fusión dinámica al 100% de cobertura (%) | 61,83 |
| Shoulder exercise reference agreement | Ídem | Balanced accuracy agrupada (*pooled*), fusión dinámica al 100% de cobertura (%) | 57,19 |
| Shoulder exercise reference agreement | Ídem | Accuracy agrupada (*pooled*), fusión dinámica al 100% de cobertura (%) | 79,87 |
| Shoulder exercise reference agreement | Ídem | Macro-F1 agrupada (*pooled*), fusión dinámica al 100% de cobertura | 0,5717 |

Además, la model card cita una comprobación en datos públicos con AUC de 0,73 a 0,74 en sujetos no vistos para separar repeticiones correctas de incorrectas. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,1 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir del tamaño de pesos.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; no se han proporcionado requisitos de memoria.
- Opciones de despliegue: inferencia en Python con `fusion_bundle.py`; inferencia en navegador con ONNX (MotionBERT ONNX y ST-GCN++ ONNX) y `inference.js`; Playground en Hugging Face Spaces; reentrenamiento con `finetune.py` (archivo `.npz`) o en la pestaña Train del Playground.
- Latencia y throughput estimados: no disponible. La animación de la modelo card indica reproducción a doble velocidad normal, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D (MotionBERT-Lite + ST-GCN++) | no disponible | ventanas de 16 poses; fusión con abstención | Balanced accuracy media 61,83% (LOPO); AUC 0,73–0,74 en datos públicos | mixed-see-model-card / research-only | Hugging Face (0,1 GB), demo en Spaces, ONNX en navegador |
| walterzhu/MotionBERT | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base) |
| PYSKL ST-GCN++ (stgcnpp_ntu60_xsub_hrnet) | no disponible | ventanas de 16 poses (joint stream COCO-17) | no disponible | no disponible en la información | OpenMMLab (checkpoint público) |

No se dispone de datos suficientes en la información proporcionada para una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia es `other` (`mixed-see-model-card`) y los tags incluyen `research-only`; el uso comercial y clínico debe verificarse contra la licencia completa, que no está detallada en la información disponible.
- Los benchmarks se declaran no verificados y proceden de un cohorte muy pequeño (4 participantes, 8 vídeos, 631 ventanas), lo que limita la generalización de las métricas.
- La balanced accuracy agrupada es de 57,19% y el macro-F1 de 0,5717, valores bajos para aplicaciones clínicas; la regla de abstención puede ocultar errores, pero también reducir la cobertura efectiva.
- Requiere poses 2D de un único punto de vista; la calidad del resultado depende de la estimación de pose previa y de la fijación de la cámara.
- La fusión está pensada para ejercicios concretos (péndulo de Codman y ejercicio del palo); para otros ejercicios hace falta reajustar la última capa.
- La salida `ABSTAIN` es esperada en algunos ejemplos (como las 16 poses sintéticas de `example-poses.json`), por lo que no debe interpretarse como fallo.
- Soporte de idioma limitado a `en` en la etiqueta de idioma; la salida clínica puede requerir revisión humana para sujetos no angloparlantes.
- Riesgo de alucinación y sesgos: no disponibles explícitamente en la información proporcionada; como modelo de visión, los errores derivan de la estimación de pose y de la calibración de la fusión.
- La cabeza de pose 3D se estima por separado y no forma parte del clasificador; los ángulos deben interpretarse con la advertencia de error indicada en la model card (mesa de ángulos frente a captura de movimiento).
- No se han proporcionado requisitos de hardware, latencia o throughput para planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/3D-Deep-Learning-Computer-Vision
- Pesos: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Demo: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Train tab del Playground: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MB_lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++ (PYSKL): https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Repositorio PYSKL (config ST-GCN++): https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- MotionBERT ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- ST-GCN++ ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesado y fusión (JS): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
- GIF de ejemplo: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/motion.gif
- Diagrama estático: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/skeleton.png
- Documentación técnica: GUIDE.md (en el repositorio)
