# quynhphuong1209/motionbert-stgcn-cross-topology-selective-fusion-3d

## Resumen

RehabMotion Fusion 3D (MotionBERT-Lite + ST-GCN++) es un modelo de clasificación de vídeo y análisis de movimiento orientado a la rehabilitación de hombro, publicado por el usuario quynhphuong1209 en Hugging Face. Combina dos redes preentrenadas de estimación y reconocimiento de pose —MotionBERT-Lite (arquitectura DSTFormer, base de walterzhu/MotionBERT) y ST-GCN++ de PYSKL entrenado sobre NTU-60— como adaptadores sobre checkpoints congelados, y añade una regla de fusión selectiva que devuelve la etiqueta `ABSTAIN` cuando ambos clasificadores discrepan o la incertidumbre supera 0,2784.

El modelo resuelve un problema concreto de fisioterapia: a partir de una pose 2D extraída de un vídeo de móvil de una sola vista, clasifica la ejecución de ejercicios de hombro (por ejemplo, el péndulo de Codman o el ejercicio de la pica) en cuatro etiquetas (`PASS`, `NEAR`, `FAIL`, `ABSTAIN`) y, de forma opcional, estima ángulos articulares 3D mediante una cabeza de pose separada. Está pensado para funcionar como segunda opinión automática en un flujo clínico o de telerehabilitación, y declara explícitamente la abstención como comportamiento esperado cuando no hay evidencia suficiente.

Es relevante ahora porque propone un patrón de "fusión selectiva" entre dos backbones de distinta topología y distinto conjunto de articulaciones (H36M-17 y COCO-17) que evita forzar una única predicción en casos dudosos, algo poco común en clasificación de acciones basadas en esqueleto. El modelo se distribuye con licencia mixta restringida a investigación, con la etiqueta `research-only`, y su entrenamiento y evaluación se han realizado sobre cohortes muy pequeñas (4 participantes, 8 vídeos, 631 ventanas), por lo que debe tratarse como una prueba de concepto y no como un dispositivo clínico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de dos backbones de clasificación sobre esqueleto: MotionBERT-Lite (DSTFormer, estimación de pose 3D/2D) y ST-GCN++ (red convolucional espacio-temporal sobre grafo de esqueleto, PYSKL); cabeza de pose 3D opcional separada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | Ventana de 16 poses consecutivas por muestra (entrada de secuencia temporal; no es un contexto de texto) |
| Tipos de cuantizacion | no disponible (se ofrecen exportaciones ONNX para navegador; no se documentan cuantizaciones GGUF, INT8 ni INT4) |
| Idiomas soportados | en (etiqueta declarada; el modelo procesa pose, no texto) |
| Licencia | other (`mixed-see-model-card`, con restricción `research-only`; consultar la model card y la licencia de los checkpoints base) |
| Formato de pesos | safetensors (bundle combinado `model.safetensors`), `.pth` para checkpoints base, ONNX para integración en navegador y `.npz` para reentrenamiento |

## Arquitectura y entrenamiento

La arquitectura es un ensamblado de dos clasificadores preentrenados que operan sobre representaciones de esqueleto 2D extraídas de una única vista de cámara. MotionBERT-Lite usa el conjunto de 17 articulaciones H36M-17 y ST-GCN++, adaptado del checkpoint oficial de NTU-60 x-sub con HRNet, usa el conjunto COCO-17. Ambos reciben ventanas de 16 poses y producen una clasificación del ejercicio; la decisión final se obtiene por una regla de fusión que combina probabilidades y devuelve `ABSTAIN` cuando la incertidumbre supera 0,2784 o la fiabilidad es nula. Adicionalmente, una cabeza de pose 3D independiente estima los ángulos articulares para la visualización.

Los backbones base están congelados y el repositorio publica adaptadores (etiquetados como `base_model:adapter`) que se cargan junto a los checkpoints originales `MB_lite.bin` y `stgcnpp_ntu60_hrnet_j.pth`. El ajuste a nuevos ejercicios se realiza reentrenando la última capa, tanto en local (`finetune.py`) como en el navegador a través de la pestaña de entrenamiento del Playground. La cohorte de referencia usada para evaluación es muy reducida: 4 participantes, 8 vídeos, 631 ventanas, con validación cruzada *leave-one-participant-out* (LOPO) y semilla 0. En una comprobación con datos públicos, el ajuste de la última capa separó repeticiones correctas de incorrectas con un AUC de 0,73 a 0,74 en personas no vistas durante el entrenamiento, según declara el autor.

