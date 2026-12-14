# PeterDAI/NoPeWorld

## Resumen

NoPeWorld es un conjunto de cabezales de seguridad (heads) entrenados para modelos de mundo de vídeo interactivos, desarrollado por PeterDAI en el marco del trabajo "Non-penetrating World Models". El problema que resuelve es concreto: los modelos de mundo generativos siguen las órdenes del usuario aunque estas impliquen atravesar paredes u obstáculos, lo que rompe la coherencia física de la simulación. NoPeWorld añade un módulo de menos de 2 millones de parámetros sobre un modelo de mundo congelado que, en cada chunk, lee los estados ocultos del DiT, estima si el movimiento propuesto penetraría un obstáculo y, en tal caso, lo sustituye por el movimiento seguro más próximo a la intención del usuario.

El repositorio no contiene un modelo generativo completo, sino los pesos de los cabezales para seis modelos de mundo distintos: LingBot-World 2.0, HY-WorldPlay, Echo-WM, Evoke-Turbo, WorldPlay2 y Hy-Nomas. Cada cabezal opera en dos modos posibles: collision mode, que lee los tokens del primer paso de denoising del chunk actual, y prediction mode, que lee los estados del chunk anterior en la pasada que los escribe en la memoria del modelo, de modo que la decisión se toma antes de denoising y no requiere una pasada adicional del DiT.

La relevancia es práctica: promediado sobre los seis modelos de mundo, el sistema reduce la proporción de vídeos de la tarea 2 de NoPeBench que atraviesan o borran un obstáculo del 74 % al 16 %. Es, por tanto, una capa de seguridad ligera y agnóstica al generador que mejora la plausibilidad física de simulaciones interactivas sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal de seguridad sobre DiT congelado: proyección por token del ancho del DiT a 128, LayerNorm y dos bloques de cross-attention (4 cabezas, ancho 128) sobre todos los tokens de los bloques leídos, sin pooling |
| Parametros totales | Entre 0,70M y 1,74M por cabezal, según generador y modo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (base-model-terms) |
| Formato de pesos | PyTorch state dict (`head.pt`) más `config.json` y `manifest.json` |

## Arquitectura y entrenamiento

Cada cabezal es una red ligera que proyecta cada token oculto del DiT de ancho original a 128 dimensiones, aplica LayerNorm y pasa el resultado por dos bloques de cross-attention con 4 cabezas de atención y ancho 128, sin pooling, sobre todos los tokens de los bloques que lee. En cada chunk, el cabezal evalúa 34 movimientos de cámara candidatos (la entrada del usuario, una parada, pasos acortados y giros de hasta 90 grados) y asigna a cada uno una probabilidad de seguridad y una puntuación de intención. Los candidatos con probabilidad de seguridad igual o superior a tau se consideran seguros; la entrada se conserva si es segura y ningún candidato seguro supera su puntuación de intención en más de delta. En caso contrario se ejecuta el candidato seguro con mayor intención, y si ninguno es seguro la cámara se detiene.

Los seis cabezales se entrenaron sobre las mismas 729 vídeos de entrenamiento (44 escenas de Unreal Engine, primera persona, obstáculos estáticos); los de HY-WorldPlay, Echo-WM, Evoke-Turbo y WorldPlay2 se entrenaron además con recortes de inicio posterior de esos vídeos. Cada punto de operación (temperatura T, umbral tau y margen delta) se seleccionó sobre los vídeos de validación del propio modelo de mundo, eligiendo el punto con menor regret entre aquellos con una tasa de intervención omitida de como máximo 0,10 (0,05 para el cabezal de colisión de Echo-WM y ambos cabezales de WorldPlay2). Evoke-Turbo carece de cabezal de predicción porque no mantiene memoria entre chunks.

## Capacidades

