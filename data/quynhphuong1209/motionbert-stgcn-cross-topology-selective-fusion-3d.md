# quynhphuong1209/motionbert-stgcn-cross-topology-selective-fusion-3d

## Resumen

MotionBERT-Lite + ST-GCN++ Cross-Topology Selective Fusion (3D) es un sistema de clasificación de vídeo para evaluar la calidad de ejercicios de rehabilitación de hombro. Lo desarrolla el usuario quynhphuong1209 en el marco de un proyecto de investigación asociado a la Trường Đại học Y tế Công cộng (HUPH, Vietnam) y combina dos adaptadores de distinta topología sobre modelos preentrenados: MotionBERT-Lite (DSTformer, representaciones 3D sobre esqueleto H36M-17) y ST-GCN++ (red de convolución de grafo sobre COCO-17, sin OpenMMLab).

El sistema no es un modelo generativo, sino un pipeline de visión por computador que recibe 16 poses 2D consecutivas de una persona y emite logits para tres clases (`FAIL`, `NEAR`, `PASS`) sobre la ventana completa. Su aportación técnica es la fusión selectiva con abstención: combina la incertidumbre predictiva con la divergencia Jensen-Shannon entre topologías para emitir `ABSTAIN` (derivar al clínico) en ventanas ambiguas u ocluidas, elevando la precisión del 80,19 % a cobertura completa hasta el 87,64 % con cobertura del 75 %.

