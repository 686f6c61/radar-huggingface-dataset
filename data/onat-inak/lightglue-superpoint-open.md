# onat-inak/lightglue-superpoint-open

## Resumen

LightGlue for SuperPoint Open es un conjunto de pesos del emparejador (matcher) LightGlue afinados específicamente para los puntos clave y descriptores de SuperPoint Open, la implementación de SuperPoint con licencia MIT del repositorio rpautrat/SuperPoint (variante `superpoint_v6_from_tf.pth`). Lo desarrolla el usuario onat-inak y parte de los pesos oficiales de LightGlue para SuperPoint publicados por el Computer Vision and Geometry Lab (CVG) de ETH Zurich. No es un modelo de lenguaje ni un extractor de características: es exclusivamente el módulo de emparejamiento, y el repositorio no incluye pesos de SuperPoint.

El modelo resuelve el problema de correspondencia de características entre pares de imágenes (feature matching), un paso central en pipelines de visión por computador como SLAM, odometría visual, reconstrucción 3D o registro de imágenes. Su relevancia radica en que permite combinar un matcher afinado con un extractor de puntos clave de licencia permisiva (MIT), evitando las restricciones de uso del SuperPoint original de Magic Leap, y todo el conjunto queda bajo Apache-2.0.

Arquitectura y tamaño: se trata de una red de atención (transformer ligero) para emparejamiento de descriptores, con 12.443.729 parámetros en float32 según los safetensors publicados. El ajuste se realizó sobre escenas renderizadas de un dron con cámara frontal a 640x480, con 512 puntos clave por imagen, por lo que su dominio de validez es acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGlue (matcher basado en atención para emparejamiento de descriptores); compatible con la configuración de ETH-CVG/lightglue_superpoint |
| Parametros totales | 12.443.729 (float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos publicados son float32 |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, float32) y config.json |
| Entrada | 512 puntos clave por imagen, posiciones normalizadas y descriptores de 256 dimensiones con norma L2 |
| Resolución de entrenamiento | 640x480 |
| Modelo base | ETH-CVG/lightglue_superpoint (fine-tune) |

## Arquitectura y entrenamiento

LightGlue es un emparejador que recibe dos conjuntos de puntos clave con sus descriptores y predice correspondencias mediante capas de atención cruzada y autoatención, con mecanismos de poda adaptativa que reducen el coste computacional en pares fáciles. Este repositorio conserva la arquitectura y los nombres de tensores de ETH-CVG/lightglue_superpoint (el `config.json` es idéntico), de modo que puede cargarse con la misma librería `lightglue`.

El ajuste partió de los pesos oficiales de LightGlue para SuperPoint de cvg/LightGlue y se realizó con el framework glue-factory, manteniendo congelado el extractor SuperPoint Open a 512 puntos clave y radio NMS 2. Los datos consisten en aproximadamente 39.000 pares de entrenamiento y 4.500 de validación a 640x480, renderizados en NVIDIA Isaac Sim desde una cámara de dron con orientación hacia delante sobre una escena de aeródromo construida únicamente con activos CC0 y CC-BY-4.0. Se aplicó entrenamiento consciente de cuantización (quantization-aware training) durante 4.000 pasos; los pesos publicados son los resultantes en float tras ese proceso.

## Capacidades

