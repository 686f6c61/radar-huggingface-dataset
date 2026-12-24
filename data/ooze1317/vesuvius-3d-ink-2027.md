# Ooze1317/vesuvius-3d-ink-2027

## Resumen

`Ooze1317/vesuvius-3d-ink-2027` es un pipeline de segmentación 3D para detección de tinta en volúmenes de tomografía computarizada (CT) de los papiros de Herculano, desarrollado por el usuario Ooze1317 en el marco del Vesuvius Challenge (premio de 3D Ink Detection). No es un modelo único, sino un ensemble de tres componentes: un motor geométrico local (RectoLift-3D), un modelo de segmentación densa tridimensional (DinoVolDirect-3D, basado en un ViT adaptado con supervisión puntual dispersa) y una fusión por rayos normales dentro de cada recorte (*crop*).

El pipeline toma únicamente un volumen CT en formato OME-Zarr (y opcionalmente una línea central del ombligo del papiro) y produce un volumen Zarr `uint8` con probabilidades de tinta. La innovación clave es que toda predicción ocurre estrictamente dentro de un recorte cúbico de como máximo 2,500 mm de lado, sin intercambiar información entre recortes ni usar mallas de superficie externas; únicamente se combinan los resultados con media ponderada de Hann 3D en las zonas solapadas.

Es relevante ahora porque el premio Vesuvius Challenge 3D Ink Detection exige precisamente predicciones 3D locales, sin mallas ni información global, y este repositorio publica una implementación determinista (semilla fija 2027) con pesos fijos, compatible con resoluciones de escaneo de 8,64 µm a 12 µm y con un modo de inferencia en streaming que mantiene el uso de RAM por debajo de 4 GB. La licencia MIT facilita su reutilización en investigación y producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de dos ramas: RectoLift-3D (segmentación 2.5D sobre superficie recto con lectura de capas 17-slice y fusión por rayos normales 1D) y DinoVolDirect-3D (ViT con `PointDenseHead`, últimos 6 bloques ajustados y cabeza residual de 96 dimensiones) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana espacial máxima de 2,500 mm por recorte cúbico, con sub-recortes de 128³ en inferencia densa |
| Tipos de cuantización | no disponible; inferencia en float32 con salida `uint8` Zarr |
| Idiomas soportados | no disponible (modelo no lingüístico; salida de probabilidad de tinta) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`teacher_305k.pt`, `soup_v51_champion.pt`); salida en OME-Zarr `uint8` |
| Tamaño del repositorio | 0,5 GB |
| Dependencias externas | `scrollprize/surface_m7_nnunet`, `ruiconte/argus-v3`, `domenicor046/reader-v4`, `domenicor046/reader-v3`, `scrollprize/dinovol_ps8_9.6um_101626` |
| Resoluciones de voxel soportadas | 8,64 µm, 9,36 µm, 9,77 µm, 10,0 µm, 12,0 µm (S = 208–256 según voxel) |

## Arquitectura y entrenamiento

RectoLift-3D predice probabilidades locales de lámina recto con `scrollprize/surface_m7_nnunet`, rota el recorte hacia la normal dominante de la lámina (tensor de estructura) y aplana los envoltorios curvos paralelos mediante integración de Poisson con FFT 2D, ventana R y condiciones de contorno de Neumann en tres pasadas y tres bandas (`max_shift = 48` vóxeles, invertible por unwarping de punto fijo). La polaridad recto-versus-verso se fija directamente desde la asimetría de intensidad CT en los picos de `surface_m7` (`d_CT = mean(CT[r+2..4] - CT[r-4..-2])`), con respaldo a una sonda de paso 8 si `|d_CT| < 3,0`. Después ejecuta un barrido denso de 17 cortes con paso 2 (`depth_shift_eval = (-1, +1)`) usando `argus-v3`, `reader-v4` y `reader-v3`, filtrado por una máscara de tolerancia de recto y ocupación de papiro.

DinoVolDirect-3D afina `scrollprize/dinovol_ps8_9.6um_101626` (cabeza `PointDenseHead` y últimos 6 bloques ViT) con supervisión 3D de puntos dispersos y una cabeza residual de 96 dimensiones (`ink_32d` inicializada con etiquetas humanas y un MLP residual `dense_64d -> 32 -> 1` con inicialización a cero). Se entrenó sobre 29 papiros legales: 313 cubos de malla verdadera a 113/116 keV, 209 cubos de destilación del tercio inferior interior y 189 cubos L2 de STOS humanos, con pérdida de margen emparejada solo sobre huecos de aire (`d = ±6,5`, `CT < 68`) y anclaje L2-SP al profesor `teacher_305k.pt`. Los pesos finales (`soup_v51_champion.pt`) son la media en el espacio de pesos 0,30 `teacher_305k` + 0,30 `v4` + 0,40 `v5.1`. En inferencia se ejecuta una lectura densa de paso 1 sobre sub-recortes solapados de 128³ dentro del recorte actual.

