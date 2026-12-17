# xiaohaoy/ViewingSoundPAQ

## Resumen

ViewingSoundPAQ es un modelo de predicción de calidad afectiva percibida del paisaje sonoro (PAQ, *perceived affective quality*) a partir de una única fotografía. Lo desarrolla el usuario xiaohaoy y se publica en Hugging Face bajo licencia CC-BY-NC-4.0. El problema que resuelve es la estimación del sonido que "se percibiría" en un lugar sin necesidad de grabar audio: dado un plano de una calle o escena urbana, predice las ocho dimensiones PAQ definidas en la norma ISO/TS 12913 (pleasant, eventful, chaotic, vibrant, uneventful, calm, annoying, monotonous), cada una con su valor medio y un intervalo del 80 %.

No es un modelo generativo ni un transformer entrenado de extremo a extremo: es un regresor de kernel ridge sobre características congeladas extraídas de dos codificadores visuales de gran tamaño (SigLIP 2 giant y Perception Encoder PE-Core bigG/14), con un segundo regresor de kernel para calibrar el ancho del intervalo. El repositorio ocupa 0,3 GB y no requiere GPU para inferencia en la práctica, aunque la extracción de características se beneficia de ella.

Su relevancia radica en que aborda una tarea multimodal poco cubierta (audio implícito a partir de imagen) con un enfoque estadísticamente honesto: reporta cobertura empírica del intervalo del 80 % y compara frente a métodos previos y frente a un VLM zero-shot (Qwen3-VL-8B), superándolos con claridad en correlación de Spearman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor de kernel ridge con kernel RBF sobre características visuales congeladas (SigLIP 2 giant + Perception Encoder PE-Core bigG/14); segundo kernel ridge para el intervalo del 80 % |
| Parametros totales | No disponible (el modelo entrenado se almacena como matriz de kernel en `model_siglip_krr_pe.npz`; los codificadores base son SigLIP 2 giant y PE-Core bigG/14) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: una imagen; panoramas se dividen en 4 vistas) |
| Tipos de cuantizacion | No disponible (no es un modelo de pesos cuantizables en el sentido habitual; los codificadores base podrían cuantizarse, pero no se documenta) |
| Idiomas soportados | Inglés (`en` en la model card) |
| Licencia | CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | `.npz` (matriz de kernel ridge); los codificadores base se cargan desde Hugging Face / timm |

## Arquitectura y entrenamiento

El pipeline tiene dos etapas. Primero se extraen características visuales congeladas de 4.352 dimensiones: 3.072 de SigLIP 2 giant (pooling + media de tokens) y 1.280 de Perception Encoder PE-Core bigG/14 a 448 px. Sobre esas características se ajusta un kernel ridge regression con kernel RBF, cuya anchura se fija en 0,5 veces la distancia cuadrática mediana entre fotos estandarizadas de entrenamiento, y el parámetro de regularización lambda se selecciona mediante validación cruzada agrupada de 5 folds. Un segundo kernel ridge sobre el mismo kernel predice el tamaño del error de cada foto, calibrado sobre los residuos out-of-fold, para producir el intervalo del 80 %.

El entrenamiento se realiza con pares foto-audio: cada foto se empareja con el clip de 10 s grabado en el mismo lugar, y el objetivo es el PAQ que SoundAQNet asigna a ese clip. En inferencia solo se necesita la foto. No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible, aunque se mencionan los datasets externos `tau`, `urban`, `lion` y `urbansas` en los scripts de preparación. No hay RLHF ni DPO: es un modelo supervisado clásico sobre características congeladas.

## Capacidades

- Predicción de las 8 dimensiones PAQ de ISO/TS 12913 a partir de una sola foto: pleasant, eventful, chaotic, vibrant, uneventful, calm, annoying y monotonous.
- Estimación de un intervalo del 80 % específico por foto (percentiles 10 y 90 del error esperado), que refleja tanto la incertidumbre del modelo como la variabilidad temporal de un clip de 10 s.
- Procesamiento de panoramas mediante división previa en 4 vistas (`scripts/model/inference/split_panoramas.py`).
- Entrada exclusivamente visual en inferencia; no requiere audio en producción.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un regresor numérico.
- Capacidades multilingües: no aplica (salida numérica; la model card declara inglés como idioma).

