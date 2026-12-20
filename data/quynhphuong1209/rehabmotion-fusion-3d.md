# quynhphuong1209/RehabMotion-Fusion-3D

## Resumen

RehabMotion Fusion 3D es un adaptador de clasificacion de video para analisis de movimiento de hombro en rehabilitacion, desarrollado por el usuario quynhphuong1209 sobre el modelo base walterzhu/MotionBERT. Combina dos clasificadores ligeros (MotionBERT-Lite y ST-GCN++) que operan sobre poses 2D extraidas de video, con una regla de fusion dinamica que pondera ambos clasificadores segun la visibilidad del brazo y la estabilidad del antebrazo. El objetivo es evaluar ejercicios de rehabilitacion de hombro (etiquetas PASS, NEAR, FAIL y ABSTAIN) a partir de la grabacion de un movil.

El modelo no es un LLM ni un transformer de lenguaje: es un pipeline de vision por computador con 4.335.017 parametros entrenables repartidos en dos ramas (3.302.917 en MotionBERT-Lite y 1.032.100 en ST-GCN++), empaquetados en un unico archivo safetensors de 267 tensores. La fusion en si no tiene pesos entrenables; se basa en una regla determinista con umbral de incertidumbre de 0,2784 y una salida explicita de absteccion (ABSTAIN) cuando la confianza es insuficiente.

