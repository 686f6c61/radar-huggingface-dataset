# quynhphuong1209/pose-motionbert-stgcn

## Resumen

RehabMotion Fusion 3D es un modelo de clasificación de vídeo para análisis de movimiento de hombro en rehabilitación, desarrollado por el usuario de Hugging Face quynhphuong1209. Combina dos redes de movimiento preentrenadas —MotionBERT-Lite (basada en DSTFormer) y ST-GCN++ (de PYSKL)— para emitir una segunda opinión sobre un ejercicio de fisioterapia a partir de un vídeo grabado con un móvil.

El modelo resuelve un problema concreto: detectar si una repetición de ejercicio de hombro (por ejemplo, el péndulo de Codman o el ejercicio del palo) se ejecuta de forma correcta. Ambas redes leen poses 2D de ventanas de 16 fotogramas y fusionan sus predicciones de forma dinámica; cuando no hay acuerdo entre ellas o la incertidumbre supera un umbral, el modelo devuelve `ABSTAIN`, con salidas posibles `PASS`, `NEAR`, `FAIL` o `ABSTAIN`.

Es relevante porque aplica predicción selectiva a un dominio clínico de bajo margen de error: en lugar de forzar una clasificación, el sistema retiene la decisión cuando no es fiable. El repositorio ocupa 0,1 GB y está orientado exclusivamente a investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Fusión de MotionBERT-Lite (transformer DSTFormer) y ST-GCN++ (grafos espacio-temporales) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de 16 poses por muestra) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | other, `mixed-see-model-card`; etiqueta `research-only` |
| Formato de pesos | safetensors, PyTorch (`.bin`, `.pth`) y ONNX |

## Arquitectura y entrenamiento

El modelo es un ensamblaje de dos clasificadores preentrenados que operan sobre esqueletos 2D extraídos de vídeo. MotionBERT-Lite emplea el esqueleto H36M-17 y ST-GCN++ emplea el flujo de articulaciones COCO-17 de PYSKL; cada ventana cubre 16 poses. Las predicciones de ambos se combinan mediante una regla de fusión dinámica que aplica predicción selectiva: la salida es `ABSTAIN` si la incertidumbre supera 0,2784 o la fiabilidad es cero. Un cabezal de pose 3D opcional, independiente, estima ángulos articulares para visualización.

No se indica en la información disponible el número de tokens de entrenamiento ni la composición del dataset de preentrenamiento de los modelos base. El ajuste se realizó sobre una cohorte de rehabilitación de hombro con 4 participantes, 8 vídeos y 631 ventanas, evaluada con validación leave-one-participant-out (LOPO). La model card describe además un protocolo de reentrenamiento de la última capa en el navegador y una comprobación en datos públicos que separó repeticiones correctas de incorrectas con un AUC de 0,73 a 0,74 sobre personas no vistas.

## Capacidades

- Clasificación de vídeo de ejercicios de hombro en cuatro clases: `PASS`, `NEAR`, `FAIL` y `ABSTAIN`.
- Estimación de pose humana 2D a partir de vídeo de una única vista (móvil).
- Estimación opcional de ángulos articulares 3D mediante un modelo de pose separado.
- Fusión dinámica con predicción selectiva: rechaza la clasificación cuando las dos redes discrepan o la incertidumbre es alta.
- Soporte de reentrenamiento de la última capa de ambas redes con datos propios (proporcionado como herramienta del playground, no como capacidad del modelo en inferencia).
- Exportación a ONNX de ambos componentes para integración en navegador.
- Capacidades multilingües: solo inglés en los metadatos.
- No dispone de tool calling, agentes ni modo de razonamiento textual: es un modelo de visión, no de lenguaje.

## Casos de uso

