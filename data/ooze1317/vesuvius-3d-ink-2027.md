# Ooze1317/vesuvius-3d-ink-2027

## Resumen

RectoLift-3D (v2.6) es un modelo de deteccion de tinta en 3D sobre volumenes de tomografia computerizada (CT) de los papiros de Herculano, desarrollado por el usuario Ooze1317 para el premio Vesuvius Challenge 3D Ink Detection Prize. El modelo procesa directamente volumenes CT OME-Zarr sin necesidad de segmentacion externa, mallas ni linea central del umbilicus, y genera como salida un volumen OME-Zarr multiescala en `uint8` listo para visualizacion en VC3D/Neuroglancer.

El sistema combina cuatro puntos de control auditables con licencia MIT (`rectina-m6`, `rectina-m4`, `argus-v3` y `WSMPolarityHead v1`) junto con el modelo de orientacion de superficie `scrollprize/winding_surface_model_v2`, que aporta solo geometria y ninguna etiqueta de tinta. La inferencia se ejecuta por cultivos cubicos de hasta 2,5 mm de lado, con fusion mediante promedio ponderado gaussiano 3D entre cultivos solapados, y funciona en una unica GPU de 16 GB con menos de 8 GB de RAM de sistema (menos de 4 GB con `--tile-yx 512`), o en GPU de 6 a 8 GB con `--reader-batch 4 --no-compile`.

Su relevancia radica en que elimina la dependencia de mallas trazadas manualmente o de la linea central del umbilicus, mantiene los mismos pesos y semilla fija (`2027`) en todos los rollos y logra resultados en `PHerc0841` y `PHerc1447` comparables o ligeramente superiores a la referencia 2D `Argus-v3` ejecutada sobre mallas oficiales trazadas a mano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido 3D: modelo de orientacion de superficie `scrollprize/winding_surface_model_v2` (WSM-v2) + tensor de estructura DoG 3D + cabeza de polaridad 3D `WSMPolarityHead` (700k parametros) + pila de superficies WLS de placas finas 3D + lectura 2.5D con mezcla Dual-DoG |
| Parametros totales | No disponible de forma agregada; la cabeza `WSMPolarityHead v1` tiene 700k parametros y el peso principal `wsm_polarity_head_v1.pt` ocupa 5,61 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el procesamiento es por cultivos cubicos de hasta 2,500 mm (`S = min(256, int(2500 / voxel_size_um) // 32 * 32)`) |
| Tipos de cuantizacion | No disponible; el peso principal se distribuye en PyTorch (`.pt`) |
| Idiomas soportados | No disponible (modelo de vision sobre volumenes CT, no de texto) |
| Licencia | MIT (pesos y codigo; `wsm_polarity_head_v1.pt` MIT con SHA-256 en `weights_sha256.json`) |
| Formato de pesos | PyTorch `.pt`; entrada y salida en OME-Zarr |

## Arquitectura y entrenamiento

El pipeline opera integramente dentro de un cultivo cubico de lado `S = min(256, int(2500 / voxel_size_um) // 32 * 32)`, lo que equivale a 256 vóxeles (2,212 mm a 8,640 um y 2,397 mm a 9,362 um). En primer lugar se estiman las normales de superficie combinando el tensor de orientacion `Q` de una pasada central de `192^3` de `scrollprize/winding_surface_model_v2` con el tensor de estructura 3D de un volumen CT filtrado con un DoG 3D separable de cinco bandas, sin pesos aprendidos. A continuacion, la cabeza `WSMPolarityHead` resuelve la polaridad firmada sin umbilicus usando caracteristicas congeladas de WSM-v2 y fue entrenada con cuatro rollos no pertenecientes al Grand Prize, aumentacion sintetica de colapso de huecos de aire y sin etiquetas de tinta (1.390 cubos con cajas delimitadoras exactas en `data/wsm_polarity_training_regions.csv`). Cuando mas del 12 % de la superficie invierte la polaridad (`pol_map < -0.30`), el motor ejecuta una pasada invertida `SO(3)` diestra y mezcla a traves del pliegue.

