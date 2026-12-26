# quynhphuong1209/pose-motionbert-stgcn

## Resumen

RehabMotion Fusion 3D (MotionBERT-Lite + ST-GCN++) es un pipeline de vision por computador para el analisis de movimientos de rehabilitacion de hombro a partir de video grabado con un movil. Lo publica el usuario de Hugging Face quynhphuong1209 y combina dos redes preentrenadas de analisis de movimiento: MotionBERT-Lite (estimacion y clasificacion de pose 3D basada en DSTformer) y ST-GCN++ de PYSKL (reconocimiento de acciones basado en esqueletos en 2D). Ambas consumen secuencias de 16 poses y emiten una etiqueta de calidad del ejercicio entre `PASS`, `NEAR`, `FAIL` y `ABSTAIN`.

Su relevancia actual radica en el enfoque de prediccion selectiva: cuando los dos clasificadores discrepan o la incertidumbre supera un umbral de 0,2784, el sistema se abstiene en lugar de forzar una etiqueta. Esta caracteristica es critica en fisioterapia, donde un falso positivo o negativo puede afectar la progresion del paciente. El modelo incluye un cabezal opcional de pose 3D para estimar angulos articulares y se distribuye como adaptador sobre el checkpoint base walterzhu/MotionBERT, con licencia de uso exclusivamente investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos redes: MotionBERT-Lite (DSTformer, transformer espacio-temporal) para pose H36M-17 y ST-GCN++ (grafo espacio-temporal) para esqueleto COCO-17, con fusion dinamica y prediccion selectiva |
| Parametros totales | no disponible (el recuento de parametros de la model card no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 16 poses por muestra |
| Tipos de cuantizacion | no disponible (no se documentan pesos cuantizados; se mencionan exportaciones ONNX para navegador) |
| Idiomas soportados | en (etiquetas y documentacion en ingles) |
| Licencia | other, "mixed-see-model-card"; el tag research-only restringe el uso a investigacion |
| Formato de pesos | safetensors (model.safetensors), pytorch, ONNX (motionbert.onnx y stgcn.onnx para el playground), .npz para fine-tuning |

## Arquitectura y entrenamiento

El sistema es un pipeline hibrido de dos vias. La primera rama es MotionBERT-Lite, un DSTformer (dual-stream transformer) que procesa secuencias de poses 2D representadas en layout H36M-17 y que puede operar como clasificador o como estimador de pose 3D. La segunda rama es el modelo ST-GCN++ del joint stream de PYSKL, que procesa esqueletos COCO-17 mediante convoluciones sobre grafos espacio-temporales. Cada ventana cubre 16 poses. Un modulo de fusion dinamica combina las salidas probabilisticas de ambas ramas y aplica una regla de abstencion: si la incertidumbre supera 0,2784 o la fiabilidad es cero, se emite `ABSTAIN`.

En cuanto al entrenamiento, no se dispone de datos detallados sobre tokens, composicion del dataset ni si se uso RLHF o DPO, que ademas no aplican a este tipo de modelo. El adaptador se ha reentrenado sobre un cohorte de rehabilitacion de hombro con 4 participantes, 8 videos y 631 ventanas, evaluado con validacion leave-one-participant-out (LOPO) con semilla 0. Los tags indican base_model walterzhu/MotionBERT y base_model_relation adapter: se reutilizan los checkpoints originales MB_lite.bin y stgcnpp_ntu60_hrnet_j.pth y se aporta un adaptador combinado. Se documenta ademas un ajuste de ultima capa evaluado sobre datos publicos, con AUC de 0,73 a 0,74 para separar repeticiones correctas de incorrectas en sujetos no vistos. El repositorio incluye un cabezal separado de pose 3D para estimar angulos articulares del hombro y del codo, y una tabla en la model card compara esos angulos con captura de movimiento.

## Capacidades

- Clasificacion de video de ejercicios de rehabilitacion de hombro (referencia: ejercicio de pendulo de Codman y de palo), por ventanas de 16 poses.
- Estimacion de pose 2D en dos layouts (H36M-17 y COCO-17) a partir de un unico punto de vista.
- Estimacion opcional de pose 3D y angulos articulares de hombro y codo cuando se procesa video completo.
- Prediccion selectiva con cuatro etiquetas (`PASS`, `NEAR`, `FAIL`, `ABSTAIN`) y regla de abstencion por incertidumbre superior a 0,2784.
- Alguna capacidad de adaptacion mediante reentrenamiento de la ultima capa de ambas redes; la model card describe un ajuste que separa repeticiones correctas de incorrectas con AUC de 0,73 a 0,74 en sujetos no vistos.
- Entrenamiento en navegador desde la pestana Train del Playground, sin subida de datos, con exportacion de model.safetensors o .npz para fine-tuning posterior.
- Exportacion ONNX para integracion en navegador (motionbert.onnx, stgcn.onnx e inference.js).
- No se documentan capacidades de generacion de texto, razonamiento general, matematicas, tool calling ni agentes; el modelo es exclusivamente de vision de movimiento.

## Casos de uso

- Evaluacion remota de fisioterapia: el paciente graba el ejercicio con el movil y el pipeline devuelve una etiqueta de calidad; la abstención evita indicar correcciones cuando la confianza es baja, algo crítico en telemedicina.
- Retroalimentacion en tiempo real en aplicaciones de rehabilitacion: la exportacion ONNX y el procesado por ventanas de 16 poses permiten ejecutar el cliente en navegador con un modelo de ~0,1 GB de repositorio.
- Analisis biomecanico de angulos articulares: el cabezal de pose 3D estima angulos de hombro y codo y permite comparar la trayectoria del paciente con rangos de referencia.
- Investigacion clínica con cohortes pequenas: el flujo de validacion LOPO y la semilla fija documentadas facilitan reproducir estudios con 4 a 8 participantes y 631 ventanas.
- Adaptacion a nuevos ejercicios de miembro superior: reentrenando solo la ultima capa se ajusta el modelo a un ejercicio distinto; el autor documenta separacion correcta/incorrecta con AUC de 0,73 a 0,74 en sujetos no vistos.
- Desarrollo de aplicaciones mHealth offline: el flujo de descarga del repositorio (~0,1 GB) y las dependencias Python permiten desplegar en equipos locales sin enviar video a servidores.
- Pruebas de integracion continua de pipelines de vision: los archivos example-poses.json y el script de carga fusion_bundle.py sirven como pruebas de regresion deterministas (la salida esperada para el ejemplo es `ABSTAIN`).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados) sobre el Shoulder Rehab Cohort (4 participantes, 8 videos, 631 ventanas, semilla 0, validacion LOPO), para RehabMotion Fusion 3D con fusion dinamica al 100 % de cobertura:

