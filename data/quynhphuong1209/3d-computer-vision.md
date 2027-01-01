# quynhphuong1209/3D-Computer-Vision

## Resumen

RehabMotion Fusion 3D es un sistema de analisis de movimiento orientado a la rehabilitacion de hombro, publicado por el usuario quynhphuong1209 en Hugging Face. Combina dos redes preentrenadas de analisis de movimiento —MotionBERT-Lite y ST-GCN++ (del ecosistema PYSKL)— para clasificar ventanas de pose 2D extraidas de video de un telefono movil, y devuelve una etiqueta selectiva (`PASS`, `NEAR`, `FAIL` o `ABSTAIN`) que se abstiene cuando los dos clasificadores no coinciden o la incertidumbre es demasiado alta.

El modelo resuelve un problema concreto de fisioterapia: dar una segunda opinion automatica sobre si una repeticion de ejercicio de hombro (por ejemplo, el pendulo de Codman o el ejercicio del palo) se ejecuta correctamente. Es relevante ahora porque demuestra un patron de fusion de clasificadores con prediccion selectiva aplicado a biomecanica, con un flujo de trabajo pensado para funcionar en navegador mediante exportaciones ONNX, y porque incluye un procedimiento de reentrenamiento de la ultima capa con validacion leave-one-participant-out (LOPO) para adaptarlo a otros ejercicios.

La arquitectura no es un transformer de lenguaje: son dos cabezas de clasificacion de esqueletos (una basada en DSTformer y otra en ST-GCN++) que operan sobre ventanas de 16 poses, mas un cabezal opcional de pose 3D que estima angulos articulares para el visor. El contexto no es una ventana de tokens, sino ventanas de 16 fotogramas de pose.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusion de MotionBERT-Lite (DSTformer, esqueleto H36M-17) y ST-GCN++ (PYSKL, esqueleto COCO-17); clasificacion de ventanas de pose 2D con prediccion selectiva |
| Parametros totales | No disponible (el recuento es de alcance no verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto textual; las ventanas de clasificacion cubren 16 poses por ventana |
| Tipos de cuantizacion | No disponible (hay exportaciones ONNX para navegador, sin detalle de cuantizacion) |
| Idiomas soportados | Ingles (no aplica al contenido del modelo, que procesa video y pose) |
| Licencia | Other / mixed-see-model-card (etiquetado como research-only en los tags) |
| Formato de pesos | safetensors (modelo combinado), ONNX (exportaciones para navegador), .bin de MotionBERT-Lite y .pth de ST-GCN++ como checkpoints base |

## Arquitectura y entrenamiento

El sistema es un ensemble de dos clasificadores de accion basados en esqueleto. MotionBERT-Lite, de walterzhu, procesa poses 2D en el layout H36M-17 y emplea una arquitectura DSTformer (dual-stream spatio-temporal transformer). ST-GCN++, del ecosistema PYSKL, procesa poses en el layout COCO-17 con un grafo espacio-temporal. Cada ventana cubre 16 poses. Los dos modelos se cargan como dependencias base y el repositorio aporta un adaptador combinado (`model.safetensors`) junto con el codigo de preprocesamiento y fusion (`fusion_bundle.py`).

La regla de fusion aplica prediccion selectiva: cuando la incertidumbre supera 0,2784 o la fiabilidad es cero, el sistema emite `ABSTAIN` en lugar de una etiqueta. El reentrenamiento consiste en reajustar la ultima capa de ambas redes sobre datos propios, con una comprobacion en datos publicos que separa repeticiones correctas de incorrectas con un AUC de 0,73 a 0,74 sobre personas excluidas del entrenamiento. Se incluye un cabezal opcional de pose 3D que estima angulos articulares para el visor. No se han publicado en la informacion disponible detalles sobre volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Clasificacion de video/pose para ejercicios de rehabilitacion de hombro con etiquetas selectivas (`PASS`, `NEAR`, `FAIL`, `ABSTAIN`).
- Estimacion de pose 2D en dos layouts (H36M-17 y COCO-17).
- Estimacion opcional de pose 3D y angulos articulares de hombro y codo para visualizacion.
- Fusion de dos clasificadores con regla de absteccion por incertidumbre.
- Adaptacion mediante reentrenamiento de la ultima capa a nuevos ejercicios de brazo.
- Ejecucion en navegador mediante exportaciones ONNX (MotionBERT ONNX y ST-GCN++ ONNX) con preprocesamiento y fusion en JavaScript.
- Interfaz de entrenamiento en navegador que reajusta la ultima capa localmente sin subir datos.
- No es un modelo de lenguaje: no tiene generacion de texto, tool calling, agentes ni capacidades multilingues de texto.

## Casos de uso

- Rehabilitacion de hombro a domicilio: el paciente graba con el telefono un ejercicio de pendulo de Codman o del palo y el sistema devuelve una etiqueta de calidad de la repeticion, absteniendose cuando la confianza es baja para no dar falsos consejos.
- Seguimiento telematico en fisioterapia: el terapeuta recibe ventanas etiquetadas y angulos articulares estimados para revisar la evolucion entre sesiones sin analizar todos los videos manualmente.
- Demo en navegador para pacientes: el Playground procesa el video localmente con ONNX, sin subir imagenes a servidores, lo que reduce barreras de privacidad en entornos clinicos.
- Adaptacion a protocolos de ejercicio propios: un centro de rehabilitacion recorta clips de sus pacientes, reentrena la ultima capa de ambas redes en el navegador y exporta un `model.safetensors` o un `.npz` para su propio pipeline.
- Investigacion en reconocimiento de acciones basado en esqueleto: el repositorio sirve como referencia reproducible de fusion MotionBERT-Lite + ST-GCN++ con validacion LOPO y prediccion selectiva.
- Analisis biomecanico preliminar: el cabezal de pose 3D aporta angulos de hombro y codo para estudios exploratorios, con la cautela de que no sustituye a captura de movimiento.
- Control de calidad en tele-rehabilitacion grupal: procesar lotes de ventanas de 16 poses y filtrar automaticamente clips con absteccion para revision humana.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados).