Sobre esa base se construye la pila de superficies WLS por profundidad con el solver MIT `ink3d_lift.py` de Yupeng Tang (`step = 4`, `smax = 120`), en un marco `(u, v, w)` alineado con el eje Z del rollo, y se aplica una mezcla de lectores 2.5D: `rectina-m6^0.35 * rectina-m4^0.25 * argus-v3^0.40` promediando 0 y 180 grados, combinando CT bruto (0,70) y vista DoG 3D (0,30). La salida se escala con `p^3.0` antes de cuantizar a `uint8`. Los cuatro puntos de control se verifican mediante metadatos incrustados para confirmar cero solapamiento con los 13 rollos del Grand Prize y con los rollos de evaluacion (`PHerc0841`, `PHerc1447`, `PHerc0846A`, `PHerc0343`). No se dispone de informacion sobre volumen total de tokens, composicion del dataset ni procesos de RLHF o DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Deteccion de tinta en 3D directamente sobre volumenes CT de papiros de Herculano a resolucion de 8 a 9,6 um.
- Inferencia sin segmentacion externa, sin mallas y sin linea central del umbilicus.
- Generacion de salida OME-Zarr multiescala `uint8` con piramide max-pooled (`0`, `1`, `2`) compatible con VC3D y Neuroglancer.
- Procesamiento por cultivos solapados con fusion mediante promedio ponderado gaussiano 3D (`sigma = 48`), sin cruce de datos entre fronteras de cultivo.
- Determinismo: mismos pesos, ajustes y semilla fija (`2027`) en todos los rollos.
- Resolucion de polaridad firmada en rollos comprimidos mediante la cabeza neural `WSMPolarityHead`, con respaldo al criterio de diferencia `CT(+3) - CT(-3)`.
- Pasada invertida `SO(3)` automatica para pliegues apretados con inversion de polaridad superior al 12 %.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision 2D convencional, tool calling, agentes ni multilingues.

## Casos de uso

- Analisis de rollos del Vesuvius Challenge: ejecutar `infer_3d_ink.py` sobre un volumen CT OME-Zarr de un rollo de Herculano para obtener un volumen de tinta etiquetado en `uint8` y evaluarlo con la metrica oficial del premio, gracias a que el pipeline no requiere mallas ni umbilicus.
- Reconstruccion de texto en rollos no abiertos: aplicar el pipeline sobre rollos completos como `PHerc0841` (1.087 cultivos) o `PHerc1447` (998 cultivos activos) para generar mapas de tinta utilizables en la lectura filologica, con un coste de 4,85 s por cultivo en una RTX 5060 Ti de 16 GB.
- Visualizacion interactiva en VC3D o Neuroglancer: la salida OME-Zarr multiescala con niveles `0`, `1` y `2` permite cargar directamente el volumen en visores WebGL para inspeccion humana de las letras detectadas.
- Investigacion en rollos con pliegues comprimidos: la cabeza `WSMPolarityHead` y la pasada invertida `SO(3)` resuelven casos donde el criterio `CT(+3) - CT(-3)` falla (62 a 73 % de cultivos invertidos en partes de `PHerc0846A`), permitiendo procesar rollos que otros metodos descartan.
- Despliegue en laboratorio con hardware modesto: con `--tile-yx 512` el pipeline cabe en menos de 4 GB de RAM de sistema y en GPU de 6 a 8 GB usando `--reader-batch 4 --no-compile`, lo que permite reproducir la inferencia en estaciones de trabajo de investigacion sin acceso a GPU de datacenter.
- Evaluacion y auditoria de modelos de tinta: los puntos de control con licencia MIT y los metadatos de verificacion de cero solapamiento con los rollos del Grand Prize permiten reproducir y auditar resultados de forma independiente, con semilla fija y sin dependencias propietarias.
- Generacion de datos de entrenamiento para modelos 2D: los volumenes de tinta producidos por `RectoLift-3D` pueden servir como pseudoetiquetas para entrenar o validar lectores 2.5D/2D sobre volumenes CT sin necesidad de trazar mallas manualmente.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a inferencia con `--mode v26`, semilla `2027`, sin malla ni umbilicus, a 4,85 s por cultivo en una RTX 5060 Ti de 16 GB. La verdad de referencia etiquetada a mano comprende 5.923.193 pixeles/puntos y se mantiene separada de las renderizaciones 2D de referencia (`PHerc0343`). La comparacion con `Argus-v3` 2D sobre mallas oficiales trazadas a mano proviene de la model card de `ruiconte/argus-v3`.

