# viktor-zaritskyi-sima/lightglue-superpoint-open-isaac

## Resumen

LightGlue para SuperPoint Open es un modelo de emparejamiento de puntos clave (keypoint matching) derivado de LightGlue, el matcher desarrollado por el Computer Vision and Geometry Lab de ETH Zurich. Lo que aporta esta variante concreta es un ajuste fino que resuelve un problema de incompatibilidad: los pesos oficiales de LightGlue se entrenaron sobre descriptores de Magic Leap SuperPoint, mientras que la implementación MIT de SuperPoint (SuperPoint Open, de Rémi Pautrat) produce descriptores distintos. El resultado es que los pesos oficiales apenas encuentran correspondencias válidas con SuperPoint Open.

Este repositorio contiene únicamente el matcher, no el extractor de características. Se debe emparejar con SuperPoint Open en tiempo de inferencia. El ajuste se realizó con glue-factory sobre pares sintéticos renderizados en NVIDIA Isaac Sim, simulando una cámara frontal de dron a 640x480 con una inclinación de unos 15 grados hacia abajo, volando sobre escenas urbanas del contenido de demostración de Omniverse.

El modelo es relevante para pipelines de odometría visual y SLAM que necesiten una pila completamente permisiva (Apache-2.0 en el matcher y MIT en el extractor), y para despliegues en hardware de borde: los pesos incluyen entrenamiento con conciencia de cuantización (QAT) que preserva la precisión al compilarse a INT8. Con 12,4 millones de parámetros, es un componente ligero dentro de un sistema de visión, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGlue (transformer de atención para emparejamiento de puntos clave) |
| Parametros totales | 12.443.729 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (entrada: pares de imágenes con 512 puntos clave y descriptores de 256 dimensiones por imagen) |
| Tipos de cuantizacion | INT8 (compilado tras QAT); pesos float tras QAT en el repo |
| Idiomas soportados | no aplicable (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | keypoint-matching |
| Modelo base | ETH-CVG/lightglue_superpoint (fine-tune) |
| Extractor asociado | SuperPoint Open (MIT, rpautrat/SuperPoint) |
| Puntos clave por imagen | 512, radio NMS 2 |
| Dimension del descriptor | 256 (L2-normalizado) |
| Resolucion de entrenamiento | 640x480, cámara de dron inclinada ~15° |

## Arquitectura y entrenamiento

LightGlue es un matcher basado en atención que procesa conjuntamente los puntos clave y descriptores de dos imágenes, con mecanismos de poda adaptativa que reducen el coste computacional en pares con pocas correspondencias. Este repositorio conserva la arquitectura y los nombres de tensores del `config.json` de ETH-CVG/lightglue_superpoint, de modo que es intercambiable con él; el `keypoint_detector_config` se mantiene solo para poder construir la clase de `transformers`.

El entrenamiento partió de los pesos oficiales de LightGlue para SuperPoint (Apache-2.0) y se ejecutó con glue-factory, con el extractor SuperPoint Open congelado a 512 puntos clave y radio NMS 2. Los datos son pares de imágenes sintéticas renderizadas en NVIDIA Isaac Sim desde una cámara frontal de dron (640x480, inclinación de ~15° hacia abajo) sobre escenas urbanas de los assets de demostración de Omniverse; la verdad de referencia proviene de profundidad y poses renderizadas. Se aplicaron 4000 pasos de QAT con sima-neat/qat, de forma que los pesos float del repositorio mantienen su precisión al compilarse a INT8. El contrato de entrada es el estándar de LightGlue: posiciones de puntos clave normalizadas y descriptores de 256 dimensiones L2-normalizados por imagen.

## Capacidades

- Emparejamiento de puntos clave entre pares de imágenes a partir de descriptores de SuperPoint Open.
- Estimación de correspondencias robusta para geometría epipolar y homografías.
- Integración en pipelines de odometría visual y SLAM como etapa de matching.
- Compilación a INT8 con precisión preservada gracias al QAT, orientada a aceleradores de borde.
- Entrada estandarizada compatible con la API de LightGlue y glue-factory.
- No incluye detección de puntos clave: requiere un extractor SuperPoint externo.
- No soporta tool calling, agentes, texto, visión general ni audio; es un componente puro de visión geométrica.

## Casos de uso

- Odometría visual en drones: estimar el movimiento relativo entre fotogramas consecutivos de una cámara frontal inclinada, usando las correspondencias que produce el matcher como entrada a un solver de pose. El ajuste específico a cámaras de dron a 640x480 lo hace directamente aplicable a este escenario.
- SLAM visual en robótica de bajo consumo: emparejar fotogramas para cierre de bucle y seguimiento de trayectoria en hardware de borde, aprovechando la compilación INT8 y el reducido tamaño del modelo.
- Reconstrucción 3D y fotogrametría: generar correspondencias entre vistas para triangulación y ajuste de haces, con una pila de licencias permisivas (Apache-2.0 + MIT) que simplifica su inclusión en productos comerciales.
- Navegación autónoma en entornos urbanos simulados: validar pipelines de percepción en escenas de Omniverse antes del despliegue en el vehículo real, dado que el entrenamiento se hizo sobre renders de esas mismas escenas.
- Registro de imágenes y alineación multi-cámara: calcular homografías entre pares de imágenes para calibración o estabilización.
- Despliegue en aceleradores SiMa.ai Modalix: el modelo se validó compilado a INT8 en ese hardware, por lo que sirve como componente de referencia para pipelines de visión en ese acelerador.
- Sustitución directa del matcher en proyectos que ya usan SuperPoint Open y descubren que los pesos oficiales de LightGlue no encuentran correspondencias.

## Benchmarks y rendimiento

Resultados medidos en SiMa.ai Modalix con estos pesos compilados a INT8 y los oficiales como build w16a16. Pares de una cámara de dron real (640x480, 512 puntos clave), deformados con homografías conocidas; una correspondencia se considera correcta si cae a menos de 3 px de la posición real.

| SuperPoint + LightGlue | Correspondencias correctas por par |
|---|---|
| SuperPoint Open + estos pesos | 252,8 |
| SuperPoint Open + pesos oficiales | 6,1 |
| Magic Leap SuperPoint + pesos oficiales | 236,8 |

Prueba adicional sobre una escena urbana renderizada no vista en entrenamiento (fotogramas consecutivos, INT8 en dispositivo): recall 0,92 y precisión 0,94.

## Requisitos de hardware

- VRAM estimada: muy reducida; con 12,4 millones de parámetros los pesos en float ocupan del orden de 50 MB y en INT8 unos 12 MB, más las activaciones de los 512 puntos clave por imagen.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo está pensado para aceleradores de borde como SiMa.ai Modalix, y funciona en GPUs de consumo para desarrollo.
- Cabe en cualquier GPU de consumo, incluidas las de gama baja, y en CPU para pruebas.
- Opciones de despliegue: librería lightglue, glue-factory, y compilación a INT8 para el acelerador objetivo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Correspondencias correctas por par (medido en Modalix) | Licencia |
|---|---|---|---|---|
| Estos pesos + SuperPoint Open | 12,4 M (matcher) | 512 puntos, descriptores 256-d | 252,8 | Apache-2.0 (matcher) + MIT (extractor) |
| Pesos oficiales LightGlue + SuperPoint Open | 12,4 M (matcher) | 512 puntos, descriptores 256-d | 6,1 | Apache-2.0 + MIT |
| Pesos oficiales LightGlue + Magic Leap SuperPoint | 12,4 M (matcher) | 512 puntos, descriptores 256-d | 236,8 | Apache-2.0 + licencia de Magic Leap SuperPoint (no disponible) |

La comparativa se limita a estas tres combinaciones porque son las que el autor midió. No se dispone de datos frente a otros matchers (SuperGlue, LoFTR, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Los pesos están ajustados para una cámara de dron inclinada hacia abajo, a 640x480 y con 512 puntos clave; otras cámaras y escenas no se han evaluado.
- El repositorio no incluye pesos de SuperPoint: sin un extractor SuperPoint Open externo el modelo no es utilizable.
- Las imágenes de entrenamiento son renders de assets urbanos de demostración de Omniverse, cubiertos por la licencia de assets de Isaac Sim, que no aborda explícitamente modelos entrenados sobre imágenes renderizadas; conviene revisar ese punto antes de un uso comercial.
- Riesgo de degradación fuera de distribución: escenas nocturnas, condiciones meteorológicas adversas, cámaras con otra resolución o inclinación no están cubiertas por la evaluación.
- El contrato de entrada exige posiciones normalizadas y descriptores L2-normalizados de 256 dimensiones; un preprocesado incorrecto invalida el emparejamiento.
- No es un modelo generativo: no produce texto, no razona y no soporta instrucciones; cualquier expectativa de ese tipo es un error de uso.
- Las métricas de recall y precisión (0,92 y 0,94) provienen de una única escena renderizada no vista en entrenamiento; no deben extrapolarse sin validación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/viktor-zaritskyi-sima/lightglue-superpoint-open-isaac
- Modelo base: https://huggingface.co/ETH-CVG/lightglue_superpoint
- Paper de LightGlue: https://arxiv.org/abs/2306.13643
- Repositorio LightGlue: https://github.com/cvg/LightGlue
- SuperPoint Open (Rémi Pautrat): https://github.com/rpautrat/SuperPoint
- glue-factory: https://github.com/cvg/glue-factory
- Herramienta de QAT: https://github.com/sima-neat/qat
