# yifei-liu/LoopVGGT

## Resumen

LoopVGGT es un marco de inferencia "training-free" (sin reentrenamiento) que mejora las capacidades de reconstruccion 3D y estimacion de pose de camara de transformers de geometria visual preentrenados. Lo desarrolla el laboratorio Visionary-Laboratory y se publica como wrapper de `AutoModel` sobre el checkpoint congelado `facebook/VGGT-1B`. La idea central es reejecutar un bloque contiguo de la ventana de atencion (concretamente los pares [5, 8]) K=4 veces aplicando actualizaciones de Euler amortiguadas con paso 1/K, sin modificar el grafo de computo nativo del backbone.

El modelo resuelve el problema de la geometria "fantasma" o desalineada que aparece en reconstrucciones multivista de VGGT en escenas con paredes, relieves o pasillos; al iterar el bloque de atencion se refina la coherencia geometrica sin necesidad de fine-tuning. Es relevante porque demuestra que un ajuste puramente de inferencia puede mejorar simultaneamente la precision de pose y la calidad de la nube de puntos en cinco backbones distintos (VGGT, Pi3, Depth Anything 3, MapAnything, VGGT-Ω) y nueve benchmarks.

El repositorio de Hugging Face no redistribuye pesos: solo contiene el codigo del wrapper (`configuration_loopvggt.py`, `modeling_loopvggt.py`, `config.json`) bajo licencia MIT, y descarga en tiempo de ejecucion el checkpoint original de VGGT-1B. El uso requiere `trust_remote_code=True` y la instalacion del paquete `vggt` desde el repositorio de Facebook Research.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Geometry Transformer (VGGT-1B) con bucle de inferencia sobre ventana de atencion [5, 8], K=4 |
| Parametros totales | 1B (heredados de facebook/VGGT-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del numero de vistas de entrada) |
| Tipos de cuantizacion | no disponible (el wrapper no especifica cuantizaciones; depende del checkpoint upstream) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | MIT para el wrapper; pesos sujetos a la licencia y politica de uso aceptable de VGGT |
| Formato de pesos | safetensors (descargados desde facebook/VGGT-1B); el wrapper no contiene pesos |

## Arquitectura y entrenamiento

LoopVGGT no entrena ningun parametro: es un marco de inferencia que reutiliza el backbone VGGT-1B congelado. La innovacion consiste en identificar un bloque contiguo de la ventana de atencion (pares [5, 8]) y reejecutarlo K=4 veces aplicando actualizaciones de Euler con paso 1/K sobre las representaciones intermedias, manteniendo intacto el grafo de computo original. Este esquema se inspira en la idea de "looped transformers" y decodificacion iterativa, pero sin modificar los pesos ni anadir capas nuevas.

El entrenamiento del modelo base VGGT-1B (Facebook Research) no se detalla en la informacion proporcionada; se sabe que es un transformer de geometria visual de 1B de parametros disenado para reconstruccion 3D, estimacion de pose de camara, profundidad y puntos 3D a partir de multiples vistas. LoopVGGT se evalua con una configuracion fija compartida por modelo en cinco backbones y nueve benchmarks, lo que sugiere que el ajuste es robusto y no requiere busqueda de hiperparametros por tarea.

## Capacidades

- Reconstruccion 3D multivista: genera nubes de puntos (`world_points`) y sus confianzas a partir de un conjunto de imagenes.
- Estimacion de pose de camara: devuelve extrinsicos e intrinsicos por vista.
- Estimacion de profundidad: produce mapas de profundidad (`depth`) y confianza (`depth_conf`) por vista.
- Extraccion de caracteristicas geometricas (`feature-extraction`).
- Inferencia sin entrenamiento: permite comparar directamente la salida "raw" y "looped" con los mismos pesos congelados.
- Configuracion del bucle personalizable en tiempo de ejecucion (`start`, `end`, `K`).
- Soporte para entrada por rutas de imagen o tensores preprocesados `(S, 3, H, W)` o `(B, S, 3, H, W)`.
- No soporta tool calling, agentes, texto ni capacidades linguisticas: es un modelo puramente de vision y geometria.

## Casos de uso