| Benchmark | True human GT | `Argus-v3` 2D (malla oficial) | `RectoLift-3D v2.6` Dual-DoG30 (por defecto, sin malla) | `RectoLift-3D v2.6` Native (`--dual-dog-weight 0`) |
|---|---:|---:|---:|---:|
| `PHerc0841` (3 hojas completas, 113 keV, `step=128`) | 3.870.143 px | 0,872 (media de 3 hojas) | 0,881 | No disponible en el fragmento |
| `PHerc1447` (998 cultivos activos, `step=160`) | No disponible | 0,826 (media de 2 hojas) | 0,824 Dual / 0,828 Native | 0,828 |

Notas adicionales aportadas por la model card: la mezcla Dual-DoG reduce falsos positivos en papiro en blanco (`PHerc0800`) y en brillo mineral (`PHerc0125`) frente a CT bruto solo, con una caida de aproximadamente 0,15 a 0,4 puntos porcentuales en AUC frente a la verdad humana. El escalado `p^3.0` reduce el suelo de papiro en blanco (de 0,28 a 0,022) sin modificar AUROC ni FPR a recall igualado, a costa de comprimir los trazos reales a `u8 = 25 a 120`. La model card esta truncada en el apartado de benchmarks, por lo que no se dispone de la tabla completa de `AUC_s3` y localizacion por hoja ni de resultados para `PHerc0846A`.

## Requisitos de hardware

- VRAM estimada: ejecucion en una unica GPU de 16 GB con `--tile-yx 1024` (menos de 8 GB de RAM de sistema) o menos de 4 GB de RAM de sistema con `--tile-yx 512`; en GPU de 6 a 8 GB es necesario `--reader-batch 4 --no-compile`.
- GPU recomendadas: RTX 5060 Ti de 16 GB (rendimiento medido de 4,85 s por cultivo); compatibles con GPU de 6 a 8 GB con los ajustes de lote reducido y compilacion desactivada.
- Cabe en GPU de consumo: si, en GPUs de 6 a 8 GB con `--reader-batch 4 --no-compile`, y en GPUs de 16 GB como la RTX 5060 Ti.
- Opciones de despliegue: script CLI `infer_3d_ink.py` del repositorio `puzzled-pancake/vesuvius-3d-ink-2027`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables, al ser un modelo de vision 3D).
- Latencia y throughput: 4,85 s por cultivo en una RTX 5060 Ti de 16 GB; la model card no publica cifras de latencia para otras GPU.
- Almacenamiento: el repositorio ocupa 0,6 GB; la salida es un OME-Zarr multiescala de `uint8`, cuyo tamano depende del volumen procesado.
- Requisitos de entrada: los metadatos de espaciado de voxel son obligatorios; si faltan, el CLI termina con error salvo que se pase `--voxel-size-um`.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Requiere malla o umbilicus | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|---|
| `RectoLift-3D v2.6` | 3D sin malla | OME-Zarr CT | No | MIT | Repositorio de codigo y pesos en Hugging Face | `PHerc0841`: 0,881 Dual-DoG30 (sin malla); `PHerc1447`: 0,824 Dual / 0,828 Native |
| `Argus-v3` (`ruiconte/argus-v3`) | 2.5D sobre malla | Mallas trazadas a mano | Si | No disponible | Hugging Face | `PHerc0841`: 0,872 (media de 3 hojas); `PHerc1447`: 0,826 (media de 2 hojas) |
| `scrollprize/winding_surface_model_v2` | Geometria de orientacion de superficie | CT OME-Zarr | No aplica (solo geometria) | No disponible | Hugging Face (`scrollprize`, publicacion oficial de 2026-12-15) | No disponible; se usa como componente del pipeline (0,18 s por pasada central de `192^3`) |
| `JasonW25/Scroll-Super-Resolution` | Filtrado DoG 3D (coeficientes matematicos, sin pesos aprendidos) | CT | No aplica | No disponible | Hugging Face | No disponible; se usa como componente de la etapa de filtrado (aproximadamente 5 ms) |