La fusión final se realiza dentro del recorte: la predicción de DinoVolDirect-3D se rota y deforma al mismo marco aplanado `(R, Z, T)`, se aplica un bloqueo de pico 1D por rayo normal (`kernel = (9, 1, 1)`, `p2_cal * ratio^1.45`) sin alcance tangencial, y se mezclan ambas ramas con `w1 = 0.05 + 0.40 * c_sheet`. La salida se escribe mediante un búfer circular Z en float32 procesando columnas macro Y-X de 1024×1024 y chunks `(128, 128, 128)` en Zarr `uint8`, con alternativa en Python puro (zarr + fsspec) cuando `vc_reader` no está instalado.

## Capacidades

- Segmentación 3D de tinta sobre volúmenes CT de papiros de Herculano, con salida de probabilidad `uint8` en formato Zarr.
- Detección directa sobre CT bruta a 8–9,6 µm sin mallas de superficie ni segmentación previa externa.
- Estimación automática de la polaridad recto-versus-verso mediante asimetría de intensidad CT, sin necesidad de la línea central del ombligo.
- Funcionamiento por recortes (*crop-local*) sin intercambio de información entre fronteras, cumpliendo la restricción del premio 3D Ink Detection.
- Inferencia determinista con semilla fija 2027 y pesos fijos; paridad entre ejecuciones dentro de `max_u8_diff <= 1`.
- Generalización a resoluciones de escaneo no vistas y a energías de 113 keV y 116 keV.
- Ejecución en streaming con memoria inferior a 4 GB incluso en volúmenes completos del tercio superior del papiro.
- Compatibilidad con entornos Python 3.10–3.14 con GPU, incluido Google Colab, mediante modo alternativo sin extensiones C++.
- No dispone de capacidades lingüísticas, tool calling, modo agente, visión general ni capacidades multimodales.

## Casos de uso

- Segmentación de tinta en nuevos papiros de Herculano: para cualquier volumen CT en OME-Zarr, el pipeline genera un volumen Zarr de probabilidades de tinta en una sola ejecución sin requerir mallas trazadas a mano, lo que permite procesar decenas de volúmenes de forma reproducible.
- Integración en el flujo de trabajo del Vesuvius Challenge: el cumplimiento estricto de la restricción de predicciones locales de 2,500 mm y la ausencia de intercambio entre recortes lo hacen apto para envíos oficiales de la competición.
- Procesamiento de volúmenes grandes con recursos limitados: el búfer circular Z de 1024×1024 píxeles y el límite de 4 GB de RAM permiten ejecutar la inferencia sobre el tercio superior completo de un papiro en una sola máquina con RTX 5060 Ti.
- Reconstrucción de texto griego en regiones ya candidatas: la métrica `corr` (correlación con texto griego) de 0,787 en `PHerc0343` a 116 keV permite ordenar y priorizar capas con probabilidad de texto legible antes de una lectura humana.
- Comprobación rápida de la polaridad y la alineación de capas: el bloqueo de polaridad mejora la AUC de 0,6984 a 0,8325 en `PHerc0211`, lo que resulta útil como diagnóstico de calidad de un escaneo nuevo antes de un entrenamiento adicional.
- Investigación reproducible en detección de tinta 3D: con pesos fijos, semilla 2027 y paridad verificada entre ejecuciones, es adecuado como línea base para comparar nuevos métodos de segmentación en desarrollo.
- Preprocesado para entrenamiento futuro: la salida Zarr `uint8` con chunks de 128³ sirve directamente como etiqueta débil o candidato de destilación para modelos de segmentación posteriores.

## Benchmarks y rendimiento

Los resultados publicados son predicciones 3D ciegas, sin malla, sin ombligo y sin test-time augmentation.

| Método | 113 keV `PHerc0841 w00` (GT humana) | 116 keV `PHerc0343` (texto griego) |
|---|---|---|
| Línea base oficial `stos-25.57m` | AUC 0,5523; AP 0,3438 | no disponible |
| Oráculo 2.5D `argus-v3` con malla trazada a mano | AUC 0,9184; AP 0,7702 | referencia |
| RectoLift-3D solo | AUC 0,7425 (s3 0,7710); AP 0,5996; bl6 0,132 | AUC 0,9919; corr 0,887; bl6 0,053 |
| DinoVolDirect-3D solo (en recorte) | AUC 0,9227; AP 0,8487; bl6 0,201 | AUC 0,8822 (s3 0,8888); corr 0,607; bl6 0,246 |
| **Ensemble combinado en recorte** | **AUC 0,8779 (s3 0,8822); AP 0,8257; bl6 0,122** | **AUC 0,9586; corr 0,787; bl6 0,101** |

Comprobaciones de extremo a extremo con `infer_3d_ink.py`, `step=160`, `seed=2027`:

| Prueba | Metrics |
|---|---|
| `PHerc0343` 116 keV nunca visto (tira 1536×512) | AUC_s3 0,9291; corr 0,7422; bl6 0,0976 |
| `PHerc0841 w00` 113 keV nunca visto (tira 1024×512 GT humana) | AUC_s3 0,8887; AP_s3 0,7529; bl6 0,1129 |
| `PHerc0211 lines123` 113 keV con solapamiento cero (tira 1536×768) | AUC_s3 0,8325; corr 0,5503; bl6 0,0208 |

