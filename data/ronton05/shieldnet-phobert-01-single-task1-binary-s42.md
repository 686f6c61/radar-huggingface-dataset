# RonTon05/shieldnet-phobert-01-single-task1-binary-s42

## Resumen

ShieldNet-PhoBERT-01 (Single Task 1, binario, semilla 42) es un clasificador de texto en vietnamita obtenido por ajuste fino de `vinai/phobert-base-v2` (PhoBERT base v2). Lo publica el usuario RonTon05 en Hugging Face y se enmarca en el proyecto "shieldnet", orientado a seguridad de dominios: detecta si un segmento de texto asociado a un dominio es peligroso o no (clasificación binaria a nivel de segmento, con agregación posterior a nivel de dominio).

El modelo tiene 134.999.810 parámetros y hereda la arquitectura RoBERTa de PhoBERT, con una ventana de entrenamiento de 256 tokens. Se entrenó durante 10 épocas sobre 61.654 filas de entrenamiento (5.381 dominios), con 9.322 filas de validación y 9.160 de test, en un particionado *domain-disjoint* que evita fuga de información entre particiones.

Su relevancia es acotada pero concreta: es un checkpoint especializado de un experimento reproducible (semilla 42) con métricas detalladas de clasificación desbalanceada (PR-AUC, Brier, ECE), útil como referencia para tareas de moderación y análisis de dominios en vietnamita. No dispone de licencia declarada ni de pipeline asignado, y el repositorio no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (PhoBERT base v2, encoder) |
| Parametros totales | 134.999.810 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia RoBERTa, inicializado desde `vinai/phobert-base-v2` y ajustado para clasificación binaria a nivel de segmento. La cabeza de clasificación se entrena junto con el resto del encoder: `freeze_epochs` es 0, es decir, no se congeló ninguna capa durante el ajuste. La configuración no usa *differential learning rates* (`diff_lr: false`), ni estimación de incertidumbre (`uncertainty: false`), ni *label smoothing* (0,0).

El entrenamiento se realizó con 10 épocas, tasa de aprendizaje 2e-5, tamaño de lote 64 con acumulación de gradientes 2 (lote efectivo 256) y pérdida ponderada con `w1 = 1.0`, `w2 = 0.0`. El particionado es *domain-disjoint*: 61.654 filas de entrenamiento repartidas en 5.381 dominios, 9.322 filas de validación en 1.152 dominios y 9.160 filas de test en 1.159 dominios. El mejor Macro-F1 de validación fue 0,92287 y el tiempo de entrenamiento registrado fue de 9.421,0 segundos. No se documenta composición del dataset, número de tokens de preentrenamiento ni uso de RLHF o DPO; al ser un ajuste supervisado de un encoder, no procede un post-entrenamiento por preferencias en este checkpoint.

## Capacidades

- Clasificación binaria de segmentos de texto en vietnamita (peligroso / no peligroso) asociados a dominios.
- Agregación a nivel de dominio mediante tres estrategias documentadas: `max`, `top2_mean` y `mean`.
- Estimación de probabilidad calibrada por segmento: la model card reporta Brier (0,0172) y ECE (0,0139) en el conjunto de test.
- Procesamiento de textos de hasta 256 tokens por segmento.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio: es un clasificador puro.
- No hay soporte multilingüe declarado más allá del vietnamita.

## Casos de uso

- Moderación de contenido en vietnamita: el modelo clasifica segmentos de texto y permite, mediante agregación `top2_mean` o `max`, decidir si una página o dominio completo debe marcarse. El umbral puede ajustarse según la precisión y el recall de la clase "danger" que se priorice.
- Análisis de reputación de dominios: en un pipeline de rastreo web, cada segmento extraído de un dominio se puntúa con el modelo y se agrega a nivel de dominio con `mean` para obtener una señal conservadora (precisión de peligro 0,9083 con `mean`).
- Filtro de entrada en sistemas de correo o mensajería: preclasificación de textos sospechosos en vietnamita antes de pasarlos a modelos generativos más costosos, aprovechando el bajo coste de inferencia de un encoder de 135 millones de parámetros.
- Señal de riesgo en motores de búsqueda: puntuación de resultados en vietnamita para ordenar o despriorizar dominios con alta probabilidad de peligro, usando la agregación `top2_mean` (Macro-F1 0,9283).
- Componente de un sistema de detección en cascada: el modelo actúa como primera etapa y solo los casos con probabilidad intermedia se derivan a revisión humana o a un modelo mayor.
- Evaluación comparativa de experimentos: al ser un checkpoint con semilla fija y configuración JSON completa, sirve como línea base reproducible para comparar variantes del proyecto ShieldNet (distintas semillas, esquemas de agregación o arquitecturas base).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test *domain-disjoint* (9.160 filas, 1.159 dominios):