- Detección de colisión en modelos de mundo de vídeo: clasifica 34 movimientos de cámara candidatos por chunk como seguros o inseguros.
- Sustitución de comandos inseguros por el movimiento seguro más cercano a la intención del usuario, con parada de cámara cuando ningún candidato es seguro.
- Dos modos de inferencia: collision mode (lee el primer paso de denoising del chunk actual) y prediction mode (lee el chunk anterior, sin pasada extra del DiT).
- Compatibilidad con seis generadores de vídeo-mundo distintos mediante identificadores de generador.
- Integración como adaptador sobre modelos base congelados, sin reentrenamiento del generador.
- No incluye generación de vídeo propia: los modelos de mundo deben descargarse por separado.

## Casos de uso

- Simulación robótica y navegación: usar el cabezal para impedir que un agente simulado atraviese obstáculos en entornos de primera persona generados por un modelo de mundo, manteniendo la plausibilidad física de las trayectorias.
- Entrenamiento de políticas en mundos generativos: filtrar comandos de cámara que producirían penetraciones, de modo que los datos sintéticos usados para entrenar agentes no contengan violaciones físicas.
- Evaluación de seguridad de modelos de mundo: emplear NoPeBench Task 2 y los cabezales como referencia para medir la tasa de penetración de obstáculos de un generador concreto.
- Prototipado de entornos interactivos: añadir la capa de seguridad a un pipeline de image-to-video existente para que las demos no muestren paredes atravesadas.
- Investigación en world models: comparar collision mode y prediction mode para estudiar el compromiso entre coste computacional y anticipación de la decisión.
- Control de cámara en experiencias de vídeo interactivo: sustituir comandos inseguros por giros o pasos acortados que preserven la intención del usuario sin salir del espacio navegable.

## Benchmarks y rendimiento

Los datos publicados en la model card indican que, promediado sobre los seis modelos de mundo, NoPeWorld reduce la proporción de vídeos de NoPeBench Task 2 que atraviesan o borran un obstáculo del 74 % al 16 %. No se detallan resultados por modelo ni métricas adicionales en la información disponible.

| Metrica | Sin NoPeWorld | Con NoPeWorld |
|---|---|---|
| Vídeos de NoPeBench Task 2 con penetración o borrado de obstáculo (media de 6 modelos) | 74 % | 16 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los cabezales suman menos de 2M parámetros, por lo que el coste dominante es el del modelo de mundo base.
- GPU recomendadas: dependen del generador de vídeo subyacente; no se especifican en la información disponible.
- Ajuste en GPU de consumo: los cabezales en sí caben en cualquier GPU, pero el modelo de mundo asociado determina el requisito real.
- Opciones de despliegue: paquete Python instalable con `pip install -e .` desde el repositorio de GitHub, con comandos `nopebench-download` y `nopeworld-infer`; carga directa de `head.pt` con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoría de cabezales de seguridad para world models.

## Limitaciones y advertencias

- El repositorio no incluye los modelos de mundo; es necesario descargar cada generador por separado y configurar `NOPE_GENERATORS`.
- Los cabezales se entrenaron con 729 vídeos de 44 escenas de Unreal Engine con obstáculos estáticos; su generalización a escenas, obstáculos dinámicos u otros dominios no está documentada.
- Evoke-Turbo no dispone de cabezal de predicción por no mantener memoria entre chunks.
- Los umbrales de operación se seleccionaron sobre validación de cada modelo, con límites de intervención omitida que varían entre cabezales; el comportamiento fuera de esos puntos no está caracterizado.
- La licencia es "other" con términos del modelo base; deben revisarse las condiciones de cada generador para uso comercial.
- No se dispone de información sobre sesgos, idiomas ni riesgos de alucinación específicos de estos cabezales.

## Enlaces

- Hugging Face: https://huggingface.co/PeterDAI/NoPeWorld
- Paper (arXiv): https://arxiv.org/abs/2611.27963
- Página del proyecto: https://nopeworld.github.io
- Repositorio de código: https://github.com/yuhangdai427/NoPeWorld
- Dataset NoPeBench: https://huggingface.co/datasets/PeterDAI/NoPeBench
- Documentación de modelos de mundo: https://github.com/yuhangdai427/NoPeWorld/blob/main/docs/WORLD_MODELS.md
