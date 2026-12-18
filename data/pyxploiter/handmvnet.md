# pyxploiter/HandMvNet

## Resumen

HandMvNet es un modelo de visión por computador para la estimación de pose 3D de manos y la reconstrucción de malla a partir de entradas RGB multivista calibradas. Lo desarrolla pyxploiter y se publica como un paquete de checkpoints de inferencia basados en una columna vertebral ResNet-50 con conciencia de cámara (camera-aware), correspondientes a la Tabla 1 del artículo arXiv:2608.20093.

El paquete incluye tres checkpoints independientes, uno por conjunto de datos: DexYCB-MV (8 vistas), MVHand (4 vistas) y HO3D-MV (5 vistas). Cada checkpoint contiene los 355 tensores del `state_dict` evaluado de Lightning, sin estado del optimizador ni hiperparámetros, y se distribuye bajo licencia MIT. El repositorio ocupa 0,3 GB.

Su relevancia radica en que ofrece pesos de inferencia reproducibles con configuraciones de evaluación y JSON de resultados exactos, lo que permite replicar las métricas publicadas (MPJPE, PAJ, AUC de articulaciones y vértices) sin necesidad de reentrenar. No es un modelo de lenguaje: no genera texto, no soporta tool calling ni dispone de ventana de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 camera-aware (visión por computador, estimación de pose 3D y malla) |
| Parámetros totales | no disponible (checkpoint con 355 tensores; tamaño del repo 0,3 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica; entrada RGB) |
| Licencia | MIT (checkpoints); datasets y assets MANO con sus propios términos |
| Formato de pesos | checkpoints de PyTorch Lightning (`.ckpt`, `state_dict` de 355 tensores) |

## Arquitectura y entrenamiento

HandMvNet emplea una columna vertebral ResNet-50 inicializada con pesos de TorchVision, adaptada para procesar múltiples vistas RGB calibradas y estimar articulaciones 3D de la mano, además de reconstruir la malla mediante decodificación con el modelo paramétrico MANO (Romero, Tzionas y Black). El diseño es "camera-aware", es decir, incorpora la información de calibración de las cámaras para fusionar las vistas.

Los checkpoints liberados corresponden a tres configuraciones de entrenamiento con distinto número de vistas y cohortes: DexYCB-MV (8 vistas; 25.812/1.201/4.737 frames de entrenamiento/validación/test en el snapshot), MVHand (4 vistas; 15.417/1.927/3.856) y HO3D-MV (5 vistas; 9.087/1.369/2.706, con `add_val_to_train: true`). Los checkpoints de inferencia son la época 150 (paso 60702) para DexYCB-MV, época 94 (paso 22800) para MVHand y época 80 (paso 11502) para HO3D-MV. No se dispone de detalles sobre función de pérdida, aumentos de datos o número total de épocas de entrenamiento más allá de lo indicado en la model card.

## Capacidades

- Estimación de articulaciones 3D de la mano a partir de entradas RGB multivista calibradas.
- Reconstrucción de malla de mano mediante decodificación MANO.
- Procesamiento multivista con conciencia de cámara (4, 5 u 8 vistas según el checkpoint).
- Evaluación reproducible con configuraciones YAML y JSON de resultados incluidos.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión genérica ni audio; su dominio es exclusivamente la pose de mano.

## Casos de uso

- Captura de movimiento de manos en estudios de interacción humano-objeto: el checkpoint DexYCB-MV (8 vistas) estima pose 3D y malla en escenas de agarre, adecuado por su MPJPE relativo de 6,726 mm en test.
- Teleoperación y robótica: la reconstrucción de malla y articulaciones 3D permite mapear movimientos de mano a efectores robóticos; MVHand (4 vistas) ofrece un error de articulación de 2,064 mm en test.
- Realidad aumentada y virtual: superposición de mallas de mano sobre vídeo multivista calibrado, usando HO3D-MV (5 vistas) en validación con AUC de articulaciones de 0,945.
- Análisis ergonómico y biomecánico: medición de trayectorias articulares en milímetros para evaluar posturas, aprovechando las métricas PA (Procrustes) publicadas.
- Replicación de investigación: reproducción exacta de la Tabla 1 del artículo mediante las configuraciones de evaluación y los JSON incluidos, útil para validar pipelines propios.
- Generación de datos sintéticos y anotación: uso de las estimaciones 3D como pseudoetiquetas en conjuntos RGB multivista, con la cautela de la degradación observada en HO3D-MV test (MPJPE relativo 21,411 mm).
- Integración en pipelines de visión industrial: inspección de manipulación de objetos con cámaras calibradas, siempre que se disponga de los loaders del repositorio GitHub.

## Benchmarks y rendimiento

