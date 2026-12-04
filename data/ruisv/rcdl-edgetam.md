# ruisv/rcdl-edgetam

## Resumen

EdgeTAM para RK3588 es un conjunto de cinco modelos compilados en formato `.rnpu` (fp16) que implementan el pipeline de segmentación y seguimiento de objetos en vídeo de EdgeTAM sobre la NPU del SoC Rockchip RK3588 y RK3588S. Lo publica el autor `ruisv` como parte de RCDL, una biblioteca en C++17 y Python para visión y voz en placas Rockchip, cuyo compilador propietario genera los `.rnpu` a partir de ONNX y cuyo runtime controla directamente el driver del kernel rknpu, sin necesidad de librknnrt ni rknn-toolkit2. La propuesta es relevante porque permite ejecutar un modelo de video object segmentation de Meta (EdgeTAM, Apache-2.0 en código y pesos) en hardware de borde de bajo consumo, de forma redistribuible incluso comercialmente.

El modelo resuelve el problema de, dado un clic o una caja sobre un objeto en un fotograma, devolver su máscara en ese fotograma y en los posteriores, además de indicar si el objeto sigue presente. La arquitectura subyacente es la de EdgeTAM (una variante optimizada de SAM 2 orientada a dispositivos de borde), dividida aquí en cinco etapas con formas fijas: codificador de fotograma a 1024×1024, atención de memoria, dos decodificadores de máscara (2 y 3 puntos de prompt) y codificador de memoria que produce 512 tokens.

El rendimiento medido es de aproximadamente 0,9 s por fotograma seguido en un solo núcleo NPU y unos 0,49 s repartiendo los modelos entre los tres núcleos del RK3588, con un IoU medio de máscara de 0,949 frente a un movimiento conocido de zoom y paneo. Está pensado por tanto para seguimiento sobre fotogramas muestreados, no para vídeo en directo a plena tasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EdgeTAM (variante de SAM 2 para borde), dividida en 5 submodelos: encoder, memory attention, 2 decodificadores de máscara y memory encoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; memoria de 512 tokens por fotograma, con ventana de 6 fotogramas recientes más 16 object pointers |
| Tipos de cuantizacion | fp16 (única variante publicada, `.rnpu`) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (código y pesos, redistribuible comercialmente) |
| Formato de pesos | `.rnpu` (formato compilado propietario de RCDL para NPU Rockchip); no hay build `.rknn` |
| Resolucion de entrada | 1024×1024 uint8 RGB |
| Hardware objetivo | Rockchip RK3588 / RK3588S (NPU, driver rknpu 0.9.8) |
| Tamano del repo | 0,2 GB |
| Runtime | RCDL 0.3.1 o superior (Linux aarch64) |

## Arquitectura y entrenamiento

El modelo es una compilación para NPU del EdgeTAM original de Meta, que a su vez deriva de SAM 2 con optimizaciones para dispositivos de borde. El pipeline se descompone en cinco redes con formas fijas exportadas desde ONNX mediante `scripts/edgetam_export.py`: un codificador de fotograma (`edgetam_enc_1024_fp16.rnpu`, 10,4 MB) que procesa cada fotograma una sola vez; una atención de memoria (`edgetam_memattn_1024_fp16.rnpu`, 90,3 MB) que relaciona las características del fotograma con la memoria acumulada; dos decodificadores de máscara (`edgetam_dec_p2_fp16.rnpu` y `edgetam_dec_p3_fp16.rnpu`, 29,7 MB cada uno) para prompts de clic y de caja respectivamente; y un codificador de memoria (`edgetam_memenc_1024_fp16.rnpu`, 7,1 MB) que convierte un fotograma y su máscara en 512 tokens de memoria.

A diferencia del predictor de referencia de EdgeTAM, que hace crecer la memoria conforme avanza el vídeo, aquí las cinco redes tienen formas fijas y es la clase `rcdl.VideoObjectTracker` la que gestiona la memoria entre fotogramas: mantiene el fotograma con prompt, los seis fotogramas más recientes y 16 object pointers, enmascarando los ausentes. Las máscaras se devuelven en píxeles de la imagen fuente. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni procesos de RLHF o DPO, ya que esta ficha se refiere a una compilación de pesos, no a un entrenamiento propio.