Clasificación binaria a nivel de segmento:

| Accuracy | Macro F1 | Precision (danger) | Recall (danger) | F1 (danger) | PR-AUC | Brier | ECE |
|---|---|---|---|---|---|---|---|
| 0,9790 | 0,9242 | 0,8485 | 0,8711 | 0,8596 | 0,9334 | 0,0172 | 0,0139 |

Agregación a nivel de dominio:

| Agregacion | PR-AUC | Precision (danger) | Recall (danger) | F1 (danger) | Macro F1 | ECE |
|---|---|---|---|---|---|---|
| `max` | 0,9461 | 0,7806 | 0,9453 | 0,8551 | 0,9175 | 0,0286 |
| `top2_mean` | 0,9433 | 0,8357 | 0,9141 | 0,8731 | 0,9283 | 0,0180 |
| `mean` | 0,9216 | 0,9083 | 0,7734 | 0,8354 | 0,9084 | 0,0232 |

Mejor Macro-F1 de validación: 0,9229. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,55 GB solo para pesos; con estados de activación y lotes pequeños de 256 tokens, aproximadamente 1-2 GB.
- En fp16/bf16: los pesos ocupan unos 0,27 GB; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere hardware de gama alta. Cualquier RTX 3060 o superior ejecuta inferencia con latencia de milisegundos por segmento; A100, H100 o L4 son válidas únicamente para procesar lotes grandes.
- Cabe en GPU de consumo (RTX 4090, RTX 3090, RTX 3060, T4) y también puede ejecutarse en CPU para cargas por lotes moderadas.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; exportación a ONNX; cuantización dinámica int8 para CPU. No hay confirmación de compatibilidad con vLLM, TGI, llama.cpp ni Ollama, ya que el repositorio no declara pipeline ni formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShieldNet-PhoBERT-01 ST1 binary (este) | 134.999.810 | 256 tokens | Clasificacion binaria de segmentos en vi | no disponible | Repositorio Hub sin descargas |
| `vinai/phobert-base-v2` (base) | ~135 M | 256 tokens | Encoder de proposito general en vi | no disponible en la informacion | Ampliamente usado |
| `vinai/phobert-large` | no disponible | 256 tokens | Encoder de proposito general en vi | no disponible en la informacion | Disponible en Hub |
| Clasificadores vietnamitas de seguridad web | no disponible | no disponible | Clasificacion de dominios/phishing en vi | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables específicos de seguridad de dominios en vietnamita. Las alternativas más directas para uso general son `vinai/phobert-base-v2` (sin cabeza de clasificación) y `vinai/phobert-large`; ninguno de los dos está entrenado para la tarea binaria de este checkpoint, por lo que no se dispone de métricas comparables.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial ni redistribución; es necesario contactar con el autor antes de integrarlo en producto.
- Repositorio sin descargas ni interacciones: el checkpoint no ha sido validado por la comunidad y su reproducibilidad no está confirmada más allá de la configuración publicada.
- Sesgos y dominios: el rendimiento depende de la distribución del dataset privado de ShieldNet; el particionado *domain-disjoint* reduce el risco de sobreajuste por dominio, pero no se documenta la composición ni la procedencia de los datos, lo que impide evaluar posible sesgo de anotación.
- Riesgo de alucinación no aplicable como generador, pero sí hay riesgo de falsos positivos y negativos: con la agregación `max`, el recall de peligro es 0,9453 pero la precisión baja a 0,7806; con `mean`, la precisión sube a 0,9083 y el recall cae a 0,7734. La elección del modo de agregación cambia sustancialmente el comportamiento operativo.
- Límite de contexto: 256 tokens por segmento; textos más largos deben trocearse antes de clasificar.
- Solo vietnamita: no tiene capacidad multilingüe declarada; los textos en otros idiomas quedan fuera del dominio de entrenamiento.
- Formato de inferencia: al no declarar pipeline ni tarea en el Hub, hay que inspeccionar el `config.json` para conocer el número de etiquetas y su orden antes de usarlo en producción.
- Datos de benchmarks generales ausentes: no hay MMLU, HumanEval ni similares; la única evidencia de calidad son las métricas del conjunto de test propio.

## Enlaces

- Hugging Face: https://huggingface.co/RonTon05/shieldnet-phobert-01-single-task1-binary-s42
- Modelo base: https://huggingface.co/vinai/phobert-base-v2
