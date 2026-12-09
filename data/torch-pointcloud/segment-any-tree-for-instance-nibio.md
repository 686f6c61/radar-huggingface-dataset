# torch-pointcloud/segment-any-tree.for-instance.nibio

## Resumen

SegmentAnyTree es un modelo de segmentación de instancias sobre nubes de puntos 3D diseñado específicamente para la detección e individualización de árboles en datos de escaneo láser. Lo desarrolla el equipo de SmartForest-no (Norwegian Institute of Bioeconomy Research, NIBIO) y esta versión concreta ha sido convertida y publicada por el proyecto torch-pointcloud de Arthur Dujardin. El modelo resuelve un problema clásico en inventario forestal: separar cada árbol individual dentro de una nube de puntos LiDAR densa, algo crítico para estimar biomasa, volumen maderable y métricas de carbono a escala de rodal.

Técnicamente se trata de una red PointGroup con una cabeza de embedding de instancias, implementada sobre la librería torch-pointcloud. Es un modelo compacto: 11,3 millones de parámetros, 4 canales de entrada (coordenadas XYZ más una característica adicional), una única clase (árbol) y 16 dimensiones de feature por vóxel. A pesar de su tamano reducido, declara métricas altas en el benchmark FOR-instance, con un F1 de 78,51 y un mIoU de 99,44.

Su relevancia actual radica en que es una implementación abierta (licencia MIT) y "sensor y plataforma agnóstica", es decir, entrenada para funcionar con datos de LiDAR aerotransportado (ALS), LiDAR terrestre (TLS) y escaneo láser de UAV (ULS), lo que la hace utilizable en flujos de inventario forestal automatizado sin reentrenamiento específico por sensor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PointGroup (red de segmentación de instancias sobre nubes de puntos) con cabeza de embedding de instancias |
| Parámetros totales | 11.360.443 (11,3 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre nubes de puntos, no secuencial) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo 3D, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 4 |
| Clases | 1 (árbol) |
| Dimensiones de feature | 16 |
| Librería | torch-pointcloud |
| Dependencia adicional | spconv (build compatible con torch y CUDA) |

## Arquitectura y entrenamiento

El modelo sigue el esquema PointGroup: una red de extracción de features sobre vóxeles de la nube de puntos que produce un embedding por punto/vóxel, seguido de una cabeza de agrupamiento de instancias que separa los árboles individuales mediante clustering sobre el espacio de embeddings. La entrada son 4 canales (coordenadas espaciales más una característica adicional, presumiblemente intensidad o altura normalizada) y la salida es un conjunto de máscaras de instancia con etiquetas y puntuaciones. El modelo es GPU-only, ya que emplea kernels de spconv para convoluciones dispersas.

El entrenamiento se realizó sobre el dataset FOR-instance, un benchmark de escaneo láser de UAV para segmentación semántica y de instancias de árboles individuales (Puliti et al., 2023). La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo etapas de refinamiento tipo RLHF/DPO (no aplicable en este dominio). El trabajo asociado, SegmentAnyTree (Wielgosz et al., 2024), enfatiza la agnosticidad de sensor y plataforma como innovación principal: el mismo modelo debe generalizar entre ALS, TLS y ULS.

## Capacidades

- Segmentación de instancias 3D sobre nubes de puntos: identifica y separa árboles individuales dentro de una escena forestal.
- Segmentación semántica binaria implícita: distingue puntos de árbol frente a no árbol (clase única).
- Extracción de features por vóxel mediante `forward_features`, con 16 dimensiones por vóxel, útil para tareas aguas abajo (clasificación, matching, análisis).
- Decodificación de instancias con `model.decode(out)`, que devuelve máscaras, etiquetas, puntuaciones y el índice de batch.
- Funcionamiento con datos de distintos sensores LiDAR (ALS, TLS, ULS) según el diseño del paper.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión 3D.
- No dispone de modo thinking, visión 2D, audio ni generación de texto.