Errores de articulaciones y vértices en milímetros; columnas PA con alineación de Procrustes; AUC normalizada con umbral de 20 mm para DexYCB-MV y MVHand, y 50 mm para HO3D-MV.

| Dataset | Split | MPJPErel | PAJ | AUCJ | MPVPErel | PAV | AUCV |
|---|---|---:|---:|---:|---:|---:|---:|
| DexYCB-MV | Validación | 6,018 | 3,272 | 0,711 | 6,864 | 3,863 | 0,667 |
| DexYCB-MV | Test | 6,726 | 4,079 | 0,674 | 7,189 | 4,518 | 0,650 |
| MVHand | Validación | 2,050 | 1,286 | 0,898 | 7,485 | 4,093 | 0,626 |
| MVHand | Test | 2,064 | 1,299 | 0,898 | 7,571 | 4,136 | 0,625 |
| HO3D-MV | Validación | 2,776 | 2,040 | 0,945 | 4,834 | 3,621 | 0,904 |
| HO3D-MV | Test | 21,411 | 10,877 | 0,589 | 20,149 | 10,146 | 0,611 |

Valores publicados en la Tabla 1 del artículo (test):

| Dataset | Fila Tabla 1 | MPJPErel | PAJ | AUCJ | MPVPErel | PAV | AUCV |
|---|---:|---:|---:|---:|---:|---:|---:|
| DexYCB-MV | 6 | 6,73 | 4,08 | 0,67 | 7,19 | 4,52 | 0,65 |
| MVHand | 19 | 2,07 | 1,30 | 0,90 | 7,57 | 4,14 | 0,62 |
| HO3D-MV | 14 | 21,43 | 10,89 | 0,59 | 20,17 | 10,16 | 0,61 |

DexYCB-MV coincide con los valores impresos con dos decimales; el artículo describe 25.387/1.412/4.951 frames, por lo que la coincidencia es entre snapshots con cohortes distintas. MVHand y HO3D-MV presentan pequeñas diferencias en test a la precisión impresa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, lo que sugiere que la inferencia de un checkpoint ResNet-50 cabe en GPU de consumo, pero no se proporcionan cifras de memoria.
- GPU recomendadas: no disponible. El autor indica que los reruns usaron una única unidad de evaluación con Python 3.8, PyTorch 2.0.1 y CUDA 11.7.
- GPU de consumo: no se confirma qué modelos concretos; por el tamaño del backbone ResNet-50 es plausible en RTX de gama media, pero es una inferencia no verificada en la información disponible.
- Opciones de despliegue: inferencia mediante `src/eval.py` del repositorio GitHub con configuraciones YAML y checkpoints `.ckpt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El artículo referencia los benchmarks DexYCB, MVHand y HO3D, pero la model card no incluye tablas comparativas frente a otros métodos de estimación de pose de mano multivista.

## Limitaciones y advertencias

- El checkpoint HO3D-MV muestra un rendimiento muy degradado en test (MPJPE relativo 21,411 mm frente a 2,776 mm en validación), lo que indica una brecha importante entre validación y test; debe evaluarse antes de usar en producción.
- Las métricas de validación y test se obtuvieron con cohortes de frames distintas a las del artículo (25.387/1.412/4.951 frente a 25.812/1.201/4.737 en DexYCB-MV), por lo que la comparación exacta con la publicación requiere cautela.
- La evaluación de malla requiere archivos MANO obtenidos por separado en `src/mano/`, con su propia licencia; los checkpoints no incluyen assets MANO.
- La reproducción del paquete requiere los loaders del repositorio GitHub con cambios locales; el código público base no basta por sí solo.
- Los datasets subyacentes (DexYCB, MVHand, HO3D, POEM-v2) mantienen sus propios términos, distintos de la licencia MIT de los checkpoints.
- No se dispone de información sobre sesgos, robustez a condiciones de iluminación, oclusión o dominios distintos a los de entrenamiento.
- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento simbólico ni soporte multilingüe.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/pyxploiter/HandMvNet
- Página del proyecto: https://pyxploiter.com/publications/handmvnet/
- Artículo (PDF): https://arxiv.org/pdf/2608.20093
- Artículo (arXiv): https://arxiv.org/abs/2608.20093
- Repositorio GitHub: https://github.com/pyxploiter/HandMvNet
- Revisión base del código: https://github.com/pyxploiter/HandMvNet/tree/aa08ed1c4aa0a600eea077f2589c79824a71f58d
- Benchmark DexYCB: https://dex-ycb.github.io/
- Dataset MVHand: https://github.com/ShichengChen/multiviewDataset
- Dataset HO-3D: https://github.com/shreyashampali/ho3d
- POEM-v2: https://github.com/JubSteven/POEM-v2
- TorchVision ResNet-50: https://docs.pytorch.org/vision/main/models.html
- Licencia MANO: https://mano.is.tue.mpg.de/license.html
