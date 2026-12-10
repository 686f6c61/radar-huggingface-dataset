# rayanical/pid-symbol-detector

## Resumen

P&ID Symbol Detector es un sistema de visión por computador en dos etapas orientado a la extracción y clasificación de símbolos en diagramas de tuberías e instrumentación (P&ID) industriales. Lo desarrolla el usuario rayanical y se publica en Hugging Face bajo una licencia combinada Apache-2.0 y AGPL-3.0. El problema que aborda es concreto: los detectores monolíticos fallan en P&ID reales porque cada empresa de ingeniería (Shell, Bechtel, Fluor) y cada normativa (ISO 10628, ISA-5.1) dibuja los símbolos con variaciones y añade iconos propios de planta.

La propuesta separa localización de clasificación. La primera etapa es un detector agnóstico de clase basado en RF-DETR Large v3 con backbone DINOv2-Base de 128 millones de parámetros, que localiza cualquier símbolo físico mediante inferencia por teselas multiescala y fusión WBF. La segunda etapa es un clasificador YOLO11m-cls v2 de 34 clases (DEXPI/ISA) que además actúa como verificador de falsos positivos y expone un embedding de forma de 1.280 dimensiones para emparejamiento zero-shot con la leyenda de planta.

El conjunto completo consume unos 3,3 GB de VRAM y procesa una hoja completa en aproximadamente 1,27 segundos sobre una NVIDIA A100. Es relevante para digitalización de planos industriales, auditoría de documentación de planta y pipelines de ingeniería asistida, donde la generalización open-set a símbolos desconocidos es un requisito práctico y no un extra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en dos etapas: RF-DETR Large v3 (DINOv2-Base 128M, P3+P5 multiescala, patch 14, 896x896) + YOLO11m-cls v2 (clasificador de 34 clases) |
| Parametros totales | no disponible (el detector pesa 541 MB y el clasificador 21 MB en disco) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 896x896 en etapa 1 y 224x224 en etapa 2; teselado multiescala 646 px + 1526 px con 20% de solape) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 para la etapa 1 y AGPL-3.0 para la etapa 2 (licencia combinada "apache-2.0-and-agpl-3.0") |
| Formato de pesos | .pth (etapa 1) y .pt (etapa 2) |

## Arquitectura y entrenamiento

La etapa 1 emplea `RFDETRLargeDeprecated`, una variante de RF-DETR con backbone DINOv2-Base de 128M de parámetros, proyector multiescala P3+P5, `patch_size=14` y `hidden_dim=384`. El autor justifica explícitamente el uso de la arquitectura con P3 y parches de 14 px frente a la variante más reciente de una sola escala P4 con DINOv2-Small: las características a stride 1/8 permiten detectar símbolos en línea de 15 a 25 px junto a equipos de gran tamaño en la misma hoja. La inferencia se hace por teselas multiescala (646 px y 1526 px con 20% de solape) y se combinan con Weighted Box Fusion.

El entrenamiento de la etapa 1 usó 12.877 teselas de entrenamiento con 230.807 cajas de clase única y 1.100 teselas de validación. Las fuentes incluyen Dataset-P&ID, el split de entrenamiento de PID2Graph, el split de DanielCerda, 2.000 hojas CAD de 1312x1312 de `ai_ready_pid` y 3.279 teselas de plantas reales verificadas por profesor. En ese último conjunto se completaron etiquetas parciales con un ensemble de dos profesores (RF-DETR v2 + YOLO11m v4), filtrando por `p(not_a_symbol) < 0.20`: se rescataron 42.250 símbolos reales sin caja y se bloquearon 22.634 falsos positivos. Se añadieron 341 aumentaciones de desvanecido y cambio de color y 160 hojas sintéticas con tubería demolida marcada como `--X--` como negativos duros. El entrenamiento fue de 7 épocas a 896x896 con `multi_scale=False`, batch 8, acumulación de gradiente 2 (batch efectivo 16), `lr=1e-4`, `lr_encoder=5e-5` y EMA 0,993, durante 101,3 minutos en una A100-80GB.