## Casos de uso

- Inventario forestal automatizado: procesar nubes de puntos LiDAR de parcelas y obtener el conteo y la delimitación de árboles individuales, base para estimar volumen maderable y biomasa por rodal.
- Estimación de carbono y biomasa aérea: a partir de las instancias segmentadas, calcular métricas dasométricas (altura, diámetro de copa) por árbol y agregarlas a escala de parcela.
- Monitorización de cubierta forestal con UAV: integrar el modelo en pipelines de fotogrametría/LiDAR aéreo para inventarios periódicos de plantaciones y bosques naturales.
- Análisis de estructura de rodal: separar estratos y competencia entre árboles usando las instancias individuales para estudios ecológicos.
- Control de plantaciones comerciales: detectar árboles faltantes o enfermos en plantaciones mediante comparación de instancias con el mapa esperado.
- Investigación en percepción 3D: usar `forward_features` como extractor de descriptores por vóxel para tareas de registro, clasificación o clustering aguas abajo.
- Validación de sensores LiDAR: comparar el rendimiento del modelo entre ALS, TLS y ULS para evaluar la calidad de nuevas capturas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el dataset FOR-instance (no verificados de forma independiente):

| Métrica | Valor |
|---|---|
| F1 | 78,51 |
| Precision | 75,79 |
| Recall | 81,42 |
| MUCov | 78,54 |
| mIoU | 99,44 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 11,3 M de parámetros el peso del modelo es de decenas de MB, pero el consumo real depende del número de puntos y del grid de vóxeles (spconv puede requerir memoria significativa con nubes densas).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA compatible con el build de spconv; se recomienda una GPU con al menos 8-16 GB para nubes de puntos de decenas de miles de puntos.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores, siempre que se ajuste el tamano de la nube de puntos y el voxel size.
- El modelo es GPU-only (kernels de spconv); no está pensado para CPU.
- Opciones de despliegue: inferencia directa con PyTorch y torch-pointcloud; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SegmentAnyTree (este checkpoint) | 11,3 M | Segmentación de instancias de árboles | Nubes de puntos, 4 canales | MIT | Hugging Face + GitHub |
| FORAINet (Xiang et al., 2024) | no disponible | Inventario forestal sobre LiDAR aéreo | Nubes de puntos | no disponible en la información | Paper |
| FOR-instance baseline (Puliti et al., 2023) | no disponible | Benchmark de segmentación de árboles | Nubes de puntos ULS | no disponible en la información | Dataset/paper |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clase única (árbol): no distingue especies ni otras clases semánticas.
- Entrenado sobre FOR-instance (ULS); aunque el paper reclama agnosticidad de sensor, el rendimiento en ALS o TLS puede degradarse sin validación adicional.
- Métricas declaradas por el autor y marcadas como no verificadas (`verified: false`); deben tomarse con cautela.
- Requiere `spconv` con un build específico para la versión de torch y CUDA, lo que complica el despliegue reproducible.
- Modelo GPU-only: no hay soporte CPU documentado.
- Riesgo de infrarrepresentación de bosques densos, árboles solapados o especies con morfología atípica; el clustering de instancias puede fusionar o fragmentar árboles.
- Licencia MIT: permite uso comercial, pero conviene citar los trabajos originales (SegmentAnyTree, FORAINet, FOR-instance) según práctica académica.
- Sin información sobre sesgos geográficos o de tipo de bosque del dataset de entrenamiento.
- No es un modelo de lenguaje: no aplicar expectativas de razonamiento textual, tool calling ni contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/segment-any-tree.for-instance.nibio
- Paper SegmentAnyTree: https://arxiv.org/abs/2401.15739
- Paper FOR-instance: https://arxiv.org/abs/2309.01279
- Repositorio original SegmentAnyTree: https://github.com/SmartForest-no/SegmentAnyTree
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Documentación de instalación de torch-pointcloud: https://pytorch-pointcloud.org/latest/installation/
