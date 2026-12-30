# xiaoyuan1996/WalkVLM-LR-EAD

## Resumen

WalkVLM-LR-EAD es el discriminador de conciencia del entorno (Environment Awareness Discriminator, EAD) asociado al sistema WalkVLM-LR, un asistente de caminata basado en modelos de lenguaje y visión para personas con discapacidad visual. Lo publica el usuario xiaoyuan1996 en Hugging Face y se apoya en el modelo base Qwen/Qwen2-VL-2B-Instruct, cuyo codificador visual se emplea para extraer características por fotograma. El modelo desarrollado no es un VLM completo: es una cabeza clasificadora sobre dichos vectores de características.

El problema que resuelve es convertir las características visuales de cada fotograma en una de tres clases de riesgo (A baja, B media, C alta) y decidir si debe lanzarse un aviso al caminar. Con 23,34 millones de parámetros, es un componente ligero frente al modelo base, pensado para integrarse en un pipeline donde el codificador visual de Qwen2-VL-2B extrae las características y este módulo realiza la decisión de seguridad.

Su relevancia es acotada: se trata de un checkpoint de investigación, con métricas modestas (exactitud de 59,31% en test) y sobreajuste reconocido por el autor. Está bajo licencia Apache 2.0 y los artefactos son un checkpoint PyTorch y la definición del módulo, lo que facilita su lectura y reproducción, pero no lo convierte en un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP clasificador sobre caracteristicas del vision tower de Qwen2-VL-2B-Instruct (input_dim 1536, num_classes 3) |
| Parametros totales | 23.341.571 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo autoregresivo; consume 646 x 1536 caracteristicas por fotograma) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`ead_model.pth`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de 23,34 millones de parámetros (`VisionDangerClassification`) definido en `EAD.py`. Recibe un tensor de forma (batch, 646, 1536) generado a partir de `model.visual(hidden_states=..., grid_thw=...)` de Qwen2-VL-2B-Instruct y produce tres logits, uno por nivel de riesgo. La extracción de características debe replicarse: las imágenes panorámicas se rotan 90 grados y toda imagen se redimensiona a (544, 960).

El entrenamiento se realizó sobre el split `train` anotado manualmente de WalkTriggerDataset-v1 (2.893 fotogramas de 16 vídeos), con splits de validación (346 fotogramas, 2 vídeos) y test (403 fotogramas, 2 vídeos) disjuntos por vídeo. Se entrenó 60 épocas con Adam y tasa de aprendizaje 1e-4, batch efectivo 128 (16 por rango en 8 rangos con DDP), función de pérdida de entropía cruzada combinada con focal loss (alpha 0,25, gamma 2,0) y label smoothing 0,1. No se aplicó parada temprana ni búsqueda de hiperparámetros, y el checkpoint publicado es el de la última época.

## Capacidades

- Clasificación de fotogramas en tres grados de riesgo: A (bajo riesgo, sin aviso), B (riesgo medio) y C (alto riesgo, activación de señal).
- Generación de una señal binaria de disparo (clase C como señal de aviso) evaluada mediante TRF, consistente en la F1 binaria de la clase C.
- Extracción de decisión determinista sobre características visuales precalculadas de Qwen2-VL-2B, sin generación de texto.
- Procesamiento por lotes de fotogramas típicos de vídeo de cámara frontal usada en asistencia a la marcha.
- No incluye tool calling, uso de agentes, multilingüismo ni modo de razonamiento.

## Casos de uso

- Señalización de obstáculos en un asistente de caminata: cada fotograma de cámara, tras pasar por el codificador visual de Qwen2-VL-2B, se envía al clasificador; si la predicción es C, se activa un aviso urgente, lo que aprovecha el TRF de 0,6559 en test como indicador de la señal de disparo.
- Componente de filtro en un sistema de doble etapa: el EAD clasifica el riesgo con 23,34 millones de parámetros y solo cuando el resultado es B o C se invoca al VLM completo para describir el entorno, reduciendo el coste computacional.
- Entrenamiento de un módulo de avisos para prototipos de bastones inteligentes o gafas con cámara, reutilizando los mismos tensores (646, 1536) generados por Qwen2-VL para otros fines.
- Investigación sobre detección de riesgos en vídeo egocéntrico con etiquetas subjetivas: el modelo sirve como línea base reproducible sobre WalkTriggerDataset-v1.
- Análisis de conjuntos de características ya extraídas en proyectos de visión asistiva, donde la inferencia es trivial (un forward de un clasificador sobre (N, 646, 1536)).
- Evaluación comparativa de métodos de clasificación de riesgo con pérdida focal y label smoothing en tareas desbalanceadas (185, 57 y 161 ejemplos por clase en test).