Su relevancia radica en el enfoque de prediccion selectiva aplicado a fisioterapia: en lugar de forzar una clasificacion cuando la calidad de la pose es mala, el sistema devuelve ABSTAIN. La evaluacion se ha realizado con validacion leave-one-participant-out (LOPO) sobre una cohorte muy pequena (4 participantes, 8 videos, 863 ventanas), lo que limita la generalizacion de los resultados. La licencia es de tipo mixto y orientada a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de dos ramas: MotionBERT-Lite (DSTformer, H36M-17) + ST-GCN++ (PYSKL, COCO-17) con fusion dinamica sin pesos |
| Parametros totales | 4.335.017 entrenables (3.302.917 MotionBERT-Lite + 1.032.100 ST-GCN++; 6.942 valores de buffer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de 16 poses (MotionBERT) interpolada a 64 pasos temporales COCO (ST-GCN++) |
| Tipos de cuantizacion | No disponible (pesos en F32; existen ONNX exportados para navegador) |
| Idiomas soportados | Ingles (etiquetas y documentacion) |
| Licencia | Other / mixed-see-model-card (uso orientado a investigacion) |
| Formato de pesos | safetensors (267 tensores, 17.398.516 bytes en disco), ONNX para integracion en navegador |

## Arquitectura y entrenamiento

El adaptador combina dos clasificadores de esqueleto que consumen poses 2D de una sola vista. MotionBERT-Lite, basado en DSTformer, opera sobre 16 poses en formato H36M-17; ST-GCN++ de PYSKL opera sobre COCO-17 e interpola la misma ventana a 64 pasos temporales. Cada rama produce una prediccion sobre el ejercicio de hombro y la regla de fusion las pondera en funcion de la visibilidad del brazo y la estabilidad del antebrazo. La salida puede ser PASS, NEAR, FAIL o ABSTAIN; esta ultima se emite cuando la incertidumbre supera 0,2784 o la fiabilidad es cero.

El archivo `model.safetensors` contiene unicamente los adaptadores de las dos ramas (267 tensores, 4.341.933 valores F32 y 26 contadores I64). Las redes base originales (checkpoint `MB_lite.bin` de MotionBERT y `stgcnpp_ntu60_hrnet_j.pth` de PYSKL) y el estimador de pose 3D XYZ no estan incluidos y deben descargarse por separado. El entrenamiento se evaluo con un protocolo LOPO sobre una cohorte de rehabilitacion de hombro (4 participantes, 8 videos, 863 ventanas, semilla 0); no se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si se empleo RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Clasificacion de video de ejercicios de rehabilitacion de hombro a partir de poses 2D de una sola camara.
- Prediccion selectiva con salida explicita ABSTAIN cuando la incertidumbre o la fiabilidad son bajas.
- Fusion dinamica de dos clasificadores heterogeneos (MotionBERT-Lite y ST-GCN++) ponderada por visibilidad del brazo y estabilidad del antebrazo.
- Procesamiento de ventanas de 16 poses (MotionBERT) y 64 pasos temporales (ST-GCN++).
- Integracion en navegador mediante modelos ONNX exportados (motionbert.onnx y stgcn.onnx) y logica de preprocesado/fusion en JavaScript.
- Estimacion opcional de angulos articulares 3D (hombro y codo) mediante un estimador de pose 3D separado, no incluido en el adaptador.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Evaluacion automatica de ejercicios de rehabilitacion de hombro en casa: el modelo clasifica cada ventana de video grabada con un movil en PASS, NEAR, FAIL o ABSTAIN, permitiendo al paciente recibir retroalimentacion sin supervision presencial.
- Triaje de calidad de grabacion en telemedicina: gracias a la salida ABSTAIN, el sistema descarta automaticamente videos con mala visibilidad del brazo o inestabilidad del antebrazo antes de enviarlos al fisioterapeuta.
- Integracion en aplicaciones web de fisioterapia: los ONNX exportados (motionbert.onnx, stgcn.onnx) y la logica de fusion en JavaScript permiten ejecutar la inferencia en el navegador sin enviar video a servidores.
- Monitorizacion longitudinal de adherencia: al procesar ventanas de 16 poses de forma continua, se puede registrar la evolucion del paciente a lo largo de sesiones y detectar ejercicios mal ejecutados.
- Apoyo a la investigacion en biomecanica: el pipeline permite comparar tecnicas de clasificacion de esqueleto (DSTformer frente a ST-GCN++) y estudiar el efecto de la fusion dinamica en prediccion selectiva.
- Prototipado de asistentes de correccion postural: combinando la clasificacion con el estimador de angulos 3D opcional (hombro y codo), se pueden generar avisos especificos sobre el rango de movimiento.
- Validacion de protocolos de rehabilitacion en ensayos pequenos: el modelo sirve como referencia automatizada para comparar la ejecucion del paciente con la del fisioterapeuta en cohortes reducidas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la tarea "Shoulder exercise reference agreement", dataset "Shoulder Rehab Cohort (4 participantes, 8 videos, 863 ventanas, semilla 0, LOPO)", con fusion dinamica al 100% de cobertura:

| Metrica | Valor |
|---|---|
| Balanced accuracy media por fold (%) | 61,75 |
| Balanced accuracy agrupada (pooled) (%) | 62,11 |
| Accuracy agrupada (pooled) (%) | 81,34 |
| Macro-F1 agrupado (pooled) | 0,6184 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 17,4 MB en F32 y las redes base (MotionBERT-Lite y ST-GCN++) son ligeras, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna; no se aportan cifras de VRAM exactas.
- Opciones de despliegue: PyTorch (loader `fusion_bundle.py`), ONNX Runtime en navegador (motionbert.onnx, stgcn.onnx), y el Space interactivo RehabMotion-Playground.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D | 4.335.017 entrenables (adaptador) | 16 poses (H36M-17) / 64 pasos (COCO-17) | Balanced accuracy 61,75% (LOPO, 4 participantes) | Other / research-only | Hugging Face, ONNX en navegador |
| MotionBERT (base) | No disponible en la informacion | No disponible | No disponible | No disponible | Hugging Face (walterzhu/MotionBERT) |
| ST-GCN++ (PYSKL) | No disponible en la informacion | No disponible | No disponible | No disponible | OpenMMLab / PYSKL |
| Otros clasificadores de accion esqueletica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Cohorte de evaluacion muy pequena (4 participantes, 8 videos, 863 ventanas): los resultados no son extrapolables a poblaciones generales.
- Metricas declaradas por el autor y marcadas como no verificadas.
- Licencia mixta orientada a investigacion (research-only): el uso comercial requiere revision legal de la model card y de las licencias de los modelos base.
- Requiere descargar por separado los checkpoints base (MB_lite.bin y stgcnpp_ntu60_hrnet_j.pth); el adaptador no es autonomo.
- Depende de poses 2D de una sola vista: la precision se degrada con oclusiones, mala iluminacion o angulos desfavorables, lo que activa ABSTAIN con frecuencia.
- El umbral de incertidumbre (0,2784) y la regla de fusion son fijos y no se han validado en otros dominios.
- El estimador de angulos 3D es un componente separado no incluido en el adaptador.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si existe riesgo de clasificacion erronea en ventanas ambiguas.
- Solo soporta ingles en etiquetas y documentacion; no hay soporte multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D
- Demo interactiva (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Pesos del adaptador: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint base MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint base ST-GCN++: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Repositorio PYSKL ST-GCN++: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- ONNX MotionBERT: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- ONNX ST-GCN++: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesado y fusion en JavaScript: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
- Guia tecnica: GUIDE.md (en el repositorio del modelo)
- GIF de ejemplo: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/skeleton.png
