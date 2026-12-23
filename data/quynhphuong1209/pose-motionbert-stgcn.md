# quynhphuong1209/pose-motionbert-stgcn

## Resumen

RehabMotion Fusion 3D es un sistema de análisis de movimiento de hombro basado en vídeo que combina dos redes preentrenadas de visión por computador: MotionBERT-Lite (estimación de pose 3D a partir de pose 2D) y ST-GCN++ (reconocimiento de acciones basado en esqueletos, de PYSKL). Lo desarrolla el usuario quynhphuong1209 y se publica como adaptador sobre el modelo base `walterzhu/MotionBERT`. El problema que resuelve es la evaluación automática de ejercicios de rehabilitación de hombro (concretamente el péndulo de Codman y el ejercicio del palo) a partir de un vídeo grabado con un teléfono móvil.

El sistema produce una etiqueta de calidad del movimiento (`PASS`, `NEAR`, `FAIL` o `ABSTAIN`) y, cuando ambas ramas discrepan o la incertidumbre supera un umbral de 0,2784, se abstiene explícitamente en lugar de forzar una predicción. La relevancia actual reside en su enfoque de predicción selectiva aplicado a fisioterapia: permite filtrar repeticiones dudosas antes de que lleguen a un clínico o a un paciente, algo poco habitual en modelos de clasificación de vídeo estándar.

El repositorio ocupa aproximadamente 0,1 GB e incluye un archivo `model.safetensors` con 267 tensores (17.398.516 bytes) que contiene los adaptadores de ambas ramas. El modelo está etiquetado como `research-only` y su licencia es mixta, con restricciones que deben revisarse antes de cualquier uso clínico o comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de dos redes: MotionBERT-Lite (transformer tipo DSTformer para pose 3D) + ST-GCN++ (graph convolutional network sobre esqueletos, rama joint de PYSKL) |
| Parametros totales | 4.335.017 parámetros entrenables en los adaptadores (3.302.917 en MotionBERT-Lite + 1.032.100 en ST-GCN++), más los pesos congelados de los modelos base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de 16 poses por muestra en ambos clasificadores) |
| Tipos de cuantizacion | No disponible (se distribuyen checkpoints ONNX para navegador, sin cuantización documentada) |
| Idiomas soportados | Inglés (etiqueta `en`); el modelo procesa vídeo, no texto |
| Licencia | Mixta, ver model card (`license: other`, `license_name: mixed-see-model-card`, etiqueta `research-only`) |
| Formato de pesos | `safetensors` (adaptadores combinados), `ONNX` (para integración en navegador), checkpoints `.bin` y `.pth` para los modelos base |

## Arquitectura y entrenamiento

La arquitectura es un ensamblaje de dos clasificadores que operan sobre representaciones 2D de la pose humana. MotionBERT-Lite consume esqueletos en formato H36M-17 y ST-GCN++ consume esqueletos en formato COCO-17; cada ventana cubre 16 poses. Las dos ramas se combinan mediante una regla de fusión dinámica que calcula incertidumbre y fiabilidad, y que emite `ABSTAIN` cuando la incertidumbre supera 0,2784 o la fiabilidad es cero. Adicionalmente, un cabezal opcional de pose 3D estima ángulos articulares para el visor interactivo, separado de los clasificadores.

El entrenamiento se realizó sobre una cohorte propia de rehabilitación de hombro con 4 participantes, 8 vídeos y 631 ventanas, evaluada con validación cruzada leave-one-participant-out (LOPO) y semilla 0. No se documenta el número total de tokens ni la composición completa del dataset en la información disponible. Como innovación destacable, el sistema incorpora predicción selectiva (selective prediction) con abstención explícita, y se distribuyen versiones ONNX de ambas ramas para inferencia en navegador junto con el código de preprocesado y fusión en JavaScript.

## Capacidades

- Clasificación de vídeo de ejercicios de rehabilitación de hombro en cuatro clases: `PASS`, `NEAR`, `FAIL` y `ABSTAIN`.
- Estimación de pose 2D en dos formatos de esqueleto simultáneos (H36M-17 y COCO-17) a partir de vídeo de una sola vista.
- Estimación opcional de ángulos articulares 3D (hombro y codo) mediante un cabezal de pose 3D separado.
- Predicción selectiva con abstención cuando la incertidumbre supera el umbral configurado.
- Fusión dinámica de dos clasificadores con regla explícita de fiabilidad e incertidumbre.
- Adaptación a nuevos ejercicios de brazo mediante reentrenamiento de la última capa (refit).
- Inferencia en navegador mediante ONNX Runtime (MotionBERT ONNX y ST-GCN++ ONNX).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.

## Casos de uso

