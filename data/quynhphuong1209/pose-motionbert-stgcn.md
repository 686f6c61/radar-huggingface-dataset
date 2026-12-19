# quynhphuong1209/pose-motionbert-stgcn

## Resumen

Pose MotionBERT-Lite + ST-GCN++ es un repositorio de adaptadores de visión por computador publicado por quynhphuong1209 que agrupa dos modelos de aprendizaje profundo entrenados para evaluar la calidad de ejecución de ejercicios de rehabilitación de hombro a partir de secuencias cortas de poses corporales. El proyecto forma parte de un trabajo de investigación de Trường Đại học Y tế Công cộng (HUPH) y se complementa con un repositorio hermano de regresión logística 2D.

El primer adaptador se construye sobre el backbone DSTformer de MotionBERT (un transformer espacial/temporal de doble flujo preentrenado para estimación de pose 3D), afinando la última capa, la normalización final, el pre-logits y una cabeza de tres clases. El segundo se construye sobre ST-GCN++, una red convolucional de grafos preentrenada en NTU RGB+D 60, afinando los tres últimos bloques de grafo y la cabeza de clasificación. Ambos reciben 16 poses 2D consecutivas de una persona y devuelven logits para las clases FAIL, NEAR y PASS sobre toda la ventana.

Su relevancia es limitada pero concreta: demuestra un pipeline completo de vídeo a etiqueta para monitorización de fisioterapia, con resultados moderados (exactitud balanceada de en torno al 62 % en validación leave-one-patient-out) y solo cuatro pacientes estudiados. Es un prototipo de investigación, no un sistema clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: DSTformer (transformer espacial/temporal de doble flujo) y ST-GCN++ (red convolucional de grafos) |
| Parametros totales | Adaptador MotionBERT-Lite: 3.302.917 parametros afinados; adaptador ST-GCN++: 1.032.100 parametros afinados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 16 poses 2D consecutivas, ventana de 3,2 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | Mixta: carpeta MotionBERT-Lite bajo Apache-2.0; carpeta ST-GCN++ research-only (sin uso comercial) |
| Formato de pesos | Pesos PyTorch; adaptador MotionBERT-Lite de 13 MB y adaptador ST-GCN++ de 4 MB |

## Arquitectura y entrenamiento

El adaptador MotionBERT-Lite parte de DSTformer, un transformer de doble flujo que combina atención espacial y temporal y que fue preentrenado para elevar keypoints 2D a coordenadas 3D. El ajuste fino cubre la última capa del DSTformer, la normalización final, el pre-logits y una cabeza de tres clases, con 3.302.917 parámetros entrenables. La entrada son 16 poses 2D consecutivas con formato H36M-17 joints y canales (x, y, confianza). El adaptador ST-GCN++ parte del checkpoint PYSKL ST-GCN++ NTU-60 y afina los tres últimos bloques de grafo más una cabeza de tres clases, con 1.032.100 parámetros entrenables; su entrada son 16 poses con formato COCO-17 joints y canales (x, y, score).