Es relevante como ejemplo reproducible de un sistema clínico de bajo coste (procesa vídeo de móvil, funciona en CPU) con gestión explícita de la incertidumbre y trazabilidad de checkpoints mediante SHA-256. Los propios autores advierten de que las métricas son moderadas, las etiquetas son proxies basados en reglas y la cohorte es de solo cuatro pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de dos backbones: DSTformer (transformer espacial/temporal de doble flujo) + ST-GCN++ (grafo convolucional) con fusión selectiva |
| Parametros totales | No disponible (adaptadores: 3.302.917 en MotionBERT-Lite y 1.032.100 en ST-GCN++; checkpoints base no redistribuidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada fija de 16 poses 2D consecutivas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (documentación); el modelo no procesa texto |
| Licencia | Mixta: Apache-2.0 para la carpeta `motionbert_lite/`, research-only (sin uso comercial) para `stgcnpp/` |
| Formato de pesos | safetensors (solo adaptadores; los checkpoints base se descargan aparte con verificación SHA-256) |

## Arquitectura y entrenamiento

El sistema empareja dos topologías complementarias de esqueleto. MotionBERT-Lite es un DSTformer (transformer de doble flujo espacial y temporal) preentrenado para estimación de pose humana 3D, que consume 17 articulaciones H36M con `(x, y, confidence)`. ST-GCN++ es una red de convolución de grafo pura en PyTorch (PYSKL) preentrenada en NTU RGB+D 60, que consume 17 articulaciones COCO con `(x, y, score)`. Durante el ajuste fino se actualizaron la última capa del DSTformer, la normalización final, el pre-logits y la cabeza de tres clases en el primer adaptador (3.302.917 parámetros, 13 MB), y los tres últimos bloques de grafo más la cabeza en el segundo (1.032.100 parámetros, 4 MB).

La fusión se realiza mediante un mecanismo de gating por fiabilidad cinemática (`fusion.py`) que pondera dinámicamente cada backbone por ventana según la estabilidad temporal de la longitud del hueso del antebrazo y la visibilidad del brazo, sin parámetros entrenados adicionales. La abstención selectiva combina la incertidumbre predictiva con la divergencia Jensen-Shannon entre las predicciones de ambas topologías para emitir `ABSTAIN` en ventanas ambiguas u ocluidas. El pipeline completo parte de vídeo de móvil con 33 landmarks (MediaPipe 0.10.14 y OpenCV 4.11) y los adaptadores se pueden reentrenar con el script `finetune.py`. Los autores no detallan el número de tokens, la composición del dataset de entrenamiento ni si se empleó RLHF o DPO (no aplica a una tarea de clasificación).

## Capacidades

- Clasificación de calidad de ejercicio de rehabilitación de hombro en tres clases (`FAIL`, `NEAR`, `PASS`) a nivel de ventana de 16 poses.
- Estimación de pose 2D de 33 landmarks a partir de vídeo de móvil como etapa previa del pipeline.
- Representaciones 3D de pose humana mediante el backbone DSTformer preentrenado.
- Reconocimiento de acciones basado en esqueleto mediante el backbone ST-GCN++.
- Fusión multi-topología con gating por fiabilidad cinemática (estabilidad de hueso y visibilidad).
- Abstención selectiva con cobertura configurable (100 %, 80 %, 75 %) para derivar casos ambiguos al clínico.
- Verificación de integridad de checkpoints base mediante SHA-256.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de vídeo, no un modelo de lenguaje.

## Casos de uso

- Monitorización de rehabilitación de hombro en casa: el sistema procesa vídeo de móvil con el pipeline de 33 landmarks y clasifica cada ventana de 16 poses como `FAIL`, `NEAR` o `PASS`, permitiendo al paciente recibir retroalimentación sin equipamiento especializado.
- Triaje clínico con abstención: al configurar la cobertura al 80 % o 75 %, el modelo emite `ABSTAIN` en ventanas ocluidas o ambiguas y deriva esos casos al fisioterapeuta, lo que eleva la precisión hasta el 86,67 % y el 87,64 % respectivamente.
- Investigación en reconocimiento de acciones por esqueleto: los dos adaptadores (DSTformer sobre H36M-17 y ST-GCN++ sobre COCO-17) sirven como base reproducible para experimentar con fusión de topologías y métodos de incertidumbre.
- Evaluación de técnicas de predicción selectiva y conformal: el repositorio implementa gating por fiabilidad y divergencia Jensen-Shannon entre topologías, útil como referencia para estudiar abstención en clasificación clínica.
- Prototipado de bajo coste en CPU: el pipeline funciona en CPU con Python 3.10, MediaPipe y OpenCV, lo que permite desplegarlo en portátiles o dispositivos sin GPU para validación preliminar.
- Auditoría y reproducibilidad de modelos clínicos: la carga verificada por SHA-256 de los checkpoints base y el uso exclusivo de safetensors facilitan la trazabilidad en entornos de investigación regulada.
- Reentrenamiento con datos propios: el script `finetune.py` permite ajustar ambos adaptadores a nuevas cohortes o ejercicios manteniendo la arquitectura de fusión.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Contexto |
|---|---|---|
| Balanced accuracy media LOPO (gated fusion) | 61,31 % | Media por paciente, leave-one-patient-out |
| Accuracy @ 100 % cobertura (gated fusion) | 80,19 % | Cobertura completa |
| Accuracy @ 80 % cobertura (selective fusion) | 86,67 % | Con abstención selectiva |
| Accuracy @ 75 % cobertura (selective fusion) | 87,64 % | Con abstención selectiva |
| Macro-F1 (gated fusion) | 0,6103 | Cobertura completa |
| Balanced accuracy MotionBERT-Lite (LOPO) | 61,4 ± 0,1 % | Adaptador individual |
| Balanced accuracy ST-GCN++ (LOPO) | 61,9 ± 1,0 % | Adaptador individual |

Dataset: HUPH Shoulder Rehab Cohort (4 pacientes, 8 vídeos brutos, 863 ventanas, LOPO). La fusión con gating supera a ambos backbones individuales en balanced accuracy media LOPO (61,3 % frente a 58,0 % y 60,8 % según la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los adaptadores ocupan 13 MB y 4 MB, y el pipeline está probado en CPU, por lo que la huella es reducida.
- GPU recomendadas: no se especifican; el pipeline funciona en CPU con Python 3.10, MediaPipe 0.10.14 y OpenCV 4.11.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna e incluso en CPU, dado que el autor indica que "CPU is enough".
- Opciones de despliegue: ejecución local mediante el repositorio (PyTorch, `pipeline.py`, `finetune.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MotionBERT-Lite + ST-GCN++ Selective Fusion (3D) | Adaptadores de 3,3 M y 1,0 M | Ventana de 16 poses 2D | Balanced accuracy LOPO 61,31 %; accuracy 80,19 % a cobertura completa | Mixta (Apache-2.0 + research-only) | Hugging Face, checkpoints base aparte |
| `canonical-upper-body-kinematic-lr-2d` (repo hermano del mismo autor) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| MotionBERT (walterzhu/MotionBERT) | No disponible | Estimación de pose 3D | No disponible | No disponible | Hugging Face |
| ST-GCN++ NTU-60 (OpenMMLab/PYSKL) | No disponible | Esqueleto COCO-17 | No disponible | No disponible | Checkpoint externo OpenMMLab |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con alternativas de la misma tarea (clasificación de calidad de rehabilitación).

## Limitaciones y advertencias

- Las métricas son moderadas (balanced accuracy LOPO de 61,31 %) y las etiquetas son proxies basados en reglas, no valoraciones independientes de clínicos.
- La cohorte es muy pequeña: 4 pacientes, 8 vídeos brutos y 863 ventanas, lo que limita la generalización.
- La carpeta `stgcnpp/` tiene licencia research-only: no se permite uso comercial de ese adaptador.
- Los checkpoints base (MotionBERT y ST-GCN++ NTU-60) no se redistribuyen en el repositorio y deben descargarse aparte; el cargador rechaza ejecutar si el SHA-256 no coincide con el registrado en `config.json`.
- El modelo solo procesa inglés en su documentación y no tiene capacidades de texto, tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en ventanas ocluidas o ambiguas, mitigado parcialmente por la abstención selectiva.
- El propio autor declara estado de investigación y recomienda revisar los modos de fallo reportados antes de cualquier uso clínico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/motionbert-stgcn-cross-topology-selective-fusion-3d
- Repositorio hermano 2D: https://huggingface.co/quynhphuong1209/canonical-upper-body-kinematic-lr-2d
- Plataforma web: https://rehab-ai-monitor.com
- GitHub del proyecto: https://github.com/quynhphuong1209/Rehabilitation-AI-Monitor
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint base MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint base ST-GCN++ NTU-60 (OpenMMLab): https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
