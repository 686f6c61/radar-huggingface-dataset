# Residual/UniCAC

## Resumen

UniCAC es un repositorio de referencia publicado por el grupo Residual que reúne 10 checkpoints de restauración de imagen entrenados para corrección computacional de aberraciones ópticas en cámaras fotográficas, junto con 2 priors de entrenamiento para FeMaSR. Acompaña al artículo "Towards Universal Computational Aberration Correction in Photographic Cameras: A Comprehensive Benchmark Analysis" (Qian, Jiang, Gao, Sun, Yi, Yang, Van Gool y Wang, arXiv:2603.12083, 2026).

No se trata de un modelo único con una arquitectura propia, sino de un banco de modelos de image-to-image (DFUNet, FeMaSR, FOV-KPN, PART, SwinIR, PI2RNet, MIMOUnetPlus, NAFNet, Restormer y Uformer) entrenados sobre el dataset UniCAC para una tarea concreta: recuperar la imagen nítida a partir de una captura degradada por aberraciones, usando la función de dispersión puntual (PSF) como información auxiliar. El repositorio ocupa 1,5 GB y se distribuye con licencia Apache 2.0.

Su relevancia radica en que ofrece una comparativa reproducible y homogénea de métodos heterogéneos bajo un mismo protocolo de evaluación (25 grupos repartidos en cinco niveles de dificultad), lo que facilita seleccionar una arquitectura de restauración para un pipeline de fotografía computacional sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Múltiple: 10 arquitecturas de restauración de imagen (DFUNet, FeMaSR, FOV-KPN, PART, SwinIR, PI2RNet, MIMOUnetPlus, NAFNet, Restormer, Uformer) |
| Parametros totales | no disponible (varía por checkpoint; no se publican cifras en la información proporcionada) |
| Parametros activos | no disponible (no son modelos MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en precisión original, formato PyTorch) |
| Idiomas soportados | no disponible (no aplica; entrada y salida son imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pth` en formato BasicSR (parámetros del generador bajo la clave `params`); incluye `network.yml` por método y `models.json` con tamaños y SHA-256 |

## Arquitectura y entrenamiento

El repositorio agrupa diez familias de redes de restauración de imagen, todas ellas redes neuronales convolucionales o transformers de visión para image-to-image. Entre ellas hay CNN con bloques de normalización sin activación (NAFNet), transformers con atención por ventanas (SwinIR, Restormer, Uformer), redes con priors generativos (FeMaSR, que emplea dos priors HQP adicionales: `HQP_v2.pth` y `HQP_d_v2.pth`) y arquitecturas específicas de corrección de aberraciones como DFUNet, FOV-KPN, PART y PI2RNet. Cada método conserva su configuración de red en un `network.yml` propio y se ejecuta mediante BasicSR.

El entrenamiento se realiza sobre el dataset UniCAC, publicado en el mismo espacio de Hugging Face, con pares de imagen degradada y PSF asociada. No se detallan en la información disponible el número de tokens, el volumen exacto de imágenes ni si hubo etapas de refinamiento adversarial o perceptual más allá de lo que implica cada método original. La innovación principal del recurso no es una arquitectura nueva, sino la unificación del protocolo de entrenamiento y evaluación: cada configuración de test contiene 25 grupos distribuidos en cinco niveles de dificultad, lo que permite comparar métodos de forma controlada.

## Capacidades

- Restauración de imagen con corrección de aberraciones ópticas (image-to-image) a partir de una imagen degradada y su PSF.
- Diez implementaciones alternativas seleccionables según compromiso entre calidad, coste computacional y arquitectura.
- Inferencia por lotes mediante BasicSR (`basicsr/test.py`) con configuración YAML por método.
- Evaluación estructurada en 25 grupos y cinco niveles de dificultad, con predicciones y logs guardados en `results/<name>/`.
- Soporte de entrenamiento para FeMaSR con dos priors adicionales (HQP).
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe: es un modelo puramente visual.

## Casos de uso

- Corrección de aberraciones en cámaras compactas y de móvil: se introduce la imagen capturada junto con la PSF estimada del objetivo y el checkpoint elegido devuelve una versión corregida, útil para pipelines de fotografía computacional en dispositivos con óptica limitada.
- Postprocesado en pipelines de visión por computador: aplicar Restormer o NAFNet como etapa previa a un detector o segmentador para reducir el impacto de aberraciones en tareas downstream.
- Benchmarking interno de arquitecturas de restauración: usar los 25 grupos y cinco niveles de dificultad como banco de pruebas reproducible al comparar nuevos métodos frente a los diez checkpoints de referencia.
- Selección de modelo para producción: evaluar DFUNet, SwinIR, Uformer y compañía bajo el mismo protocolo antes de fijar una arquitectura para un producto de captura o edición.
- Investigación en óptica computacional: analizar la relación entre PSF y calidad de restauración por nivel de dificultad, con datos y pesos públicos.
- Formación y reproducción de experimentos: el repositorio incluye configuraciones de test y entrenamiento listas para ejecutar con BasicSR, adecuado para docencia o replicación de resultados del artículo.
- Integración en herramientas de edición fotográfica: como módulo de corrección automática cuando se dispone de metadatos ópticos o PSF calibrada del sistema de captura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio remite al artículo arXiv:2603.12083 para la comparativa completa entre los diez métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 1,5 GB, por lo que cada checkpoint individual es manejable en GPU de consumo, aunque el consumo en inferencia depende de la resolución de entrada y de la arquitectura elegida.
- GPU recomendadas: no disponible; al ejecutarse con BasicSR y PyTorch sobre CUDA, cualquier GPU NVIDIA con soporte CUDA es candidata, siendo las de gama alta (A100, H100, RTX 4090) las más adecuadas para lotes grandes y resoluciones altas.
- Cabe en GPU de consumo: previsiblemente sí para los checkpoints individuales en resoluciones moderadas, aunque no se aportan cifras concretas de VRAM.
- Opciones de despliegue: BasicSR (flujo oficial documentado en el README del repositorio de código); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniCAC (este repositorio) | Banco de 10 modelos de restauración de imagen | no disponible | no aplica | Apache 2.0 | Hugging Face + GitHub |
| Restormer (incluido en UniCAC) | Transformer de restauración | no disponible | no aplica | según su repo original | Checkpoint en este repo |
| SwinIR (incluido en UniCAC) | Transformer con atención por ventanas | no disponible | no aplica | según su repo original | Checkpoint en este repo |
| NAFNet (incluido en UniCAC) | CNN sin activación | no disponible | no aplica | según su repo original | Checkpoint en este repo |

No se dispone de datos comparativos de rendimiento entre estos métodos en la información proporcionada; la comparativa cuantitativa está en el artículo asociado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta texto, razonamiento, código ni tool calling; cualquier uso fuera de restauración de imagen no está cubierto.
- Requiere la PSF asociada a la imagen degradada; sin ella, el flujo de inferencia documentado no es directamente aplicable.
- Los checkpoints están en formato BasicSR y dependen del código del repositorio GitHub para cargarse; no hay exportación a GGUF, ONNX u otros formatos en la información disponible.
- El repositorio no publica cifras de parámetros, VRAM ni latencia por checkpoint, lo que dificulta el dimensionamiento previo en producción.
- Licencia Apache 2.0 para el repositorio, pero los métodos incluidos pueden tener licencias propias de sus autores originales; el README remite a los avisos de terceros en el repositorio de código.
- Sesgos conocidos y riesgo de alucinación: no disponible (no aplica en el sentido habitual de modelos generativos de texto; en restauración de imagen el riesgo es de artefactos o reconstrucción inexacta).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face (repositorio de modelos): https://huggingface.co/Residual/UniCAC
- Dataset UniCAC: https://huggingface.co/datasets/Residual/UniCAC
- Código e instalación: https://github.com/XiaolongQian/UniCAC
- Artículo: https://arxiv.org/abs/2603.12083
- Licencia y avisos de terceros: https://github.com/XiaolongQian/UniCAC/tree/main/LICENSE
