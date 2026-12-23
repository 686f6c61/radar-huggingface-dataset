# quynhphuong1209/3D-Computer-Vision

## Resumen

RehabMotion Fusion 3D es un sistema de visión por computador en 3D para el análisis de movimiento de hombro orientado a rehabilitación física. Lo desarrolla el usuario quynhphuong1209 y se distribuye como un adaptador combinado sobre dos redes preentrenadas: MotionBERT-Lite (pose 3D, esqueleto H36M-17) y ST-GCN++ de PYSKL (reconocimiento de acciones basado en esqueleto, layout COCO-17). El modelo recibe poses 2D extraídas de un vídeo de móvil y devuelve una etiqueta selectiva (`PASS`, `NEAR`, `FAIL` o `ABSTAIN`) sobre la ejecución del ejercicio, absteniéndose cuando la incertidumbre supera 0,2784 o la fiabilidad es nula.

El problema que resuelve es la evaluación automática de ejercicios de hombro (pendular de Codman y ejercicio del palo) a partir de una única vista de vídeo, sin sensores ni captura de movimiento. Su relevancia radica en la combinación de dos clasificadores con fusión dinámica y predicción selectiva, que permite señalar cuándo el sistema no es fiable en lugar de forzar una etiqueta. El adaptador combinado ocupa 267 tensores (17 398 516 bytes en disco) y el repositorio completo 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de MotionBERT-Lite (DSTFormer, H36M-17) y ST-GCN++ (PYSKL, COCO-17); ventanas de 16 poses |
| Parametros totales | 4 335 017 entrenables en el adaptador (MotionBERT-Lite: 3 302 917; ST-GCN++: 1 032 100) más 6 942 valores de buffer |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de 16 poses por muestra) |
| Tipos de cuantizacion | No disponible (se distribuyen ONNX para navegador y safetensors para PyTorch) |
| Idiomas soportados | Inglés (en) |
| Licencia | Otra, mixta según model card (research-only) |
| Formato de pesos | safetensors (adaptador combinado), ONNX (MotionBERT y ST-GCN++ para navegador), checkpoints originales .bin y .pth |

## Arquitectura y entrenamiento

El sistema combina dos ramas preentrenadas que operan sobre poses 2D de una sola vista. MotionBERT-Lite, basada en DSTFormer, procesa esqueletos en layout H36M-17; ST-GCN++ de PYSKL procesa el flujo de articulaciones en layout COCO-17. Cada ventana cubre 16 poses. Un cabezal opcional de pose 3D estima ángulos articulares para el visor, de forma separada al clasificador.

El adaptador combinado contiene 267 tensores: 56 de MotionBERT-Lite (3 302 917 parámetros entrenables) y 211 de ST-GCN++ (1 032 100 parámetros entrenables y 6 942 valores de buffer). La fusión es dinámica y aplica predicción selectiva: emite `ABSTAIN` cuando la incertidumbre supera 0,2784 o la fiabilidad es cero. El repositorio incluye los checkpoints base requeridos (MB_lite.bin de walterzhu/MotionBERT y stgcnpp_ntu60_hrnet_j.pth de OpenMMLab). No se especifican en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación de vídeo de ejercicios de hombro con etiquetas selectivas `PASS`, `NEAR`, `FAIL` y `ABSTAIN`.
- Estimación de pose 2D en dos layouts (H36M-17 y COCO-17) a partir de vídeo de móvil de una sola vista.
- Estimación opcional de ángulos articulares 3D (hombro y codo) mediante un cabezal de pose 3D separado.
- Reconocimiento de acciones basado en esqueleto (skeleton-based action recognition) con ST-GCN++.
- Predicción selectiva con umbral de incertidumbre (0,2784) y regla de abstención por fiabilidad nula.
- Fusión dinámica de dos clasificadores con salida de probabilidades de fusión.
- Integración en navegador mediante exportaciones ONNX (MotionBERT ONNX y ST-GCN++ ONNX) y lógica de preprocesado y fusión en JavaScript.
- Reentrenamiento de la última capa para adaptar el modelo a otros ejercicios de brazo.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión general ni audio.

## Casos de uso

