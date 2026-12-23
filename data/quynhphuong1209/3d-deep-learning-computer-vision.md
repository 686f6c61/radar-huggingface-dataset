# quynhphuong1209/3D-Deep-Learning-Computer-Vision

## Resumen

RehabMotion Fusion 3D es un sistema de análisis de movimiento 3D para rehabilitación de hombro que combina dos redes preentrenadas de visión por computador: MotionBERT-Lite y ST-GCN++. Desarrollado por el usuario quynhphuong1209, el modelo toma vídeo grabado con un teléfono móvil y produce una clasificación del ejercicio (PASS, NEAR, FAIL o ABSTAIN), un esqueleto 2D y una reconstrucción 3D de la pose con ángulos articulares estimados. Resuelve el problema de evaluar la calidad de repeticiones de fisioterapia de hombro fuera de un entorno clínico, usando únicamente una vista de cámara.

El sistema no es un modelo de lenguaje: es un pipeline de clasificación de vídeo basado en pose estimation. La fusión dinámica de dos ramas (una sobre layout H36M-17 con MotionBERT-Lite y otra sobre COCO-17 con ST-GCN++) permite abstenerse (`ABSTAIN`) cuando la incertidumbre supera 0.2784 o la fiabilidad es cero, lo que lo hace relevante para aplicaciones clínicas donde predecir mal es peor que no predecir. El repo pesa 0.1 GB e incluye adaptadores combinados en `model.safetensors` (267 tensores, 17 398 516 bytes).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Fusión de dos ramas: MotionBERT-Lite (transformer sobre poses 2D, layout H36M-17) + ST-GCN++ (grafo espacio-temporal, layout COCO-17) |
| Parámetros totales | No disponible de forma agregada; adaptadores entrenables: 3 302 917 (MotionBERT-Lite) + 1 032 100 (ST-GCN++), más 6 942 valores de buffer |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de 16 poses por muestra |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (etiquetas y documentación) |
| Licencia | Otra (`mixed-see-model-card`), etiqueta `research-only` |
| Formato de pesos | `safetensors` (adaptadores combinados), checkpoints base en `.bin` y `.pth`; exportaciones ONNX para navegador |

## Arquitectura y entrenamiento

El sistema fusiona dos clasificadores que operan sobre poses 2D extraídas de una única vista de vídeo. MotionBERT-Lite procesa secuencias de 16 poses en layout H36M-17 y ST-GCN++ procesa las mismas ventanas en layout COCO-17. La salida de ambas ramas se combina mediante una regla de fusión dinámica que emite `PASS`, `NEAR`, `FAIL` o `ABSTAIN` según la incertidumbre y la fiabilidad. Un cabezal opcional de pose 3D estima ángulos articulares para la visualización.

Los adaptadores se entrenaron sobre un cohorte de rehabilitación de hombro (4 participantes, 8 vídeos, 631 ventanas, semilla 0, validación leave-one-participant-out). El modelo base es `walterzhu/MotionBERT` y el checkpoint ST-GCN++ proviene de PYSKL (NTU60, HRNet). No se especifican en la información disponible el número de tokens, la composición completa del dataset ni si se aplicó RLHF/DPO (no aplica a un modelo de visión). Se menciona un experimento de reentrenamiento de la última capa sobre datos públicos que separó repeticiones correctas e incorrectas con AUC de 0.73 a 0.74 en sujetos no vistos.

## Capacidades

