# OpenExplorer/bev_multitask_henet_tinym

## Resumen

BEV Multitask + HENet-tiny es un modelo de percepción multitarea para conducción autónoma que opera exclusivamente con cámaras. Desarrollado por OpenExplorer (Horizon Robotics), toma seis cámaras surround y las proyecta en un espacio de representación bird's-eye view (BEV) compartido, sobre el que ejecuta cinco cabezas de predicción simultáneas: detección 3D de objetos dinámicos, detección 3D de objetos estáticos, ocupación volumétrica, detección de líneas de parada y mapeo vectorizado online de carriles.

El modelo resuelve un problema clásico en percepción automotriz: la inconsistencia entre tareas cuando se ejecutan redes separadas. Al compartir una única feature BEV, las predicciones de detección, espacio libre y mapa quedan alineadas geométricamente. La arquitectura combina un backbone HENet-tiny con un neck FPN y un view transformer BevFormer de una sola pasada, y está calibrado para despliegue en los SoC Horizon J6M y J6P sin lidar en inferencia.

Es relevante porque demuestra la viabilidad de un pipeline multitarea camera-only en hardware embebido automotriz de gama media, con latencias de 77,82 ms en J6M y 47,65 ms en J6P. El repositorio ocupa 4,1 GB y se publica bajo licencia "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BEV multitarea: backbone HENet-tiny + FPN + BevFormer view transformer + cinco cabezas (SparseBEV-style, ocupación, MapTR-style) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de percepción, no de lenguaje) |
| Tipos de cuantizacion | float, calibration y hbm (compilado para Horizon J6M/J6P) |
| Idiomas soportados | no aplica |
| Licencia | other |
| Formato de pesos | no disponible (repo de 4,1 GB; pesos para HEAL / hbdk4-compiler) |

## Arquitectura y entrenamiento

El modelo procesa una entrada de seis cámaras con resolución `(B, 6, 3, 512, 960)` en formato YUV444 con normalización de 128. El backbone HENet-tiny emplea bloques `GroupDWCB`/`AltDWCB`/`DWCB` con downsampling `S2DDown`, con configuración `block_nums=[4,3,8,6]` y `embed_dims=[64,128,192,384]`, inicializado desde un checkpoint preentrenado en ImageNet (`henet_tinym`). Sobre él se aplica un FPN con `in_strides=[32]` y `out_strides=[32]` de dimensión 256, seguido de un `BevFuseModule` que fusiona las features del backbone (384 canales) con las del neck (256) en 256 canales; la rama lidar está desactivada (`lidar_input=False`).

La proyección a BEV se realiza con un `SingleBevFormerViewTransformer` de un solo frame, que genera un canvas compacto de unos 100 m alrededor del vehículo. Sobre esa feature compartida operan cinco cabezas: `DenseBEVSparseHead` para objetos dinámicos (8 clases, 384 anchors, 6 decoder layers, `MemoryBank` con 128 instancias temporales para tracking); otro `DenseBEVSparseHead` para estáticos (2 clases: cono y barrera, 200 anchors); `BevformerOccDetDecoder` + `BEVOCCHead2D` para ocupación (`Dz=16`, 18 clases); `BEVFormerDet2DDecoder` para líneas de parada (1 clase, 100 queries); y `MaptrDetDecoder` + `MapInstanceDetectorHead` para mapa online (3 clases: separador, paso de peatones, borde; 20 puntos por polilínea). Las pérdidas combinan Focal, L1, CrossEntropy, GaussianFocal, MapTRCriterion y BevFormer2DCriterion. No se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Detección 3D de objetos dinámicos con 8 clases y seguimiento temporal mediante banco de memoria de 128 instancias.
- Detección 3D de objetos estáticos (conos y barreras) con 200 anchors.
- Predicción de ocupación volumétrica con 18 clases semánticas y 16 niveles en el eje Z.
- Detección de líneas de parada como cajas 2D en el plano BEV.
- Mapeo vectorizado online de carriles con tres clases (separador, paso de peatones, borde) y polilíneas de 20 puntos.
- Percepción camera-only: no requiere lidar en inferencia.
- Fusión multitarea sobre una feature BEV compartida, lo que garantiza coherencia geométrica entre tareas.
- Despliegue optimizado en SoC Horizon J6M y J6P mediante HEAL 0.14.0 y hbdk4-compiler 4.13.1.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de percepción visual, no un modelo de lenguaje.

## Casos de uso

- Percepción de entorno en ADAS nivel 2+: el modelo entrega detecciones dinámicas y estáticas en un único pase, reduciendo la latencia total del stack de percepción frente a ejecutar redes separadas.
- Planificación de espacio libre: la cabeza de ocupación (18 clases, `Dz=16`) proporciona un mapa volumétrico que el planificador puede usar para evitar colisiones con obstáculos no incluidos en las clases de detección.
- Localización y mapas: la cabeza MapTR genera polilíneas de carril en tiempo real, útil para sistemas que no dispongan de mapas HD actualizados o para validar su consistencia.
- Detección de líneas de parada en intersecciones: la cabeza dedicada (`num_query=100`) permite al vehículo detenerse con precisión en cruces regulados por semáforo o señalización.
- Seguimiento multi-objeto: el `MemoryBank` con 128 instancias temporales permite mantener identidad de objetos entre frames, necesario para predicción de trayectorias.
- Validación y regresión de percepción: el modelo sirve como referencia cuantitativa (NDS, mIoU, mAP) para comparar variantes de backbone, calibración o compilación en el mismo hardware.
- Prototipado en vehículo de bajo coste: al ser camera-only y caber en J6M/J6P, permite desplegar percepción BEV sin lidar ni GPUs de gran consumo.

