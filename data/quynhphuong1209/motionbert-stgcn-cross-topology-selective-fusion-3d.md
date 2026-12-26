# quynhphuong1209/motionbert-stgcn-cross-topology-selective-fusion-3d

## Resumen

RehabMotion Fusion 3D es un sistema de análisis de movimiento diseñado para rehabilitación de hombro. Combina dos redes preentrenadas de estimación de movimiento (MotionBERT-Lite, que opera sobre esqueletos H36M-17, y ST-GCN++ de PYSKL, que opera sobre COCO-17) para clasificar ejercicios de fisioterapia a partir de vídeo de móvil. El autor es quynhphuong1209 y el modelo base es walterzhu/MotionBERT, sobre el que se añade un adaptador de fusión.

El sistema resuelve un problema concreto: dar una "segunda opinión" automatizada sobre si un ejercicio de hombro se ejecuta correctamente, con capacidad de abstenerse (`ABSTAIN`) cuando las dos redes discrepan o la incertidumbre supera 0,2784. Está orientado a investigación y a ejercicios específicos como el péndulo de Codman y el ejercicio del palo, con posibilidad de reentrenar la última capa para otros ejercicios.

Es relevante ahora porque permite entrenar y probar el modelo íntegramente en el navegador (Playground con ONNX), sin subir datos clínicos, y porque cuantifica explícitamente su error frente a captura de movimiento. El repositorio ocupa 0,1 GB y el pipeline declarado es `video-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión selectiva de dos redes: MotionBERT-Lite (DSTformer, H36M-17) y ST-GCN++ (PYSKL, COCO-17); clasificadores sobre ventanas de 16 poses |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de 16 poses 2D) |
| Tipos de cuantizacion | no disponible (exportación a ONNX para navegador; no se documentan cuantizaciones) |
| Idiomas soportados | en |
| Licencia | other (mixed-see-model-card; etiqueta research-only) |
| Formato de pesos | safetensors (adaptador combinado) y ONNX (motionbert.onnx, stgcn.onnx); requiere además MB_lite.bin y stgcnpp_ntu60_hrnet_j.pth |

## Arquitectura y entrenamiento

El modelo no es un LLM, sino un sistema de clasificación de vídeo skeleton-based. La rama MotionBERT-Lite (DSTformer) procesa poses 2D en formato H36M-17 y la rama ST-GCN++ (PYSKL) procesa poses en formato COCO-17; cada una trabaja sobre ventanas de 16 poses. Una regla de fusión selectiva combina ambas salidas y emite una de cuatro etiquetas: `FAIL`, `NEAR`, `PASS` o `ABSTAIN` (cuando la incertidumbre supera 0,2784 o la fiabilidad es cero). Un cabezal opcional de pose 3D estima ángulos articulares para el visor.

Los clasificadores se entrenaron y validaron sobre una cohorte propia de rehabilitación de hombro (4 participantes, 8 vídeos, 631 ventanas, semilla 0, validación LOPO). Se permite reajustar la última capa de ambas redes con datos propios (en el Playground o con `finetune.py`); en una comprobación con datos públicos, ese reajuste separó repeticiones correctas de incorrectas con AUC de 0,73 a 0,74 en sujetos no vistos en entrenamiento.

## Capacidades

- Clasificación de ejercicios de rehabilitación de hombro a partir de vídeo de móvil (péndulo de Codman y ejercicio del palo de forma nativa).
- Fusión selectiva con abstención explícita (`ABSTAIN`) ante desacuerdo o baja fiabilidad.
- Estimación de pose 2D en dos layouts (H36M-17 y COCO-17) y estimación opcional de ángulos articulares 3D.
- Reentrenamiento de la última capa en el navegador (Playground) sin subir datos, con exportación de `model.safetensors` o `.npz`.
- Exportación ONNX para integración en navegador (`motionbert.onnx`, `stgcn.onnx`).
- No dispone de generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidad multilingüe.

## Casos de uso

- Rehabilitación domiciliaria supervisada: el paciente graba el ejercicio con el móvil y el modelo devuelve `PASS`, `NEAR`, `FAIL` o `ABSTAIN`, permitiendo detectar ejecuciones incorrectas sin supervisión presencial.
- Fisioterapia asíncrona: clínicas que reciben vídeos de pacientes entre sesiones pueden priorizar automáticamente los casos con `FAIL` o `ABSTAIN` gracias a la clasificación por ventanas de 16 poses.
- Teleconsulta con segunda opinión: el profesional revisa la etiqueta del modelo junto con el esqueleto y los ángulos articulares 3D estimados antes de valorar la sesión.
- Adaptación a nuevos ejercicios: reajustando la última capa con vídeos etiquetados y validando por LOPO, un equipo clínico puede extender el sistema a otros movimientos de brazo sin entrenar desde cero.
- Investigación en biomecánica: el AUC de 0,73–0,74 en sujetos no vistos sirve como referencia para estudios controlados de separación de repeticiones correctas e incorrectas.
- Integración web sin transferencia de datos sensibles: la versión ONNX y la pestaña de entrenamiento del Playground permiten procesar y ajustar localmente en el navegador, útil en entornos con requisitos de privacidad clínica.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la cohorte Shoulder Rehab Cohort (4 participantes, 8 vídeos, 631 ventanas, semilla 0, LOPO), con fusión dinámica al 100 % de cobertura:

| Metrica | Valor |
|---|---|
| Exactitud balanceada media por pliegue | 61,83 % |
| Exactitud balanceada agrupada | 57,19 % |
| Exactitud agrupada | 79,87 % |
| F1 macro agrupado | 0,5717 |

Comprobación adicional en datos públicos (no incluida en el model-index): AUC de 0,73 a 0,74 para separar repeticiones correctas de incorrectas en sujetos no vistos tras reajustar la última capa.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB y la cuantización no se documenta.
- GPU recomendadas: no disponible; el sistema está pensado también para ejecutarse en navegador mediante ONNX.
- GPU de consumo: previsiblemente viable por el tamaño del repositorio y la ejecución ONNX, aunque no se especifican modelos concretos.
- Opciones de despliegue: Python con PyTorch (`fusion_bundle.py`, `finetune.py`), ONNX en navegador y Hugging Face Spaces (RehabMotion Playground).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D | Fusión MotionBERT-Lite + ST-GCN++ | no disponible | Ventanas de 16 poses | other (research-only) | Hugging Face |
| MotionBERT (walterzhu) | DSTformer pose/motion | no disponible | no disponible | no disponible | Hugging Face |
| ST-GCN++ (PYSKL, NTU60) | GCN esquelético | no disponible | Ventanas de poses | no disponible | OpenMMLab / GitHub |
| no disponible | - | - | - | - | - |

## Limitaciones y advertencias

- Entrenado y evaluado con una cohorte muy pequeña (4 participantes, 8 vídeos, 631 ventanas): la generalización a otros pacientes y condiciones no está demostrada.
- La validación LOPO arroja exactitud balanceada de 61,83 % y F1 macro de 0,5717, lo que indica rendimiento moderado y posible sesgo hacia clases mayoritarias (la exactitud agrupada es 79,87 %).
- El modelo puede y debe abstenerse (`ABSTAIN`); en el ejemplo incluido produce `ABSTAIN` por defecto cuando la incertidumbre supera 0,2784.
- Solo admite inglés y está orientado a dos ejercicios concretos; para otros requiere reajuste de la última capa.
- Licencia `other` (mixed-see-model-card) con etiqueta `research-only`: no está autorizado de forma clara para uso comercial ni clínico en producción.
- Requiere descargar por separado los pesos originales (`MB_lite.bin`, `stgcnpp_ntu60_hrnet_j.pth`), cuyas licencias propias deben respetarse.
- Al procesar vídeo de pacientes, deben considerarse las obligaciones de privacidad y protección de datos sanitarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/motionbert-stgcn-cross-topology-selective-fusion-3d
- Repositorio RehabMotion-Fusion-3D: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D
- Demo (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Entrenamiento en navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Pesos safetensors: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MB_lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- PYSKL ST-GCN++ (GitHub): https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- ONNX MotionBERT: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- ONNX ST-GCN++: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesado y fusión: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