## Limitaciones y advertencias

- Alucinacion: no aplica en el sentido de un modelo de lenguaje, pero la deteccion de tinta puede producir falsos positivos en papiro en blanco y en brillo mineral; la mezcla Dual-DoG mitiga ese efecto con una caida de 0,15 a 0,4 puntos porcentuales en AUC frente a la verdad humana.
- Compresion de contraste en la salida: el escalado `p^3.0` comprime los trazos reales a `u8 = 25 a 120`, lo que puede dificultar la inspeccion visual directa de trazos debiles.
- Inversion de polaridad: en rollos comprimidos el criterio `CT(+3) - CT(-3)` se invierte en el 62 a 73 % de los cultivos en partes de `PHerc0846A` y queda por debajo de umbral (`|d_CT| < 2`) en 5 de 13 cultivos del Grand Prize; la cabeza de polaridad lo resuelve solo parcialmente, con umbral de confianza `|pol_score| >= 0,35`.
- Pliegues apretados: la pasada invertida `SO(3)` se activa cuando mas del 12 % de la superficie invierte la polaridad (`pol_map < -0,30`) y mezcla a traves del pliegue, lo que puede introducir artefactos en zonas de pliegue intenso.
- Resolucion y escala: los cultivos estan limitados a 2,500 mm de lado, por lo que los trazos que cruzan fronteras de cultivo dependen de la fusion gaussiana; un ajuste de `step` mayor (por ejemplo, 160 frente al valor por defecto 128) reduce el tiempo de evaluacion pero puede afectar a la cobertura.
- Metadatos obligatorios: sin metadatos de espaciado de voxel, el CLI falla salvo que se indique `--voxel-size-um`; el ajuste de `tile-yx` y `reader-batch` debe reducirse en GPU de 6 a 8 GB.
- Cobertura incompleta de la informacion: la model card publicada esta truncada en el apartado de benchmarks, por lo que faltan resultados completos de `PHerc0846A` y las metricas por hoja de `AUC_s3` y localizacion.
- Licencia: los pesos y el codigo son MIT, pero el uso de `scrollprize/winding_surface_model_v2` se rige por los terminos del tercero (documentados en `THIRD_PARTY.md`), que no se detallan en la informacion disponible.
- Adopcion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion independiente por terceros.
- Sesgos: no se dispone de informacion sobre sesgos de dominio; el modelo declara comprobacion de cero solapamiento con los 13 rollos del Grand Prize y con los rollos de evaluacion, pero no con otros papiros o volumenes CT ajenos al reto.

## Enlaces

- Hugging Face: https://huggingface.co/Ooze1317/vesuvius-3d-ink-2027
- Repositorio de codigo (GitHub): https://github.com/puzzled-pancake/vesuvius-3d-ink-2027
- Vesuvius Challenge 3D Ink Detection Prize: https://scrollprize.org/prizes#3d-ink-detection-prize
- Modelo de orientacion de superficie: https://huggingface.co/scrollprize/winding_surface_model_v2 (referencia oficial de 2026-12-15)
- Coeficientes de filtrado DoG: https://huggingface.co/JasonW25/Scroll-Super-Resolution
- Modelo de referencia 2.5D: https://huggingface.co/ruiconte/argus-v3
- Archivos mencionados en el repositorio: `weights_sha256.json`, `THIRD_PARTY.md`, `data/wsm_polarity_training_regions.csv`, `sample_pherc0343_v26_ome.zarr/`, `docs/before_after_v26.png`, `infer_3d_ink.py`, `rectolift3d/engine_v25.py`, `rectolift3d/wsm_polarity_head.py`