## Capacidades

- Segmentación de objetos en vídeo a partir de un único prompt: un clic (`point=(x, y)`) o una caja (`box=(x1, y1, x2, y2)`), en píxeles de la imagen fuente.
- Seguimiento del objeto a través de fotogramas posteriores sin nuevo prompt, usando la memoria acumulada.
- Indicador de presencia del objeto (`.present`) que señala si el modelo considera que el objeto sigue en escena.
- Generación de máscaras binarias (uint8, valores 0 y 1) en resolución de la imagen original.
- Un prompt por trayectoria: llamar de nuevo a `start()` inicia una nueva pista.
- Reparto opcional de los cinco submodelos entre los tres núcleos NPU del RK3588 (`core=rcdl.NpuCore.ALL`).
- No incluye procesamiento de lenguaje, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Seguimiento de personas u objetos en vídeo muestreado: dado un clic o una caja sobre un sujeto en un fotograma, el tracker devuelve su máscara en los siguientes fotogramas desde memoria, adecuado para analítica de vídeo en placas RK3588 donde no se necesita cada fotograma.
- Segmentación asistida en herramientas de etiquetado: un operario marca un objeto en el primer fotograma y el modelo propaga la máscara a lo largo de un clip, reduciendo el trabajo manual de anotación.
- Vigilancia y conteo en el borde: seguimiento de un objeto de interés a través de fotogramas con detección de presencia, integrable en dispositivos empotrados que ya ejecutan el driver rknpu sin stack adicional.
- Robótica y drones con RK3588: seguimiento visual de un objetivo a partir de una caja inicial, con latencias de ~0,5–0,9 s por fotograma que encajan en bucles de control de baja frecuencia.
- Análisis de vídeo industrial o agrícola: seguimiento de piezas, vehículos o cultivos sobre fotogramas muestreados en entornos sin GPU, aprovechando la licencia Apache-2.0 para despliegue comercial.
- Prototipado de pipelines de video object segmentation: servir de base para comparar el rendimiento de SAM 2/EdgeTAM en NPU frente a GPU, usando las métricas de IoU publicadas como referencia.
- Aplicaciones de realidad aumentada o edición de vídeo en dispositivo: generación de máscaras de objeto para composición o borrado, siempre que la tasa de fotogramas no sea crítica.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el tracker construido a partir de los modelos exportados con el predictor de referencia de EdgeTAM, y miden latencia e IoU en placas RK3588S y RK3588.

| Metrica | Valor |
|---|---|
| IoU del tracker exportado frente al predictor de referencia (2 vídeos, 25 fotogramas) | 1,000 |
| IoU medio de máscara de los builds NPU (2 vídeos) | 0,988 y 0,995 |
| IoU con movimiento conocido (bus.jpg, 10 fotogramas) | mínimo 0,943; medio 0,949 |
| Latencia por fotograma seguido, un núcleo NPU, RK3588S | 897,5 ms |
| Latencia por fotograma seguido, un núcleo NPU, RK3588 | 882,6 ms |
| Latencia por fotograma seguido, tres núcleos NPU, RK3588 | ~490 ms |

