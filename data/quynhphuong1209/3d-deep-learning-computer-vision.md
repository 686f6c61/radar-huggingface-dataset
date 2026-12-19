# quynhphuong1209/3D-Deep-Learning-Computer-Vision

## Resumen

Este repositorio, publicado por el usuario quynhphuong1209, no contiene un modelo de lenguaje sino dos adaptadores de visión por computador entrenados para evaluar la calidad de ejercicios de rehabilitación de hombro (péndulo de Codman y ejercicios con bastón o polea) a partir de secuencias cortas de poses 2D. Forma parte de un proyecto de investigación de la Trường Đại học Y tế Công cộng (HUPH) y se apoya en dos backbones preentrenados: MotionBERT-Lite (transformer DSTformer para estimación de pose 3D) y ST-GCN++ (red convolucional de grafos para reconocimiento de acciones esqueléticas).

La entrada es una ventana de 16 poses 2D consecutivas de una persona, y la salida son logits para tres clases (`FAIL`, `NEAR`, `PASS`) que describen la calidad global de la ventana. El adaptador sobre MotionBERT ajusta la última capa DSTformer, la normalización final, la capa pre-logits y una cabeza de 3 clases (3.302.917 parámetros, 13 MB); el adaptador sobre ST-GCN++ ajusta los últimos 3 bloques de grafo y la cabeza (1.032.100 parámetros, 4 MB).

El interés actual es metodológico: demuestra un flujo completo desde vídeo bruto hasta pesos ajustados con validación leave-one-patient-out, e ilustra el uso de representaciones "3D" (lifting de keypoints 2D a 3D) para clasificar calidad de movimiento sin emitir coordenadas 3D ni ángulos articulares. Los resultados son moderados (exactitud balanceada en torno al 62 %) y el estado es explícitamente de prototipo de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos adaptadores: DSTformer (dual-stream spatial/temporal transformer) sobre MotionBERT-Lite; ST-GCN++ (graph convolutional network) |
| Parametros totales | 3.302.917 (adaptador MotionBERT-Lite) y 1.032.100 (adaptador ST-GCN++) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada de 16 poses 2D consecutivas (aprox. 3,2 s de vídeo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión); la documentación está en inglés |
| Licencia | Mixta: carpeta MotionBERT-Lite bajo Apache-2.0; carpeta ST-GCN++ research-only (sin uso comercial) |
| Formato de pesos | Pesos PyTorch (adaptadores de 13 MB y 4 MB); los checkpoints base no se redistribuyen |
| Entrada | H36M-17 joints `(x, y, confidence)` para MotionBERT-Lite; COCO-17 joints `(x, y, score)` para ST-GCN++ |
| Salida | Logits de 3 clases (`FAIL`, `NEAR`, `PASS`) por ventana |

## Arquitectura y entrenamiento

El adaptador principal se construye sobre MotionBERT-Lite, cuyo backbone DSTformer está preentrenado para estimación de pose humana 3D. El ajuste fino cubre la última capa del DSTformer, la normalización final, la capa pre-logits y una cabeza de clasificación de 3 clases, sumando 3.302.917 parámetros. El segundo adaptador se construye sobre ST-GCN++, preentrenado en NTU RGB+D 60 para acciones esqueléticas, y ajusta los últimos 3 bloques de grafo más la cabeza de 3 clases (1.032.100 parámetros).

El entrenamiento se realizó sobre ventanas de 16 poses 2D extraídas de vídeos de pacientes reales mediante MediaPipe (probado con mediapipe 0.10.14 y OpenCV 4.11). Las etiquetas son proxies basadas en reglas, no valoraciones de clínicos, y el conjunto de estudio comprende solo cuatro pacientes. La evaluación se hizo con validación leave-one-patient-out, obteniendo exactitudes balanceadas de 61,4 ± 0,1 (MotionBERT-Lite) y 61,9 ± 1,0 (ST-GCN++). No se redistribuyen los checkpoints base: cada cargador descarga nada y se niega a ejecutar si el SHA-256 del checkpoint base proporcionado no coincide con el registrado en `config.json`.

## Capacidades

- Clasificación de calidad de movimiento en ventanas de 16 poses 2D consecutivas con tres etiquetas (`FAIL`, `NEAR`, `PASS`).
- Procesamiento de vídeo de una sola persona mediante pipeline con MediaPipe y OpenCV.
- Generación de ficheros de resultados por ventana (CSV), resúmenes agregados (JSON) y vídeos superpuestos con el esqueleto coloreado por etiqueta.
- Reutilización de representaciones 3D implícitas de MotionBERT (geometría corporal, orden de profundidad y movimiento) sin emitir coordenadas 3D ni ángulos articulares.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras modalidades.

## Casos de uso

