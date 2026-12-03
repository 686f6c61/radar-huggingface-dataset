# triq0/lifeguard-drone-pose

## Resumen

Lifeguard Drone Pose es un conjunto de checkpoints de estimación de pose humana publicado por el usuario triq0 en Hugging Face, vinculado al proyecto Lifeguard Drone (repositorio de tarekmhmd), un asistente de vigilancia para piscinas. El modelo no es un modelo de lenguaje: es un detector de keypoints basado en YOLO11s-pose de Ultralytics, con 17 puntos clave en formato COCO, pensado para dibujar el esqueleto de nadadores sobre vídeo de vigilancia. El checkpoint adoptado en producción es el YOLO11s-pose oficial de Ultralytics entrenado sobre COCO-Pose, sin modificar; los otros cuatro checkpoints son experimentos de entrenamiento propios del proyecto que no fueron adoptados.

El modelo resuelve un subproblema concreto dentro de un pipeline mayor: detección de nadadores, seguimiento con ByteTrack, recorte de cada nadador rastreado y estimación de pose sobre el recorte. Los keypoints resultantes se usan solo para visualización en el panel del operador y para registro, con peso cero en el motor de riesgo. La relevancia actual es acotada: sirve como referencia reproducible de un componente de visión por computador en un sistema de seguridad acuática, no como modelo de propósito general.

