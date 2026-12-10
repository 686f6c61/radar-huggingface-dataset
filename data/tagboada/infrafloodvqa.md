# tagboada/InfraFloodVQA

## Resumen

InfraFloodVQA es un adaptador LoRA sobre LLaVA-1.5-7B diseñado para una tarea muy concreta: responder si el edificio situado en el centro de una imagen aérea posinundación está inundado. El modelo devuelve "Yes." o "No." y fue desarrollado por T. Agboada y L. Hashemi-Beni en el contexto de un trabajo académico sobre respuesta a desastres naturales mediante VQA en imágenes aéreas. El adaptador se entrena sobre etiquetas a nivel de edificio del conjunto InfraFlood-NC, centrado en inundaciones por huracanes en el este de Carolina del Norte.

La relevancia del modelo es doble. Por un lado, demuestra que un ajuste fino ligero (QLoRA con r=16 sobre `q_proj` y `v_proj`) mejora de forma estadísticamente significativa un VLM genérico en una tarea de clasificación binaria sobre imágenes aéreas: F1 de 0,856 frente a 0,828 en zero-shot, con un test pareado de p=0,014. Por otro lado, mantiene un perfil de recursos muy contenido: unos 4,26 GB de VRAM en 4 bits y 0,89 s por edificio en una RTX A4000, lo que lo sitúa en el rango de despliegue en hardware de gama media.

No es un modelo de propósito general. Es un artefacto de investigación especializado, con geografía y sensor acotados, y su utilidad práctica depende de respetar el formato de entrada (ventana de unos 100 m x 100 m centrada en el edificio, redimensionada a 224 x 224 píxeles) y el prompt exacto con el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LLaVA-1.5-7B (transformer multimodal vision-language: encoder visual + LLM decoder) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA es de rango bajo (r=16) sobre `q_proj` y `v_proj` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de LLaVA-1.5-7B) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (QLoRA) para el base; el adaptador se carga en fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 2 Community License (derivado de LLaVA-1.5 / Vicuna / Llama 2) |
| Formato de pesos | safetensors (adaptador PEFT); el base se descarga en safetensors desde `llava-hf/llava-1.5-7b-hf` |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA aplicado sobre LLaVA-1.5-7B, un VLM que combina un encoder visual con un decoder de lenguaje de 7B. El adaptador se entrena con QLoRA: el base se carga en 4-bit NF4 con doble cuantizacion, y solo se actualizan las proyecciones `q_proj` y `v_proj` con r=16, alpha=32 y dropout de 0,05. El entrenamiento usa fp16, 3 epocas, batch efectivo de 8 (batch 2 x acumulacion de gradiente 4) y tasa de aprendizaje 2e-4.

Los datos provienen de InfraFlood-NC: siete areas de entrenamiento (Elizabethtown 1-2, Grifton 1-2, Kinston 1-2 y Washington) con 8.457 edificios en total. La etiqueta es binaria: un edificio se considera inundado si alguna parte de su huella toca agua de inundacion en las mascaras de DeepFlood. El objetivo de entrenamiento es la respuesta "Yes." o "No." seguida del token de fin de secuencia, y la perdida se calcula solo sobre los tokens de la respuesta. Las ventanas de entrenamiento se generan como recortes cuadrados alrededor del centroide de la huella del edificio en Web Mercator, de unos 100 m x 100 m en el terreno, redimensionados a 224 x 224 píxeles. No se menciona RLHF ni DPO; es un ajuste supervisado sobre una unica pregunta.

## Capacidades

- Respuesta binaria de inundacion a nivel de edificio sobre imagenes aereas y de UAV posdesastre, con salida "Yes." o "No.".
- Comprension de imagenes aereas de muy alta resolucion en el formato de ventana de 100 m x 100 m centrada en el edificio.
- Descripcion en texto libre de la escena cuando se le formula una pregunta neutral; segun la model card, estas descripciones concuerdan bien con las mascaras de inundacion.
- Capacidades multimodales heredadas de LLaVA-1.5-7B (image-text-to-text, conversacional).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes.
- No se documenta modo thinking, vision adicional, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Triaje rapido de edificios tras un huracan: dado un lote de recortes aereos centrados en huellas de edificios, el modelo clasifica cada uno como inundado o no inundado en menos de un segundo por edificio en una GPU de gama media, lo que permite priorizar la revision humana en las zonas con mayor proporcion de positivos.
- Preetiquetado para anotacion geoespacial: el adaptador puede generar etiquetas preliminares sobre nuevas areas y usarse como paso previo a la validacion manual, reduciendo el coste de anotacion en proyectos de cartografia de inundaciones.
- Control de calidad de mascaras de inundacion: comparar las predicciones del modelo con las mascaras de agua existentes (por ejemplo, DeepFlood) para detectar discrepancias en edificios concretos y dirigir la revision a los casos dudosos.
- Evaluacion comparativa de VLMs en teledeteccion: sirve como linea base ajustada frente a LLaVA-1.5-7B zero-shot para estudiar el efecto del ajuste fino en tareas binarias sobre imagenes aereas, con metricas y latencias publicadas.
- Despliegue en hardware de borde con GPU modesta: con unos 5 GB de VRAM libres y cuantizacion 4-bit, puede ejecutarse en estaciones de trabajo con RTX A4000 o GPUs consumer de gama alta para procesamiento en campo o en nodos locales.
- Investigacion sobre el "trilema VQA" en respuesta a desastres: el modelo y su evaluacion permiten analizar el equilibrio entre precision, razonamiento abierto y latencia viable en el borde, tal como plantea el articulo asociado.
- Filtrado de escenas en pipelines de imagenes de dron: integrar el modelo como clasificador binario en un pipeline que reciba recortes centrados en edificios y descarte o marque los que requieran atencion.