- Monitorización domiciliaria de ejercicios de hombro: el pipeline procesa vídeos de péndulo de Codman o de bastón/polea grabados con un móvil y produce una etiqueta por ventana de 3,2 s, permitiendo al fisioterapeuta revisar sesiones sin estar presente.
- Investigación en rehabilitación: los adaptadores sirven como línea base reproducible para comparar arquitecturas (DSTformer frente a ST-GCN++) en clasificación de calidad de movimiento con validación leave-one-patient-out.
- Generación de vídeos de superposición para revisión clínica: el pipeline produce `<video>_<model>_overlay.mp4` con el esqueleto coloreado según la etiqueta de la ventana, lo que facilita la inspección visual de los tramos marcados como `FAIL`.
- Extracción de características esqueléticas para modelos posteriores: las ventanas de 16 poses 2D y las probabilidades por ventana pueden alimentar análisis estadísticos o modelos clásicos del repositorio hermano `2D-Machine-Learning-Computer-Vision`.
- Prototipado de sistemas de feedback en tiempo casi real: con un paso de análisis configurable (`--step 6`) y un rendimiento de unas 5 ventanas analizadas por segundo en CPU de 12 núcleos, es viable procesar vídeos de pocos minutos en un portátil.
- Validación de pipelines de visión 3D en entornos con recursos limitados: al ejecutarse en CPU y requerir solo adaptadores de 4-13 MB más los checkpoints base, sirve para probar flujos de lifting 2D→3D sin GPU.

## Benchmarks y rendimiento

| Modelo | Exactitud balanceada (leave-one-patient-out) | Parámetros ajustados | Tamaño del adaptador |
|---|---|---|---|
| MotionBERT-Lite adapter | 61,4 ± 0,1 | 3.302.917 | 13 MB |
| ST-GCN++ adapter | 61,9 ± 1,0 | 1.032.100 | 4 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el pipeline está diseñado para ejecutarse en CPU (Python 3.10, mediapipe 0.10.14, OpenCV 4.11).
- GPU recomendadas: no se especifican; el autor indica que CPU es suficiente.
- Cabe en GPU de consumo: sí, aunque no se documentan requisitos de VRAM; los adaptadores ocupan 4-13 MB y los backbones base son de tamaño moderado.
- Opciones de despliegue: ejecución directa con `pipeline.py` (PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: aproximadamente 5 ventanas analizadas por segundo en CPU de 12 núcleos; un vídeo de 3 minutos tarda unos 4 minutos.
- Opciones de configuración relevantes: `--step 6` (analizar cada N-ésimo fotograma), `--rotate auto|none|90|180|270`, `--min-visibility 0.5`, `--no-overlay`, `--limit 100`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros ajustados | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MotionBERT-Lite adapter (este repo) | Adaptador DSTformer | 3.302.917 | 16 poses 2D H36M-17 | Apache-2.0 (carpeta) | Pesos en HF; checkpoint base externo |
| ST-GCN++ adapter (este repo) | Adaptador GCN | 1.032.100 | 16 poses 2D COCO-17 | Research-only | Pesos en HF; checkpoint base externo |
| MotionBERT (walterzhu) | Backbone de estimación de pose 3D | No disponible | Secuencias 2D | No disponible | Checkpoint base en HF |
| ST-GCN++ NTU60 HRNet (PySKL) | Backbone de reconocimiento de acciones | No disponible | Esqueletos COCO-17 | No disponible | Checkpoint en OpenMMLab |

No se dispone de datos comparativos de rendimiento frente a otros adaptadores de clasificación de calidad de movimiento en la información proporcionada.

## Limitaciones y advertencias

- Estado de prototipo de investigación: exactitud balanceada moderada (en torno al 62 %) y solo cuatro pacientes en el estudio.
- Las etiquetas son proxies basadas en reglas, no valoraciones de clínicos, por lo que no deben interpretarse como diagnóstico ni evaluación clínica.
- El pipeline no filtra una segunda persona en el encuadre; un ayudante junto al paciente puede producir ventanas poco fiables.
- No repara muestras rechazadas y emite una etiqueta por ventana, no por fotograma.
- No emite coordenadas 3D ni mide ángulos articulares, pese a la denominación "3D" del repositorio.
- Restricciones de licencia: la carpeta ST-GCN++ es research-only y no permite uso comercial; la carpeta MotionBERT-Lite es Apache-2.0, pero la licencia global del repositorio es mixta y debe revisarse el modelo card.
- Los checkpoints base no se redistribuyen y los cargadores verifican el SHA-256, lo que exige descargar los ficheros externos correctos.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica a un modelo de clasificación, pero sí existe riesgo de clasificaciones erróneas en ventanas con baja visibilidad de landmarks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quynhphuong1209/3D-Deep-Learning-Computer-Vision
- Repositorio hermano (machine learning 2D): https://huggingface.co/quynhphuong1209/2D-Machine-Learning-Computer-Vision
- Checkpoint base MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint base ST-GCN++ NTU60 HRNet: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