El repositorio no redistribuye los checkpoints base: cada cargador descarga cero ficheros y se niega a ejecutarse si el SHA-256 del checkpoint base aportado por el usuario no coincide con el registrado en `config.json`. La evaluación se realizó con validación leave-one-patient-out sobre cuatro pacientes, con etiquetas proxy generadas por reglas y no por valoración clínica. No se documentan en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificación de calidad de movimiento en tres clases (FAIL, NEAR, PASS) sobre ventanas de 16 poses 2D consecutivas.
- Procesamiento de secuencias de pose 2D con dos representaciones de esqueleto distintas: H36M-17 (MotionBERT-Lite) y COCO-17 (ST-GCN++).
- Aprovechamiento de la representación interna de MotionBERT, que codifica geometría corporal, orden de profundidad y movimiento más allá de las coordenadas 2D planas.
- Pipeline de extremo a extremo desde vídeo bruto: detección de pose con MediaPipe, construcción de ventanas, inferencia y generación de CSV, JSON y vídeo de superposición con el esqueleto coloreado por etiqueta.
- Opciones de preprocesado: submuestreo de fotogramas (`--step`), rotación automática o manual (`--rotate`), umbral de visibilidad (`--min-visibility`) y límite de fotogramas (`--limit`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No output coordenadas 3D ni mide ángulos articulares, pese a estar construido sobre un backbone de elevación 2D a 3D.

## Casos de uso

- Monitorización de ejercicios de Codman o de palo/polea en fisioterapia de hombro: el pipeline procesa vídeos de un paciente ejecutando el ejercicio y emite una etiqueta FAIL, NEAR o PASS por cada ventana de 3,2 s, lo que permite generar informes objetivos de adherencia y calidad de ejecución sin revisión manual fotograma a fotograma.
- Investigación en reconocimiento de acciones basado en esqueleto: los dos adaptadores sirven como línea base reproducible para comparar DSTformer frente a ST-GCN++ en una tarea de clasificación de movimiento con datos propios.
- Prototipado de sistemas de tele-rehabilitación: el pipeline completo (MediaPipe más adaptadores) se ejecuta en CPU y produce vídeos de superposición con el esqueleto coloreado por etiqueta, útiles para que el paciente o el terapeuta revise la sesión.
- Generación de datasets etiquetados de calidad de movimiento: las salidas CSV y JSON por ventana permiten construir conjuntos de datos con probabilidades por clase y confianza, reutilizables para entrenar o validar otros clasificadores.
- Validación de pipelines de pose estimation: al exigir la verificación SHA-256 de los checkpoints base, el repositorio sirve como ejemplo de integración reproducible de MotionBERT y PYSKL en un flujo de inferencia.
- Docencia y experimentación con grafos de esqueleto: el adaptador ST-GCN++ de 4 MB y 1.032.100 parámetros es ligero enough para experimentar con fine-tuning de bloques de grafo en entornos con recursos limitados.
- Análisis retrospectivo de vídeos de sesiones: el modo `--step 6` y `--limit 100` permiten pruebas rápidas sobre fragmentos antes de procesar vídeos completos, con un rendimiento aproximado de 5 fotogramas analizados por segundo en una CPU de 12 núcleos.

## Benchmarks y rendimiento

| Modelo | Metrica | Resultado |
|---|---|---|
| MotionBERT-Lite adapter | Exactitud balanceada leave-one-patient-out | 61,4 ± 0,1 |
| ST-GCN++ adapter | Exactitud balanceada leave-one-patient-out | 61,9 ± 1,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de clasificación de pose. El rendimiento en inferencia documentado es de aproximadamente 5 fotogramas analizados por segundo en una CPU de portátil de 12 núcleos, con un vídeo de 3 minutos procesado en unos 4 minutos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los adaptadores pesan 13 MB (MotionBERT-Lite) y 4 MB (ST-GCN++), pero los checkpoints base no se redistribuyen y su huella no se detalla.
- GPU recomendadas: no disponible. El pipeline está probado en CPU (Python 3.10, mediapipe 0.10.14 y OpenCV 4.11), lo que sugiere que no requiere GPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer, dado que el pipeline funciona en CPU; no se documentan modelos concretos.
- Opciones de despliegue: ejecución directa con `pipeline.py` tras instalar `requirements-pipeline.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: aproximadamente 5 fotogramas analizados por segundo en CPU de 12 núcleos; un vídeo de 3 minutos tarda unos 4 minutos.

## Comparativa con modelos similares

| Modelo | Parametros afinados | Entrada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pose MotionBERT-Lite + ST-GCN++ (este) | 3.302.917 (MB-Lite) y 1.032.100 (ST-GCN++) | 16 poses 2D (H36M-17 y COCO-17) | Ventana de 3,2 s | Exactitud balanceada ~61,4-61,9 | Mixta: Apache-2.0 y research-only | Hugging Face, adaptadores de 13 MB y 4 MB |
| walterzhu/MotionBERT (base) | No disponible | Keypoints 2D | No disponible | No disponible | No disponible | Hugging Face |
| PYSKL ST-GCN++ NTU-60 (base) | No disponible | Esqueletos COCO-17 | No disponible | No disponible | No disponible | OpenMMLab (checkpoint externo) |
| pose-logistic-regression-2d (repositorio hermano) | No disponible | Poses 2D | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos base ni del repositorio hermano en la información proporcionada, por lo que la comparativa se limita a parámetros afinados, formato de entrada y licencia.

## Limitaciones y advertencias

- Estado de prototipo de investigación: la exactitud balanceada ronda el 62 %, insuficiente para uso clínico.
- Etiquetas proxy generadas por reglas, no valoraciones de clínicos.
- Solo cuatro pacientes estudiados, lo que limita la generalización.
- El pipeline no filtra a una segunda persona en el encuadre; un ayudante junto al paciente puede producir ventanas poco fiables.
- No repara muestras rechazadas y emite una etiqueta por ventana, no por fotograma.
- No devuelve coordenadas 3D ni mide ángulos articulares.
- Licencia mixta: la carpeta ST-GCN++ es research-only y prohíbe el uso comercial; la carpeta MotionBERT-Lite es Apache-2.0.
- Los checkpoints base no se redistribuyen y su SHA-256 debe coincidir con el registrado en `config.json` para que el cargador se ejecute.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto), pero sí existe riesgo de clasificaciones erróneas en ventanas con oclusiones o baja visibilidad de landmarks.
- Solo se declara soporte de inglés en los metadatos, aunque el modelo no procesa texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quynhphuong1209/pose-motionbert-stgcn
- Modelo base MotionBERT: https://huggingface.co/walterzhu/MotionBERT
- Checkpoint base MotionBERT-Lite: https://huggingface.co/walterzhu/MotionBERT/resolve/main/checkpoint/pretrain/MB_lite/latest_epoch.bin
- Checkpoint base ST-GCN++ NTU-60: https://download.openmmlab.com/mmaction/pyskl/ckpt/stgcnpp/stgcnpp_ntu60_xsub_hrnet/j.pth
- Repositorio hermano de regresión logística 2D: https://huggingface.co/quynhphuong1209/pose-logistic-regression-2d