## Benchmarks y rendimiento

| Conjunto de evaluación | Exactitud | Macro F1 | TRF (F1 binaria de clase C) |
|---|---|---|---|
| Validation (346 fotogramas) | 69,94% | 0,5285 | 0,7740 |
| Test (403 fotogramas) | 59,31% | 0,4792 | 0,6559 |

| Clase (test) | Precisión | Recall | F1 | Soporte |
|---|---|---|---|---|
| A | 0,7255 | 0,6000 | 0,6568 | 185 |
| B | 0,1538 | 0,1053 | 0,1250 | 57 |
| C | 0,5782 | 0,7578 | 0,6559 | 161 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El checkpoint pesa aproximadamente 0,1 GB y tiene 23,34 millones de parámetros, por lo que la inferencia del clasificador cabe con holgura en cualquier GPU de consumo (RTX 3060, RTX 4090) y es viable incluso en CPU para un batch pequeño.
- La extracción de características requiere cargar el codificador visual de Qwen2-VL-2B-Instruct: alrededor de 2.000 millones de parámetros en precisión BF16 (unos 4-5 GB de VRAM). Con cuantización del modelo base cabría en GPU de 6-8 GB; los datos de cuantización de ese modelo base no aparecen en esta ficha.
- Opciones de despliegue: la ficha solo proporciona un archivo PyTorch y `EAD.py`, con un bucle de inferencia estándar en `torch.no_grad()`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo autoregresivo esos servidores no son directamente aplicables al clasificador.
- Latencia y throughput: no disponibles. Se espera baja latencia en el clasificador por su tamaño (tensor de entrada de 646 x 1536, un forward de MLP), pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Evaluación publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WalkVLM-LR-EAD | Clasificador de riesgo sobre características de Qwen2-VL-2B | 23,34 M | no aplica | Test: 59,31% exactitud, macro F1 0,4792, TRF 0,6559 | Apache 2.0 | Checkpoint y definición en GitHub y Hugging Face |
| Qwen/Qwen2-VL-2B-Instruct | VLM generativo | 2.000 M aprox. (dato del modelo base, no del checkpoint) | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face |
| Otros clasificadores de riesgo en vídeo egocéntrico | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada, más allá del propio modelo base.

## Limitaciones y advertencias

- Sobreajuste evidente: la exactitud en entrenamiento llega al 100% frente al 59,31% en test, sobre 2.893 fotogramas de 16 vídeos.
- La clase B (riesgo medio) está prácticamente sin aprender, con F1 de 0,125 en test y 57 ejemplos de soporte; la mayoría de fotogramas de riesgo medio se asignan a A o C.
- Sesgo de dominio y de anotación: entrenado solo con 16 vídeos y con etiquetas de riesgo subjetivas anotadas por personas.
- El checkpoint corresponde a la última época, sin parada temprana ni búsqueda de hiperparámetros, según reconoce el autor, por lo que los números no están ajustados.
- Uso comercial: la licencia Apache 2.0 lo permite, pero las métricas y el tamaño del conjunto de datos hacen desaconsejable usarlo en producción de asistencia a personas con discapacidad visual sin un reentrenamiento y validación propios.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de falsos positivos y negativos de clasificación; con recall de 0,7578 en clase C, aproximadamente una de cada cuatro situaciones de alto riesgo no dispararía el aviso en test.
- Dependencia de la extracción de características: si no se replica exactamente el preprocesamiento (rotación 90 grados de imágenes panorámicas y redimensionado a 544 x 960), las previsiones no son fiables.
- No dispone de información sobre idiomas ni sobre cuantizaciones publicadas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/xiaoyuan1996/WalkVLM-LR-EAD
- Repositorio WalkVLM-LR: https://github.com/xiaoyuan1996/walkvlm
- Dataset WalkTriggerDataset-v1: https://huggingface.co/datasets/xiaoyuan1996/WalkTriggerDataset-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Paper WalkVLM: arXiv:2412.20903, Z. Yuan et al., "WalkVLM: Aid Visually Impaired People Walking by Vision Language Model" (30 de diciembre de 2024)
- Artículo WalkVLM-LR: Li, C., Yuan, Z., Bi, H., Jia, Z., & Zhang, J. (2026, mayo), "Less Redundancy: Boosting Practicality of Vision Language Model in Walking Assistants", ICASSP 2026, pp. 8387-8391
