# quynhphuong1209/pose-motionbert-stgcn

## Resumen

RehabMotion Fusion 3D es un sistema de analisis de movimiento de hombro para rehabilitacion que combina dos redes preentrenadas: MotionBERT-Lite (estimacion de pose 3D, basada en DSTFormer) y ST-GCN++ (reconocimiento de acciones basado en esqueletos, de PYSKL). El modelo, publicado por el usuario quynhphuong1209, toma poses 2D extraidas de un video grabado con un telefono y produce una segunda opinion sobre la ejecucion del movimiento, con cuatro posibles salidas: `PASS`, `NEAR`, `FAIL` y `ABSTAIN`.

La caracteristica diferencial es la selectividad: cuando las dos redes discrepan o la incertidumbre supera el umbral 0.2784, el sistema se abstiene en lugar de emitir una prediccion poco fiable. El modelo se distribuye como adaptador sobre `walterzhu/MotionBERT` y esta orientado a investigacion en fisioterapia, con licencia mixta y etiqueta `research-only`. El repo ocupa 0.1 GB y los pesos se publican en `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble de dos redes: MotionBERT-Lite (DSTFormer, transformer para pose 3D) y ST-GCN++ (grafo espacio-temporal para esqueletos, PYSKL) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de 16 poses por muestra |
| Tipos de cuantizacion | No disponible (se distribuyen checkpoints PyTorch y adaptadores ONNX para navegador) |
| Idiomas soportados | Ingles (etiqueta de idioma `en`) |
| Licencia | Mixta, consultar model card (`other` / `mixed-see-model-card`); etiqueta `research-only` |
| Formato de pesos | `safetensors` (adaptador combinado), checkpoints PyTorch (`MB_lite.bin`, `stgcnpp_ntu60_hrnet_j.pth`) y ONNX para navegador |

## Arquitectura y entrenamiento

El sistema fusiona dos clasificadores que operan sobre poses 2D de una sola vista. MotionBERT-Lite procesa esqueletos con layout H36M-17 y ST-GCN++ procesa esqueletos con layout COCO-17; cada ventana cubre 16 poses. Un cabezal opcional de pose 3D estima angulos articulares para el visor 3D. La regla de fusion aplica prediccion selectiva: cuando la incertidumbre supera 0.2784 o la fiabilidad es cero, la salida es `ABSTAIN`.

No se dispone de informacion detallada sobre los datos de entrenamiento del adaptador (numero de tokens o clips, composicion del dataset o si hubo RLHF o DPO). La model card indica que el modelo es un adaptador sobre `walterzhu/MotionBERT` y que se puede reentrenar la ultima capa de ambas redes en el navegador con clips propios, comparando el resultado con los pesos publicados en personas excluidas del entrenamiento.

## Capacidades

- Clasificacion de video orientada a ejercicios de rehabilitacion de hombro (video-classification).
- Estimacion de pose 2D a partir de video de telefono, con dos layouts de esqueleto (H36M-17 y COCO-17).
- Estimacion opcional de angulos articulares 3D mediante un cabezal separado para el visor.
- Prediccion selectiva con abstenccion (`ABSTAIN`) cuando la incertidumbre es alta o las redes discrepan.
- Ajuste fino de la ultima capa de ambas redes con datos propios, con evaluacion en sujetos excluidos.
- Exportacion a ONNX para integracion en navegador.
- Salidas disponibles: `PASS`, `NEAR`, `FAIL`, `ABSTAIN`.
- No dispone de capacidades de generacion de texto, codigo, matematicas, tool calling ni agentes.

## Casos de uso

- Seguimiento remoto de ejercicios de hombro en fisioterapia: el paciente graba el movimiento con el telefono y el sistema clasifica la ejecucion como `PASS`, `NEAR` o `FAIL`, con abstenccion cuando la confianza es insuficiente, lo que permite filtrar revisiones manuales.
- Evaluacion de adherencia en programas de rehabilitacion: el sistema procesa ventanas de 16 poses de videos de sesiones para cuantificar cuantas repeticiones cumplen el criterio de referencia, usando la selectividad para evitar falsos positivos.
- Triaje de videos para revision profesional: las salidas `ABSTAIN` y `FAIL` se enrutan a un fisioterapeuta mientras las `PASS` se aceptan automaticamente, reduciendo la carga de revision.
- Demo interactiva en navegador: con los exportes ONNX de MotionBERT y ST-GCN++, la inferencia y la fusion se ejecutan en el cliente sin subir videos, util para prototipos y pruebas con pacientes.
- Adaptacion a nuevos ejercicios de brazo: reentrenando la ultima capa de ambas redes con clips propios, el modelo puede separar repeticiones correctas e incorrectas en sujetos excluidos del entrenamiento (AUC reportada de 0.73 a 0.74 en datos publicos).
- Investigacion en biomecanica: el cabezal 3D separado permite estimar angulos de hombro y codo para analisis comparativos frente a captura de movimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el cohorte Shoulder Rehab Cohort: 4 participantes, 8 videos, 631 ventanas, seed 0, validacion LOPO (leave-one-participant-out).

| Metrica | Valor |
|---|---|
| Balanced accuracy media por fold (%) | 61.83 |
| Balanced accuracy agrupada (%) | 57.19 |
| Accuracy agrupada (%) | 79.87 |
| Macro-F1 agrupado | 0.5717 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 0.1 GB y requiere descargar dos checkpoints base (MotionBERT-Lite y ST-GCN++), por lo que la huella de memoria es pequena.
- GPU recomendadas: no especificadas por el autor; al tratarse de dos redes pequenas de vision, cualquier GPU consumer moderna es suficiente, aunque no hay datos oficiales de rendimiento.
- Compatibilidad con GPU consumer: previsiblemente si, incluida cualquier RTX reciente, si bien no se publican mediciones de VRAM.
- Opciones de despliegue: PyTorch (`fusion_bundle.py`, `finetune.py`), exportes ONNX para navegador (integrar en Spaces o web con `inference.js`), y el Playground de Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/ventana | Benchmarks propios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D | Ensamble MotionBERT-Lite + ST-GCN++ con prediccion selectiva | 16 poses por ventana | Balanced accuracy 57.19-61.83 %, accuracy 79.87 %, macro-F1 0.5717 (LOPO, cohorte propio) | Mixta, research-only | Hugging Face, ONNX, demo |
| MotionBERT (walterzhu) | Estimador de pose 3D basado en DSTFormer | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| ST-GCN++ (PYSKL) | Reconocimiento de acciones basado en esqueleto | No disponible | No disponible en esta ficha | No disponible | OpenMMLab / PYSKL |

## Limitaciones y advertencias

- Resultados de benchmarks no verificados y obtenidos en un cohorte muy pequeno (4 participantes, 8 videos), por lo que la generalizacion es limitada.
- Las metricas de balanced accuracy y macro-F1 son moderadas (57 a 62 % y 0.57), lo que indica errores relevantes en clases desbalanceadas.
- La salida por defecto puede ser `ABSTAIN` con frecuencia; el ejemplo incluido en la model card produce abstenccion, lo que reduce la cobertura util si no se ajusta el umbral.
- Entrenado y evaluado solo en ingles y en ejercicios concretos (Codman pendulum y stick raise); otros ejercicios requieren reentrenamiento de la ultima capa.
- Licencia mixta con etiqueta `research-only`: revisar la model card antes de cualquier uso comercial o clinico.
- El modelo es un adaptador sobre MotionBERT y requiere descargar los checkpoints originales de MotionBERT-Lite y ST-GCN++ por separado; el archivo `safetensors` combinado no es autosuficiente.
- No debe usarse como dispositivo medico ni para diagnosticos; la abstenccion y la revision humana son necesarias.
- Estimacion de angulos articulares 3D con error medido frente a captura de movimiento; consultar la tabla del guide para detalles, no incluida en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/pose-motionbert-stgcn
- Repo relacionado (RehabMotion-Fusion-3D): https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Demo en Spaces: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Instructivo de entrenamiento: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- MotionBERT ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- ST-GCN++ ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesado y fusion: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
- Checkpoint base MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint base ST-GCN++: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Config ST-GCN++ de PYSKL: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
