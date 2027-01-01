# quynhphuong1209/motionbert-stgcn-cross-topology-selective-fusion-3d

## Resumen

RehabMotion Fusion 3D es un modelo de análisis de movimiento 3D orientado a la rehabilitación de hombro, publicado por el usuario quynhphuong1209 en Hugging Face. Combina dos redes de movimiento preentrenadas, MotionBERT-Lite (arquitectura DSTFormer sobre esqueletos H36M-17) y ST-GCN++ (sobre COCO-17), que operan sobre poses 2D extraídas de vídeos de un solo plano y fusionan sus predicciones mediante una regla selectiva que puede emitir la etiqueta `ABSTAIN` cuando las redes discrepan o la incertidumbre supera un umbral.

El modelo está pensado para clasificar ventanas de movimiento en cuatro clases (`FAIL`, `NEAR`, `PASS` y `ABSTAIN`) en ejercicios de hombro como el péndulo de Codman y el ejercicio del palo. Se apoya en el modelo base walterzhu/MotionBERT y añade un adaptador de fusión selectiva entrenado sobre una cohorte pequeña de rehabilitación (4 participantes, 8 vídeos, 631 ventanas). Su relevancia actual radica en que propone un pipeline completo de análisis biomecánico con vídeo de móvil, incluyendo estimación de ángulos articulares 3D y una interfaz web para entrenar la última capa en el navegador, aunque su alcance es estrictamente de investigación.

El repositorio ocupa 0,1 GB, se distribuye como pesos safetensors y checkpoints PyTorch, y el autor lo etiqueta explícitamente como `research-only`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión de MotionBERT-Lite (DSTFormer) y ST-GCN++ (PYSKL), con regla de predicción selectiva |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las ventanas de entrada cubren 16 poses) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other (mixed-see-model-card) |
| Formato de pesos | safetensors, checkpoints PyTorch (.bin, .pth) y ONNX en la demo |

## Arquitectura y entrenamiento

El modelo combina dos ramas de clasificación de movimiento a partir de secuencias de poses 2D. La primera rama es MotionBERT-Lite, un transformer de doble flujo (DSTFormer) que procesa esqueletos en formato H36M-17; la segunda es ST-GCN++, la implementación de PYSKL con stream conjunto en COCO-17. Cada ventana de análisis comprende 16 poses. Ambas ramas producen predicciones que se agregan mediante una fusión dinámica; la regla selectiva retiene la etiqueta cuando la incertidumbre es baja (umbral 0,2784) y la fiabilidad distinta de cero, y en caso contrario devuelve `ABSTAIN`, junto con las clases `FAIL`, `NEAR` y `PASS`.

Existe además un cabezal opcional de pose 3D separado que estima ángulos articulares (hombro y codo derechos) para la visualización en un visor 3D giratorio. El entrenamiento del adaptador se realizó sobre una cohorte de rehabilitación de hombro (4 participantes, 8 vídeos, 631 ventanas, semilla 0, validación LOPO) y el autor indica que se pueden reajustar las últimas capas de ambas redes sobre datos propios desde la pestaña "Train" del Playground, sin subir datos a ningún servidor.

## Capacidades

- Clasificación de ventanas de movimiento de hombro en cuatro clases (`FAIL`, `NEAR`, `PASS`, `ABSTAIN`).
- Detección de la incertidumbre y abstención explícita cuando las dos ramas discrepan o la fiabilidad es nula.
- Estimación de ángulos articulares 3D de hombro y codo a partir de vídeo de un solo plano mediante un cabezal de pose independiente.
- Procesamiento de poses 2D en dos layouts (H36M-17 y COCO-17) con ventanas de 16 poses.
- Soporte para reajustar la última capa de ambas redes sobre nuevos ejercicios o participantes y obtener un `model.safetensors` o un `.npz` para `finetune.py`.
- Integración en navegador mediante exportaciones ONNX (MotionBERT y ST-GCN++) y un script `inference.js` de preprocesado y fusión.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales más allá del vídeo de entrada.

## Casos de uso

