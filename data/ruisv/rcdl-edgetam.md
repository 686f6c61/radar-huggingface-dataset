# ruisv/rcdl-edgetam

## Resumen

EdgeTAM para RK3588 es un conjunto de cinco modelos compilados en formato `.rnpu`, listos para ejecutarse en la NPU de los SoC Rockchip RK3588 y RK3588S. El paquete lo publica el autor ruisv dentro del ecosistema RCDL, una biblioteca en C++17 y Python para visión y voz en estas placas, y está construido a partir del modelo EdgeTAM original de Meta (Facebook Research).

El modelo resuelve el seguimiento de objetos en vídeo a partir de una única indicación del usuario: un clic o una caja delimitadora sobre un fotograma inicial. A partir de ahí devuelve la máscara del objeto en ese fotograma y en los posteriores, e indica si el objeto sigue presente. Es relevante porque permite ejecutar segmentación y seguimiento de vídeo de alta calidad (la familia SAM 2 optimizada para borde) sobre hardware embebido de bajo consumo, sin depender de `librknnrt` ni de `rknn-toolkit2`, y con licencia Apache-2.0 tanto en código como en pesos, lo que habilita su redistribución comercial.

El repositorio ocupa 0,2 GB y se distribuye en fp16 con formas fijas para la entrada de 1024×1024. El rendimiento medido ronda los 0,9 s por fotograma seguido en un núcleo NPU y los 0,49 s repartiendo los modelos entre los tres núcleos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EdgeTAM (familia SAM 2): encoder de imagen, atención sobre memoria, decodificador de máscaras y encoder de memoria; compilado a NPU |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (memoria de vídeo fija: fotograma con prompt, 6 últimos fotogramas y 16 punteros de objeto) |
| Tipos de cuantizacion | fp16 (todos los ficheros `.rnpu`) |
| Idiomas soportados | no disponible (modelo de visión, sin interfaz de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rnpu` (compilados para NPU RK3588; no existe build `.rknn`) |

Desglose de artefactos:

| Fichero | Función | Tamano |
|---|---|---|
| `edgetam_enc_1024_fp16.rnpu` | Encoder de fotograma (1024×1024 uint8 RGB → características) | 10,4 MB |
| `edgetam_memattn_1024_fp16.rnpu` | Atención sobre memoria | 90,3 MB |
| `edgetam_dec_p2_fp16.rnpu` | Decodificador de máscara con 2 puntos de prompt (clic) | 29,7 MB |
| `edgetam_dec_p3_fp16.rnpu` | Decodificador de máscara con 3 puntos de prompt (caja) | 29,7 MB |
| `edgetam_memenc_1024_fp16.rnpu` | Encoder de memoria (fotograma + máscara → 512 tokens de memoria) | 7,1 MB |

## Arquitectura y entrenamiento

El paquete exporta cinco modelos independientes con formas fijas que reproducen el predictor de EdgeTAM original, pero adaptados para no crecer dinámicamente en memoria. Mientras el predictor de referencia de EdgeTAM acumula memoria sin límite a medida que avanza el vídeo, aquí se fija una ventana de estados: el fotograma con prompt, los seis fotogramas más recientes y 16 punteros de objeto, con los ausentes enmascarados. La clase `rcdl.VideoObjectTracker` mantiene ese estado entre fotogramas y devuelve las máscaras en píxeles del vídeo original.

La conversión se realiza desde ONNX mediante el compilador propio de RCDL, y su runtime invoca directamente el driver de kernel `rknpu`. Por eso no se necesita `librknnrt` ni `rknn-toolkit2`: basta con el driver que ya trae la imagen de la placa. No se publican detalles sobre el entrenamiento original de EdgeTAM (número de tokens, composición del dataset, uso de RLHF/DPO) en la información disponible.

## Capacidades

- Segmentación de vídeo inducida por prompt: una caja (`start(frame, box=...)`) o un clic (`start(frame, point=...)`), en píxeles de origen.
- Seguimiento del objeto en fotogramas posteriores sin nuevo prompt, a partir de la memoria interna.
- Generación de máscaras binarias (uint8 con valores 0 y 1) devueltas en resolución de origen.
- Indicador de presencia del objeto (`present`) para detectar pérdida o ausencia de la entidad seguida.
- Soporte de prompt único cubierto en el paquete: los cinco modelos están preparados para un prompt por seguimiento (`start()` reinicia una nueva pista).
- Ejecución en los tres núcleos NPU de forma opcional (`core=rcdl.NpuCore.ALL`).
- Sin capacidades de texto, lenguaje, tool calling ni agentes; es un modelo estrictamente visual.

## Casos de uso

- Seguimiento de personas u objetos en vídeo almacenado: extraer los fotogramas de muestreo de una grabación, indicar una caja sobre la persona de interés en un fotograma y obtener máscaras por fotograma a ~0,9 s cada uno; adecuado para analítica offline.
- Videovigilancia en borde con muestreo temporal: procesar uno de cada tres o cinco fotogramas para seguir un vehículo o una persona, aprovechando el indicador `present` para saber cuándo el objeto entra o sale del plano.
- Análisis de imágenes médicas o científicas en placa: segmentar manualmente una región mediante clic y seguirla en una secuencia de cortes o fotogramas consecutivos, dado que el modelo opera sobre píxeles sin requisito de webcam.
- Automatización industrial con cámara fija: seguir el contorno de una pieza en movimiento con una caja inicial y verificar su planta mediante IoU entre máscaras de referencia y máscaras producidas.
- Robótica y drones embebidos con cámara a bordo: mantener la máscara de un objeto objetivo en fotogramas muestreados, con el coste computacional acotado a la NPU y a ~500-900 ms por fotograma.
- Demostraciones y prototipos de edición de vídeo interactiva: permitir que el usuario haga clic sobre un objeto y obtenga una máscara por fotograma que puede alimentar tareas posteriores de composición o borrado.
- Investigación en segmentación de vídeo sobre placas Rockchip: comparar el comportamiento de EdgeTAM en NPU con la referencia en GPUs, dada la coincidencia de máscaras (IoU 1,000) entre el predictor y los modelos exportados.

## Benchmarks y rendimiento

Los datos publicados comparan los modelos exportados y el predictor de referencia de EdgeTAM, y miden tiempos de seguimiento en RK3588 y RK3588S.

| Metrica | Valor |
|---|---|
| Similitud con el predictor de referencia de EdgeTAM (dos vídeos, 25 fotogramas cada uno) | IoU 1,000 |
| IoU media de las máscaras producidas por los modelos en NPU | 0,988 y 0,995 |
| Tiempo por fotograma seguido en RK3588S (un núcleo NPU) | 897,5 ms |
| Tiempo por fotograma seguido en RK3588 (un núcleo NPU) | 882,6 ms |
| Tiempo por fotograma seguido en RK3588 con los tres núcleos (`core=rcdl.NpuCore.ALL`) | ~490 ms |
| IoU con el movimiento conocido en la prueba de `bus.jpg` (10 fotogramas, zoom 2 % y desplazamiento de 6 px) | mínima 0,943; media 0,949 |
| Seguimiento de un disco en movimiento desde caja o clic | IoU superior a 0,9 en todos los fotogramas |

Condiciones declaradas: paquetes de RCDL 0.3.0, runtime NPU propio, driver NPU 0.9.8 (kernels BSP 6.1.118 y 6.1.141), gobernador de CPU `performance` y todos los modelos en un núcleo NPU salvo en la medición de tres núcleos. Según la documentación, la mayor parte del tiempo por fotograma corresponde a la atención sobre memoria (4096 consultas frente al propio fotograma y hasta 3648 tokens de memoria).

## Requisitos de hardware

- VRAM/NPU: el paquete va destinado íntegramente a la NPU de Rockchip RK3588 / RK3588S. El conjunto de cinco ficheros suma ~167 MB en disco, con el mayor de ellos (atención sobre memoria) en 90,3 MB.
- GPU: no es un modelo diseñado para GPU; se suministra compilado en `.rnpu` y no existe un `.rknn` equivalente. Para ejecutarlo en GPU habría que recurrir al EdgeTAM original.
- Placas objetivo: RK3588 y RK3588S con kernel BSP 6.1.118 o 6.1.141 y driver `rknpu` 0.9.8.
- Despliegue: la única vía soportada por la documentación es RCDL >= 0.3.1 en `linux-aarch64`, instalado mediante conda desde `https://mirrors.ruis.ai/conda` y `conda-forge`. No hay soporte anunciado para vLLM, llama.cpp, Ollama o TGI.
- Latencia: ~0,9 s por fotograma en un núcleo y ~0,49 s repartiendo entre los tres.
- Ajuste de rendimiento: activar el gobernador de CPU `performance`; con `schedutil` (por defecto) las tareas que alternan NPU y CPU pueden llegar a ser hasta cuatro veces más lentas.

## Comparativa con modelos similares

| Modelo | Tipo de paquete | Gestión de memoria de vídeo | Licencia | Disponibilidad en NPU RK3588 |
|---|---|---|---|---|
| rcdl-edgetam | Cinco modelos `.rnpu` fp16 con formas fijas | Ventana acotada (prompt + 6 fotogramas + 16 punteros) | Apache-2.0 | Sí, con RCDL |
| EdgeTAM (referencia) | Predictor de Meta (formato original) | Crece con la duración del vídeo | Apache-2.0 | No; requiere exportación y conversión |
| Modelos SAM / SAM 2 originales | Pesos PyTorch, no compilados | Ventana de memoria configurable en SAM 2 | Apache-2.0 en algunos pesos | No disponible de forma directa |

La comparativa es aproximada: la información disponible solo permite contrastar con el EdgeTAM de referencia citado en la model card, que produce el mismo resultado en máscaras (IoU 1,000) pero sin la limitación fija de memoria y sobre un formato no compilado para NPU.

## Limitaciones y advertencias

- Velocidad: ~0,9 s por fotograma seguido en un núcleo y ~490 ms en tres. Adecuado para seguimiento sobre fotogramas muestreados, no para flujos en directo fotograma a fotograma.
- Ventana de memoria limitada y fija por diseño: fotograma con prompt, últimos 6 fotogramas y 16 punteros de objeto. Objetos que cambian de apariencia o que se ocluyen durante periodos largos pueden perder su máscara.
- Un prompt por pista: llamar a `start()` reinicia el seguimiento; no se documenta soporte multipista simultáneo.
- Sensibilidad al gobernador de CPU: con `schedutil` las tareas mixtas NPU/CPU pueden ser hasta 4 veces más lentas.
- Dependencia de una placa concreta y de la versión de RCDL: `linux-aarch64`, RCDL >= 0.3.1, kernel BSP concreto y driver `rknpu` 0.9.8. No hay build `.rknn` para otras herramientas.
- Ausencia de idiomas: es un modelo puramente visual; no se documenta ningún tratamiento de texto.
- Riesgo de alucinación de máscara en objeto débilmente definido no cuantificado en la documentación; el indicador `present` mitiga parcialmente, pero no cubre falsos positivos de segmentación.
- Licencia Apache-2.0: se permite uso comercial y redistribución, sin restricciones adicionales anunciadas sobre los ficheros `.rnpu` ni sobre los pesos heredados de EdgeTAM.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ruisv/rcdl-edgetam)
- [Repositorio RCDL](https://github.com/ruisv/rcdl)
- [Documentación de la pila NPU abierta (OPEN_NPU.md)](https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md)
- [EdgeTAM (repositorio de referencia de Meta)](https://github.com/facebookresearch/EdgeTAM)
- [Imágenes de ejemplo de RCDL (`bus.jpg`)](https://github.com/ruisv/rcdl/tree/main/data/images)