## Capacidades

- Clasificación de ejercicios de rehabilitación de hombro en cuatro etiquetas: `PASS`, `NEAR`, `FAIL` y `ABSTAIN`.
- Análisis de movimiento a partir de pose 2D de una sola vista en vídeo, con ventanas de 16 poses.
- Fusión selectiva de dos clasificadores con topologías de esqueleto distintas (H36M-17 y COCO-17).
- Estimación opcional de ángulos articulares 3D (hombro y codo) mediante una cabeza de pose separada.
- Detección explícita de incertidumbre: el modelo se abstiene en lugar de emitir una etiqueta forzada.
- Reentrenamiento de la última capa para adaptarlo a otros ejercicios de brazo, en local o en navegador sin subir datos.
- Exportación a ONNX de ambos backbones y del código de preprocesado y fusión para ejecución en cliente.
- Soporte de evaluación LOPO (leave-one-participant-out) con métricas declaradas de balanced accuracy, accuracy y macro-F1.
- No dispone de generación de texto, tool calling, agentes, visión general, audio ni capacidades multilingües: es un clasificador de secuencias de pose específico de dominio.

## Casos de uso

- Telerehabilitación de hombro domiciliaria: el paciente graba el ejercicio con el móvil y el sistema devuelve `PASS`, `NEAR`, `FAIL` o `ABSTAIN` como orientación; la abstención evita falsos positivos cuando la pose es ambigua y el fisioterapeuta revisa solo esos casos.
- Segunda opinión para fisioterapia presencial: el clínico graba al paciente durante el ejercicio y contrasta su valoración con la clasificación automática, usando la ventana de 16 poses para muestrear repeticiones individuales.
- Monitorización de adherencia en estudios de investigación: el modelo procesa lotes de vídeos de la cohorte y registra la distribución de etiquetas por participante y sesión, con la salvedad de que la cohorte de evaluación es de 4 participantes.
- Prototipado rápido en navegador: gracias a las exportaciones ONNX y al Playground, un desarrollador puede probar el pipeline de preprocesado, clasificación y visualización 3D sin instalar PyTorch ni subir vídeos a servidores.
- Adaptación a nuevos ejercicios de brazo: reentrenando la última capa con clips propios (por ejemplo, elevación lateral o rotaciones externas) se obtiene un bundle `.safetensors` o `.npz` listo para `fusion_bundle.py`, con comparación frente a los pesos publicados en sujetos no vistos.
- Análisis biomecánico exploratorio: la cabeza de pose 3D separada estima ángulos de hombro y codo para visualizar rangos de movimiento en una figura 3D giratoria, útil para educación clínica y generación de diagramas.
- Control de calidad de datos de captura: usar `ABSTAIN` como indicador de baja fiabilidad de la pose para filtrar automáticamente vídeos mal grabados antes de entrenar modelos propios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados). Tarea: *Shoulder exercise reference agreement*, tipo `video-classification`. Conjunto: Shoulder Rehab Cohort (4 participantes, 8 vídeos, 631 ventanas, semilla 0, validación LOPO).

| Métrica | Valor | Condición |
|---|---|---|
| Balanced accuracy, media de pliegues (%) | 61,83 | Fusión dinámica a 100 % de cobertura |
| Balanced accuracy, agrupada (%) | 57,19 | Fusión dinámica a 100 % de cobertura |
| Accuracy, agrupada (%) | 79,87 | Fusión dinámica a 100 % de cobertura |
| Macro-F1, agrupado | 0,5717 | Fusión dinámica a 100 % de cobertura |

