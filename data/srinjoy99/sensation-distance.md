# Srinjoy99/sensation-distance

## Resumen

SENSATION Distance es un modelo de estimación de profundidad monocular métrica desarrollado por Srinjoy99 (GhoshSrinjoy) como componente del proyecto SENSATION, un asistente de voz gratuito para personas ciegas. Se trata de un modelo tipo CNN de 8,64 millones de parámetros, destilado por conocimiento a partir de Depth Anything 3 Metric Large, que recibe una única imagen y devuelve, para cada píxel, el logaritmo natural de la distancia física en metros que abarca cada punto de la imagen, de modo que conociendo la longitud focal de la lente se obtienen distancias reales en metros.

El modelo está diseñado para ejecutarse en tiempo real sobre CPU en un ordenador o dispositivo móvil: infiere en 10-16 ms por imagen en un Intel Core i7-13700K con 4 hilos y en torno a 43-46 ms en CPUs de gamma baja o servidores ARM, lo que lo hace apto para aplicaciones de navegación asistida en las que la latencia es crítica. Se distribuye en formato ONNX (17 MB) y también en safetensors, con licencia Apache 2.0, lo que facilita su integración en aplicaciones comerciales y su uso en dispositivos con recursos limitados.

Su relevancia inmediata radica en que ocupa un nicho concreto: la estimación de profundidad métrica precisa y ligera en entornos de interior y peatonal (flats, salas, calles), con métricas publicadas frente a datasets como NYU Depth V2, SANPO, ARKitScenes y DIODE, y comparación directa con su modelo docente. Fue publicado el 29 de diciembre de 2026 y no registra aún descargas ni likes en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV4 conv medium como backbone, timm/mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k), destilación de conocimiento |
| Parámetros totales | 8.641.071 (aprox. 8,64M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada con lado mayor 384 px y múltiplos de 32) |
| Tipos de cuantización | ONNX (sin cuantización específica documentada); pesos safetensors en fp32 presumiblemente; no disponible |
| Idiomas soportados | no disponible (tarea de visión, independiente de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo parte de un backbone MobileNetV4 convolucional preentrenado en timm (`mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k`) y se afina para la tarea de estimación de profundidad métrica mediante destilación de conocimiento. La salida es un mapa por píxel del logaritmo natural de la cobertura en metros por punto de imagen (`covers`), que multiplicado por la longitud focal en píxeles de la imagen redimensionada y aplicando la exponente da distancias en metros. Este diseño desacopla el modelo de la lente concreta: el usuario debe proporcionar el ángulo de visión (o longitud focal) para obtener medidas métricas exactas.

No se especifica en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta del dataset, ni si se empleó RLHF o DPO (no aplica a un modelo de visión). La destilación se realizó a partir de Depth Anything 3 Metric Large, que supervisó los datos de entrenamiento; la model card indica que la evaluación se hizo sobre conjuntos no vistos y que el docente se ejecutó a 504 puntos en el lado mayor mientras el modelo pequeño usa 384.

## Capacidades

- Estimación de profundidad monocular métrica a partir de una sola imagen RGB.
- Salida expresada en metros cuando se proporciona la longitud focal/ángulo de visión de la cámara.
- Inferencia en tiempo real sobre CPU (10-16 ms en i7-13700K, 4 hilos) y sobre Apple M1 (18 ms).
- Integración con aplicaciones de asistencia a personas ciegas (aviso de obstáculos cercanos y distancia a los mismos).
- Funciona con imágenes de cualquier resolución interna, redimensionadas con el lado mayor a 384 píxeles y ambos lados múltiplos de 32.
- Compatible con ONNX Runtime, lo que permite despliegue sin PyTorch.
- No se documentan capacidades de generación de texto, razonamiento, código, visión general, tool calling ni agentes; es una red de estimación de profundidad.

## Casos de uso

- Navegación asistida para personas ciegas: el modelo, integrado en la app SENSATION, estima la distancia a obstáculos en tiempo real y la aplicación avisa por voz. En el programa completo, con ayuda del suelo detectado, la distancia al objeto más cercano se desvió típicamente 14 cm en 357 imágenes de 107 pisos.
- Detección de obstáculos en interiores (flats, salas): con una precisión del 65% dentro del 25% en ARKitScenes y del 84% en NYU Depth V2, es adecuado para avisos de proximidad en espacios domésticos.
- Seguridad peatonal en exteriores: en SANPO (paseos callejeros) obtiene un 74% de aciertos dentro del 25%, lo que permite avisar de escalones, bancos o señales con un error mediano del 11%.
- Robots móviles de bajo coste: al ejecutarse en CPU en decenas de milisegundos, puede integrarse en robots con recursos limitados para percepción de obstáculos sin GPU.
- Aplicaciones móviles de accesibilidad: el formato ONNX de 17 MB y la latencia de una decena de milisegundos permiten su despliegue en dispositivos móviles y en apps de ayuda visual.
- Medición de distancias en fotografía de interior: conociendo el ángulo de visión de la lente y aplicando `exp(covers)·focal`, se obtienen distancias métricas aproximadas para inventario de espacios o estimación de dimensiones.
- Aplicaciones de realidad aumentada ligera en dispositivos sin GPU: el modelo puede aportar un mapa de profundidad por fotograma en tempo real en flujos de vídeo a baja resolución.

## Benchmarks y rendimiento

Resultados publicados en la model card (imágenes no vistas en entrenamiento, puntos entre 0,4 y 6 m; "usualmente" es la mediana del error):

| Tipo de imagen | Test set | Imágenes | Dentro del 25% | Error mediano | Profesor: dentro del 25% | Profesor: error mediano |
|---|---|---:|---:|---:|---:|---:|
| habitaciones | NYU Depth V2 | 654 | 84% | 9% | 97% | 5% |
| paseos por calles | SANPO | 462 | 74% | 11% | 63% | 17% |
| pisos | ARKitScenes | 353 | 65% | 14% | 94% | 6% |
| pasillos y oficinas | DIODE | 311 | 34% | 29% | 13% | 32% |
| edificios y parques | DIODE | 399 | 18% | 39% | 16% | 37% |

Tiempos de inferencia por imagen con ONNX Runtime:

| Máquina | Tiempo |
|---|---:|
| Intel Core i7-13700K, 4 hilos | 10-16 ms (según forma) |
| Apple M1 (virtual), gráficos y motor neuronal | 18 ms |
| AMD EPYC 9V45, 2 núcleos | 20 ms |
| Intel Core i7-8700B, 4 núcleos | 43 ms |
| Servidor ARM, 4 núcleos | 43-46 ms |
| AMD EPYC 7763, 2 núcleos | 46 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa 17 MB en ONNX y ~8,6M parámetros; requiere una cantidad de memoria muy reducida (inferior a 1 GB en CPU) y no se publicó VRAM específica para GPU.
- GPU recomendadas: no disponible; la model card destaca ejecución en CPU (Core i7-13700K, EPYC, ARM) y en Apple M1. No se proporcionan medidas con GPU dedicada.
- Cabe en GPU de consumo: sí, por tamaño (17 MB) cabe en cualquier GPU de consumo; no hay datos de latencia publicados para RTX 4090 u otras.
- Opciones de despliegue: ONNX Runtime (recomendado en la model card y en el ejemplo); PyTorch según los pesos safetensors; otros runtimes compatibles con ONNX no se mencionan explícitamente (no hay datos de vLLM, llama.cpp, Ollama o TGI, por no ser un modelo de lenguaje).
- Latencia y throughput estimados: 10-16 ms por imagen en i7-13700K a 4 hilos; 18 ms en M1; 43-46 ms en CPUs de 2-4 núcleos; el throughput se deriva directamente de estos tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SENSATION Distance | 8,64M | Lado mayor 384 px, múltiplos de 32 | NYU 84%, SANPO 74%, ARKit 65%, DIODE sala 34%/exterior 18% | Apache 2.0 | ONNX + safetensors en Hugging Face |
| Depth Anything 3 Metric Large (profesor) | no disponible | 504 px en lado mayor (en evaluación) | NYU 97%, SANPO 63%, ARKit 94%, DIODE sala 13%/exterior 16% | no disponible | Hugging Face (depth-anything/DA3METRIC-LARGE) |
| sensation-detector-nano | no disponible | no disponible | no disponible | no disponible | Hugging Face (Srinjoy99) |
| sensation-detector-small | no disponible | no disponible | no disponible | no disponible | Hugging Face (Srinjoy99) |

La comparativa con otros estimadores de profundidad monocular de propósito general (MiDaS, ZoeDepth, Depth Anything V2) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La salida es logarítmica (`covers`) y necesita la longitud focal o ángulo de visión para convertirse en metros; un ángulo un 30% menor del real produce un error de escala de aproximadamente 1,5 veces.
- Rendimiento bajo en exteriores amplios (DIODE edificios y parques: 18% dentro del 25%, error mediano 39%) y en pasillos/oficinas (34%); no es fiable para mediciones precisas en esos entornos.
- Entrenado y afinado para escenas peatonales (flats, habitaciones, calles), por lo que puede degradarse en entornos no representados.
- Está destilado de un profesor con sus propios sesgos y errores; en pasillos y exteriores el profesor tampoco rinde bien, lo que limita la mejora aprendida.
- No se documentan sesgos específicos, pero al ser un modelo de visión puede heredar sesgos de los datos de entrenamiento no especificados.
- Riesgo de alucinación de profundidad: no se puede descartar que estime distancias plausibles pero incorrectas en oclusiones u objetos no vistos.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; no se documentan restricciones adicionales.
- El modelo no gestiona texto ni idiomas; no es aplicable para tareas de lenguaje.
- Publicado recientemente (29-12-2026) con 0 descargas y 0 likes; la madurez y el soporte comunitario son nulos por ahora.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Srinjoy99/sensation-distance
- Aplicación, código fuente y programa de entrenamiento: https://github.com/GhoshSrinjoy/SENSATION-Voice-assistant
- Modelo hermano detector nano: https://huggingface.co/Srinjoy99/sensation-detector-nano
- Modelo hermano detector small: https://huggingface.co/Srinjoy99/sensation-detector-small
- Modelo hermano de comandos: https://huggingface.co/Srinjoy99/sensation-commands
- Profesor Depth Anything 3 Metric Large: https://huggingface.co/depth-anything/DA3METRIC-LARGE
- Dataset NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
- Dataset SANPO: https://github.com/google-research-datasets/sanpo_dataset
- Dataset ARKitScenes: https://github.com/apple/ARKitScenes
- Dataset DIODE: https://diode-dataset.org
- Backbone base: https://huggingface.co/timm/mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k
