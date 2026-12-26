# quynhphuong1209/3D-Computer-Vision

## Resumen

RehabMotion Fusion 3D es un sistema de análisis de movimiento de hombro orientado a rehabilitación física, publicado en Hugging Face por el usuario quynhphuong1209. Combina dos redes de análisis de movimiento preentrenadas —MotionBERT-Lite y ST-GCN++— para clasificar ejercicios de hombro a partir de poses 2D leídas de vídeo grabado con un teléfono móvil. El pipeline está etiquetado como `video-classification` y su modelo base es `walterzhu/MotionBERT`, del que actúa como adaptador.

El problema que resuelve es la evaluación automática de ejercicios de fisioterapia de hombro (el péndulo de Codman y el ejercicio del palo) sin hardware especializado, y con capacidad de refit de la última capa para adaptarlo a otros ejercicios. Su mecanismo diferencial es la predicción selectiva: cuando los dos clasificadores no coinciden o la incertidumbre supera el umbral 0,2784, el sistema emite `ABSTAIN` en lugar de una etiqueta, con salidas posibles `FAIL`, `NEAR`, `PASS` y `ABSTAIN`. Una cabeza de pose 3D separada estima ángulos articulares para el visor.

El repositorio ocupa 0,1 GB y la card no declara el número de parámetros; se trata de un componente especializado de análisis biomecánico, no de un modelo de lenguaje, con licencia de investigación y soporte únicamente en inglés. Su relevancia reciente radica en llevar la estimación de pose y el reconocimiento de acciones basado en esqueletos a un caso clínico acotado, medible y desplegable en navegador mediante ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de dos redes de esqueleto: MotionBERT-Lite (DSTformer, grafo H36M-17) + ST-GCN++ (grafo COCO-17), ventanas de 16 poses, con regla de fusión y predicción selectiva |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 16 poses 2D por clasificación |
| Tipos de cuantizacion | No disponible; se distribuyen pesos safetensors y exportaciones ONNX |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Otra (`license: other`, identificador `mixed-see-model-card`), etiquetada como `research-only` |
| Formato de pesos | `model.safetensors` combinado y exportaciones ONNX (`motionbert.onnx`, `stgcn.onnx`); requiere además los checkpoints base `MB_lite.bin` y `stgcnpp_ntu60_hrnet_j.pth` |
| Pipeline | `video-classification` |
| Libreria | PyTorch |
| Modelo base | `walterzhu/MotionBERT` (relación: adapter) |

## Arquitectura y entrenamiento

El Sistema compone dos clasificadores de pose 2D. MotionBERT-Lite opera sobre el grafo H36M-17 y el flujo de joints de PYSKL ST-GCN++ sobre COCO-17; cada ventana cubre 16 poses. Ambos clasificadores producen etiquetas que se combinan mediante una regla de fusión que fija un umbral de incertidumbre de 0,2784 y una condición de fiabilidad; si no se satisface, la salida es `ABSTAIN`. El abanico de etiquetas es `FAIL`, `NEAR`, `PASS` y `ABSTAIN`. Una cabeza opcional de pose 3D estima ángulos articulares (hombro y codo derechos) de forma independiente cuando se procesa un vídeo.

El adaptador se puede reentrenar: refit de la última capa de ambas redes sobre clips o fotogramas propios, con comparación frente a los pesos liberados sobre sujetos excluidos del entrenamiento. La validación declarada se realizó sobre una cohorte de rehabilitación de hombro (4 participantes, 8 vídeos, 631 ventanas, semilla 0, esquema LOPO). La card también menciona una comprobación en datos públicos en la que el refit separó repeticiones correctas de incorrectas con AUC de 0,73 a 0,74 en sujetos no vistos. No se documentan el número de tokens ni la composición del dataset de entrenamiento original; los modelos base provienen de sus release respectivos (MotionBERT y ST-GCN++ preentrenado en NTU-60).

## Capacidades

