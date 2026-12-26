# quynhphuong1209/RehabMotion-Fusion-3D

## Resumen

RehabMotion Fusion 3D es un sistema de clasificación de vídeo para análisis de movimiento de hombro en rehabilitación, publicado por el usuario quynhphuong1209 en Hugging Face. El modelo combina dos redes de movimiento preentrenadas de distinta naturaleza —MotionBERT-Lite (arquitectura DSTformer, sobre poses H36M-17) y ST-GCN++ (grafos espacio-temporales de PYSKL, sobre poses COCO-17)— y fusiona dinámicamente sus salidas en una predicción selectiva con cuatro etiquetas posibles: `PASS`, `NEAR`, `FAIL` y `ABSTAIN`.

La relevancia del modelo reside en su enfoque de predicción selectiva: cuando ambas redes no coinciden o la incertidumbre supera un umbral de 0,2784, el sistema se abstiene en lugar de emitir una evaluación clínica. Además, incorpora una cabeza opcional de estimación de pose 3D para mostrar ángulos de hombro y codo, un visor 3D rotatorio y un flujo de reentrenamiento de la última capa directamente en el navegador.

El repositorio ocupa aproximadamente 0,1 GB, se distribuye en formato safetensors sobre PyTorch y se apoya en los checkpoints base `walterzhu/MotionBERT` y `stgcnpp_ntu60_hrnet_j.pth`, que el usuario debe descargar por separado. La licencia es mixta y restringida a investigación (`mixed-see-model-card`), lo que limita su uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble adaptado (adapter) de MotionBERT-Lite (DSTformer sobre H36M-17) y ST-GCN++ (skeleton-based action recognition sobre COCO-17), con fusión dinámica y predicción selectiva |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Ventanas de 16 poses por ventana; no aplica contexto textual |
| Tipos de cuantizacion | No disponible; se distribuyen pesos safetensors y conversiones ONNX para navegador |
| Idiomas soportados | Inglés (en) |
| Licencia | Mixta, restringida a investigación (`other` / `mixed-see-model-card`) |
| Formato de pesos | `safetensors` (modelo combinado), más checkpoints base `.bin` y `.pth`, y exportaciones `motionbert.onnx` y `stgcn.onnx` |

## Arquitectura y entrenamiento

El sistema es un ensemble de dos clasificadores de movimiento que operan sobre pose 2D procedente de una única cámara (habitualmente un teléfono). MotionBERT-Lite, derivado del modelo base `walterzhu/MotionBERT`, procesa secuencias de 17 keypoints en el esquema H36M-17 mediante procesamiento transformador espacio-temporal (DSTformer); ST-GCN++, implementado con PYSKL, procesa 17 keypoints en esquema COCO-17 mediante grafos espacio-temporales preentrenados en NTU-60. Cada ventana de inferencia abarca 16 poses.

La fusión combina las probabilidades de ambos cabezales con una regla selectiva: si la incertidumbre supera 0,2784 o la fiabilidad es cero, la salida es `ABSTAIN`. El autor indica que la última capa de ambas redes puede reajustarse in situ (en la pestaña "Train" del Playground) sobre clips o fotogramas propios, comparando el resultado con los pesos publicados en personas excluidas del entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset del adaptador ni si se empleó RLHF/DPO.

Como complemento, una cabeza de pose 3D separada estima ángulos articulares de hombro y codo cuando se procesa vídeo; el autor publica una tabla de error angular respecto a captura de movimiento en la guía técnica.

## Capacidades

- Clasificación de vídeo de ejercicios de rehabilitación de hombro con etiquetas `PASS`, `NEAR`, `FAIL` y `ABSTAIN`.
- Predicción selectiva: el sistema se abstiene cuando la incertidumbre o la fiabilidad de los modelos no permiten una decisión fiable.
- Estimación de pose 2D en dos esquemas de keypoints simultáneos: H36M-17 (MotionBERT-Lite) y COCO-17 (ST-GCN++).
- Estimación opcional de pose 3D y cálculo de ángulos articulares de hombro y codo para visualización.
- Análisis por ventanas de 16 poses sobre secuencias de vídeo de un único punto de vista.
- Reentrenamiento de la última capa de ambas redes sobre datos propios, directamente en el navegador (nada se sube a servidores).
- Exportación e inferencia en navegador mediante ONNX (`motionbert.onnx`, `stgcn.onnx`) y un módulo JavaScript de preprocesamiento y fusión.
- Soporte de flujo offline mediante un script Python (`fusion_bundle.py`) y un `finetune.py`.
- No dispone de generación de texto, tool calling ni capacidades de agente: es un modelo de visión por computador.

## Casos de uso

