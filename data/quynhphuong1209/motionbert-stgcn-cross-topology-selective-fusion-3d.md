# quynhphuong1209/motionbert-stgcn-cross-topology-selective-fusion-3d

## Resumen

RehabMotion Fusion 3D es un adaptador de clasificación de vídeo para análisis de movimiento de hombro en rehabilitación, publicado por el usuario quynhphuong1209 sobre el modelo base walterzhu/MotionBERT. Combina dos redes preentrenadas de esqueleto (MotionBERT-Lite con layout H36M-17 y ST-GCN++ con layout COCO-17) mediante fusión selectiva: cuando ambas ramas discrepan o la incertidumbre supera un umbral, el sistema emite la etiqueta `ABSTAIN` en lugar de forzar una predicción. Las etiquetas de salida posibles son `FAIL`, `NEAR`, `PASS` y `ABSTAIN`.

El modelo está pensado para el dominio clínico de fisioterapia de hombro: recibe poses 2D extraídas de un vídeo de móvil (ventanas de 16 poses) y clasifica la calidad de la repetición. Incluye un adaptador combinado en `model.safetensors` (267 tensores, 17.398.516 bytes) con 3.302.917 parámetros entrenables en la rama MotionBERT-Lite y 1.032.100 en ST-GCN++. Su relevancia radica en el enfoque de abstención selectiva y en la validación leave-one-participant-out (LOPO), poco habitual en modelos de análisis de movimiento aplicados a rehabilitación.