- Clasificación de ejercicios de hombro en secuencias de vídeo (`video-classification`) a partir de poses 2D de una sola vista.
- Predicción selectiva: abstención explícita (`ABSTAIN`) ante desacuerdo entre clasificadores o incertidumbre alta.
- Estimación de pose 3D y cálculo de ángulos articulares (hombro y codo derechos) para visualización.
- Análisis de ventanas de 16 poses y fusión de dos representaciones de esqueleto (H36M-17 y COCO-17).
- Reentrenamiento del adaptador (última capa) sobre datos propios mediante `finetune.py` o el modo de entrenamiento en navegador del Playground.
- Exportación ONNX para integración en navegador.
- No es un modelo de lenguaje: no ofrece generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Seguimiento domiciliario del péndulo de Codman: el sistema clasifica `PASS`, `NEAR`, `FAIL` o `ABSTAIN` sobre grabaciones de teléfono, lo que permite al paciente o al fisioterapeuta recibir una segunda opinión sin equipamiento de mo-cap.
- Evaluación del ejercicio del palo en consulta: el modelo viene ajustado para esta tarea y puede integrarse en una aplicación web de laboratorio para revisar repeticiones y ángulos de hombro y codo.
- Adaptación a otros ejercicios de brazo: mediante refit de la última capa sobre clips propios, el adaptador extiende su uso a nuevos movimientos con una validación de AUC de 0,73 a 0,74 en sujetos no vistos.
- Tele-rehabilitación con revisión automática: la abstención reduce falsos positivos en triaje, indicando al clínico qué ventanas requieren revisión manual.
- Investigación biomecánica con cohortes: los ángulos 3D estimados y las etiquetas por ventana sirven como variables derivadas de vídeos de bajo coste.
- Prototipado en navegador: las exportaciones ONNX y `inference.js` permiten desplegar preprocessing y fusión en cliente sin subir vídeos.
- Educación en fisioterapia: el Playground muestra pose 2D, figura 3D rotatoria y probabilidades de fusión junto al vídeo del teléfono.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados: `verified: false`) para RehabMotion Fusion 3D (MotionBERT-Lite + ST-GCN++) sobre la cohorte de rehabilitación de hombro (4 participantes, 8 vídeos, 631 ventanas, semilla 0, LOPO):

| Metrica (fusion dinamica, cobertura 100%) | Valor |
|---|---|
| Balanced accuracy media por fold | 61,83 % |
| Balanced accuracy agrupada (pooled) | 57,19 % |
| Accuracy agrupada (pooled) | 79,87 % |
| Macro-F1 agrupada (pooled) | 0,5717 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM exacta: no disponible; la card no declara parámetros ni presupuesto de memoria.
- Tamaño del repositorio: 0,1 GB, lo que sugiere que la inferencia cabe en GPU de consumo (RTX 30/40) y previsiblemente en CPU, aunque no hay cifras oficiales.
- GPU recomendadas: al ser un pipeline de pose y grafos, no es necesario GPU de datacenter (A100/H100); opciones como RTX 4090, L4 o incluso CPU son plausibles, sin cifras de latencia publicadas.
- Despliegue: PyTorch (`fusion_bundle.py`, `finetune.py`), ONNX para navegador y Hugging Face Spaces; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Licencia | uso en rehab de hombro |
|---|---|---|---|---|
| RehabMotion Fusion 3D (este) | MotionBERT-Lite + ST-GCN++ con fusión y abstención | 16 poses | Otra, `research-only` | específico (péndulo, palo) |
| walterzhu/MotionBERT | Backbone de pose 3D/2D (DSTformer) | configuración por variante | según repositorio | no especializado |
| ST-GCN++ (PYSKL, NTU-60) | Reconocimiento de acciones de esqueleto | por ventana de frames | según PYSKL | no especializado |
| DSTformer / St-GCN clásicos | Alternativas de la misma familia | por ventana | varias | no disponible |

No se dispone de datos comparativos de rendimiento en la misma cohorte para el resto de modelos.

## Limitaciones y advertencias

- Cohorte muy pequeña (4 participantes, 8 vídeos, 631 ventanas): los resultados no son verificados y podrían no generalizar.
- Ángulos 3D estimados de una sola vista: la card indica que la estimación se midió contra captura de movimiento con error reproducido en su guía técnica; no sustituye a mo-cap de precisión.
- Licencia mixta (`research-only`, `mixed-see-model-card`): probable restricción de uso comercial; revisar la guía del autor antes de producción clínica.
- Sesgos: sin información sobre diversidad de personas, cámaras, iluminación; un único punto de vista de teléfono fijo.
- Riesgo de abstención frecuente: la regla de fusión devuelve `ABSTAIN` cuando la incertidumbre supera 0,2784 o la fiabilidad es cero; en el ejemplo incluido la salida es `ABSTAIN` por diseño.
- Dependencia de checkpoints externos: el archivo safetensors combinado requiere descargar `MB_lite.bin` y `stgcnpp_ntu60_hrnet_j.pth`.
- Idioma: solo inglés; no es un sistema de diálogo ni de texto.
- Uso clínico: no se declara validación regulatoria; tratarlo como herramienta de investigación y evaluación asistida.

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/3D-Computer-Vision
- Demo en Spaces: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Entrenamiento en navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Pesos: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Guía técnica y cita: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/blob/main/GUIDE.md
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MB_lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Repositorio PYSKL: https://github.com/kennymckormick/pyskl
- Documentación PYSKL ST-GCN++: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- GIF y figura de ejemplo: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/motion.gif y https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/skeleton.png
