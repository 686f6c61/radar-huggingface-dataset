# patrickamadeus/gemma-4-E4B-law-300-lr1e-4

## Resumen

`patrickamadeus/gemma-4-E4B-law-300-lr1e-4` es un conjunto de adaptadores LoRA (PEFT) entrenados sobre el modelo base `google/gemma-4-E4B-it`, un modelo multimodal de Google de la familia Gemma 4 en su variante E4B. El autor, patrickamadeus, lo publica como un piloto de investigación ("research-trial") para ajustar hiperparámetros en una tarea de edición de texto legal en inglés e indonesio, usando un conjunto de datos ficticio de 328 filas y 24 patrones de tarea.

No es un modelo final ni un producto listo para producción: contiene 20 checkpoints organizados en 4 ejecuciones (una por grupo de patrones dejado fuera) y 5 épocas cada una, sin un modelo entrenado sobre todos los datos. Su relevancia es metodológica: documenta de forma transparente curvas de pérdida, exact match, acierto numérico y chrF en validación cruzada por patrones, lo que permite evaluar cómo escala un LoRA de rango 16 en un modelo base de aproximadamente 4.000 millones de parámetros efectivos.

La licencia declarada es Apache 2.0, los idiomas de entrenamiento son inglés e indonesio, y el repositorio ocupa 2,8 GB (principalmente pesos del adaptador en safetensors y configuraciones de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E4B) con adaptadores LoRA sobre capas de atención y MLP del modelo de lenguaje |
| Parametros totales | No disponible (del base Gemma 4 E4B; el adaptador LoRA es de rango 16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el entrenamiento usó el base en bfloat16 sin cuantizar; los adaptadores están en float32) |
| Idiomas soportados | Inglés (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con alpha 32 y dropout 0,05, aplicado sobre las capas de atención y MLP del modelo de lenguaje de `google/gemma-4-E4B-it`. El modelo base es multimodal (la model card usa `AutoModelForImageTextToText`), se mantiene en bfloat16 sin cuantizar durante el entrenamiento y los pesos LoRA se guardan en float32. La pérdida se calcula únicamente sobre la respuesta.

El entrenamiento usó 328 filas ficticias repartidas en 24 patrones de tarea, divididas en 4 grupos por patrón. Se ejecutaron 4 experimentos de validación cruzada (cada uno deja fuera un grupo de 6 patrones) con 5 épocas cada uno, batch size 8, optimizador AdamW sin weight decay, gradiente recortado a norma 1,0, learning rate 1e-4 con decaimiento coseno hasta 0 tras un 5 % de warmup, semilla 0 y plantilla de chat de Gemma 4 sin system prompt y con el modo de razonamiento desactivado. El repositorio contiene 20 checkpoints en subcarpetas `group<N>/epoch<N>`, cada uno con su `training_config.json`.

## Capacidades

- Generación de texto en inglés e indonesio orientada a edición de documentos legales ficticios.
- Aplicación de patrones de transformación legal (24 patrones distintos en el conjunto de entrenamiento).
- Procesamiento multimodal heredado del modelo base Gemma 4 E4B (entrada de imagen y texto, según el uso de `AutoModelForImageTextToText`).
- Soporte de conversación con la plantilla de chat de Gemma 4 (sin system prompt en el entrenamiento).
- No hay evidencia de soporte de tool calling, function calling ni agentes en la información proporcionada.
- No hay evidencia de modo de razonamiento activado (se entrenó con thinking off).

## Casos de uso

- Investigación de hiperparámetros de LoRA: los 20 checkpoints permiten comparar épocas y grupos para decidir configuración antes de un entrenamiento completo; es el propósito declarado del repositorio.
- Análisis de generalización por patrones: la división en 4 grupos por patrón permite medir si el adaptador generaliza a tareas legales no vistas, útil para diseñar protocolos de evaluación en dominios regulados.
- Prototipado de edición de cláusulas legales en inglés e indonesio: puede usarse como punto de partida para experimentar con transformaciones de texto legal sobre datos sintéticos antes de incorporar datos reales.
- Estudio de olvido catastrófico y sobreajuste: las curvas de pérdida y exact match por época muestran degradación tras la época 1-2, lo que sirve como caso práctico para analizar regularización en LoRA.
- Evaluación de métricas automáticas en tareas legales: el repositorio incluye exact match, acierto numérico y chrF, útil para comparar métricas de similitud frente a exactitud estricta.
- Base para experimentos de adaptación multimodal legal: al partir de un modelo imagen-texto, permite explorar tareas que combinen documentos escaneados y edición textual, siempre con datos ficticios.
- Referencia docente: ejemplo reproducible de entrenamiento PEFT con configuración documentada (semilla, optimizador, plantilla de chat) para cursos de ajuste fino.

## Benchmarks y rendimiento

Resultados del autor sobre el grupo dejado fuera en cada ejecución (media de los 4 grupos):

| Metrica | Antes de entrenar | Epoca 1 | Epoca 2 | Epoca 3 | Epoca 4 | Epoca 5 |
|---|---|---|---|---|---|---|
| Pérdida held-out (menor mejor) | 1,041 | 0,710 | 1,023 | 1,066 | 1,080 | 1,081 |
| Exact match (%) | 33,7 | 35,9 | 36,5 | 36,2 | 36,2 | 36,2 |
| Todos los números correctos (%) | 80,1 | 78,0 | 75,5 | 76,5 | 76,5 | 76,8 |
| Similitud chrF (0-1) | 0,757 | 0,752 | 0,754 | 0,751 | 0,752 | 0,750 |

Desglose por grupo en la mejor época (época 1) para pérdida held-out: grupo 0 = 0,965; grupo 1 = 0,958; grupo 2 = 0,571; grupo 3 = 0,348. El autor advierte que estas comparaciones automáticas con una única respuesta de referencia pueden penalizar respuestas correctas con otra redacción y no miden calidad legal; se usó una semilla por ejecución y las 164 filas finales de holdout no se emplearon.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base Gemma 4 E4B en bfloat16 requiere aproximadamente 8 GB de VRAM solo para pesos; con cuantización a 4 bits podría bajar a unos 3-4 GB, aunque no se documentan cuantizaciones probadas.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del base, cabría en GPUs consumer de gama alta (RTX 4090, 24 GB) en bfloat16 y en GPUs de 8-12 GB con cuantización.
- Cabe en GPU consumer: previsiblemente sí en RTX 4090 y similares; no confirmado por el autor.
- Opciones de despliegue: carga mediante `peft.PeftModel.from_pretrained` con `transformers` y `AutoModelForImageTextToText`, indicando la subcarpeta `group<N>/epoch<N>`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-law-300-lr1e-4 (este) | Adaptador LoRA r16 sobre Gemma 4 E4B | No disponible | Exact match 36,5 % en holdout por patrón | Apache 2.0 | Hugging Face, 20 checkpoints |
| google/gemma-4-E4B-it (base) | ~4B efectivos (E4B) | No disponible | Base sin ajuste legal | Licencia Gemma (no confirmada aquí) | Hugging Face |
| Adaptadores LoRA legales comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparación con el base se limita a las métricas del propio autor (antes de entrenar frente a después).

## Limitaciones y advertencias

- El autor indica explícitamente que no debe usarse para fines legales ("Not for legal use").
- Los datos de entrenamiento son ficticios (328 filas, 24 patrones); no se usaron datos de clientes ni corpus legales reales.
- No existe un modelo final entrenado con todos los datos: los checkpoints son ejecuciones de selección de ajustes.
- El rendimiento mejora poco y se degrada tras la época 1-2: la pérdida held-out sube de 0,710 a 1,081 y el acierto numérico baja de 80,1 % a 76,8 %, lo que sugiere sobreajuste.
- Las métricas automáticas (exact match, chrF) con una sola referencia pueden marcar como incorrectas respuestas válidas con otra formulación y no evalúan corrección jurídica.
- Un solo seed por ejecución; sin intervalos de confianza.
- Idiomas limitados a inglés e indonesio; no hay evaluación en castellano.
- Riesgo de alucinación en contenidos legales no mitigado por datos reales ni verificación humana.
- Licencia Apache 2.0 declarada en el repositorio, pero el uso comercial del modelo base Gemma 4 está sujeto a los términos de Google, no verificados en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/gemma-4-E4B-law-300-lr1e-4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
