# rosssssson/SAKI

## Resumen

SAKI (Semantic-Aware Mask Distillation for Open-Vocabulary Dense Perception) es un modelo de segmentación semántica de vocabulario abierto presentado en el artículo aceptado en AAAI'27. Lo desarrolla el usuario rosssssson y se distribuye como pesos oficiales del paper bajo licencia Apache 2.0. El modelo parte del backbone EVA02-CLIP-B-16 y se entrena mediante destilación de máscaras semánticamente conscientes, usando DINOv2reg-B como profesor visual durante el entrenamiento.

El problema que resuelve es la segmentación densa de vocabulario abierto: asignar una clase semántica a cada píxel sin haber sido entrenado específicamente para ese vocabulario cerrado, apoyándose en el espacio de embeddings alineado texto-imagen de CLIP. Es relevante porque combina la capacidad zero-shot de CLIP con una etapa de destilación que refina las máscaras, un enfoque habitual en la literatura de segmentación abierta de 2024-2026.

El checkpoint publicado es una única pieza de pesos (`SAKI_eva_vitb16.pt`, en torno a 1,2 GB de repositorio) pensada para evaluarse con el repositorio de código del autor. No se publican en la model card datos de parámetros totales, longitud de contexto (no aplica, es un modelo de visión), composición del dataset ni resultados numéricos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (ViT) sobre backbone EVA02-CLIP-B-16, con módulo de segmentación por destilación de máscaras |
| Parametros totales | no disponible (backbone ViT-B/16; cifra exacta no publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen) |
| Tipos de cuantizacion | no disponible (se distribuye un checkpoint `.pt` en precisión original) |
| Idiomas soportados | no disponible (modelo visual; el vocabulario textual depende del encoder de texto CLIP) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

SAKI se construye sobre EVA02-CLIP-B-16, un ViT de tamaño base con parche 16 y encoder de texto CLIP, lo que le permite proyectar etiquetas de clase en el mismo espacio que las características visuales y operar en régimen zero-shot. Sobre ese backbone, el método aplica una destilación de máscaras semánticamente conscientes: durante el entrenamiento se usa DINOv2reg-B como profesor visual, cuyas representaciones densas guían el refinamiento de las máscaras predichas por el estudiante. El resultado es un modelo de segmentación densa que hereda el alineamiento texto-imagen de CLIP pero con fronteras y coherencia semántica mejoradas por la supervisión del profesor.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF/DPO (no procede en un modelo de segmentación). Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal. La información disponible se limita al backbone, el profesor de destilación y el flujo de evaluación.

## Capacidades

- Segmentación semántica zero-shot de vocabulario abierto: asigna clases a píxeles a partir de etiquetas textuales no vistas durante el entrenamiento.
- Percepción densa: produce máscaras a nivel de píxel, no solo cajas o clasificación de imagen.
- Evaluación sobre múltiples benchmarks: el repositorio incluye ocho configuraciones de evaluación (`eval_all.py`) y una configuración concreta para VOC21 (`configs/zero_shot/cfg_voc21.py`).
- Integración con el ecosistema CLIP: reutiliza el espacio de embeddings texto-imagen de EVA02-CLIP-B-16.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, visión generativa, audio ni modo thinking; no aplican a este tipo de modelo.
- Capacidades multilingües: no disponibles; dependen del tokenizador y encoder de texto de CLIP, sin datos publicados.

## Casos de uso

- Segmentación zero-shot en producción sin reentrenamiento: desplegar SAKI sobre un vocabulario de clases definido en texto para etiquetar imágenes nuevas, aprovechando que el modelo no requiere ajuste por clase.
- Anotación automática de datasets: generar máscaras preliminares sobre grandes volúmenes de imágenes para acelerar el etiquetado humano, usando el checkpoint con `eval.py` y revisión posterior.
- Segmentación abierta en dominios con vocabulario cambiante: entornos donde las categorías de interés varían con frecuencia (por ejemplo, catálogos de producto o inventarios), donde un modelo de vocabulario cerrado obligaría a reentrenar.
- Preprocesado para pipelines de visión: producir máscaras semánticas que alimenten etapas posteriores de detección, seguimiento o análisis de escenas.
- Investigación en percepción densa: servir como baseline reproducible para comparar métodos de destilación de máscaras y segmentación abierta, dado que el paper y el código están publicados.
- Evaluación comparativa multi-benchmark: usar `eval_all.py` para medir el rendimiento del checkpoint en ocho configuraciones y contrastarlo con otros métodos de segmentación abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de mIoU ni comparaciones numéricas con otros métodos; solo referencia el artículo de AAAI'27 y las configuraciones de evaluación del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 1,2 GB y el backbone es un ViT-B/16, por lo que el checkpoint cabe holgadamente en GPUs de consumo, aunque la VRAM real depende del tamaño de lote y la resolución de entrada.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del backbone (ViT-B), una GPU consumer de gama media-alta (por ejemplo, RTX 3060/4070 o superiores) debería ser suficiente para inferencia; para evaluación a gran escala se recomiendan A100 o H100.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del backbone, aunque no hay cifras oficiales de VRAM.
- Opciones de despliegue: el flujo documentado es el repositorio propio con `eval.py`/`eval_all.py` y PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros métodos de segmentación abierta (por ejemplo, variantes de GroupViT, MaskCLIP o SAN), por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- No se publican métricas de rendimiento, por lo que no es posible evaluar su calidad frente a alternativas sin ejecutar la evaluación del repositorio.
- El vocabulario está limitado por el encoder de texto de CLIP: conceptos poco representados en el espacio texto-imagen pueden segmentarse mal.
- Riesgo de error en clases visualmente similares o poco frecuentes, habitual en segmentación zero-shot.
- Sesgos heredados de los datos de entrenamiento de EVA02-CLIP y DINOv2reg-B, no documentados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base (EVA-CLIP y DINOv2) y de los datasets de evaluación.
- El checkpoint es un `.pt` de PyTorch; no hay versiones safetensors ni GGUF, lo que limita su uso en runtimes ligeros.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.
- No hay información sobre idiomas, robustez ante dominios fuera de distribución ni latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rosssssson/SAKI
- Checkpoint directo: https://huggingface.co/rosssssson/SAKI/resolve/main/SAKI_eva_vitb16.pt
- Repositorio de código: https://github.com/Rossssson/SAKI
- Documentación de checkpoints y evaluación: https://github.com/Rossssson/SAKI#checkpoints-and-evaluation
- Modelo base EVA-CLIP: https://huggingface.co/QuanSun/EVA-CLIP