| Metrica | Valor | Descripcion |
|---|---|---|
| Balanced accuracy (media por fold) | 61,83 % | Fusion dinamica al 100 % de cobertura, media de balanced accuracy por fold |
| Balanced accuracy (agregada) | 57,19 % | Fusion dinamica al 100 % de cobertura, balanced accuracy agregada |
| Accuracy (agregada) | 79,87 % | Fusion dinamica al 100 % de cobertura, accuracy agregada |
| Macro-F1 (agregado) | 0,5717 | Fusion dinamica al 100 % de cobertura, macro-F1 agregado |

Dataset: Shoulder Rehab Cohort (4 participantes, 8 videos, 631 ventanas, seed 0, validacion LOPO). Ademas, la model card reporta un AUC de 0,73 a 0,74 al separar repeticiones correctas e incorrectas en personas excluidas del entrenamiento tras reajustar la ultima capa sobre datos publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y los checkpoints base son ligeros, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible; al ser un ensemble de dos clasificadores de esqueleto (DSTformer y ST-GCN++), es esperable que funcione en GPU de gama media, aunque el autor no lo especifica.
- Cabida en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: inferencia en Python con `fusion_bundle.py` y `finetune.py`; exportaciones ONNX para ejecucion en navegador; demo en Hugging Face Spaces (RehabMotion Playground). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D | Fusion MotionBERT-Lite + ST-GCN++ | Ventana de 16 poses 2D | Etiqueta selectiva + angulos 3D opcionales | Other / research-only | Hugging Face |
| MotionBERT (walterzhu) | DSTformer | Poses 2D | Pose 3D y representacion | No disponible en la informacion | Hugging Face |
| ST-GCN++ (PYSKL) | GCN espacio-temporal | Poses 2D COCO-17 | Clase de accion | No disponible en la informacion | OpenMMLab / PYSKL |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y validado con una cohorte muy pequena (4 participantes, 8 videos, 631 ventanas), por lo que la generalizacion a otros pacientes y condiciones es incierta.
- La balanced accuracy agregada es del 57,19 %, cercana al azar en un problema de varias clases; la accuracy agregada del 79,87 % puede estar inflada por desbalance de clases.
- Uso declarado como research-only en los tags y licencia mixta (mixed-see-model-card); hay que revisar la licencia antes de cualquier uso comercial o clinico.
- El modelo emite `ABSTAIN` con frecuencia cuando los clasificadores discrepan (como en el ejemplo incluido), lo que reduce la cobertura efectiva si no se ajusta el umbral de 0,2784.
- Depende de la calidad de la pose 2D extraida del video; oclusiones, camaras mal colocadas o ropa holgada degradan la entrada.
- Solo cubre ejercicios de hombro (pendulo de Codman y ejercicio del palo de forma directa); otros movimientos requieren reentrenamiento de la ultima capa.
- No es un dispositivo medico ni sustituye la valoracion de un fisioterapeuta; la estimacion de angulos 3D tiene error medido frente a captura de movimiento, pero no se aportan cifras en la informacion disponible.
- El pipeline de inferencia usa solo vista unica (una camara).

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/3D-Computer-Vision
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Demo en Spaces: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Entrenamiento en navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Pesos combinados: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Archivo ONNX MotionBERT: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- Archivo ONNX ST-GCN++: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesamiento y fusion en JS: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
- Configuracion ST-GCN++ en PYSKL: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
