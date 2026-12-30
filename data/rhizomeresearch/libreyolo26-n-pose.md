# RhizomeResearch/libreyolo26-n-pose

## Resumen

`libreyolo26-n-pose` es una conversión a JAX/Equinox (librería Meristax) de los pesos del modelo de estimación de pose LibreYOLO26n-pose, publicado por RhizomeResearch. Se trata de un modelo de visión por computador para detección de puntos clave (keypoint detection), orientado a la estimación de pose humana sobre imágenes RGB de 640 × 640 píxeles. El modelo original lo desarrolla LibreYOLO y esta conversión mantiene la licencia Apache 2.0 del proyecto upstream.

La relevancia de esta ficha radica en que permite ejecutar un detector de pose YOLO dentro del ecosistema JAX/Equinox, lo que facilita su integración en pipelines diferenciables, entrenamiento con `jax.vmap` y despliegue en aceleradores TPU/GPU con el stack de JAX. El checkpoint ocupa 18,2 MB y tiene 4.526.077 parámetros, lo que lo sitúa en la gama "nano" de la familia LibreYOLO26.

No hay datos de idiomas ni de benchmarks publicados en la información disponible; el modelo es puramente visual y no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26: backbone HGNetv2 con cuello CSP-PAFPN y cabeza específica de pose (keypoint detection) |
| Parametros totales | 4.526.077 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 3 × 640 × 640 RGB) |
| Tipos de cuantizacion | no disponible (pesos en float32; el cargador admite `dtype=` para otra precisión) |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26, no la MIT/Apache-2.0 de Meristax) |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

LibreYOLO26 combina un backbone HGNetv2 con un cuello CSP-PAFPN y una cabeza específica de tarea. En el caso de `n-pose`, la cabeza realiza detección de keypoints sobre la imagen de entrada. La familia LibreYOLO26 incluye variantes de detección COCO, segmentación de instancias, pose, detección orientada DOTA, clasificación ImageNet y preentrenamiento con Objects365. La conversión a Meristax preserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables.

Los pesos se convirtieron desde el checkpoint PyTorch `LibreYOLO26n-pose.pt` (revisión `913c9d7e545e7b859de3f4bacc06fd738b93cf17`, SHA-256 `dcce90baa3e52ad3f253fae0ea3eaf40251a78cb30ef9fd803fd1e29592fbba9`) al layout de parámetros JAX/Equinox y se almacenaron en safetensors. La validación frente a la implementación upstream reporta un error absoluto máximo de 0,0018 y un error absoluto medio de 0,000116. El registro de validación en `config.json` incluye replay en doble precisión de la cabeza cruda y diferencias en float32 junto con la deriva de fusión de PyTorch. No se dispone de información sobre el número de tokens, composición del dataset ni uso de RLHF/DPO (no aplica a un modelo de visión).

## Capacidades

- Detección de puntos clave (keypoints) sobre imágenes RGB de 640 × 640, típicamente para estimación de pose humana.
- Preprocesado integrado (`model.preprocessing.preprocess(rgb)`) que acepta arrays HWC uint8 RGB y produce la entrada letterboxed en [0, 1].
- Inferencia sobre un único ejemplo no batcheado; el batching se realiza con `jax.vmap`.
- Carga con verificación de digest SHA-256 de cada fichero descargado.
- Selección de precisión y dispositivo al cargar (`dtype=`, `device=`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo exclusivamente visual).
- No dispone de modo "thinking" ni capacidades de audio.

## Casos de uso

- Análisis de pose en vídeo deportivo: el modelo detecta keypoints por fotograma a 640 × 640, permitiendo extraer ángulos articulares y trayectorias en aplicaciones de biomecánica con JAX como backend.
- Control de calidad ergonómico en entornos industriales: se integra en un pipeline de cámara para estimar posturas de operarios y detectar posturas de riesgo, aprovechando la baja huella de memoria del checkpoint (18,2 MB).
- Investigación en visión con modelos diferenciables: al estar en JAX/Equinox, puede combinarse con gradientes y `jax.vmap` para experimentos de adaptación o fine-tuning sobre datasets propios de pose.
- Prototipado en TPU/GPU con el stack JAX: útil en entornos donde no se quiere depender de PyTorch y se prefiere un runtime JAX unificado para modelos multimodales de Meristax.
- Aplicaciones de realidad aumentada o animación: la salida de keypoints alimenta rigs esqueléticos o avatares en tiempo real en dispositivos con acelerador.
- Evaluación comparativa de conversiones: el registro de validación (error máximo 0,0018, MAE 0,000116) sirve como referencia para verificar la fidelidad de conversiones PyTorch→JAX en proyectos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 4.526.077 parámetros en float32 el peso ronda los 18 MB, por lo que la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con soporte JAX (RTX 4090, A100, H100, TPU) es sobrada.
- Cabe en GPU consumer: sí, por el tamaño del checkpoint (18,2 MB) y la entrada de 640 × 640.
- Opciones de despliegue: Meristax (`meristax.from_pretrained` o `libreyolo26_n_pose(pretrained=True)`), con backend JAX/Equinox; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión JAX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, la familia LibreYOLO26 incluye variantes de detección, segmentación y clasificación, pero no se aportan cifras comparativas.

## Limitaciones y advertencias

- Modelo exclusivamente visual: no procesa texto ni idiomas; la ausencia de datos de idiomas es esperable.
- No es una release oficial de los autores upstream (LibreYOLO); es una conversión independiente y no implica aval de los autores.
- La licencia Apache 2.0 proviene de LibreYOLO26 y puede cambiar upstream; conviene revisar la versión vigente antes de uso comercial. `LICENSE` es una instantánea y `NOTICE` contiene la atribución requerida.
- La conversión preserva estadísticas de batch sin fusionar y ramas auxiliares entrenables, lo que puede introducir diferencias respecto al modelo PyTorch original (error máximo reportado 0,0018).
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de detecciones falsas de keypoints en imágenes fuera de dominio.
- No se han publicado benchmarks ni evaluación de sesgos; no hay garantías de rendimiento en producción sin validación propia.
- El modelo espera entrada RGB letterboxed en [0, 1] de 640 × 640; un preprocesado incorrecto degrada la precisión.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-n-pose
- Modelo base upstream: https://huggingface.co/LibreYOLO/LibreYOLO26n-pose
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
