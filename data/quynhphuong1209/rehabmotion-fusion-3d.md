# quynhphuong1209/RehabMotion-Fusion-3D

## Resumen

RehabMotion Fusion 3D es un adaptador de visión por computador desarrollado por quynhphuong1209 que analiza el movimiento del hombro en vídeos de rehabilitación grabados con un teléfono móvil. El modelo combina dos redes preentrenadas de análisis de movimiento —MotionBERT-Lite (sobre esqueleto H36M-17) y ST-GCN++ (sobre COCO-17)— y aplica una regla de fusión selectiva que devuelve `ABSTAIN` cuando ambas ramas discrepan, además de las etiquetas `FAIL`, `NEAR` y `PASS`. Cada ventana de análisis cubre 16 poses.

El modelo se apoya en el checkpoint base `walterzhu/MotionBERT` y se distribuye como un adaptador combinado en `model.safetensors` (267 tensores, 17.398.516 bytes). Está orientado a investigación (etiqueta `research-only`) y su caso de uso principal son dos ejercicios concretos: el péndulo de Codman y el ejercicio del palo. La relevancia actual radica en que permite obtener una "segunda opinión" automática sobre la ejecución de ejercicios de fisioterapia usando únicamente un vídeo de móvil, con estimación opcional de ángulos articulares 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de MotionBERT-Lite (DSTformer) + ST-GCN++ (PYSKL), con cabeza opcional de pose 3D |
| Parametros totales | 4.335.017 parámetros entrenables en los adaptadores (3.302.917 en MotionBERT-Lite + 1.032.100 en ST-GCN++) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como LLM; ventana de 16 poses por muestra |
| Tipos de cuantizacion | No disponible (se ofrecen exportaciones ONNX para navegador) |
| Idiomas soportados | Inglés (en) |
| Licencia | Otra: `mixed-see-model-card` (etiquetada como `research-only`) |
| Formato de pesos | safetensors (adaptador combinado) + checkpoints base `.bin` y `.pth` |

## Arquitectura y entrenamiento

El modelo es un adaptador de fusión sobre dos redes de reconocimiento de acciones basadas en esqueleto. La rama MotionBERT-Lite procesa poses 2D en formato H36M-17 con ventanas de 16 poses; la rama ST-GCN++ (configuración `stgcnpp_ntu60_xsub_hrnet/j`) procesa poses 2D en formato COCO-17. Ambas ramas se combinan mediante una regla de fusión selectiva que retiene la predicción cuando la incertidumbre no supera 0,2784 y la fiabilidad es distinta de cero; en caso contrario emite `ABSTAIN`. El adaptador combinado contiene 267 tensores (56 de MotionBERT-Lite y 211 de ST-GCN++, con 6.942 valores de buffer en esta última).

El entrenamiento se evaluó con un protocolo LOPO (leave-one-participant-out) sobre una cohorte de rehabilitación de hombro con 4 participantes, 8 vídeos y 631 ventanas (semilla 0). No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento ni sobre el uso de RLHF/DPO (no aplica a este tipo de modelo). Como innovación destacable, el modelo incorpora una cabeza opcional de pose 3D que estima ángulos articulares para el visor, y exportaciones ONNX de ambas ramas para integración en navegador.

## Capacidades

- Clasificación de vídeo de ejercicios de rehabilitación de hombro con etiquetas `PASS`, `NEAR`, `FAIL` y `ABSTAIN`.
- Fusión selectiva de dos ramas de reconocimiento de acciones basadas en esqueleto (H36M-17 y COCO-17).
- Estimación opcional de ángulos articulares 3D (hombro y codo) mediante una cabeza de pose separada.
- Análisis de movimiento a partir de vídeo grabado con teléfono móvil en una sola vista.
- Reentrenamiento de la última capa para adaptarse a otros ejercicios de brazo (verificado con AUC de 0,73 a 0,74 en datos públicos con personas fuera del entrenamiento).
- Exportación a ONNX para inferencia en navegador.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (solo inglés).

## Casos de uso