## Benchmarks y rendimiento

Evaluacion sobre 582 edificios en tres areas no vistas en entrenamiento (Kinston 3, Princeville y Lumberton), con el modelo en 4 bits y decodificacion greedy sobre una NVIDIA RTX A4000.

| Modelo | F1 | Precision | Recall | Accuracy | Latencia por edificio | VRAM pico |
|---|---|---|---|---|---|---|
| LLaVA-1.5-7B zero-shot | 0,828 | 0,782 | 0,878 | 0,840 | 0,59 s | 4,23 GB |
| InfraFloodVQA | 0,856 (IC 95% 0,823-0,886) | 0,827 | 0,886 | 0,869 | 0,89 s | 4,26 GB |

La mejora frente a zero-shot es significativa (test pareado, p=0,014). Desglose por area:

| Area | Edificios (inundados) | F1 | Recall |
|---|---|---|---|
| Kinston 3 | 487 (208) | 0,840 | 0,885 |
| Princeville | 41 (40) | 0,988 | 1,000 |
| Lumberton | 54 (6) | 0,286 | 0,167 |

Si el adaptador se fusiona en los pesos del base, la latencia baja a 0,74 s con F1 de 0,854.

## Requisitos de hardware

- VRAM estimada: unos 4,26 GB en pico con el base en 4-bit NF4 y el adaptador en fp16; la model card indica que se necesitan aproximadamente 5 GB libres en una GPU CUDA.
- GPU recomendadas: NVIDIA RTX A4000 (hardware de la evaluacion publicada); cualquier GPU con al menos 5-6 GB de VRAM libre deberia ser suficiente en 4 bits.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM en cuantizacion 4-bit; en fp16 el base de 7B requiere bastante mas memoria y no cabria en GPUs consumer pequenas.
- Opciones de despliegue: el repositorio proporciona un script `inference.py` basado en `transformers`, `peft` y `bitsandbytes`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,89 s por edificio con adaptador separado y 0,74 s con adaptador fusionado, medidos en una RTX A4000 con decodificacion greedy y `max_new_tokens=10`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InfraFloodVQA | 7B (base) + LoRA | No disponible | 0,856 | Llama 2 Community License | Hugging Face (adaptador PEFT) |
| LLaVA-1.5-7B zero-shot | 7B | No disponible | 0,828 | Llama 2 Community License | Hugging Face |
| Otros VLM de proposito general | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion cuantitativa publicada en la informacion disponible es frente al base LLaVA-1.5-7B sin ajustar. No se proporcionan resultados de otros adaptadores especializados en inundaciones ni de modelos alternativos de teledeteccion.

## Limitaciones y advertencias

- El modelo fue entrenado con una unica pregunta y formato; usarlo con prompts distintos degrada el rendimiento. La model card recomienda formular preguntas neutrales.
- Sigue la premisa de preguntas capciosas: ante una pregunta que asume inundacion (por ejemplo, "Describe the flooding around the building"), generara una descripcion de inundacion aunque no haya agua. Con pregunta neutral, describio inundacion solo en el 2% de edificios secos y omitio el 14% de los inundados.
- Debil en inundaciones raras y pequenas: en Lumberton, con solo 6 de 54 edificios inundados, encontro 1, menos que el modelo zero-shot.
- Geografia estrecha: todo el entrenamiento y la evaluacion provienen del este de Carolina del Norte, con imagenes aereas y de UAV de muy alta resolucion tras huracanes. Se espera menor precision en otras regiones, sensores, resoluciones o tipos de desastre.
- Dificultad para detectar inundacion bajo vegetacion y aguas poco profundas.
- No es una herramienta operativa: es un modelo de investigacion no validado para decisiones de emergencia.
- Licencia Llama 2 Community License: el uso comercial esta sujeto a los terminos de dicha licencia y a las condiciones del modelo base; conviene revisarlos antes de cualquier despliegue productivo.
- Riesgo de alucinacion en descripciones de texto libre, especialmente con preguntas que sugieren una respuesta.
- Solo ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tagboada/InfraFloodVQA
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Dataset InfraFlood-NC (figshare): https://doi.org/10.6084/m9.figshare.31817134
- Articulo asociado: T. Agboada and L. Hashemi-Beni, "The VQA Trilemma in Aerial Imagery-Based Natural Disaster Response: Balancing Accuracy, Open-Ended Reasoning, and Edge-Viable Latency," under review, 2026 (sin enlace disponible)
- DeepFlood (Fawakherji et al., Scientific Data 12, 271, 2025): sin enlace disponible en la informacion proporcionada