La etapa 2 es un clasificador YOLO11m-cls v2 de 34 clases DEXPI/ISA que recibe recortes con contexto ampliado 1,45x, rellenados en blanco hasta 224x224. Aplica un gating jerárquico: primero rechaza falsos positivos con la clase `not_a_symbol`, después clasifica entre 31 clases y conserva las formas no familiares como `unknown_symbol`. De su penúltima capa expone un embedding de forma de 1.280 dimensiones que permite el emparejamiento con la leyenda de planta sin reentrenamiento.

## Capacidades

- Detección de símbolos P&ID agnóstica de clase en hojas de alta resolución (3000-7200 px) mediante teselado multiescala y WBF.
- Clasificación en 34 clases DEXPI/ISA, incluyendo verificación de falsos positivos mediante la clase `not_a_symbol`.
- Soporte open-set: los símbolos no reconocidos se etiquetan como `unknown_symbol` en lugar de forzarse a una clase incorrecta.
- Emparejamiento zero-shot con la leyenda de planta (Plant Legend Matching) usando el embedding de 1.280 dimensiones, sin fine-tuning ni pesos adicionales.
- Búsqueda de símbolos 1-shot a partir de un único recorte de referencia.
- Procesamiento de hojas completas de ingeniería en una sola pasada del pipeline.
- Ejecución en GPU de consumo, Apple Silicon MPS y CPU, según la model card.

## Casos de uso

- Digitalización de archivos históricos de planta: el pipeline procesa hojas P&ID escaneadas de alta resolución y extrae símbolos con sus clases, lo que permite reconstruir inventarios de instrumentación y valvulería a partir de documentación en papel o PDF.
- Migración a estándares DEXPI: la clasificación en 34 clases alineadas con DEXPI/ISA facilita convertir planos legacy a modelos de datos estructurados para intercambio con herramientas de ingeniería.
- Auditoría de documentación de ingeniería: la etapa 2 actúa como verificador de falsos positivos, de modo que se puede contrastar la lista declarada de símbolos de una hoja contra lo realmente dibujado y detectar omisiones o duplicados.
- Gestión de cambios en planta: la detección de tubería demolida marcada con `--X--` (entrenada como negativo duro) permite distinguir elementos retirados de elementos activos durante revisiones de modificación.
- Emparejamiento automático con leyendas de planta: usando el embedding de forma y la búsqueda 1-shot, se puede mapear la leyenda específica de cada cliente a las clases del modelo sin reentrenar, algo útil en proyectos con simbología propia.
- Inventario de instrumentación para mantenimiento: la categoría `instrument` alcanza F1 de 0,984 en el benchmark OPEN100, lo que hace viable extraer listados de lazos de instrumentación para planificación de mantenimiento.
- Control de calidad en pipelines CAD: la inferencia a 1,27 s por hoja en A100 permite integrar el detector en un proceso batch que valide automáticamente hojas recién generadas antes de su publicación.

## Benchmarks y rendimiento

Métricas de validación por etapa:

| Componente | Conjunto de validación | Métricas |
|---|---|---|
| Etapa 1 (RF-DETR Large v3) | 1.100 teselas (9.304 cajas) | F1 0,9931 (P 99,24%, R 99,39%), mAP@50 0,9905, mAP@75 0,9892, mAP@50:95 0,9136 |
| Etapa 2 (YOLO11m-cls v2) | 9.019 recortes (34 clases) | Top-1 95,64%, Top-5 99,38% |

Benchmarks de hoja completa:

| Benchmark | Descripción | Precisión | Recall | F1 |
|---|---|---:|---:|---:|
| `val_pid` (in-domain) | 20 hojas de 7168x4561, 2.489 símbolos físicos | 97,1% | 100,0% (2.489/2.489) | 0,985 |
| `test_zenodo_hard` (11 plantas reales) | Zero-shot, 1.014 símbolos | 82,9% | 77,9% | 0,8033 |
| `test_zenodo_hard` (12 plantas) | Incluye hoja 105 con tubería demolida, 1.320 símbolos | 80,2% | 77,1% | 0,7864 |
| `test_zenodo_hard` (hoja 105) | Tubería demolida `--X--`, 306 símbolos | 76,8% | 71,2% | 0,7390 |
| `OPEN100` (12 hojas nucleares, sin leyenda) | Zero-shot, 892 GT | 93,1% | 79,2% | 0,8558 |