- Emparejamiento de características entre pares de imágenes a partir de puntos clave y descriptores de SuperPoint Open.
- Predicción de correspondencias punto a punto con puntuaciones de confianza asociadas.
- Funcionamiento con 512 puntos clave por imagen y descriptores de 256 dimensiones L2-normalizados.
- Integración con la librería `lightglue` y compatibilidad de configuración con ETH-CVG/lightglue_superpoint.
- Diseñado para cámaras con inclinación descendente a resolución 640x480 (dominio de entrenamiento).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Odometría visual y SLAM: el matcher establece correspondencias entre fotogramas consecutivos o entre fotograma y mapa, y su poda adaptativa reduce el coste en pares con poco solapamiento, lo que encaja en pipelines de tiempo real con cámaras de dron.
- Registro de imágenes aéreas: para alinear tomas de un vehículo aéreo con cámara hacia delante sobre escenas tipo aeródromo, el dominio exacto con el que se entrenó el modelo.
- Reconstrucción 3D y structure-from-motion: las correspondencias fiables entre pares de vistas alimentan la triangulación y el ajuste de haces en pipelines de fotogrametría.
- Localización visual basada en mapa: comparar la imagen actual de la cámara con una base de imágenes georreferenciadas para estimar la pose, aprovechando la licencia permisiva del conjunto extractor más matcher.
- Sustitución de SuperPoint propietario en productos comerciales: al combinar SuperPoint Open (MIT) con este matcher (Apache-2.0), se evitan las restricciones del SuperPoint original de Magic Leap en despliegues de producción.
- Prototipado e investigación en visión: punto de partida reproducible para experimentar con fine-tuning de LightGlue sobre otros dominios, dado que el repositorio documenta el pipeline (glue-factory, Isaac Sim) y los datos sintéticos empleados.
- Verificación de pares de imágenes en inspección: detección de cambios o validación de solapamiento entre capturas sucesivas en tareas de inspección con UAV, siempre que la cámara y la escena se aproximen al dominio de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 12,4 millones de parámetros en float32 los pesos ocupan aproximadamente 50 MB, y el consumo real lo domina el extractor SuperPoint y el tamaño del lote de puntos clave, no el matcher.
- GPU recomendadas: cualquier GPU moderna sirve; para despliegue en producción con vídeo a alta frecuencia se recomiendan RTX 4090, A100 o H100 por margen de throughput, aunque el matcher en sí no las exige.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM, e incluso en CPU para pares de imágenes aislados.
- Opciones de despliegue: librería `lightglue` (PyTorch) junto con el extractor SuperPoint Open de rpautrat/SuperPoint; exportación a ONNX/TensorRT no documentada en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Licencia | Notas |
|---|---|---|---|---|
| onat-inak/lightglue-superpoint-open | 12,4 M | Matcher afinado para SuperPoint Open, escena de dron 640x480 | Apache-2.0 | Pesos solo del matcher; requiere extractor aparte |
| ETH-CVG/lightglue_superpoint | no disponible | Matcher oficial LightGlue para SuperPoint | no disponible en la informacion | Punto de partida del fine-tune; configuración idéntica |
| cvg/LightGlue (repositorio oficial) | no disponible | Matcher genérico con variantes para SuperPoint, DISK, ALIKED | Apache-2.0 | Referencia original de ETH Zurich; sin ajuste al dominio de dron |
| SuperPoint original (Magic Leap) | no disponible | Extractor de puntos clave y descriptores | Licencia no comercial | No es un matcher, pero condiciona la elección del pipeline por sus restricciones de uso |

## Limitaciones y advertencias

- Dominio muy restringido: los pesos se ajustaron con una cámara de dron hacia delante, inclinación descendente y resolución 640x480; el autor indica que otras cámaras y escenas no se han evaluado, por lo que el rendimiento fuera de ese dominio puede degradarse.
- Entrenamiento exclusivamente sintético (Isaac Sim sobre una escena de aeródromo), lo que puede introducir una brecha de dominio respecto a imágenes reales.
- El repositorio contiene solo el matcher: es imprescindible disponer por separado del extractor SuperPoint Open (`superpoint_v6_from_tf.pth`) para usarlo.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de correspondencias incorrectas en escenas con poca textura, cambios de iluminación extremos u oclusiones; no se documentan métricas de precisión o recall que permitan acotar ese riesgo.
- Aunque la licencia del matcher es Apache-2.0, los activos CC-BY-4.0 de la escena de entrenamiento exigen atribución según CREDITS.md; conviene revisarlo antes de redistribuir derivados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onat-inak/lightglue-superpoint-open
- Modelo base: https://huggingface.co/ETH-CVG/lightglue_superpoint
- Repositorio oficial de LightGlue: https://github.com/cvg/LightGlue
- Framework de entrenamiento glue-factory: https://github.com/cvg/glue-factory
- SuperPoint Open (MIT): https://github.com/rpautrat/SuperPoint
- Paper de LightGlue: https://arxiv.org/abs/2306.13643