Las mediciones se realizaron con paquetes de RCDL 0.3.0 sobre su propio runtime NPU, con todos los modelos en un núcleo NPU y driver 0.9.8 (kernels BSP 6.1.118 y 6.1.141), con el gobernador de CPU en `performance`. La mayor parte del tiempo por fotograma corresponde a la atención de memoria: 4096 consultas contra el propio fotograma y hasta 3648 tokens de memoria. Con el gobernador por defecto `schedutil`, las tareas que alternan NPU y CPU pueden medirse hasta cuatro veces más lentas.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 o RK3588S con NPU integrada; no se ejecuta en GPU ni CPU convencionales.
- Memoria: los cinco modelos suman aproximadamente 167 MB en fp16 (10,4 + 90,3 + 29,7 + 29,7 + 7,1 MB), más el estado de memoria del tracker (fotograma con prompt, 6 fotogramas recientes y 16 object pointers).
- Driver: rknpu 0.9.8 con kernels BSP 6.1.118 o 6.1.141; no requiere librknnrt ni rknn-toolkit2.
- Sistema operativo: Linux aarch64.
- Despliegue: instalación de RCDL 0.3.1 o superior vía conda (`conda create -n rcdl -c https://mirrors.ruis.ai/conda -c conda-forge rcdl`) y carga de los cinco `.rnpu` con `rcdl.VideoObjectTracker.from_files(...)`.
- Latencia: ~0,88–0,90 s por fotograma en un núcleo y ~0,49 s repartiendo entre los tres núcleos del RK3588.
- No cabe en GPU de consumo tipo RTX 4090 ni en A100/H100: el formato `.rnpu` es específico de la NPU Rockchip.
- Recomendación de gobernador de CPU: `performance`, ya que `schedutil` penaliza hasta 4× en cargas que alternan NPU y CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/memoria | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeTAM para RK3588 (esta ficha) | no disponible | 512 tokens por fotograma, ventana de 6 fotogramas + 16 pointers | NPU RK3588/RK3588S | Apache-2.0 | Hugging Face (`.rnpu`) |
| EdgeTAM original (Meta) | no disponible | memoria creciente con el vídeo | GPU/CPU convencional | Apache-2.0 | GitHub facebookresearch/EdgeTAM |
| SAM 2 (Meta) | no disponible | memoria creciente con el vídeo | GPU/CPU convencional | Apache-2.0 (versión base) | Repositorio oficial de Meta |

La comparación cuantitativa de parámetros y rendimiento frente a EdgeTAM original y SAM 2 no está disponible en la información proporcionada; el autor solo aporta la equivalencia de máscaras (IoU 1,000) con el predictor de referencia de EdgeTAM y las latencias en NPU.

## Limitaciones y advertencias

- Latencia alta: ~0,9 s por fotograma en un núcleo y ~0,49 s en tres, insuficiente para vídeo en directo a tasa completa; adecuado solo para fotogramas muestreados.
- Dependencia de hardware: exclusivo para NPU Rockchip RK3588/RK3588S; no hay build `.rknn` ni versión para GPU/CPU.
- Dependencia de software: requiere RCDL 0.3.1 o superior y el driver rknpu 0.9.8; el rendimiento se degrada hasta 4× con el gobernador `schedutil` por defecto.
- Un solo prompt por trayectoria: no admite múltiples objetos simultáneos en la misma pista; hay que iniciar una nueva con `start()`.
- Memoria acotada: a diferencia del predictor original, la memoria es fija (6 fotogramas recientes y 16 object pointers), lo que puede afectar a seguimientos largos con oclusiones prolongadas.
- Riesgo de deriva y falsos negativos de presencia: el indicador `.present` puede fallar en oclusiones o cambios de apariencia; el IoU mínimo medido con movimiento conocido fue 0,943, no 1,0.
- Sesgos: no se documentan sesgos específicos, pero al derivar de SAM 2/EdgeTAM hereda los sesgos de sus datos de entrenamiento, no disponibles en esta ficha.
- Licencia Apache-2.0 permite uso comercial y redistribución, pero conviene verificar las condiciones del EdgeTAM original y de SAM 2 en los que se basa.
- Sin soporte de lenguaje: no es un modelo conversacional ni multilingüe; cualquier integración con texto debe hacerse en una capa externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-edgetam
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación del stack NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- EdgeTAM original (Meta): https://github.com/facebookresearch/EdgeTAM
- Imágenes de ejemplo de RCDL: https://github.com/ruisv/rcdl/tree/main/data/images
- Canal conda de RCDL: https://mirrors.ruis.ai/conda