El repositorio ocupa 0,1 GB, tiene 846 descargas y ninguna valoración. La licencia declarada es AGPL-3.0 con datos no verificados, lo que condiciona fuertemente su uso comercial. No hay información sobre idiomas ni sobre benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-pose (Ultralytics), detector de keypoints de una etapa |
| Parametros totales | no disponible (checkpoint de 20.373.161 bytes, aproximadamente 20 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | FP32 en el checkpoint adoptado; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 con datos no verificados (agpl-3.0-and-unverified-data) |
| Formato de pesos | .pt (PyTorch, Ultralytics); no se documentan safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint adoptado es el YOLO11s-pose oficial de Ultralytics, entrenado sobre COCO-Pose con resolución de entrada de 640 píxeles y metadatos de Ultralytics 8.2.100 (fecha 2024-09-25). Es un detector de una etapa que predice simultáneamente cajas de persona y 17 keypoints en esquema COCO. No fue entrenado ni ajustado por el proyecto Lifeguard: se usa byte a byte idéntico al original, con SHA-256 `1060bda4a27012060eca246f9b2adeea22eabb045a1e58f8d229be29b7ebc2ba`.

Los cuatro checkpoints experimentales del proyecto cubren destilación desde un profesor ViTPose, una pérdida consciente de puntos ignorados (E1), una variante que sitúa puntos desconocidos en el centro de la caja (E1b) y objetivos de confianza suavizados (E2). Ninguno superó los criterios de aceptación. La comparación cuantitativa se hizo contra keypoints de referencia generados por IA (ViTPose y colocación visual asistida), sin verdad terreno anotada por humanos, por lo que las cifras de concordancia no son precisión real verificada. En tiempo de ejecución se aplican recortes de las cajas rastreadas con un margen del 15 %, entrada de 320 píxeles, confianza de persona 0,25, un máximo de 8 pistas por fotograma y precisión FP32.

## Capacidades

- Estimación de pose humana con 17 keypoints en esquema COCO sobre recortes de personas.
- Detección de persona y keypoints en una sola pasada, adecuada para vídeo en tiempo real.
- Integración con seguimiento multiobjeto (ByteTrack) para asociar keypoints a cada pista.
- Funciona sobre vistas cenitales de piscina y, según la configuración, sobre vistas laterales con el detector Z5CC.
- Dibujo de esqueleto en panel de operador y registro de keypoints junto a la pista.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo de pensamiento, visión general, audio ni generación de texto.

## Casos de uso

- Visualización de esqueletos de nadadores en un panel de vigilancia: el modelo recibe recortes de cada pista de ByteTrack y devuelve 17 keypoints que se dibujan sobre el vídeo para que el operador humano interprete la escena.
- Registro y auditoría de incidentes: los keypoints se almacenan junto a la pista y permiten revisar a posteriori la postura del nadador en los fotogramas previos a una alerta, sin que el motor de riesgo los consulte.
- Prototipado de sistemas de seguridad acuática: sirve como componente de pose de referencia en un pipeline de detección, seguimiento y evaluación temporal de riesgo en piscinas.
- Investigación reproducible en estimación de pose sobre dominios acuáticos: los cuatro checkpoints experimentales permiten reproducir las comparaciones de destilación y pérdidas alternativas documentadas por el proyecto.
- Evaluación de modelos de pose en escenarios de oclusión parcial por agua: el recorte con margen del 15 % y la entrada a 320 píxeles ofrecen un punto de partida para medir degradación en vistas cenitales.
- Integración en drones de simulación: el proyecto contempla una respuesta de dron solo en simulación, donde la pose alimenta la representación visual del nadador, nunca la decisión de alerta.
- Docencia y demostraciones de YOLO11s-pose: al ser el checkpoint oficial sin modificar, sirve para ilustrar el flujo detección-pose en Ultralytics con un caso de uso realista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona comparaciones cualitativas y de concordancia contra keypoints de referencia generados por IA (ViTPose y colocación asistida), sin verdad terreno humana, y no proporciona cifras de precisión, mAP ni AUROC numéricos.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa unos 20 MB en FP32; la inferencia sobre recortes de 320 píxeles requiere muy poca memoria, del orden de menos de 1 GB incluyendo el runtime de Ultralytics y los buffers de vídeo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o superior permite procesar varios flujos a la vez. En entornos de servidor, A100 o H100 no aportan ventaja significativa para este tamaño de modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM; también puede ejecutarse en CPU para vídeo de baja resolución.
- Opciones de despliegue: Ultralytics (Python), exportación a ONNX, TensorRT o OpenVINO para producción; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. El proyecto limita a 8 pistas por fotograma y usa FP32, lo que sugiere un objetivo de tiempo real en vídeo de vigilancia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lifeguard Drone Pose (YOLO11s-pose) | no disponible (~20 MB) | no aplica | Pose 17 keypoints COCO | AGPL-3.0 con datos no verificados | Hugging Face, Ultralytics |
| YOLO11m-pose / YOLO11l-pose (Ultralytics) | no disponible | no aplica | Pose 17 keypoints COCO | AGPL-3.0 | Ultralytics |
| ViTPose (profesor usado en el proyecto) | no disponible | no aplica | Pose humana | no disponible en esta ficha | Repositorios académicos |
| MediaPipe Pose | no disponible | no aplica | Pose 33 keypoints | Apache 2.0 | Google |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada. La diferencia principal frente a MediaPipe es el esquema de 17 keypoints COCO y la integración nativa con el ecosistema Ultralytics; frente a ViTPose, el modelo adoptado es mucho más ligero y apto para tiempo real, a costa de menor precisión potencial.

## Limitaciones y advertencias

- No es un dispositivo de seguridad: la estimación de pose por sí sola no puede determinar ahogamiento y no sustituye a socorristas humanos.
- En el sistema Lifeguard la pose es solo visualización y registro; el motor de riesgo nunca lee los keypoints y la pose no puede generar alertas.
- Los cuatro checkpoints experimentales no están adoptados, no son aptos para producción y no se recomiendan como sustituto del modelo en tiempo de ejecución.
- Las comparaciones de keypoints se hicieron contra referencias generadas por IA, sin verdad terreno anotada por humanos; las cifras de concordancia no son precisión real verificada.
- La licencia AGPL-3.0 con datos no verificados impone obligaciones de copyleft y añade incertidumbre sobre la procedencia de los datos; conviene revisar la sección de licencia antes de cualquier uso comercial.
- El modelo solo se ha integrado en la configuración `configs/ai_z5cc_pose.yaml` con detector de vista lateral; ninguna configuración cenital (DDT) habilita la pose.
- La integración de pose subacuática se plantea solo como extensión futura y no está validada.
- No hay información sobre sesgos, idiomas ni robustez frente a oclusiones, reflejos o cambios de iluminación en el agua.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí de keypoints espurios con confianza baja en recortes ambiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/triq0/lifeguard-drone-pose
- Repositorio del proyecto Lifeguard Drone: https://github.com/tarekmhmd/lifeguard-drone-dataset-analysis
- Checkpoint oficial YOLO11s-pose de Ultralytics: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11s-pose.pt
- Sección de licencia y redistribución: https://huggingface.co/triq0/lifeguard-drone-pose/blob/main/README.md#licensing-and-redistribution
- Documentación de Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