- Seguimiento telerehabilitado de hombro: el paciente graba su ejercicio con el móvil y el modelo devuelve `PASS`, `NEAR`, `FAIL` o `ABSTAIN` por ventana de 16 poses, permitiendo al fisioterapeuta priorizar las repeticiones que requieren revisión.
- Validación de adherencia en ensayos clínicos: procesar vídeos de pacientes para cuantificar repeticiones correctas de ejercicios protocolizados como el péndulo de Codman o el palo.
- Aplicación móvil de fisioterapia con retroalimentación: integración vía ONNX en navegador o dispositivo para avisar al paciente cuando una repetición resulta dudosa o incorrecta.
- Triaje automático de vídeos de pacientes: gracias a la salida `ABSTAIN`, el sistema evita falsos positivos y solo escala al profesional los casos con confianza suficiente o discrepancia entre redes.
- Investigación en predicción selectiva aplicada a visión médica: el umbral de incertidumbre (0,2784) y la regla de fusión son un caso reproducible para estudiar compromisos entre cobertura y precisión.
- Reentrenamiento rápido para nuevos ejercicios de brazo: reajustar la última capa con clips propios (con AUC de 0,73-0,74 en la comprobación pública reportada) y desplegar el `model.safetensors` resultante.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la cohorte de rehabilitación de hombro (4 participantes, 8 vídeos, 631 ventanas, semilla 0, validación LOPO):

| Métrica | Valor |
|---|---|
| Exactitud equilibrada media por fold (%) | 61,83 |
| Exactitud equilibrada agrupada (%) | 57,19 |
| Exactitud agrupada (%) | 79,87 |
| Macro-F1 agrupada | 0,5717 |

Todas las métricas corresponden a fusión dinámica al 100 % de cobertura. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeño y apto para inferencia en CPU o GPU de gama baja; no se proporcionan cifras de parámetros ni VRAM estimada.
- Despliegue posible en GPU de consumo (RTX 3060 o superior) con alta probabilidad, aunque no hay datos confirmados.
- Opciones de despliegue: PyTorch (scripts del repositorio), ONNX Runtime (exportaciones `motionbert.onnx` y `stgcn.onnx` incluidas para navegador), y ejecución en el Space de Hugging Face.
- Latencia y throughput: no disponibles.
- Requiere descargar dos checkpoints externos (`MB_lite.bin` de walterzhu/MotionBERT y `stgcnpp_ntu60_hrnet_j.pth` de OpenMMLab) además del archivo safetensors combinado.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana / contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|
| RehabMotion Fusion 3D | Ensamblaje MotionBERT-Lite + ST-GCN++ | 16 poses | Exactitud agrupada 79,87 %; macro-F1 0,5717 | other / research-only |
| MotionBERT (base, walterzhu) | Transformer DSTFormer para pose 3D y movimiento | no disponible | no aplica (modelo base, sin cabezal de rehabilitación) | no disponible |
| ST-GCN++ (PYSKL) | GCN espacio-temporal para reconocimiento de acciones | ventana configurable | no aplica (modelo base) | no disponible |

No se conocen modelos comparables específicamente orientados a clasificación de ejercicios de rehabilitación de hombro en la información disponible.

## Limitaciones y advertencias

- Licencia restrictiva: etiqueta `research-only` y licencia `other` con nombre `mixed-see-model-card`; el uso comercial requiere revisar la model card y las licencias de los modelos base.
- Entrenamiento y evaluación con cohortes muy pequeñas (4 participantes, 8 vídeos, 631 ventanas): los resultados no garantizan generalización a otras poblaciones, ángulos de cámara o condiciones de iluminación.
- Solo entrenado para dos ejercicios (péndulo de Codman y ejercicio del palo); otros ejercicios requieren reentrenamiento de la última capa.
- Dependencia de pose 2D de una única vista: la oclusión, la ropa o el encuadre degradan la extracción de esqueleto.
- Salida `ABSTAIN` frecuente: la cobertura del 100 % reportada corresponde aun así a métricas de exactitud equilibrada moderadas (57-62 %), lo que indica confusión entre clases cercanas.
- Riesgo de uso clínico indebido: el modelo no es un dispositivo médico y no debe utilizarse para diagnóstico sin validación adicional.
- Solo metadatos en inglés.
- Requiere descargar checkpoints externos de terceros cuyas licencias no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/pose-motionbert-stgcn
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Playground de entrenamiento en navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Guía técnica y método de revisión: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/blob/main/GUIDE.md
- Pesos combinados: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/resolve/main/model.safetensors
- Ejemplo de poses: https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D/blob/main/example-poses.json
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint ST-GCN++ (OpenMMLab): https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Repositorio PYSKL (configuración ST-GCN++): https://github.com/kennymckormick/pyskl/blob/main/configs/stgcn%2B%2B/README.md