## Casos de uso

- Planificación urbana y evaluación de paisaje sonoro: dado un banco de fotos de calles, el modelo estima el PAQ esperado de cada ubicación para priorizar intervenciones (por ejemplo, detectar tramos con alta puntuación en "annoying" o "chaotic").
- Auditoría remota de entornos sin grabación de audio: en lugares donde no se puede desplegar micrófono (interiores sensibles, zonas privadas), la foto de street-view permite una estimación preliminar del PAQ.
- Filtrado previo de candidatos para campañas de medición acústica: usar el intervalo del 80 % para seleccionar las ubicaciones con mayor incertidumbre o mayor valor esperado de "calm" antes de enviar equipos de grabación.
- Investigación en percepción ambiental: generar variables PAQ a escala de miles de fotos para estudios epidemiológicos o de salud urbana, aprovechando que la inferencia es ligera y no requiere GPU dedicada.
- Comparación de escenarios de diseño: evaluar variantes de una misma escena (mobiliario, vegetación, señalización) y comparar las diferencias predichas en PAQ entre grupos de fotos, como muestran las figuras de contrastes por tipo de escena.
- Análisis de series temporales de street-view: procesar capturas históricas de la misma ubicación para detectar cambios en el PAQ percibido tras remodelaciones, con el intervalo del 80 % como control de fiabilidad.
- Docencia y divulgación en acústica ambiental: ilustrar la relación entre composición visual y calidad afectiva del sonido con un modelo reproducible y de bajo coste computacional.

## Benchmarks y rendimiento

Resultados de validación cruzada de 10 folds reportados en la model card:

| Dimension | Spearman ρ | Pearson r | RMSE (1–5) | MAE (1–5) | Cobertura 80 % | Ancho 80 % | Winkler |
|---|---|---|---|---|---|---|---|
| Eventful | 0,679 | 0,687 | 0,412 | 0,333 | 0,812 | 1,10 | 1,415 |
| Uneventful | 0,661 | 0,673 | 0,385 | 0,311 | 0,811 | 1,01 | 1,320 |
| Chaotic | 0,656 | 0,651 | 0,513 | 0,417 | 0,820 | 1,37 | 1,746 |
| Calm | 0,641 | 0,639 | 0,571 | 0,461 | 0,815 | 1,50 | 1,935 |
| Monotonous | 0,600 | 0,615 | 0,395 | 0,316 | 0,803 | 1,02 | 1,378 |
| Pleasant | 0,592 | 0,588 | 0,533 | 0,431 | 0,807 | 1,39 | 1,815 |
| Annoying | 0,575 | 0,576 | 0,602 | 0,488 | 0,809 | 1,60 | 2,067 |
| Vibrant | 0,562 | 0,577 | 0,369 | 0,291 | 0,803 | 0,93 | 1,281 |
| **Media** | **0,621** | **0,626** | **0,472** | **0,381** | **0,810** | **1,24** | **1,620** |

Comparación con métodos previos solo-foto (media de las 8 AQ, Spearman):