## Benchmarks y rendimiento

Resultados medidos con configuración `March.NASH_M` (J6M); la tarea no tiene fase QAT. Versión HEAL 0.14.0 / hbdk4-compiler 4.13.1 / horizon_plugin_pytorch 3.4.5 (board UCP 3.16.2).

| Plataforma | Métrica | float | calibration | hbm |
|---|---|---|---|---|
| J6M | Dynamic NDS | 0,4553 | 0,4480 | 0,4535 |
| J6M | Static NDS | 0,4873 | 0,4839 | 0,4842 |
| J6M | Occ mIoU | 0,3422 | 0,3401 | 0,3399 |
| J6M | stop_line NDS | 0,4802 | 0,4762 | 0,4759 |
| J6M | MapTR mAP | 0,5486 | 0,5405 | 0,5376 |

Rendimiento (FPS con 8 hilos single-core; latencia single-core single-thread; memoria como pico de uso DDR; fuente `tools/test_perf_all.py`, intervalo de muestreo 200 ms):

| Plataforma | Latencia (ms) | FPS | Memoria (MB) |
|---|---|---|---|
| J6M | 77,82 | 13,21 | 386,90 |
| J6P | 47,65 | 76,17 | 373,50 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Despliegue objetivo en SoC Horizon J6M y J6P; no se documenta soporte para GPU convencionales.
- VRAM estimada: no disponible (el modelo se compila a formato `hbm` para NPU Horizon).
- GPU recomendadas: no aplica; el modelo está calibrado para aceleradores Horizon.
- Memoria DDR: 386,90 MB en J6M y 373,50 MB en J6P (pico).
- Latencia: 77,82 ms (J6M) y 47,65 ms (J6P) en single-core single-thread.
- Throughput: 13,21 FPS (J6M) y 76,17 FPS (J6P) con 8 hilos single-core.
- Opciones de despliegue: HEAL 0.14.0 + hbdk4-compiler 4.13.1 + horizon_plugin_pytorch 3.4.5; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Entrada: 6 cámaras a 512x960 en YUV444.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia arquitectónica, el modelo se apoya en dos trabajos publicados con los que comparte diseño de cabezas:

| Modelo | Tipo | Tareas | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEV Multitask + HENet-tiny | Multitarea BEV camera-only | 5 tareas | 6 cámaras 512x960 | other | Hugging Face (OpenExplorer) |
| SparseBEV | Detección 3D | 1 tarea | Multi-cámara | no disponible | GitHub (MCG-NJU) |
| MapTR | Mapeo online | 1 tarea | Multi-cámara | no disponible | GitHub (hustvl) |

Comparativa de rendimiento numérico: no disponible.

## Limitaciones y advertencias

- Modelo de percepción visual: no procesa lenguaje, no soporta tool calling ni razonamiento simbólico.
- Dependencia de cámara: sin lidar en inferencia, el rendimiento puede degradarse en condiciones de baja iluminación, lluvia, deslumbramiento o cámaras sucias.
- Métricas modestas: NDS dinámico de 0,4553 y mIoU de ocupación de 0,3422 indican margen de mejora; no apto para conducción autónoma nivel 4+ sin validación adicional.
- Licencia "other": es imprescindible revisar los términos exactos antes de cualquier uso comercial; no es una licencia open source estándar.
- Calibración específica: los resultados están medidos en J6M/J6P con versiones concretas de HEAL y hbdk4-compiler; cambios de versión pueden alterar precisión y latencia.
- Idiomas: no aplica; el modelo no tiene capacidades lingüísticas.
- Riesgo de alucinación: en el contexto de percepción, se traduce en detecciones falsas positivas o mapas inconsistentes; requiere validación con ground truth en el dominio de despliegue.
- Sesgos: no documentados en la información disponible; el dataset de entrenamiento no se especifica.
- Sin fase QAT declarada, la variante `hbm` puede presentar pequeñas diferencias de precisión frente a `float`.

## Enlaces

- Hugging Face: https://huggingface.co/OpenExplorer/bev_multitask_henet_tinym
- Blog de referencia Horizon (Dense multitask_v3.0): https://developer.horizon.auto/blog/14189
- Repositorio SparseBEV: https://github.com/MCG-NJU/SparseBEV
- Paper SparseBEV: https://arxiv.org/abs/2308.09244
- Repositorio MapTR: https://github.com/hustvl/MapTR
- Paper MapTR: https://arxiv.org/abs/2208.14437
