# quynhphuong1209/3D-Deep-Learning-Computer-Vision

## Resumen

RehabMotion Fusion 3D es un modelo de visión por computador para el análisis de movimiento de hombro orientado a rehabilitación fisioterapéutica. Lo publica el usuario quynhphuong1209 en Hugging Face y combina dos redes preentrenadas de análisis de movimiento —MotionBERT-Lite y ST-GCN++— que operan sobre poses 2D extraídas de vídeo y producen una clasificación selectiva del ejercicio (etiquetas `PASS`, `NEAR`, `FAIL` o `ABSTAIN`) junto con una visualización esquelética 3D.

El modelo resuelve un problema concreto: dar una "segunda opinión" automática sobre si una repetición de un ejercicio de hombro (como el péndulo de Codman o el ejercicio del palo) se ejecuta correctamente, a partir de un único vídeo grabado con teléfono móvil. La fusión dinámica de los dos clasificadores permite abstenerse cuando la incertidumbre supera 0.2784 o la fiabilidad es nula, algo relevante en contextos clínicos donde una falsa seguridad es peor que no responder.

Es relevante ahora porque demuestra un flujo completo de extremo a extremo —preprocesado de pose, fusión selectiva, estimación de ángulos articulares 3D y ajuste fino en el navegador sin subir datos— para un caso de uso sanitario real. El repositorio ocupa 0.1 GB, se distribuye en safetensors y se apoya en el modelo base walterzhu/MotionBERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de dos redes de esqueleto: MotionBERT-Lite (transformer sobre poses H36M-17) y ST-GCN++ (grafo espacio-temporal, COCO-17), con regla de fusión selectiva |
| Parametros totales | No disponible (el recuento de parámetros de la API está sin verificar; no se infiere tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (cada ventana cubre 16 poses) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en |
| Licencia | other (mixed-see-model-card; etiqueta research-only en los tags) |
| Formato de pesos | safetensors (combinado), .bin (MotionBERT-Lite), .pth (ST-GCN++), ONNX para navegador y .npz para finetune |

## Arquitectura y entrenamiento

El sistema integra dos clasificadores que consumen poses 2D de una sola vista. MotionBERT-Lite trabaja sobre el layout H36M-17 y ST-GCN++ sobre el layout COCO-17 (extraído del flujo de joints de PYSKL). Cada ventana de entrada abarca 16 poses. Sobre las probabilidades de ambos clasificadores se aplica una regla de fusión dinámica que devuelve `ABSTAIN` cuando la incertidumbre supera 0.2784 o la fiabilidad es cero, y en caso contrario clasifica en `FAIL`, `NEAR` o `PASS`.

El modelo se presenta como adaptador del modelo base walterzhu/MotionBERT. Incluye además una cabeza de pose 3D separada que estima ángulos articulares cuando se procesa vídeo, y un flujo de ajuste fino que reentrena la última capa de ambas redes: bien en el navegador (pestaña Train del Playground, sin subir datos), bien mediante finetune.py a partir de un .npz. El autor indica que, en una comprobación sobre datos públicos, el ajuste separó repeticiones correctas de incorrectas con un AUC de 0.73 a 0.74 en personas no vistas en entrenamiento. No se detallan el número de tokens ni la composición del dataset de entrenamiento.

## Capacidades

- Clasificación de vídeo de ejercicios de hombro en cuatro etiquetas: `PASS`, `NEAR`, `FAIL` y `ABSTAIN` (predicción selectiva).
- Análisis de movimiento mediante fusión de dos clasificadores de esqueleto (MotionBERT-Lite + ST-GCN++).
- Estimación de ángulos articulares 3D de hombro y codo con una cabeza de pose 3D separada.
- Visualización esquelética 3D con vista rotatoria generada a partir de las posiciones simuladas.
- Flujo de ajuste fino de la última capa de ambas redes, entrenable en el navegador o con finetune.py.
- Exportación a ONNX (motionbert.onnx y stgcn.onnx) para integración en navegador.
- Soporte de vídeo de teléfono móvil de vista única como entrada.
- No dispone de generación de texto, tool calling, agentes ni capacidad multilingüe (solo inglés).

## Casos de uso

- Seguimiento domiciliario de rehabilitación de hombro: el modelo clasifica cada repetición del péndulo de Codman o del ejercicio del palo a partir de un vídeo de móvil, devolviendo `PASS`/`NEAR`/`FAIL` y `ABSTAIN` cuando no hay confianza suficiente, lo que evita falsos diagnósticos al paciente.
- Segunda opinión para fisioterapeutas: integrado en una ficha clínica, aporta una señal objetiva de ejecución que el profesional revisa junto al vídeo y al esqueleto 3D superpuesto.
- Adaptación a otros ejercicios de brazo: reentrenando la última capa con finetune.py o desde el navegador, el modelo se reutiliza para nuevos movimientos sin reentrenar las redes base.
- Análisis biomecánico con ángulos articulares: la cabeza de pose 3D estima ángulos de hombro y codo para comparar rangos de movimiento entre sesiones.
- Telemedicina con privacidad: el Playground permite ajustar el modelo en el navegador sin subir los vídeos del paciente, lo que encaja con requisitos de protección de datos sanitarios.
- Investigación en reconocimiento de acciones basado en esqueleto: el modelo sirve como referencia reproducible de fusión selectiva sobre layouts H36M-17 y COCO-17 con PYSKL y MotionBERT.
- Control de calidad en ensayos clínicos: la etiqueta `ABSTAIN` permite filtrar automáticamente las repeticiones ambiguas antes de que las revise un evaluador humano.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Contexto |
|---|---|---|
| Balanced accuracy (media por fold) | 61.83 % | Fusión dinámica al 100 % de cobertura, cohorte de hombro (4 participantes, 8 vídeos, 631 ventanas, seed 0, LOPO) |
| Balanced accuracy (pooled) | 57.19 % | Fusión dinámica al 100 % de cobertura, pooled |
| Accuracy (pooled) | 79.87 % | Fusión dinámica al 100 % de cobertura, pooled |
| Macro-F1 (pooled) | 0.5717 | Fusión dinámica al 100 % de cobertura, pooled |

Comprobación adicional declarada por el autor sobre datos públicos: AUC de 0.73 a 0.74 para separar repeticiones correctas de incorrectas en personas no vistas en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.1 GB, pero el tamaño exacto de pesos no está verificado y no se infiere VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (el modelo exporta a ONNX para navegador, lo que sugiere ejecución ligera en cliente, pero no se publican requisitos).
- Opciones de despliegue: Python con PyTorch (fusion_bundle.py, finetune.py), ONNX en navegador (motionbert.onnx, stgcn.onnx) y Hugging Face Spaces (RehabMotion-Playground).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| RehabMotion Fusion 3D | Fusión MotionBERT-Lite + ST-GCN++ (adaptador) | 16 poses por ventana | other (research-only en tags) | Hugging Face, Space y exportación ONNX |
| MotionBERT (walterzhu) | Transformer sobre poses | No disponible | No disponible en la información | Hugging Face (modelo base) |
| ST-GCN++ (PYSKL) | Grafo espacio-temporal | No disponible | No disponible en la información | Repositorio PYSKL / OpenMMLab |
| Modelos comparables de clasificación de rehabilitación | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la licencia es "other" con etiqueta research-only y licencia mixta (mixed-see-model-card); debe revisarse el texto completo antes de cualquier uso comercial o clínico.
- Cohorte muy pequeña: los benchmarks proceden de 4 participantes, 8 vídeos y 631 ventanas, con validación LOPO; los resultados son preliminares y no generalizan necesariamente a otras poblaciones.
- Balanced accuracy moderada (61.83 % media por fold; 57.19 % pooled), lo que indica capacidad limitada para distinguir clases minoritarias.
- Requiere los dos checkpoints originales (MB_lite.bin y stgcnpp_ntu60_hrnet_j.pth) descargados aparte para cargar el adaptador combinado.
- Depende de la calidad de la pose 2D extraída de una sola vista; oclusiones, ángulos de cámara adversos o iluminación deficiente degradan la entrada.
- Los ángulos 3D provienen de una cabeza de pose separada y de posiciones simuladas en la demo; el autor advierte de errores medidos frente a captura de movimiento.
- Idioma único (inglés) en metadatos; no hay soporte multilingüe documentado.
- Riesgo de alucinación no aplica como tal, pero sí de clasificación errónea cuando la fusión no se abstiene; en contexto clínico debe usarse como apoyo, nunca como diagnóstico autónomo.
- El resultado `ABSTAIN` es esperado en ejemplos como las 16 poses sintéticas incluidas; no debe interpretarse como fallo del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/3D-Deep-Learning-Computer-Vision
- Repositorio de pesos RehabMotion-Fusion-3D: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D
- Demo interactiva (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Entrenamiento en navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Configuración ST-GCN++ en PYSKL: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- MotionBERT ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- ST-GCN++ ONNX: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesado y fusión (inference.js): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