- Rehabilitación de hombro supervisada: el modelo clasifica cada ventana de 16 poses del ejercicio del péndulo de Codman o del palo y devuelve `PASS`/`NEAR`/`FAIL`, permitiendo al fisioterapeuta revisar la ejecución sin estar presente.
- Segunda opinión automática en consulta: la regla de fusión selectiva emite `ABSTAIN` cuando las dos ramas discrepan, lo que evita falsos positivos y señala los segmentos que requieren revisión humana.
- Adaptación a nuevos ejercicios: reentrenando la última capa con datos propios se puede reutilizar el modelo para otros movimientos de brazo; el autor reporta AUC de 0,73 a 0,74 en personas no vistas durante el entrenamiento.
- Integración en aplicaciones web de fisioterapia: las exportaciones ONNX de MotionBERT y ST-GCN++ permiten ejecutar la inferencia en el navegador sin servidor, como demuestra el espacio RehabMotion Playground.
- Análisis biomecánico con ángulos 3D: la cabeza opcional de pose 3D estima ángulos de hombro y codo para visualizar la ejecución en una figura 3D rotatoria.
- Investigación en reconocimiento de acciones basadas en esqueleto: el adaptador sirve como punto de partida para experimentos con fusión selectiva y protocolos LOPO en cohorts pequeñas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la cohorte Shoulder Rehab Cohort (4 participantes, 8 vídeos, 631 ventanas, semilla 0, LOPO), con fusión dinámica al 100 % de cobertura:

| Metrica | Valor |
|---|---|
| Balanced accuracy media por fold (%) | 61,83 |
| Balanced accuracy agrupada (%) | 57,19 |
| Accuracy agrupada (%) | 79,87 |
| Macro-F1 agrupado | 0,5717 |

Adicionalmente, el autor reporta un AUC de 0,73 a 0,74 para separar repeticiones correctas de incorrectas en datos públicos con personas fuera del entrenamiento, tras reentrenar la última capa. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,1 GB y los adaptadores suman 4,3 M de parámetros entrenables, pero no se especifica el tamaño total de los checkpoints base.
- GPU recomendadas: no disponible. El modelo está pensado para ejecutarse también en CPU o navegador mediante ONNX.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño reducido del adaptador, aunque no se confirma en la documentación.
- Opciones de despliegue: script Python propio (`fusion_bundle.load_bundle`), exportaciones ONNX para navegador (MotionBERT ONNX y ST-GCN++ ONNX), y el espacio Hugging Face RehabMotion Playground.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| RehabMotion Fusion 3D | 4,3 M entrenables (adaptadores) | 16 poses por ventana | `mixed-see-model-card` (research-only) | Hugging Face, 47 descargas |
| MotionBERT (base) | No disponible | No disponible | No disponible | Hugging Face (`walterzhu/MotionBERT`) |
| ST-GCN++ (PYSKL) | No disponible | No disponible | No disponible | OpenMMLab / PYSKL |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: etiquetada como `research-only` y `mixed-see-model-card`; el uso comercial requiere revisar la model card y las licencias de los checkpoints base.
- Cohorte de evaluación muy pequeña: 4 participantes, 8 vídeos y 631 ventanas; los resultados tienen alta varianza y no son generalizables sin validación adicional.
- Métricas moderadas: balanced accuracy agrupada del 57,19 % y macro-F1 de 0,5717, lo que indica dificultad para separar clases minoritarias.
- Dependencia de dos checkpoints base externos (MotionBERT-Lite y ST-GCN++ de PYSKL) que deben descargarse por separado.
- Análisis limitado a una sola vista 2D y a dos ejercicios concretos (péndulo de Codman y ejercicio del palo); otros ejercicios requieren reentrenamiento.
- Idioma único (inglés) y sin capacidades de texto, razonamiento o tool calling.
- Riesgo de falsos negativos/positivos en la clasificación de ejecución; la etiqueta `ABSTAIN` mitiga la incertidumbre pero no la elimina.
- No se han publicado datos de sesgos, latencia ni requisitos de hardware detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D
- Demo interactiva (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Pesos combinados: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Checkpoint base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint base MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint base ST-GCN++: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Repositorio PYSKL: https://github.com/kennymckormick/pyskl
- Configuración ST-GCN++ en PYSKL: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- MotionBERT ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- ST-GCN++ ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesamiento y fusión (JS): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
- Guía técnica: GUIDE.md (en el repositorio del modelo)
- GIF de demostración: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/skeleton.png