Desglose por categoría en OPEN100: instrument 0,984, valve 0,906, equipment 0,721, fitting 0,542.

Emparejamiento con leyenda de planta (hojas 1-11 de OPEN100, n=799):

| Configuración | Exactitud global | Equipment | Fitting | Instrument | Valve | Sin resolver |
|---|---:|---:|---:|---:|---:|---:|
| Solo YOLO11m-cls v2 | 83,0% (663/799) | 67,4% | 48,1% | 99,4% | 96,9% | 45 |
| Vecino más cercano puro sobre leyenda | 91,4% (730/799) | 73,5% | 83,6% | 99,4% | 91,4% | 0 |
| Combo (YOLO-cls v2 + leyenda sobre `unknown`/rechazados) | 94,4% (754/799) | 83,7% | 85,1% (+37,0%) | 99,4% | 98,7% | 5 |

## Requisitos de hardware

- VRAM total estimada del pipeline: aproximadamente 3,3 GB.
- Velocidad de referencia: aproximadamente 1,27 s por hoja en NVIDIA A100.
- GPU recomendadas: A100 (referencia de entrenamiento y medición), H100 para mayor throughput; cualquier GPU con al menos 4 GB de VRAM libre debería acomodar el pipeline según la cifra declarada.
- Cabe en GPU de consumo: sí, según la model card; también funciona en Apple Silicon MPS y CPU.
- Opciones de despliegue: no se detallan frameworks concretos en la información disponible; los pesos son .pth (etapa 1) y .pt (etapa 2), compatibles con el ecosistema PyTorch, y la etapa 2 es un modelo Ultralytics YOLO11.
- Latencia y throughput: 1,27 s por hoja en A100; no se publican cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto / entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| P&ID Symbol Detector (este) | Dos etapas: detector agnóstico + clasificador | no disponible (541 MB + 21 MB) | Imagen 896x896 + teselado multiescala | F1 0,985 in-domain; 0,8033 zero-shot en 11 plantas | Apache-2.0 + AGPL-3.0 |
| Detectores monolíticos P&ID (genéricos) | Detección con clases fijas en una sola pasada | no disponible | Variable | No disponible en la información proporcionada | Variable |
| RF-DETR Large (base, sin adaptar) | Detector genérico COCO | DINOv2-Base 128M en la variante usada | 896x896 | No evaluado sobre P&ID en la información disponible | Apache-2.0 |
| YOLO11m-cls (base, sin adaptar) | Clasificador de imagen genérico | no disponible | 224x224 | No evaluado sobre P&ID en la información disponible | AGPL-3.0 |

No se dispone de cifras comparativas publicadas frente a otros detectores específicos de P&ID en la información proporcionada.

## Limitaciones y advertencias

- La categoría `fitting` es claramente la más débil: F1 de 0,542 en OPEN100 y 48,1% de exactitud con el clasificador solo.
- El rendimiento zero-shot cae de forma notable respecto al dominio de validación: F1 de 0,985 in-domain frente a 0,8033 en 11 plantas reales no vistas.
- La hoja 105, con abundante tubería demolida marcada como `--X--`, obtiene el peor resultado (F1 0,7390), lo que indica dificultad con anotaciones de revisión superpuestas.
- El clasificador de la etapa 2 está bajo AGPL-3.0, lo que impone obligaciones de copyleft de red si se ofrece como servicio; la etapa 1 es Apache-2.0. Es necesario revisar la combinación antes de un uso comercial.
- El modelo no procesa texto de las hojas: las etiquetas de línea (`line_label`) quedan excluidas y se delegan explícitamente a OCR externo.
- No se declaran idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación en sentido estricto no aplica (no es un modelo generativo de texto), pero sí existe riesgo de clasificación errónea forzada; el diseño lo mitiga derivando formas no familiares a `unknown_symbol`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- No se especifican tipos de cuantización ni opciones de despliegue concretas (vLLM, llama.cpp, TGI no aplican a este tipo de modelo).

## Enlaces

- Hugging Face: https://huggingface.co/rayanical/pid-symbol-detector
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
