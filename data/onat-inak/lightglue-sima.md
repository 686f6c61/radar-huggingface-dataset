# onat-inak/lightglue-sima

## Resumen

LightGlue (SiMa) es un modelo de emparejamiento de puntos clave (feature matching) entre pares de imágenes, especializado en la correspondencia de keypoints y descriptores. Lo desarrolla SiMa.ai mediante un ajuste fino (fine-tuning) de los pesos oficiales de LightGlue para SuperPoint, partiendo del modelo base ETH-CVG/lightglue_superpoint. No es un modelo de lenguaje: es un componente de visión por computador que resuelve la tarea de estimar correspondencias locales entre dos imágenes, un paso fundamental en pipelines de SLAM, reconstrucción 3D, odometría visual y registro de imágenes.

El modelo contiene únicamente el emparejador (matcher), con 12.443.729 parámetros en float32 y formato safetensors, y no incluye los pesos del extractor de características SuperPoint, que debe aportarse por separado. Está afinado específicamente para trabajar con SuperPoint Open (la versión con licencia MIT de rpautrat/SuperPoint), no con la versión de Magic Leap.

Su relevancia radica en dos aspectos: por un lado, adapta un matcher de referencia académica (LightGlue, de ETH Zurich) a un escenario concreto de dron con cámara inclinada hacia abajo a resolución 640x480, entrenado con datos sintéticos de NVIDIA Isaac Sim; por otro, incorpora entrenamiento consciente de cuantización (QAT), lo que lo hace interesante para despliegue en hardware de borde como el de SiMa.ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGlue (matcher basado en atención, transformer ligero sobre keypoints y descriptores) |
| Parametros totales | 12.443.729 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje; opera sobre 512 keypoints por imagen) |
| Tipos de cuantizacion | pesos publicados en float32; entrenado con quantizacion-aware training (QAT) durante 4.000 pasos |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, float32) |

## Arquitectura y entrenamiento

LightGlue es un emparejador de puntos clave que combina representaciones de keypoints y descriptores mediante mecanismos de atención, con un diseño iterativo que adapta la profundidad de cómputo según la dificultad del par de imágenes. En este caso, el matcher opera sobre los keypoints y descriptores L2-normalizados de 256 dimensiones producidos por SuperPoint Open, con 512 keypoints por imagen y radio NMS de 2. El extractor SuperPoint permanece congelado durante todo el proceso.

El entrenamiento parte de los pesos oficiales de LightGlue para SuperPoint (cvg/LightGlue) y se realiza con el framework glue-factory. El conjunto de datos consta de aproximadamente 39.000 pares de entrenamiento y 4.500 pares de validación a 640x480, renderizados en NVIDIA Isaac Sim desde una cámara frontal de dron sobre una escena de aeródromo construida exclusivamente con activos CC0 y CC-BY-4.0. El ajuste fino incluye entrenamiento consciente de cuantización de 4.000 pasos, y los pesos publicados son la versión float resultante. La configuración (config.json) es idéntica a la de ETH-CVG/lightglue_superpoint, por lo que los nombres de tensores y la arquitectura coinciden.

## Capacidades

- Emparejamiento de puntos clave entre dos imágenes (feature matching) a partir de keypoints y descriptores de SuperPoint Open.
- Estimación de correspondencias locales, base para cálculo de homografías, matrices esenciales o fundamentales.
- Funcionamiento con 512 keypoints por imagen y descriptores de 256 dimensiones L2-normalizados.
- Diseño optimizado para cámaras inclinadas hacia abajo a resolución 640x480 (escenario de dron).
- Pesos entrenados con QAT, orientados a inferencia cuantizada en hardware de borde.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües, por no ser un modelo de lenguaje.

## Casos de uso

- Odometría visual y SLAM: el matcher proporciona correspondencias entre fotogramas consecutivos o entre fotograma y mapa, permitiendo estimar el movimiento de la cámara en sistemas de navegación de drones.
- Reconstrucción 3D y fotogrametría: las correspondencias generadas alimentan el cálculo de matrices esenciales y el triangulado de puntos 3D en pipelines de structure-from-motion.
- Registro de imágenes (image registration): útil para alinear imágenes aéreas de un mismo terreno capturadas en distintos momentos o ángulos, por ejemplo en inspección de infraestructuras.
- Navegación visual de UAV: al estar afinado para cámara frontal inclinada hacia abajo a 640x480, encaja en el pipeline de un dron que necesita localizarse respecto a una referencia visual.
- Despliegue en hardware de borde: gracias al entrenamiento con QAT, es candidato para inferencia cuantizada en plataformas embebidas con recursos limitados.
- Localización visual en interiores o exteriores controlados: emparejamiento entre la imagen en vivo y una base de imágenes de referencia para estimar la pose de la cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 12,4 millones de parámetros en float32 el modelo ocupa aproximadamente 50 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; para producción en borde se orienta a aceleradores de SiMa.ai. En servidor, una RTX 4090 o A100 es sobredimensionada para el matcher, pero puede compartirse con el extractor SuperPoint y el resto del pipeline.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM disponible, incluidas GTX 1060 o superiores.
- Opciones de despliegue: el repositorio usa la librería lightglue; también puede integrarse vía PyTorch nativo o exportarse a ONNX/TensorRT para producción. No se documenta soporte directo en vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightGlue (SiMa) | 12,4 M | Matching SuperPoint Open | Fine-tuning sobre escena sintética de dron con QAT | Apache-2.0 | Hugging Face (onat-inak/lightglue-sima) |
| ETH-CVG/lightglue_superpoint | no disponible | Matching SuperPoint (Magic Leap) | Pesos oficiales de LightGlue | Apache-2.0 | Hugging Face |
| SuperGlue | no disponible | Matching SuperPoint | Entrenamiento original | no disponible en la informacion | Repositorio oficial |

La comparación con SuperGlue se incluye por ser el predecesor conceptual de LightGlue; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo es compatible con SuperPoint Open (rpautrat/SuperPoint); no debe usarse con la versión de SuperPoint de Magic Leap, para la que existe ETH-CVG/lightglue_superpoint.
- El repositorio contiene únicamente el matcher; es necesario aportar por separado los pesos del extractor SuperPoint Open.
- Los pesos están afinados para una cámara inclinada hacia abajo a 640x480; el autor recomienda probarlos en imágenes propias antes de confiar en ellos para otras cámaras o escenas.
- El entrenamiento se realizó sobre datos sintéticos de Isaac Sim (escena de aeródromo), lo que puede introducir una brecha de dominio (domain gap) respecto a imágenes reales.
- Riesgo de emparejamientos incorrectos en escenas con poca textura, cambios de iluminación extremos o movimientos grandes, inherente a los métodos de matching local.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso NOTICE que indica que SiMa.ai modificó los pesos originales y respetarse las atribuciones de CREDITS.md para los activos CC-BY-4.0.
- No aplica a tareas de lenguaje, generación de texto ni razonamiento; su alcance es exclusivamente visión por computador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onat-inak/lightglue-sima
- Modelo base: https://huggingface.co/ETH-CVG/lightglue_superpoint
- Paper de LightGlue: https://arxiv.org/abs/2306.13643
- Repositorio oficial de LightGlue: https://github.com/cvg/LightGlue
- Framework de entrenamiento glue-factory: https://github.com/cvg/glue-factory
- SuperPoint Open (rpautrat): https://github.com/rpautrat/SuperPoint