| Método | Media 8 AQ | Delta vs. nuestro [IC 95 %] |
|---|---|---|
| ViewingSoundPAQ (SigLIP 2 + PE + kernel ridge) | 0,607 | - |
| CLIP ViT-B/16 + ridge | 0,552 | -0,055 [-0,071, -0,043] |
| ResNet-50 (ImageNet) + ridge | 0,492 | -0,115 [-0,135, -0,099] |
| Zhao et al. 2023, gradient-boosted trees | 0,493 | -0,114 [-0,132, -0,099] |
| Zhao et al. 2023, random forest | 0,489 | -0,118 [-0,139, -0,099] |
| Composición de vistas (19 ratios de segmentación) + regresión lineal | 0,351 | -0,256 [-0,286, -0,229] |
| Qwen3-VL-8B zero-shot PAQ | 0,318 | -0,289 [-0,318, -0,261] |
| Media del objetivo de entrenamiento por dataset | 0,252 | -0,355 [-0,392, -0,318] |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,3 GB y la inferencia usa el `.npz` de kernel ridge más los codificadores congelados. Con SigLIP 2 giant y PE-Core bigG/14 en fp16 se estima del orden de 10-14 GB de VRAM para la extracción de características; el regresor en sí es de tamaño despreciable.
- GPU recomendadas: A100, H100 o L40S para procesar lotes grandes de fotos; RTX 4090 o RTX 3090 suficientes para extracción por lotes moderados.
- Cabe en GPU de consumo: sí, con cuantización o carga en fp16 en GPUs de 16-24 GB; en CPU es viable pero lento por la extracción de características.
- Opciones de despliegue: scripts propios (`predict_photo_aq.py`), entorno conda provisto por `setup_env.sh` con backends `cu126`, `cu128`, `cu130` o `cpu` (macOS: `cpu`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (media 8 AQ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ViewingSoundPAQ | Regresor kernel ridge sobre SigLIP 2 giant + PE-Core bigG/14 | No disponible (codificadores base de gran tamaño) | No aplica | 0,607 Spearman | CC-BY-NC-4.0 | Hugging Face (`xiaohaoy/ViewingSoundPAQ`) |
| CLIP ViT-B/16 + ridge | Regresor ridge sobre CLIP | ~86 M (ViT-B/16) | No aplica | 0,552 | MIT (CLIP) | Hugging Face |
| ResNet-50 + ridge | Regresor ridge sobre ResNet-50 | ~25 M | No aplica | 0,492 | Apache 2.0 (ResNet) | Torchvision |
| Qwen3-VL-8B zero-shot PAQ | VLM generativo | ~8 B | Amplio | 0,318 | Según versión (verificar) | Hugging Face |
| Zhao et al. 2023 (GBDT / RF) | Árboles sobre características de escena | No aplica | No aplica | 0,489-0,493 | No disponible | Paper |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin permiso explícito del autor.
- El modelo predice el PAQ del sonido grabado en el mismo lugar a partir de la foto; no genera audio ni mide niveles de presión sonora reales.
- El intervalo del 80 % es un intervalo de predicción para una grabación concreta, no un intervalo de confianza para la media; no debe interpretarse como tal.
- El ancho del intervalo es específico por foto: valores anchos indican alta variabilidad del sonido en escenas similares o baja confianza del modelo.
- Entrenado con pares foto-audio de datasets concretos (`tau`, `urban`, `lion`, `urbansas`); puede generalizar mal a dominios visuales o acústicos no representados (interiores, entornos rurales, climas no cubiertos).
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al depender de codificadores visuales preentrenados, hereda sus sesgos de representación.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí riesgo de predicciones poco fiables en escenas fuera de distribución, reflejado en intervalos más anchos.
- Idiomas: la model card declara inglés; la salida es numérica, por lo que el idioma afecta principalmente a la documentación y a las etiquetas PAQ.
- Dependencia de características congeladas: no se ajustan los codificadores, por lo que la calidad está acotada por SigLIP 2 giant y PE-Core bigG/14.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente por terceros.
- Los pesos se almacenan con Git LFS; es necesario ejecutar `git lfs pull` antes de la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/xiaohaoy/ViewingSoundPAQ
- Modelo base SigLIP 2: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Modelo base Perception Encoder: https://huggingface.co/timm/PE-Core-bigG-14-448
- Papers citados en los tags: arXiv:2404.00989, arXiv:2505.12734, arXiv:2406.05914, arXiv:2207.01078
- Script de división de panoramas: `scripts/model/inference/split_panoramas.py` (en el repositorio)
- Script de inferencia: `scripts/model/inference/predict_photo_aq.py` (en el repositorio)
- Documentación de datasets: `docs/DATASETS.md` (en el repositorio)