- Evaluación de ejercicios de rehabilitación de hombro en casa: el modelo clasifica cada ventana de 16 poses como `PASS`, `NEAR`, `FAIL` o `ABSTAIN`, permitiendo al paciente recibir retroalimentación sobre el pendular de Codman y el ejercicio del palo sin supervisión presencial.
- Telemedicina y seguimiento remoto en fisioterapia: a partir de un vídeo grabado con el móvil, el sistema genera una segunda opinión sobre la ejecución y marca como `ABSTAIN` los tramos dudosos para revisión humana, reduciendo falsos positivos en informes clínicos.
- Integración en aplicaciones web de rehabilitación: las exportaciones ONNX de MotionBERT y ST-GCN++ junto con la lógica de fusión en JavaScript permiten ejecutar la inferencia en el navegador del paciente sin enviar vídeo a servidores.
- Adaptación a nuevos ejercicios de brazo: reentrenando la última capa del adaptador se puede reutilizar el sistema para otros movimientos; en una comprobación con datos públicos, esta adaptación separó repeticiones correctas de incorrectas con un AUC de 0,73 a 0,74 en personas excluidas del entrenamiento.
- Investigación en biomecánica y análisis de movimiento: el cabezal de pose 3D y los ángulos articulares estimados permiten estudiar rangos de movimiento de hombro y codo en cohortes pequeñas con vídeo convencional.
- Validación de sistemas de captura sin marcadores: el modelo sirve como referencia para comparar estimaciones de ángulos articulares frente a captura de movimiento, con la tabla de error publicada en la model card.
- Prototipado de pipelines de reconocimiento de acciones basado en esqueleto: al combinar DSTFormer y ST-GCN++ con fusión selectiva, es un punto de partida para experimentos de clasificación de vídeo con abstención.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el conjunto Shoulder Rehab Cohort (4 participantes, 8 vídeos, 631 ventanas, semilla 0, validación LOPO) para la tarea de clasificación de vídeo "Shoulder exercise reference agreement":

| Metrica | Valor |
|---|---|
| Balanced accuracy media por fold (fusión dinámica, cobertura 100 %) | 61,83 % |
| Balanced accuracy agrupada (fusión dinámica, cobertura 100 %) | 57,19 % |
| Accuracy agrupada (fusión dinámica, cobertura 100 %) | 79,87 % |
| Macro-F1 agrupado (fusión dinámica, cobertura 100 %) | 0,5717 |

Además, en la comprobación con datos públicos citada en la model card, el reentrenamiento de la última capa separó repeticiones correctas de incorrectas con un AUC de 0,73 a 0,74 en personas no vistas en entrenamiento. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador combinado pesa 17 398 516 bytes en disco (unos 17 MB) y el repositorio completo 0,1 GB, por lo que la huella de memoria es reducida.
- GPU recomendadas: no se especifican; por el tamaño del adaptador y de las dos ramas preentrenadas, cabe en GPU de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, aunque no se publican cifras exactas.
- Opciones de despliegue: PyTorch (librería pytorch, script `fusion_bundle.load_bundle`), ONNX para navegador (MotionBERT ONNX y ST-GCN++ ONNX) y el Space RehabMotion Playground. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros del adaptador | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D | Fusión MotionBERT-Lite + ST-GCN++ para rehabilitación de hombro | 4 335 017 entrenables | 16 poses por ventana | Mixta, research-only | Hugging Face, Space y ONNX |
| MotionBERT (walterzhu/MotionBERT) | Pose 3D basada en DSTFormer | No disponible | No disponible | No disponible en la información | Hugging Face (modelo base) |
| ST-GCN++ (PYSKL, NTU60) | Reconocimiento de acciones basado en esqueleto | No disponible | No disponible | No disponible en la información | OpenMMLab / PYSKL |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables en la información proporcionada; las dos alternativas listadas son los componentes base del propio sistema.

## Limitaciones y advertencias

- Licencia mixta con etiqueta research-only: el uso comercial requiere revisar la model card y las licencias de los modelos base (walterzhu/MotionBERT y PYSKL ST-GCN++), que no se detallan.
- Cohorte de evaluación muy pequeña: 4 participantes, 8 vídeos y 631 ventanas, con validación LOPO; los resultados (balanced accuracy agrupada del 57,19 %) no garantizan generalización a poblaciones mayores.
- Riesgo de abstención elevada: la regla de fusión emite `ABSTAIN` cuando la incertidumbre supera 0,2784 o la fiabilidad es cero; el ejemplo incluido en la model card devuelve `ABSTAIN`, lo que puede limitar la cobertura en producción.
- Dependencia de poses 2D de una sola vista: la precisión depende de la calidad de la extracción de pose y de la vista de la cámara; no se documenta robustez frente a oclusiones o ángulos desfavorables.
- Idiomas: solo inglés (en) en los metadatos; no se documenta soporte multilingüe.
- Ángulos 3D: la model card indica que se midieron frente a captura de movimiento, pero la tabla de error no está incluida en la información disponible.
- Pesos: el archivo safetensors combinado requiere descargar por separado los dos checkpoints base (MB_lite.bin y stgcnpp_ntu60_hrnet_j.pth); no es un paquete autocontenido.
- Sesgos conocidos: no disponibles en la información proporcionada.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/3D-Computer-Vision
- Space de demostración: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Pesos combinados: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Repositorio PYSKL: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- MotionBERT ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- ST-GCN++ ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesado y fusión en JavaScript: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
- Guía técnica: GUIDE.md (referenciada en la model card)
- Animación de ejemplo: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/skeleton.png
