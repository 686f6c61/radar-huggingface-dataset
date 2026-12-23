# tysirai/DINOv2-ViT-L-RFMiD

## Resumen

DINOv2-ViT-L-RFMiD es un modelo de clasificación multilabel de imágenes médicas de retina publicado por TysirAI. Se construye sobre el encoder DINOv2 ViT-L/14 (ViT-Large, patch 14, ventana de 142 millones de parámetros de imagen) preentrenado de forma auto-supervisada en LVD-142M, al que se le añade una cabeza lineal de regresión logística por etiqueta para predecir 28 enfermedades del dataset RFMiD (Retinal Fundus Multi-disease Image Dataset).

El modelo no entrena el encoder: lo congela y ajusta únicamente la cabeza (una regresión logística por etiqueta con estandarización de características, C = 0,01) sobre las 1.920 imágenes del split oficial de entrenamiento de RFMiD. Reporta un AUROC medio de 0,867 (intervalo del 95 %: 0,841 a 0,893) en el split de test.

Su relevancia radica en que demuestra un flujo de trabajo de sonda lineal sobre un backbone visual fuerte y ampliamente disponible, con pesos del encoder referenciados externamente (no alojados en el repo) y licencia Apache-2.0, lo que facilita la reproducibilidad en investigación de clasificación retiniana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 ViT-L/14) con cabeza lineal multilabel |
| Parametros totales | No disponible (el repo solo contiene la cabeza lineal; el encoder ViT-L se carga externamente desde timm) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; ventana de imagen de 142 millones de parámetros de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento RFMiD con CC-BY-4.0 |
| Formato de pesos | safetensors (cabeza lineal en el repo; encoder externo en timm/vit_large_patch14_dinov2.lvd142m) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer Large con patch de 14 píxeles, preentrenado con el método DINOv2 (auto-supervisado, sin etiquetas) sobre el dataset LVD-142M de imágenes naturales, tal como se describe en Oquab et al. (TMLR 2024). Sobre ese encoder congelado se añade una cabeza de clasificación multilabel compuesta por 28 regresores logísticos independientes, uno por cada enfermedad del dataset RFMiD, con estandarización de características incorporada en la cabeza.

El ajuste se realizó únicamente sobre la cabeza, usando las 1.920 imágenes del split oficial de entrenamiento de RFMiD. El hiperparámetro de regularización C = 0,01 se seleccionó maximizando el AUROC medio en el split oficial de validación. El encoder no se modifica ni se reentrena, y sus pesos no se copian en el repositorio: el grafo los carga desde `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1ca` y verifica su SHA-256. El modelo se distribuye como modelo "hosted" bajo la librería `tysirai`, con interfaz de entrada `images` y salidas `multilabel:logits` y `multilabel:probs`.

## Capacidades

- Clasificación multilabel de imágenes de fondo de ojo para 28 enfermedades retinianas del dataset RFMiD.
- Extracción de características visuales de alta calidad mediante el encoder DINOv2 ViT-L/14 congelado.
- Salida de logits y probabilidades por etiqueta (`multilabel:logits`, `multilabel:probs`).
- Inferencia por lotes sobre imágenes (`Tensor(B, K)`).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo puramente visual de clasificación).
- No dispone de modo de razonamiento ni de visión generativa; solo clasificación.

## Casos de uso

- Cribado asistido de retinopatías en investigación: el modelo devuelve probabilidades para 28 patologías retinianas, útil como primera etapa de filtrado en estudios epidemiológicos o conjuntos de datos de fondo de ojo.
- Etiquetado automático de datasets de retina: permite preanotar imágenes de fondo de ojo con las 28 etiquetas RFMiD para acelerar la curación de datos antes de revisión humana.
- Evaluación de backbones visuales: sirve como referencia de sonda lineal sobre DINOv2 ViT-L/14 para comparar con otros encoders (CLIP, SigLIP, ViT supervisados) en tareas médicas.
- Prototipado de pipelines de clasificación médica: al estar integrado en la librería `tysirai`, permite cargar el modelo y obtener logits/probabilidades con una API mínima para experimentos reproducibles.
- Análisis de comorbilidad retiniana: al ser multilabel, permite estudiar la co-ocurrencia de múltiples patologías en una misma imagen, algo que los clasificadores de etiqueta única no capturan.
- Benchmarking de protocolos de evaluación: su métrica publicada (AUROC medio 0,867 con intervalo del 95 %) sobre el protocolo `retina/rfmid@v1` sirve como línea base reproducible para nuevos métodos en el mismo split.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| AUROC medio | 0,867 (IC 95 %: 0,841 a 0,893) | RFMiD test split (protocolo retina/rfmid@v1) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es de clasificación de imágenes médicas y no de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El encoder ViT-L/14 de DINOv2 tiene del orden de 300 millones de parámetros (dato no confirmado en la ficha); la cabeza lineal es mínima.
- GPU recomendadas: no disponible. Por el tamaño del backbone ViT-L, se espera que requiera GPU con al menos 8-16 GB de VRAM en precisión completa, aunque este dato no está confirmado en la información disponible.
- Cabe en GPU de consumo: no disponible de forma explícita; el backbone ViT-L suele caber en GPUs de consumo de gama alta (RTX 3090/4090) en fp16, pero no se confirma en la ficha.
- Opciones de despliegue: la librería `tysirai` (carga vía `tysirai.load("hf://tysirai/DINOv2-ViT-L-RFMiD@v1")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv2-ViT-L-RFMiD (este) | No disponible (solo cabeza en repo; encoder ViT-L externo) | No aplica (imagen) | AUROC medio 0,867 en RFMiD test | Apache-2.0 | Hugging Face (tysirai) |
| DINOv2 ViT-L/14 (timm) | ~300 M (no confirmado en ficha) | No aplica (imagen) | No disponible para RFMiD | Apache-2.0 | Hugging Face (timm) |
| Otros clasificadores RFMiD | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otros modelos de clasificación multilabel sobre RFMiD en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; el propio autor indica "research use only; not for diagnosis". No debe emplearse en diagnóstico clínico.
- El encoder no se reentrena: el rendimiento depende íntegramente de la calidad de las características DINOv2 y de la sonda lineal, lo que puede limitar la adaptación a dominios distintos de RFMiD.
- Entrenado solo con 1.920 imágenes del split de entrenamiento de RFMiD; posible sobreajuste a la distribución de ese dataset y sesgo hacia sus patologías y características de adquisición.
- Riesgo de falsos positivos/negativos en patologías poco representadas; el AUROC medio no refleja el rendimiento por clase.
- Los pesos del encoder no están alojados en el repositorio: la inferencia requiere descargar `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1ca` y verificar su SHA-256; un cambio de disponibilidad de ese repo externo rompería la carga.
- Licencia de los datos de entrenamiento RFMiD: CC-BY-4.0; el uso comercial puede requerir revisar los términos de atribución de los datos.
- No soporta texto, tool calling ni agentes; no es un modelo de propósito general.
- No se han publicado datos de cuantización, latencia ni requisitos de hardware en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-RFMiD
- Encoder externo (timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Pesos del encoder (commit referenciado): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
- Código original DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2 (Oquab et al., TMLR 2024): no disponible como enlace directo en la información proporcionada.
