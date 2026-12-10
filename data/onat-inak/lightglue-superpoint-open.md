# onat-inak/lightglue-superpoint-open

## Resumen

LightGlue (SiMa) es un modelo de emparejamiento de puntos clave (keypoint matching) derivado de LightGlue, el matcher basado en aprendizaje desarrollado por el Computer Vision and Geometry Lab de ETH Zurich. El modelo ha sido ajustado por SiMa.ai a partir de los pesos oficiales de LightGlue para SuperPoint, empleando como extractor los puntos clave y descriptores de SuperPoint Open, la variante con licencia MIT de rpautrat/SuperPoint. El repositorio contiene exclusivamente el matcher: no incluye los pesos de SuperPoint.

El modelo resuelve el problema de establecer correspondencias entre los puntos clave de dos imágenes, una etapa central en pipelines de visión por computador como SLAM, reconstrucción 3D, odometría visual o registro de imágenes. Frente al LightGlue original, este ajuste está especializado en un dominio concreto: escenas de aeródromo renderizadas desde una cámara de dron con inclinación descendente a resolución 640x480.

Con 12,4 millones de parámetros en float32, es un modelo ligero orientado a despliegue eficiente. Su relevancia actual radica en que demuestra un flujo de ajuste fino con entrenamiento consciente de cuantización sobre datos sintéticos, pensado para integrarse en sistemas embebidos de visión (SiMa.ai fabrica aceleradores de inferencia para edge). La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGlue (matcher basado en atención, derivado de ETH-CVG/lightglue_superpoint) |
| Parametros totales | 12.443.729 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | pesos publicados en float32; ajuste con entrenamiento consciente de cuantización (QAT), pasos de cuantización no especificados |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, float32) |

## Arquitectura y entrenamiento

El modelo es un matcher LightGlue que opera sobre puntos clave y descriptores de SuperPoint Open. La entrada sigue la convención de LightGlue: posiciones de puntos clave normalizadas y descriptores L2-normalizados de 256 dimensiones, con 512 puntos clave por imagen y radio NMS de 2. La arquitectura y los nombres de tensores coinciden con los de ETH-CVG/lightglue_superpoint, ya que el config.json se mantiene sin cambios.

El ajuste fino partió de los pesos oficiales de LightGlue para SuperPoint y se realizó con el framework glue-factory, manteniendo congelado el extractor SuperPoint Open. El conjunto de datos comprende aproximadamente 39.000 pares de entrenamiento y 4.500 de validación a 640x480, renderizados en NVIDIA Isaac Sim desde una cámara frontal de dron sobre una escena de aeródromo construida únicamente con activos CC0 y CC-BY-4.0. Se aplicaron 4.000 pasos de entrenamiento consciente de cuantización (QAT); los pesos publicados son los resultantes en float32 tras dicho proceso.

## Capacidades

- Emparejamiento de puntos clave entre dos imágenes, devolviendo correspondencias a partir de descriptores SuperPoint Open.
- Extracción implícita de correspondencias robustas mediante atención, propia de la arquitectura LightGlue.
- Operación con 512 puntos clave por imagen y descriptores de 256 dimensiones.
- Diseñado para cámaras con inclinación descendente y resolución 640x480 (dominio de ajuste).
- Compatible con el ecosistema glue-factory y con la librería lightglue.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión semántica, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Odometría visual y SLAM aéreo: el modelo empareja puntos clave entre fotogramas consecutivos de una cámara de dron, proporcionando correspondencias para estimar el movimiento relativo de la cámara. Su ajuste específico a cámaras descendentes lo hace adecuado para navegación de UAV en escenas tipo aeródromo.
- Registro de imágenes en reconstrucción 3D: las correspondencias entre pares de vistas alimentan etapas de triangulación y bundle adjustment en pipelines de fotogrametría aérea.
- Localización visual: comparación de una imagen capturada en vuelo con un mapa o conjunto de referencia para estimar la pose mediante correspondencias de puntos clave.
- Seguimiento de características en vídeo: emparejamiento entre fotogramas para mantener trayectorias de puntos y estimar flujo o movimiento de la escena.
- Despliegue en edge: con 12,4 millones de parámetros y pesos float32, el modelo es candidato a ejecutarse en aceleradores de inferencia de bajo consumo, coherente con el origen del ajuste en SiMa.ai, previa conversión y cuantización.
- Evaluación de pipelines de matching sintético-a-real: sirve para probar la transferencia de un matcher entrenado en Isaac Sim a imágenes reales de dron antes de desplegarlo en producción.
- Prototipado en investigación: base ligera y con licencia permisiva para experimentar con variantes de SuperPoint y flujos de matching en visión geométrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 12,4 millones de parámetros en float32, los pesos ocupan aproximadamente 50 MB, por lo que la inferencia cabe en cualquier GPU consumer con margen amplio (el consumo dominante será el del extractor SuperPoint, no incluido en el repositorio).
- GPU recomendadas: cualquier GPU moderna es suficiente; para despliegue en edge, aceleradores tipo SiMa.ai MLSoC previa conversión; en servidor, tarjetas de gama media o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 3060 en adelante) e incluso en GPUs integradas para lotes pequeños.
- Opciones de despliegue: librería lightglue, PyTorch con safetensors, glue-factory para evaluación; no aplican vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onat-inak/lightglue-superpoint-open (este) | 12,4 M | no aplica | Matcher LightGlue ajustado a SuperPoint Open, escena aérea 640x480 | Apache-2.0 | Hugging Face |
| ETH-CVG/lightglue_superpoint | no disponible | no aplica | Matcher LightGlue oficial para SuperPoint de Magic Leap | Apache-2.0 | Hugging Face |
| cvg/LightGlue (oficial) | no disponible | no aplica | Matcher generalista para SuperPoint y otros extractores | Apache-2.0 | GitHub / Hugging Face |

## Limitaciones y advertencias

- Debe usarse únicamente con SuperPoint Open; no es compatible con el SuperPoint de Magic Leap (para ese caso existe ETH-CVG/lightglue_superpoint).
- Los pesos están ajustados a una cámara descendente a 640x480; el rendimiento puede degradarse con otras cámaras, resoluciones o escenas. El autor recomienda probarlos con imágenes propias antes de confiar en ellos.
- Entrenado sobre escenas sintéticas de aeródromo renderizadas en Isaac Sim; posible brecha de dominio respecto a imágenes reales.
- No incluye los pesos de SuperPoint: requiere el extractor por separado.
- No es un modelo de lenguaje ni de visión semántica; no admite prompts, texto ni razonamiento.
- Riesgo de correspondencias erróneas en regiones repetitivas o con poca textura, inherente al matching de puntos clave.
- Licencia Apache-2.0 permite uso comercial; el NOTICE indica que SiMa.ai modificó los pesos originales y CREDITS.md atribuye los activos CC-BY-4.0 de la escena de entrenamiento, cuyo cumplimiento debe respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onat-inak/lightglue-superpoint-open
- Modelo base: https://huggingface.co/ETH-CVG/lightglue_superpoint
- Paper de LightGlue: https://arxiv.org/abs/2306.13643
- Repositorio LightGlue (cvg): https://github.com/cvg/LightGlue
- Framework glue-factory: https://github.com/cvg/glue-factory
- SuperPoint Open (rpautrat): https://github.com/rpautrat/SuperPoint