Tiempo de referencia: 30,8 s para un recorte de 256³ en una RTX 5060 Ti en modo Python puro (sin `vc_reader`), con paridad dentro de `max_u8_diff <= 1`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la inferencia densa trabaja con sub-recortes de 128³ en float32 y el búfer de salida es `uint8` Zarr, por lo que el requisito de VRAM depende de los modelos backbone cargados (`surface_m7`, `argus-v3`, `reader-v4`, `reader-v3`, `dinovol`) y no se detalla en la model card.
- RAM del sistema: inferior a 4 GB gracias al búfer circular Z para volúmenes completos del tercio superior del papiro.
- GPU recomendada por el autor: RTX 5060 Ti, con 30,8 s por recorte de 256³.
- Compatibilidad con GPU consumer: sí, verificado en RTX 5060 Ti; no se detallan otras tarjetas.
- Aceleradores profesionales: no disponible (no se especifican pruebas en A100, H100 u otros).
- Opciones de despliegue: script CLI `infer_3d_ink.py`; con `vc_reader` instalado o en modo Python puro con `zarr`, `fsspec` y `pillar2/dinovol_loader.py` sobre Python 3.10–3.14, incluido Google Colab.
- Latencia y throughput: 30,8 s por recorte de 256³ en RTX 5060 Ti en el modo sin C++ y paridad con el modo `vc_reader`.

## Comparativa con modelos similares

| Modelo | Tipo | Predicción | Resultado destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ooze1317/vesuvius-3d-ink-2027` | Ensemble 3D en recorte | Volumen `uint8` Zarr desde CT bruta | AUC 0,9586 en `PHerc0343` 116 keV | MIT | Hugging Face, 0 descargas |
| `stos-25.57m` (línea base oficial) | Línea base 3D | Probabilidad 3D | AUC 0,5523 en `PHerc0841 w00` | no disponible | Referencia citada en la model card |
| Oráculo `argus-v3` con malla manual | Modelo 2.5D | Probabilidad sobre malla | AUC 0,9184; AP 0,7702 en `PHerc0841 w00` | no disponible | Modelo accesible, pero requiere malla trazada a mano |
| `domenicor046/reader-v4` y `reader-v3` | Lectores 2.5D | Probabilidad por capa | Usados como componente dentro de RectoLift-3D | no disponible | Hugging Face |

El diferencial del ensemble es que alcanza métricas cercanas al oráculo con malla manual sin usar malla alguna, superando la línea base oficial `stos-25.57m` en más de 0,32 puntos de AUC en `PHerc0841 w00`. En contrapartida, la línea base oficial y el oráculo no requieren ensamblar cinco checkpoints externos.

## Limitaciones y advertencias

- El pipeline depende de cinco checkpoints externos (`surface_m7_nnunet`, `argus-v3`, `reader-v4`, `reader-v3`, `dinovol_ps8_9.6um_101626`); sus licencias individuales no se detallan en la model card y deben revisarse antes de uso comercial.
- El ensemble no supera a DinoVolDirect-3D por separado en la métrica AUC de `PHerc0841 w00` (0,8779 frente a 0,9227); la ventaja del ensemble está en el parámetro `bl6` y en la consistencia entre energías.
- El rendimiento cae en regiones con solapamiento cero o líneas múltiples: AUC_s3 0,8325 y corr 0,5503 en `PHerc0211 lines123`.
- El bloqueo de polaridad depende de umbrales heurísticos (`|d_CT| < 3,0` para activar la sonda de respaldo); escaneos con contraste pobre pueden invertir la polaridad recto-verso.
- La ventana está limitada a 2,500 mm por recorte y no se intercambia información entre recortes, lo que puede degradar la coherencia global en capas con discontinuidades mayores que ese tamaño.
- Solo se documentan volúmenes de 113 keV y 116 keV; el comportamiento en otras energías de haz no está cuantificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline de Hugging Face declarado: no existe validación de terceros más allá de las métricas de la propia model card.
- No se documentan sesgos del modelo en el sentido estadístico (es un modelo de imagen espacial), pero sí existe riesgo de falsos positivos y falsos negativos en zonas con delaminación o papiro destruido, tal como reflejan los valores de `bl6` y `corr`.
- El tiempo de inferencia de 30,8 s por recorte de 256³ implica horas por volumen completo; debe planificarse el cómputo antes de lanzar volúmenes enteros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ooze1317/vesuvius-3d-ink-2027
- Vesuvius Challenge, premio 3D Ink Detection: https://scrollprize.org/prizes#3d-ink-detection-prize
- Modelo `scrollprize/surface_m7_nnunet`: https://huggingface.co/scrollprize/surface_m7_nnunet
- Modelo `ruiconte/argus-v3`: https://huggingface.co/ruiconte/argus-v3
- Modelo `domenicor046/reader-v4`: https://huggingface.co/domenicor046/reader-v4
- Modelo `domenicor046/reader-v3`: https://huggingface.co/domenicor046/reader-v3
- Modelo `scrollprize/dinovol_ps8_9.6um_101626`: https://huggingface.co/scrollprize/dinovol_ps8_9.6um_101626