La licencia es mixta y de solo investigación (`research-only`), y los benchmarks declarados por el autor proceden de una cohorte muy pequeña (4 participantes, 8 vídeos, 631 ventanas), por lo que deben interpretarse como evidencia preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de dos clasificadores de esqueleto: MotionBERT-Lite (DSTformer, layout H36M-17) + ST-GCN++ (PYSKL, layout COCO-17) |
| Parametros totales | No disponible (solo se declaran parámetros entrenables del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de 16 poses por muestra |
| Tipos de cuantizacion | No disponible (se ofrecen exportaciones ONNX para navegador) |
| Idiomas soportados | Inglés (etiquetas de la model card) |
| Licencia | Mixta, solo investigación (`mixed-see-model-card`, `research-only`) |
| Formato de pesos | safetensors (adaptador combinado, 267 tensores, ~17,4 MB) + checkpoints base `.bin` y `.pth` + ONNX |

## Arquitectura y entrenamiento

El modelo es un adaptador sobre dos backbones preentrenados. La rama MotionBERT-Lite (arquitectura DSTformer, entrada H36M-17) aporta 3.302.917 parámetros entrenables en 56 tensores; la rama ST-GCN++ de PYSKL (entrada COCO-17, checkpoint NTU60 xsub HRNet) aporta 1.032.100 parámetros entrenables y 6.942 valores de buffer en 211 tensores. Cada ventana cubre 16 poses 2D. La fusión es dinámica y selectiva: si la incertidumbre supera 0,2784 o la fiabilidad es cero, se emite `ABSTAIN`. Un cabezal 3D opcional (modelo de pose separado) estima ángulos articulares para visualización.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (no aplica en un clasificador). La validación se realizó con protocolo LOPO sobre una cohorte de rehabilitación de hombro (4 participantes, 8 vídeos, 631 ventanas, semilla 0). El autor reporta además una comprobación en datos públicos donde el reajuste de la última capa separa repeticiones correctas de incorrectas con AUC de 0,73 a 0,74 en sujetos no vistos en entrenamiento.

## Capacidades

- Clasificación de vídeo de ejercicios de hombro en cuatro etiquetas: `PASS`, `NEAR`, `FAIL` y `ABSTAIN`.
- Fusión selectiva de dos ramas con layouts de esqueleto distintos (H36M-17 y COCO-17).
- Abstención calibrada ante incertidumbre alta o desacuerdo entre ramas.
- Estimación opcional de ángulos articulares 3D mediante un modelo de pose separado.
- Procesamiento de poses 2D extraídas de vídeo de móvil con vista única.
- Exportación a ONNX para inferencia en navegador (MotionBERT ONNX y ST-GCN++ ONNX).
- Reentrenamiento de la última capa para adaptar el modelo a otros ejercicios de brazo.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales de lenguaje.

## Casos de uso

- Tele-rehabilitación de hombro: el modelo clasifica cada repetición del ejercicio de péndulo de Codman o de elevación con palo a partir de un vídeo de móvil y devuelve `PASS`, `NEAR`, `FAIL` o `ABSTAIN`, permitiendo al fisioterapeuta priorizar revisiones solo en los casos dudosos.
- Triaje automático en consulta: al emitir `ABSTAIN` cuando la incertidumbre supera 0,2784, el sistema deriva a revisión humana las repeticiones ambiguas en lugar de dar una valoración errónea.
- Seguimiento longitudinal del paciente: al procesar ventanas de 16 poses de forma consistente, permite comparar la evolución de la calidad de ejecución entre sesiones.
- Adaptación a nuevos ejercicios: reentrenando la última capa se puede reutilizar el adaptador para otros movimientos de brazo; el autor reporta AUC de 0,73 a 0,74 en sujetos no vistos.
- Investigación en biomecánica: el cabezal 3D opcional estima ángulos de hombro y codo para estudios comparativos con captura de movimiento.
- Demo interactiva en navegador: las exportaciones ONNX permiten ejecutar la inferencia en cliente dentro de una Space de Hugging Face sin servidor GPU.
- Docencia y formación en fisioterapia: la visualización de esqueleto y ángulos en 3D sirve para explicar la ejecución correcta de ejercicios.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la cohorte Shoulder Rehab Cohort (4 participantes, 8 vídeos, 631 ventanas, semilla 0, LOPO), con fusión dinámica al 100 % de cobertura:

| Metrica | Valor |
|---|---|
| Balanced accuracy media por fold (%) | 61,83 |
| Balanced accuracy agrupada (%) | 57,19 |
| Accuracy agrupada (%) | 79,87 |
| Macro-F1 agrupado | 0,5717 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador combinado ocupa ~17,4 MB en disco y los backbones base son ligeros (MotionBERT-Lite y ST-GCN++), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier tarjeta con unos pocos GB de VRAM; no se dan cifras exactas.
- Opciones de despliegue: PyTorch (script `fusion_bundle.load_bundle`), ONNX Runtime en navegador (MotionBERT ONNX y ST-GCN++ ONNX), y la Space RehabMotion Playground.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D | 3,30 M + 1,03 M entrenables (adaptador) | 16 poses | Clasificación de ejercicios de hombro | Mixta, solo investigación | Hugging Face |
| MotionBERT (base) | No disponible | No disponible | Estimación de pose 3D | No disponible | Hugging Face (walterzhu/MotionBERT) |
| ST-GCN++ (PYSKL, NTU60) | No disponible | No disponible | Reconocimiento de acciones por esqueleto | No disponible | OpenMMLab / PYSKL |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- Cohorte de evaluación muy pequeña (4 participantes, 8 vídeos, 631 ventanas); los resultados no son estadísticamente robustos.
- Balanced accuracy agrupada de 57,19 % y macro-F1 de 0,5717 indican rendimiento moderado; el accuracy del 79,87 % puede estar influido por desbalance de clases.
- Licencia de solo investigación (`research-only`): no apta para uso comercial ni clínico sin autorización.
- Requiere descargar dos checkpoints base externos (MotionBERT-Lite y ST-GCN++ de PYSKL) para funcionar.
- Depende de poses 2D de vista única, sensible a oclusión, ángulo de cámara y calidad del vídeo.
- El modelo emite `ABSTAIN` con frecuencia ante incertidumbre; no debe interpretarse como diagnóstico médico.
- Solo se documentan dos ejercicios (péndulo de Codman y elevación con palo); otros requieren reentrenamiento.
- Idiomas: la documentación está en inglés; no hay evaluación multilingüe.
- Riesgo de alucinación no aplica (clasificador), pero sí de falsos positivos/negativos en la clasificación.

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/motionbert-stgcn-cross-topology-selective-fusion-3d
- Space de demo: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Pesos combinados: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Repositorio PYSKL ST-GCN++: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- MotionBERT ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- ST-GCN++ ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesado y fusión: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