| Metrica | Valor |
|---|---|
| Balanced accuracy media por fold (%) | 61,83 |
| Balanced accuracy pooled (%) | 57,19 |
| Accuracy pooled (%) | 79,87 |
| Macro-F1 pooled | 0,5717 |
| AUC (ajuste de ultima capa, datos publicos, sujetos no vistos) | 0,73 a 0,74 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no son aplicables a esta modalidad. Tampoco se han declarado comparativas con otros modelos de analisis de movimiento en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numerica; el repositorio ocupa 0,1 GB y el autor indica que el recuento de parametros no esta verificado, por lo que no se debe inferir tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponibles; el pipeline procesa ventanas de 16 poses con dos redes pequenas y dispone de exportacion ONNX, lo que sugiere ejecucion viable en CPU y GPU de gama media, pero el autor no publica requisitos especificos.
- Cabe en GPU consumer: no confirmado de forma explicita; por el tamano del repositorio (0,1 GB) y la arquitectura liviana de MotionBERT-Lite y ST-GCN++, es plausible que si, aunque no se dispone de datos verificados.
- Opciones de despliegue: PyTorch (fusion_bundle.py y finetune.py), ONNX Runtime en navegador (motionbert.onnx, stgcn.onnx, inference.js), Hugging Face Spaces (RehabMotion-Playground) y descarga via Hugging Face CLI. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Fusion 3D (este modelo) | no disponible (repo de 0,1 GB) | 16 poses por ventana | Clasificacion de ejercicio de hombro + pose 3D | other / research-only | Hugging Face + Playground + ONNX |
| MotionBERT (walterzhu) | no disponible | secuencias de pose 2D/3D (DSTformer) | Estimacion de pose 3D y reconocimiento | no disponible | Hugging Face |
| PYSKL ST-GCN++ (NTU60 HRNet) | no disponible | esqueleto COCO-17 | Reconocimiento de acciones | no disponible | OpenMMLab / PYSKL |
| Otros clasificadores de rehabilitacion | no disponible | no disponible | Clasificacion ergonomica/ejercicio | no disponible | no disponible |

Los dos primeros son los modelos base que este adaptador reutiliza; la comparacion se limita a esos porque no se han identificado otros modelos equivalentes en la informacion disponible.

## Limitaciones y advertencias

- Licencia de tipo "other" con tag research-only y licencia mixta: no hay autorizacion explicita para uso comercial; cualquier despliegue en producto requiere revisar la model card y los terminos de los modelos base.
- Cohortes muy pequenas: los benchmarks declarados provienen de 4 participantes, 8 videos y 631 ventanas; el balanced accuracy pooled (57,19 %) y el macro-F1 (0,5717) son bajos, por lo que el modelo no es fiable como unico criterio clinico.
- Sesgo de dominio: solo se documenta el ejercicio de palo y el pendulo de Codman como uso directo; para otros ejercicios requiere reajuste de la ultima capa y el AUC reportado para esa adaptacion es de 0,73 a 0,74, no suficiente para uso autonomo.
- Dependencia de pose 2D desde un unico punto de vista: la estimacion puede degradarse con oclusiones, ropa holgada, mala iluminacion o camara no fija.
- Riesgo de alucinacion en el sentido de falsas etiquetas: se mitiga con la regla de abstencion, pero el ejemplo incluido en la model card devuelve `ABSTAIN`, lo que sugiere una cobertura efectiva inferior al 100 % en casos reales.
- Idiomas: solo se documenta ingles; no se describe soporte multilingue en las etiquetas ni en la interfaz.
- Datos de hardware y latencia ausentes: el autor no publica requisitos de VRAM, GPU recomendadas ni throughput, por lo que la planificacion de despliegue requiere medidas propias.
- Los resultados del model-index aparecen marcados como no verificados por el autor; no se han reproducido de forma independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/quynhphuong1209/pose-motionbert-stgcn
- Repositorio de pesos alternativo citado en la model card: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D
- Playground interactivo: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Entrenamiento en navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MB_lite.bin: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++ (PYSKL, NTU60 HRNet): https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Repositorio PYSKL: https://github.com/kennymckormick/pyskl
- Configuracion ST-GCN++ en PYSKL: https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
- Guia tecnica: GUIDE.md en el repositorio del modelo
- Archivos auxiliares del playground: motionbert.onnx, stgcn.onnx, inference.js en https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