- Reconstruccion 3D de interiores: en escenas tipo HiRoom, LoopVGGT mejora el F1 de reconstruccion de 53,79 a 60,43, lo que lo hace adecuado para digitalizacion de habitaciones y planos 3D a partir de fotos.
- Fotogrametria de exteriores y terrenos: en ETH3D elimina geometria fantasma en relieves de pared y endereza pasillos, util para levantamientos arquitectonicos y patrimonio.
- Escenas dinamicas: en DyCheck reduce el AbsRel de profundidad un 6,1% y mejora δ1.25, adecuado para captura de movimiento o escenas con objetos en movimiento.
- SLAM y odometria visual: la mejora en AUC de pose de camara (por ejemplo +4,01 en HiRoom AUC@3°) lo hace util como modulo de estimacion de pose en pipelines de navegacion.
- Escaneo 3D con drones o robots: la mejora en coherencia geometrica reduce el ruido en nubes de puntos, lo que simplifica el postprocesado y la malla final.
- Investigacion en vision geometrica: sirve como baseline "training-free" para comparar tecnicas de refinamiento iterativo sin reentrenar.
- Demos interactivas: el Space ZeroGPU permite probar el modelo en navegador sin infraestructura propia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Raw (VGGT-1B) | LoopVGGT ([5, 8], K=4) | Ganancia |
|---|---|---:|---:|---|
| HiRoom | 3D Reconstruction F1 ↑ | 53,79 | 60,43 | +6,64 |
| HiRoom | Camera Pose AUC@3° ↑ | 48,19 | 52,20 | +4,01 |
| ETH3D | 3D Reconstruction F1 ↑ | 62,86 | 64,52 | +1,66 |
| ETH3D | Camera Pose AUC@30° ↑ | 81,68 | 82,87 | +1,19 |
| ScanNet++ | 3D Reconstruction F1 ↑ | 67,40 | 68,27 | +0,87 |
| DyCheck (Dynamic) | Depth AbsRel ↓ | 0,0640 | 0,0601 | −6,1% |
| DyCheck (Dynamic) | Depth δ1.25 ↑ | 93,41 | 94,65 | +1,24 |

Segun la model card, el bucle mejora el AUC de pose de camara en los cinco backbones evaluados y el F1 de reconstruccion 3D en los cuatro modelos con esa metrica. No se proporcionan resultados detallados por backbone ni por benchmark mas alla de los de VGGT-1B.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un modelo de 1B de parametros en fp32, se estima en torno a 4 GB solo para pesos, mas memoria para activaciones y multiples vistas (crece con el numero de imagenes).
- GPU recomendadas: no especificadas; el Space oficial usa ZeroGPU de Hugging Face, lo que sugiere que funciona en GPUs de gama media-alta. Para produccion se recomienda al menos una GPU con 16 GB (RTX 4090, A10, L4) y A100/H100 para lotes grandes o muchas vistas.
- Cabe en GPU de consumo: probablemente si (RTX 3090/4090, 24 GB) para un numero moderado de vistas; no confirmado en la informacion disponible.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True`; requiere instalar el paquete `vggt` desde el repositorio de Facebook Research. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / vistas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopVGGT (wrapper) | 1B (VGGT-1B) | depende del numero de vistas | Reconstruccion 3D, pose, profundidad | MIT (wrapper) + licencia VGGT | Hugging Face, GitHub, Space |
| VGGT-1B (raw) | 1B | idem | idem | licencia VGGT | Hugging Face |
| Pi3 | no disponible | no disponible | Geometria multivista | no disponible | adaptador en GitHub LoopVGGT |
| Depth Anything 3 | no disponible | no disponible | Profundidad y geometria | no disponible | adaptador en GitHub LoopVGGT |
| MapAnything | no disponible | no disponible | Reconstruccion 3D | no disponible | adaptador en GitHub LoopVGGT |

La comparativa directa con metricas solo esta disponible frente a VGGT-1B raw (ver tabla de benchmarks). Para el resto de backbones, la model card indica mejoras agregadas pero no detalla cifras.

## Limitaciones y advertencias

- No es un modelo linguistico: no genera texto, no soporta tool calling ni agentes.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el wrapper antes de usarlo en produccion.
- Depende del checkpoint upstream `facebook/VGGT-1B`, sujeto a su propia licencia y politica de uso aceptable; el uso comercial debe verificar esas condiciones ademas de la MIT del wrapper.
- La seleccion de la ventana [5, 8] y K=4 es la configuracion por defecto del paper; no se garantiza que sea optima para todos los backbones o escenas.
- El bucle incrementa el coste computacional (K=4 pasadas sobre el bloque), lo que puede afectar a la latencia en produccion.
- No se han publicado datos sobre sesgos, alucinacion geometrica en escenas muy dinamicas o limites de idioma (no aplica).
- La memoria requerida crece con el numero de vistas; escenas con decenas de imagenes pueden exceder GPUs de consumo.
- No hay informacion sobre cuantizaciones soportadas ni sobre rendimiento en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yifei-liu/LoopVGGT
- Modelo base VGGT-1B: https://huggingface.co/facebook/VGGT-1B
- Paper (arXiv): https://arxiv.org/abs/2611.38227
- Pagina del proyecto: https://visionary-laboratory.github.io/LoopVGGT/
- Repositorio GitHub: https://github.com/Visionary-Laboratory/LoopVGGT
- Demo interactiva (Space): https://huggingface.co/spaces/yifei-liu/LoopVGGT
- Codigo VGGT de Facebook Research: https://github.com/facebookresearch/vggt
- Licencia VGGT: https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/LICENSE.txt