- Evaluación remota de ejercicios de hombro en fisioterapia: el clasificador puede procesar vídeos grabados con un teléfono fijo y devolver `PASS`, `NEAR` o `FAIL` sobre ejercicios como el péndulo de Codman o la elevación con bastón, con abstención cuando la confianza es insuficiente.
- Seguimiento asincrónico de pacientes: el sistema permite procesar sesiones en lote y presentar al clínico las ventanas clasificadas y las que han requerido abstención, priorizando así la revisión manual.
- Reentrenamiento personalizado por ejercicio: el usuario puede ajustar la última capa de MotionBERT-Lite y ST-GCN++ con clips propios desde el navegador para adaptar el modelo a otro ejercicio de brazo (el autor reporta AUC de 0,73–0,74 en personas excluidas del entrenamiento sobre datos públicos).
- Generación de informes de movimiento con ángulos articulares: usando la cabeza de pose 3D, se pueden extraer ángulos de hombro y codo a lo largo del vídeo y usarlos como indicadores biomecánicos cuantitativos.
- Integración en aplicaciones web de rehabilitación: las exportaciones ONNX y el script `inference.js` permiten ejecutar inferencia en el navegador sin servidor, útil para aplicaciones de privacidad reforzada.
- Investigación en reconocimiento de acciones basado en esqueletos: la comparación entre dos arquitecturas preentrenadas sobre distintos esquemas de keypoints sirve como base para estudiar fusiones dinámicas y estrategias de abstención.
- Prototipado de sistemas de triaje clínico: la salida `ABSTAIN` actúa como filtro para derivar únicamente los casos ambiguos a un humano o a un sistema de mayor nivel.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| Exactitud equilibrada media por fold (%, cobertura 100 %, fusión dinámica, LOPO) | 61,83 % |
| Exactitud equilibrada agrupada (%, cobertura 100 %, fusión dinámica) | 57,19 % |
| Exactitud agrupada (%, cobertura 100 %, fusión dinámica) | 79,87 % |
| F1 macro agrupado (cobertura 100 %, fusión dinámica) | 0,5717 |

| Detalle del benchmark | Valor |
|---|---|
| Tarea | Acuerdo con la referencia de ejercicios de hombro |
| Dataset | Shoulder Rehab Cohort (4 participantes, 8 vídeos, 631 ventanas, semilla 0, LOPO) |
| Verificación | No verificados por el autor del encabezado |

El autor reporta además, en su comprobación sobre datos públicos reentrenando la última capa, un AUC de separación entre repeticiones correctas e incorrectas de entre 0,73 y 0,74 en personas excluidas del entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa aproximadamente 0,1 GB y se apoya en checkpoints externos de MotionBERT-Lite y ST-GCN++; el recuento de parámetros no está verificado.
- GPU recomendadas: no disponible. No se indican GPU de referencia en la información publicada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño del repositorio y el uso de dos clasificadores de pose, es plausible en GPU de consumo, pero no hay datos publicados que lo certifiquen.
- Opciones de despliegue: inferencia en Python mediante `fusion_bundle.py` y `finetune.py`; inferencia en navegador con ONNX (`motionbert.onnx`, `stgcn.onnx`) y el módulo `inference.js`; carga del modelo combinado con `safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La animación publicada indica que se reproduce a doble velocidad, pero no se reportan tiempos por ventana.

## Comparativa con modelos similares

| Modelo | Tipo | Componentes | Entrada | Licencia | Etiquetas de calidad |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D | Ensemble adaptado (adapter) | MotionBERT-Lite (H36M-17) + ST-GCN++ (COCO-17) + fusión selectiva | Pose 2D por ventanas de 16 poses | Mixta, solo investigación | PASS / NEAR / FAIL / ABSTAIN |
| MotionBERT / MotionBERT-Lite | Modelo base de estimación de pose 3D a partir de vídeo | DSTformer | Pose 2D (H36M-17) | No disponible en esta fuente | No aplica |
| ST-GCN++ (PYSKL) | Clasificador de acciones basado en esqueletos | Grafo espacio-temporal | Pose 2D (COCO-17) | No disponible en esta fuente | Clases de acciones NTU-60 |
| Modelo base de referencia | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia mixta y restringida a investigación (`mixed-see-model-card`): el uso comercial, clínico o en producción sanitaria requiere revisar la model card y sus términos; no se garantiza permisividad para redistribución en producción.
- Evaluación limitada: el benchmark principal se realizó con 4 participantes, 8 vídeos y 631 ventanas; el tamaño de muestra es muy reducido y los resultados (exactitud equilibrada de 57,19 %–61,83 %) no son verificados.
- Dependencia de una única vista 2D: los clasificadores utilizan poses 2D procedentes de una sola cámara, por lo que el rendimiento puede degradarse ante oclusiones, malas condiciones de luminosidad o ángulos desfavorables.
- Los ángulos 3D provienen de una cabeza separada y el autor reconoce errores frente a captura de movimiento; se recomienda consultar la tabla de referencia antes de tomar decisiones clínicas.
- El sistema no está validado como dispositivo médico ni se presenta como diagnóstico; debe considerarse una segunda opinión o herramienta de apoyo.
- El ejemplo publicado con las 16 poses sintéticas devuelve `ABSTAIN`, lo que ilustra la frecuencia con que la regla de abstención puede activarse por defecto.
- Sesgos por composición del conjunto de estudio no disponibles; no se especifica diversidad de participantes, condiciones demográficas ni patologías.
- Reentrenamiento de la última capa: no se especifica el procedimiento completo de validación fuera de los casos reportados; el rendimiento fuera del dominio de los ejercicios Codman y bastón no está cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Pestaña de entrenamiento en navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Pesos publicados: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Modelo base MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint base de MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Configuración de ST-GCN++ en PYSKL: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- Exportación ONNX de MotionBERT: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- Exportación ONNX de ST-GCN++: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Módulo de preprocesamiento y fusión: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
- Guía técnica (`GUIDE.md`): https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/blob/main/GUIDE.md
- Imagen de demostración (`motion.gif`): https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/motion.gif