- Evaluación remota de ejercicios de rehabilitación de hombro: el paciente graba el péndulo de Codman o el ejercicio del palo con el teléfono y el sistema devuelve `PASS`, `NEAR`, `FAIL` o `ABSTAIN`, permitiendo al fisioterapeuta priorizar revisiones solo en los casos dudosos.
- Filtrado de repeticiones en aplicaciones de telerehabilitación: la abstención explícita evita mostrar retroalimentación errónea al paciente cuando la confianza del modelo es baja (incertidumbre > 0,2784 o fiabilidad nula).
- Adaptación a nuevos ejercicios de brazo: reentrenando la última capa con datos propios se pueden clasificar repeticiones correctas e incorrectas de otros movimientos; en la comprobación con datos públicos se obtuvo un AUC de 0,73 a 0,74 sobre personas no vistas en entrenamiento.
- Visor interactivo de movimiento en navegador: las versiones ONNX de ambas ramas permiten mostrar un esqueleto y una figura 3D rotatoria junto a los ángulos de hombro y codo estimados, sin servidor backend.
- Investigación en biomecánica y análisis de movimiento: el pipeline de preprocesado y fusión en JavaScript y Python sirve como base reproducible para estudios con cohortes pequeñas y validación LOPO.
- Control de calidad de grabaciones clínicas: el sistema puede marcar vídeos con pose defectuosa o movimiento atípico (`FAIL` o `ABSTAIN`) antes de que un evaluador humano revise el material.
- Prototipado de asistencia diagnóstica en fisioterapia: los ángulos articulares 3D estimados (con error medido frente a captura de movimiento, aunque no se detalla en la información disponible) permiten comparar rangos de movimiento entre sesiones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Descripcion |
|---|---|---|
| Balanced accuracy (media por fold) | 61,83 % | Fusión dinámica al 100 % de cobertura, media de folds |
| Balanced accuracy (pooled) | 57,19 % | Fusión dinámica al 100 % de cobertura, pooled |
| Accuracy (pooled) | 79,87 % | Fusión dinámica al 100 % de cobertura, pooled |
| Macro-F1 (pooled) | 0,5717 | Fusión dinámica al 100 % de cobertura, pooled |

Dataset de evaluación: Shoulder Rehab Cohort (4 participantes, 8 vídeos, 631 ventanas, semilla 0, validación LOPO). Los resultados están marcados como `verified: false`. El autor reporta además un AUC de 0,73 a 0,74 en la comprobación sobre datos públicos tras reentrenar la última capa, pero no se proporcionan métricas adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los adaptadores suman 4.335.017 parámetros entrenables y el repositorio ocupa 0,1 GB, por lo que la inferencia con los modelos base cargados es viable en GPU de gama media.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los modelos base (MotionBERT-Lite y ST-GCN++), es razonable esperar ejecución en GPU consumer, aunque el autor no lo documenta.
- Cabe en GPU consumer: no confirmado en la documentación; las versiones ONNX permiten ejecución en navegador sin GPU dedicada.
- Opciones de despliegue: inferencia en Python con PyTorch (script `fusion_bundle.load_bundle`), inferencia en navegador con ONNX Runtime (MotionBERT ONNX y ST-GCN++ ONNX), y despliegue interactivo en Hugging Face Spaces.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D | 4.335.017 entrenables (adaptadores) + bases congelados | Ventana de 16 poses | Balanced accuracy pooled 57,19 %; accuracy 79,87 %; macro-F1 0,5717 (LOPO, 4 participantes) | Mixta, research-only | Hugging Face (23 descargas, 1 like) |
| MotionBERT (walterzhu/MotionBERT) | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| ST-GCN++ (PYSKL, NTU60 xsub HRNet) | No disponible | No disponible | No disponible | No disponible | OpenMMLab / PYSKL |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de la misma categoría (clasificación de acciones esqueléticas en rehabilitación) más allá de los modelos base empleados.

## Limitaciones y advertencias

- Cohorte de entrenamiento muy pequeña: 4 participantes, 8 vídeos y 631 ventanas, lo que limita la generalización a otras poblaciones, cámaras o entornos.
- Métricas no verificadas (`verified: false`) y balanced accuracy pooled de 57,19 %, lo que indica un rendimiento moderado y riesgo de sesgo hacia clases mayoritarias.
- Licencia mixta con etiqueta `research-only`: no se autoriza el uso clínico ni comercial sin revisar la model card y los términos de los modelos base.
- Dependencia de dos checkpoints externos (`MB_lite.bin` y `stgcnpp_ntu60_hrnet_j.pth`) que deben descargarse por separado; el archivo `model.safetensors` no es autosuficiente.
- Los clasificadores usan pose 2D de una sola vista, por lo que la oclusión, el ángulo de cámara y la iluminación degradan la estimación.
- El modelo está entrenado y validado solo para dos ejercicios (péndulo de Codman y ejercicio del palo); otros movimientos requieren reentrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea cuando la incertidumbre queda por debajo del umbral de abstención.
- Idioma: etiqueta `en`; no hay soporte multilingüe ni de texto.
- No se documentan sesgos demográficos ni análisis de equidad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/pose-motionbert-stgcn
- Demo interactiva (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Pesos combinados: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++ (PYSKL): https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Repositorio PYSKL: https://github.com/kennymckormick/pyskl
- Configuración ST-GCN++ en PYSKL: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- MotionBERT ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- ST-GCN++ ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesado y fusión en JavaScript: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
- GIF de demostración: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/skeleton.png
- Guía técnica: GUIDE.md (referenciado en la model card del repositorio)
