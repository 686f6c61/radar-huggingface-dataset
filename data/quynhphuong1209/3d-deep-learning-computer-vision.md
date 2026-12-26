# quynhphuong1209/3D-Deep-Learning-Computer-Vision

## Resumen

RehabMotion Fusion 3D es un modelo de clasificación de vídeo orientado al análisis de movimiento de hombro en rehabilitación. Lo desarrolla el usuario quynhphuong1209 y se distribuye como adaptador sobre el modelo base walterzhu/MotionBERT. Su función es tomar poses 2D extraídas de un vídeo (por ejemplo, la grabación de un móvil) y emitir una etiqueta sobre la calidad o corrección del ejercicio, además de estimar ángulos articulares 3D mediante un cabezal opcional.

Técnicamente combina dos redes preentrenadas de análisis de movimiento humano: MotionBERT-Lite (que trabaja con poses en formato H36M-17) y el ST-GCN++ de PYSKL (que trabaja con poses COCO-17). Cada ventana procesa 16 poses. Un mecanismo de fusión dinámica decide entre las salidas de ambos clasificadores y aplica una regla de abstención: cuando la incertidumbre supera 0,2784 o la fiabilidad es cero, el modelo devuelve la etiqueta ABSTAIN en lugar de una clasificación forzada.

Su relevancia radica en el enfoque de "segunda opinión" con capacidad de abstención (selective prediction), poco habitual en modelos de rehabilitación, y en su estatus de investigación: el repositorio ocupa 0,1 GB, está etiquetado como research-only y su validación se limita a una cohorte muy reducida (4 participantes, 8 vídeos, 631 ventanas). Las clases de salida posibles son ABSTAIN, FAIL, NEAR y PASS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de dos clasificadores: MotionBERT-Lite (Transformer) + ST-GCN++ (grafos espacio-temporales), con regla de fusión dinámica y abstención selectiva; cabezal 3D opcional para ángulos articulares |
| Parametros totales | No disponible (el repositario no declara recuento de parámetros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Ventanas de 16 poses (2D, una vista) |
| Tipos de cuantizacion | No disponible; se distribuyen ONNX (motionbert.onnx, stgcn.onnx) y safetensors |
| Idiomas soportados | en |
| Licencia | other / mixed-see-model-card (etiquetado como research-only) |
| Formato de pesos | safetensors, .bin/.pth originales, ONNX, .npz |

## Arquitectura y entrenamiento

El modelo es una fusión ("fusion 3D") de dos redes preentrenadas de pose y acción: MotionBERT-Lite, que consume poses 2D en formato H36M-17 y emplea una arquitectura Transformer (DSTformer según los tags), y el flujo articular de ST-GCN++ de PYSKL, que consume poses COCO-17. Cada ventana abarca 16 poses. Las salidas probabilísticas de ambos clasificadores se combinan mediante una fusión dinámica que también calcula una medida de incertidumbre y fiabilidad; si la incertidumbre supera 0,2784 o la fiabilidad es nula, el sistema emite ABSTAIN.

No se detallan en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset. La model card sí afirma que se puede reentrenar la última capa ("refit the last layer") de ambas redes y que, en una comprobación sobre datos públicos, esta adaptación separó repeticiones correctas de incorrectas con un AUC de 0,73 a 0,74 en personas excluidas del entrenamiento. El repositorio incluye un flujo de entrenamiento en navegador (pestaña Train del Playground) que reajusta la última capa sobre clips propios sin subir datos. Para los ángulos 3D, un modelo de pose separado estima ángulos articulares que se muestran en rojo para los ángulos de hombro y codo derechos en la animación de ejemplo.

## Capacidades

- Clasificación de vídeo de ejercicios de hombro en rehabilitación, con salidas PASS / NEAR / FAIL / ABSTAIN.
- Estimación de pose 2D (entrada) y estimación opcional de ángulos articulares 3D para visualización.
- Fusión dinámica de dos clasificadores con regla de abstención selectiva (selective prediction) basada en umbral de incertidumbre (0,2784).
- Reconocimiento de acciones basado en esqueleto (skeleton-based action recognition) mediante ST-GCN++.
- Integración en navegador mediante ONNX (inference.js) y en Python mediante fusion_bundle.py / finetune.py.
- Reentrenamiento de la última capa sobre datos propios (en navegador o con finetune.py).
- Soporte de datos de ejemplo (16 poses sintéticas del ejercicio de stick raise en example-poses.json).
- No se declaran capacidades de tool calling, agentes, generación de texto, matemáticas ni multilingüismo más allá del inglés (en).

## Casos de uso

- Seguimiento domiciliario de ejercicios de hombro: el paciente graba con el móvil una serie (p. ej., péndulo de Codman o stick raise) y el modelo clasifica cada ventana de 16 poses en PASS/NEAR/FAIL, absteniéndose cuando la incertidumbre es alta; es adecuado porque incluye una salida ABSTAIN explícita en lugar de forzar una respuesta.
- Segunda opinión en fisioterapia: el clínico utiliza la salida del modelo como verificación automática de la calidad de la repetición, contrastándola con su valoración manual; el flujo de fusion_bundle.py permite ejecutarlo en local sin subir datos.
- Investigación en reconocimiento de acciones basado en esqueleto: se aprovecha la combinación de dos codificadores (H36M-17 y COCO-17) como baseline reproducible con AUC reportado (0,73–0,74 en datos públicos) para comparar métodos de fusión.
- Adaptación a nuevos ejercicios de brazo: mediante el reentrenamiento de la última capa en el navegador o con finetune.py, se ajusta el modelo a otro ejercicio con clips propios y se valida sobre personas excluidas del entrenamiento.
- Evaluación de selective prediction en biomédica: el umbral 0,2784 y la métrica de cobertura permiten estudiar el compromiso entre cobertura y precisión (a 100 % de cobertura se reportan las cifras de la sección de benchmarks).
- Integración web sin servidor GPU: las exportaciones ONNX (motionbert.onnx y stgcn.onnx) se ejecutan en navegador con inference.js, útil para aplicaciones de tele rehabilitación con privacidad de datos (procesamiento local).
- Generación de visualizaciones biomecánicas: el cabezal 3D opcional y el esqueleto animado permiten mostrar ángulos de hombro y codo junto al vídeo de referencia, útil para material formativo de fisioterapia.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el model-index: cohorte de rehabilitación de hombro con 4 participantes, 8 vídeos y 631 ventanas, semilla 0, validación leave-one-participant-out (LOPO), fusión dinámica al 100 % de cobertura.

| Metrica | Valor |
|---|---|
| Balanced accuracy medio entre pliegues (%) | 61,83 |
| Balanced accuracy agrupada (%) | 57,19 |
| Accuracy agrupada (%) | 79,87 |
| Macro-F1 agrupado | 0,5717 |

Adicionalmente, la model card cita un AUC de 0,73 a 0,74 en una comprobación sobre datos públicos para separar repeticiones correctas e incorrectas en personas no vistas en entrenamiento. No se declaran cifras de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, por no ser un modelo de texto.

## Requisitos de hardware

- El repositorio pesa 0,1 GB; el modelo base MotionBERT-Lite más ST-GCN++ es ligero y no se declara VRAM concreta en la información disponible.
- Ejecución en CPU viable para inferencia por ventanas de 16 poses; GPU consumer (p. ej., RTX serie 30/40) ampliamente suficiente, aunque no se proporcionan cifras de VRAM medidas.
- Opciones de despliegue: Python con fusion_bundle.py y PyTorch; ONNX Runtime en navegador (inference.js del Playground); no se mencionan vLLM, llama.cpp ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.
- Requiere descargar además los checkpoints originales MB_lite.bin (walterzhu/MotionBERT) y stgcnpp_ntu60_hrnet_j.pth (OpenMMLab/PYSKL), que el adaptador combinado necesita.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Estado |
|---|---|---|---|---|
| RehabMotion Fusion 3D (este) | Fusión MotionBERT-Lite + ST-GCN++ | Ventanas de 16 poses, 2 vistas/H36M-17 + COCO-17 | research-only (mixed) | Disponible en HF, 85 descargas |
| walterzhu/MotionBERT | Transformer (DSTformer) de pose 3D | Secuencias de poses 2D | No disponible en la información | Base del adaptador |
| ST-GCN++ (PYSKL, NTU60 HRNet) | GCN espacio-temporal | Secuencias de pose COCO-17 | No disponible en la información | Checkpoint público de OpenMMLab |

Los modelos comparables en la misma categoría (MotionBERT y ST-GCN++) ya están integrados en esta ficha como componentes; no se dispone de datos de rendimiento comparados del autor para otros modelos de rehabilitación de hombro.

## Limitaciones y advertencias

- Validación muy limitada: 4 participantes, 8 vídeos y 631 ventanas con LOPO; la balanced accuracy agrupada es 57,19 % y el macro-F1 0,5717, lo que indica rendimiento moderado y riesgo de sobreajuste a la cohorte.
- Etiquetado como research-only en los tags; la licencia es "other / mixed-see-model-card", por lo que el uso comercial requiere revisar la model card y las licencias de los componentes base (MotionBERT y PYSKL/ST-GCN++).
- El modelo solo trabaja con poses 2D de una vista; la estimación de ángulos 3D proviene de un modelo de pose separado y los ángulos mostrados en la demo proceden de posiciones articulares simuladas.
- Funciona para ejercicios concretos (péndulo de Codman y stick raise); para nuevos ejercicios hay que reajustar la última capa.
- Idiomas: solo inglés en los metadatos; no hay generación de texto ni capacidades conversacionales.
- Riesgo de abstención frecuente: en el ejemplo incluido, la salida esperada es ABSTAIN, ya que la regla fusión retiene predicciones con incertidumbre > 0,2784 o fiabilidad nula.
- Los datos del model-index están marcados como "verified": false; conviene replicar la evaluación antes de uso clínico o en producción.
- No se declaran sesgos demográficos ni evaluaciones fuera de la cohorte reducida.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/quynhphuong1209/3D-Deep-Learning-Computer-Vision)
- [Modelo base MotionBERT](https://huggingface.co/walterzhu/MotionBERT)
- [Checkpoint MB_lite.bin](https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin)
- [Checkpoint ST-GCN++ (PYSKL/OpenMMLab)](https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth)
- [Repositorio PYSKL y configuraciones ST-GCN++](https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md)
- [Playground (demo y entrenamiento en navegador)](https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground)
- [Pestaña de entrenamiento del Playground](https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train)
- [Guía técnica (GUIDE.md)](GUIDE.md)
- [Weights (model.safetensors)](https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors)
- [MotionBERT ONNX](https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx)
- [ST-GCN++ ONNX](https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx)
- [Preprocesado y fusión (inference.js)](https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js)
- [Animación de ejemplo (motion.gif)](https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/motion.gif)
- [Diagrama de esqueleto (skeleton.png)](https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/skeleton.png)
- [CLI de Hugging Face](https://huggingface.co/docs/huggingface_hub/guides/cli)