El autor indica además un AUC de 0,73 a 0,74 en la separación de repeticiones correctas frente a incorrectas sobre datos públicos, evaluando con personas fuera del entrenamiento. No se han publicado en la información disponible resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estándar de LLM, por no ser aplicables a este modelo. No hay datos de benchmarks frente a modelos alternativos de fusión o de reconocimiento de acciones en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,1 GB, pero se trata de adaptadores y utilidades; los checkpoints base (`MB_lite.bin` y `stgcnpp_ntu60_hrnet_j.pth`) se descargan por separado y el autor no publica su tamaño ni el consumo de memoria.
- El dato de "alcance del recuento de parámetros sin verificar" no permite inferir tamaño de pesos ni VRAM, según se indica en la información disponible.
- GPU recomendadas: no disponible. Al tratarse de redes de reconocimiento de pose y ST-GCN sobre ventanas de 16 poses, es esperable que quepan en GPU de consumo, pero no hay mediciones publicadas.
- Cabe en GPU de consumo: no confirmado por el autor.
- Opciones de despliegue: PyTorch en local (`fusion_bundle.py`, `finetune.py`) y exportación a ONNX para ejecución en navegador; el Playground de Hugging Face Spaces demuestra el despliegue web. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Preprocesado: requiere un extractor de pose 2D externo que produzca los esqueletos H36M-17 y COCO-17 antes de la inferencia; el modelo no incluye el detector de persona.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D (este modelo) | Fusión MotionBERT-Lite + ST-GCN++ con abstención | Pose 2D de una vista, 16 poses por ventana | 16 poses | other, uso solo de investigación | Hugging Face, ONNX y Playground |
| walterzhu/MotionBERT | Estimación/recuperación de pose 3D con DSTFormer | Pose 2D H36M-17 | Secuencias de pose; valor concreto no disponible | no disponible | Hugging Face (modelo base) |
| PYSKL ST-GCN++ NTU-60 x-sub HRNet | Reconocimiento de acciones esquelético (COCO-17) | Pose 2D COCO-17 | Valor concreto no disponible | licencia del proyecto MMAction2/PYSKL | OpenMMLab, Hugging Face |
| Otros clasificadores de acción esquelética (p. ej. PoseC3D, CTR-GCN) | Clasificación de acciones sobre esqueleto | Pose 2D | Valor concreto no disponible | no disponible | Repositorios de investigación |

No hay comparativas de rendimiento publicadas entre este modelo y alternativas del mismo dominio; la tabla recoge únicamente las características estructurales conocidas de los modelos base y de familias próximas.

## Limitaciones y advertencias

- Licencia: etiqueta `research-only` y `mixed-see-model-card`; el uso comercial no está autorizado sin revisar previamente las condiciones de la model card y de los checkpoints base (MotionBERT y PYSKL/OpenMMLab).
- Cohorte de evaluación muy pequeña: 4 participantes, 8 vídeos y 631 ventanas. La balanced accuracy agrupada es de 57,19 % y el macro-F1 de 0,5717, lo que indica un rendimiento moderado y un fuerte riesgo de sobreajuste al conjunto de referencia.
- El modelo devuelve `ABSTAIN` con frecuencia cuando la incertidumbre supera 0,2784 o la fiabilidad es nula; es el comportamiento esperado en el ejemplo incluido (16 poses sintéticas) y no debe interpretarse como un fallo, pero reduce la cobertura de predicciones en producción.
- Requiere una pose 2D de calidad obtenida de una sola vista; oclusiones, ángulos de cámara no previstos o detecciones de pose erróneas degradan la clasificación y pueden provocar abstenciones o etiquetas incorrectas.
- Ángulos 3D: el autor ha comparado los ángulos articulares frente a captura de movimiento, pero las cifras de error no están incluidas en la información disponible; la estimación 3D es una ayuda visual y no una medición clínica certificada.
- Sesgos conocidos: no documentados. Al entrenarse con una cohorte mínima de 4 participantes, la generalización a otras poblaciones, morfologías o lesiones no está establecida.
- No es un dispositivo médico ni sustituye la valoración de un profesional sanitario; su salida no debe usarse como diagnóstico.
- No procesa texto ni admite etiquetas conversacionales o de razonamiento; la etiqueta de idioma `en` es declarativa y no implica soporte multilingüe.
- Los resultados de la model card están marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/motionbert-stgcn-cross-topology-selective-fusion-3d
- Espacio de demostración (Playground): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Pestaña de entrenamiento en navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Pesos combinados (safetensors): https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Guía técnica (GUIDE.md): incluida en el repositorio del modelo
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++ NTU-60 HRNet: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Repositorio PYSKL: https://github.com/kennymckormick/pyskl
- Configuración ST-GCN++ en PYSKL: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- Exportaciones ONNX: MotionBERT (https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx), ST-GCN++ (https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx) y preprocesado/fusión (https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js)
- GIF de demostración: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/skeleton.png