- Seguimiento de ejercicios de rehabilitación de hombro (péndulo de Codman y palo): el modelo clasifica cada ventana de 16 poses en `PASS`, `NEAR` o `FAIL`, y emite `ABSTAIN` cuando la señal no es fiable, lo que permite avisar al paciente sin forzar una valoración errónea.
- Revisión remota por fisioterapeuta: se graba vídeo con un móvil fijo y se obtiene una segunda opinión automática sobre la calidad de cada repetición, con abstención en casos dudosos para que el profesional decida.
- Readaptación a otros ejercicios de brazo: reajustando la última capa de MotionBERT-Lite y ST-GCN++ sobre clips propios (desde el Playground o con `finetune.py`), se obtiene un clasificador específico para el nuevo movimiento.
- Análisis biomecánico con ángulos 3D: el cabezal de pose estima ángulos de hombro y codo para un visor 3D giratorio, útil para documentar el rango articular durante la sesión.
- Prototipado en navegador sin backend: las exportaciones ONNX y `inference.js` permiten ejecutar la preprocesado y la fusión localmente en una web, evitando el envío de vídeos a servidores.
- Investigación sobre predicción selectiva en visión por computador: el umbral de incertidumbre (0,2784) y la etiqueta `ABSTAIN` sirven como caso de estudio de modelos que rechazan predecir cuando la fiabilidad es baja.
- Detección de repeticiones incorrectas en cohortes pequeñas: sobre datos públicos el autor reporta una AUC de 0,73 a 0,74 para separar repeticiones correctas e incorrectas en personas no vistas en entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados) sobre la cohorte de rehabilitación de hombro (4 participantes, 8 vídeos, 631 ventanas, semilla 0, LOPO), con fusión dinámica al 100 % de cobertura:

| Metrica | Valor |
|---|---|
| Balanced accuracy media por fold (%) | 61,83 |
| Balanced accuracy agrupada (%) | 57,19 |
| Accuracy agrupada (%) | 79,87 |
| Macro-F1 agrupado | 0,5717 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no infiere tamaño de pesos ni VRAM a partir del recuento de parámetros y el repositorio ocupa 0,1 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia en Python con `fusion_bundle.py` y `finetune.py`; exportaciones ONNX para ejecución en navegador con `inference.js`; demo interactiva en Hugging Face Spaces (RehabMotion-Playground).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D | Fusión MotionBERT-Lite + ST-GCN++ con predicción selectiva | no disponible | Ventanas de 16 poses | other (mixed-see-model-card), research-only | Hugging Face y Spaces |
| MotionBERT (walterzhu/MotionBERT) | Estimación de pose 3D y representación de movimiento (DSTFormer) | no disponible | no disponible | no disponible | Hugging Face |
| ST-GCN++ (PYSKL) | Reconocimiento de acciones basado en esqueleto | no disponible | no disponible | no disponible | GitHub / OpenMMLab |

Los datos de parámetros, contexto y licencia de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other` con nombre `mixed-see-model-card` y etiqueta `research-only`: no se autoriza el uso comercial sin revisar los términos de la model card y de los modelos base (walterzhu/MotionBERT y PYSKL ST-GCN++).
- Cohorte de validación muy pequeña (4 participantes, 8 vídeos, 631 ventanas): la balanced accuracy agrupada es del 57,19 %, lo que indica un rendimiento limitado y posible sobreajuste a los participantes de entrenamiento.
- El modelo clasifica únicamente los ejercicios del péndulo de Codman y el palo como viene publicado; para otros movimientos requiere reajuste de la última capa.
- Riesgo de alucinación en el sentido de falsos `PASS` o `FAIL`: la regla de abstención reduce el riesgo pero depende del umbral 0,2784 y de la fiabilidad, y no elimina errores cuando ambas ramas coinciden en una predicción incorrecta.
- Solo admite inglés como idioma declarado y no incluye capacidades de texto ni de razonamiento.
- La estimación de ángulos 3D depende de un cabezal de pose separado y de una vista única; el autor recomienda comparar contra captura de movimiento, cuyos errores se documentan en la guía técnica.
- Los resultados de benchmark declarados no están verificados (`verified: false`) y no deben tratarse como cifras de referencia sin reproducirlos.
- No hay datos publicados de VRAM, latencia ni throughput, por lo que el dimensionamiento de despliegue debe medirse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/motionbert-stgcn-cross-topology-selective-fusion-3d
- Demo interactiva (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Playground para entrenamiento: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Pesos safetensors: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Repositorio PYSKL: https://github.com/kennymckormick/pyskl
- Exportación ONNX de MotionBERT: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/motionbert.onnx
- Exportación ONNX de ST-GCN++: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/stgcn.onnx
- Preprocesado y fusión en JavaScript: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground/blob/main/inference.js
- Guía técnica: GUIDE.md (dentro del repositorio del modelo)
- Ejemplo animado: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/skeleton.png