- Clasificación de ejercicios de rehabilitación de hombro en cuatro clases: `PASS`, `NEAR`, `FAIL`, `ABSTAIN`.
- Estimación de pose 2D en dos layouts (H36M-17 y COCO-17) a partir de vídeo de una sola vista.
- Reconstrucción de pose 3D y estimación de ángulos articulares (hombro y codo) mediante un cabezal separado.
- Predicción selectiva: el sistema se abstiene cuando la incertidumbre supera 0.2784 o la fiabilidad es cero.
- Fusión dinámica de dos ramas con reglas explícitas de abstención.
- Exportación a ONNX para inferencia en navegador.
- Reentrenamiento de la última capa para adaptar el modelo a otros ejercicios de brazo.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Tele-rehabilitación domiciliaria: el paciente graba con el teléfono el ejercicio de péndulo de Codman o de palo y el sistema clasifica cada repetición como correcta, cercana o fallida, absteniéndose cuando la confianza es baja para no dar falsos positivos al fisioterapeuta.
- Seguimiento longitudinal en fisioterapia: integración en una app que registra ventanas de 16 poses y almacena la evolución de ángulos de hombro y codo estimados en 3D para comparar sesiones.
- Triaje clínico remoto: uso de la salida `ABSTAIN` como señal para derivar el vídeo a revisión humana, reduciendo la carga de revisión manual en cohortes grandes.
- Adaptación a nuevos ejercicios: reentrenamiento de la última capa con datos etiquetados de otro movimiento de brazo (por ejemplo, abducción o flexión), aprovechando el AUC de 0.73-0.74 documentado en sujetos no vistos.
- Investigación en reconocimiento de acciones basado en esqueleto: uso de las dos ramas (MotionBERT-Lite y ST-GCN++) como baseline reproducible sobre datasets de rehabilitación con validación LOPO.
- Demo interactiva en navegador: despliegue de los modelos ONNX en una Space de Hugging Face para que fisioterapeutas prueben el pipeline sin instalar dependencias.
- Análisis biomecánico asistido: extracción de ángulos articulares estimados para comparar la ejecución del paciente con referencias de movimiento capturado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el cohorte Shoulder Rehab Cohort (4 participantes, 8 vídeos, 631 ventanas, semilla 0, LOPO), con fusión dinámica al 100 % de cobertura:

| Métrica | Valor |
|---|---|
| Balanced accuracy media por fold (%) | 61.83 |
| Balanced accuracy agrupada (%) | 57.19 |
| Accuracy agrupada (%) | 79.87 |
| Macro-F1 agrupado | 0.5717 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0.1 GB y los adaptadores combinados pesan 17 398 516 bytes, por lo que la huella es reducida, pero no se especifica VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por tamaño del repo es plausible, pero no se confirma.
- Opciones de despliegue: inferencia en Python con el bundle (`fusion_bundle.load_bundle`) y exportaciones ONNX para navegador (MotionBERT ONNX y ST-GCN++ ONNX en la Space de demostración).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. Como referencia estructural, el modelo se apoya en dos bases conocidas: MotionBERT (walterzhu/MotionBERT) y ST-GCN++ de PYSKL (NTU60, HRNet). No se han encontrado en la información disponible métricas de esos modelos sobre el mismo cohorte de rehabilitación para establecer una comparación directa.

## Limitaciones y advertencias

- Licencia `mixed-see-model-card` con etiqueta `research-only`: el uso comercial no está autorizado de forma explícita y requiere revisar la model card y las licencias de los checkpoints base (MotionBERT y ST-GCN++ de PYSKL).
- Cohorte de evaluación muy pequeño (4 participantes, 8 vídeos): los resultados de balanced accuracy (61.83 % media por fold) y macro-F1 (0.5717) tienen alta varianza y no garantizan generalización.
- El sistema está entrenado específicamente para dos ejercicios de hombro (péndulo de Codman y ejercicio de palo); otros movimientos requieren reentrenamiento de la última capa.
- La clasificación se basa en pose 2D de una sola vista, lo que introduce ambigüedad en la profundidad y en la estimación de ángulos 3D; los ángulos provienen de un cabezal separado y deben interpretarse con cautela.
- El pipeline emite `ABSTAIN` con frecuencia cuando la incertidumbre supera 0.2784, lo que reduce la cobertura efectiva en casos ambiguos.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí riesgo de clasificación errónea en repeticiones límite o con oclusiones.
- Idioma: solo inglés en etiquetas y documentación.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/3D-Deep-Learning-Computer-Vision
- Repo de pesos: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D
- Demo interactiva: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Pesos combinados: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++ (PYSKL): https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Configuración ST-GCN++ en PYSKL: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- MotionBERT ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- ST-GCN++ ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesado y fusión (JS): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
- Guía técnica: GUIDE.md (referenciada en la model card)
- GIF de demostración: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/skeleton.png
