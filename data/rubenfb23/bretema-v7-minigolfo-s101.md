# rubenfb23/bretema-v7-minigolfo-s101

## Resumen

Brétema v7 · Minigolfo (semilla 101) es un modelo de lenguaje causal de arquitectura transformer con mezcla de expertos (MoE), desarrollado por el usuario rubenfb23 dentro del proyecto cervanteslabs/parametro-golfo. Cuenta con 145.523.876 parámetros neuronales y 134.217.728 celdas discretas, y se ha entrenado desde cero sobre 500 millones de predicciones utilizadas en orden secuencial sin repetición de filas. Su propósito declarado es la investigación sobre predicción de texto en lenguas iberorromances (español, catalán, gallego y euskera).

El modelo destaca por combinar una mezcla de expertos que activa dos de ocho redes por token, 16 capas de anchura 640 con diferencias causales por canal, y una memoria de entrada que representa cada pareja de tokens mediante dos índices independientes. La recuperación incorpora contexto anterior y el entrenamiento pondera progresivamente las fuentes del corpus. Es relevante como ejemplo de modelo pequeño entrenado íntegramente desde cero con presupuesto acotado (500 millones de predicciones) y enfoque multilingüe dentro del ámbito peninsular.

No obstante, debe considerarse un artefacto de investigación: dispone de una sola semilla de entrenamiento, carece de ajuste conversacional y utiliza código personalizado (`custom_code`) que obliga a revisar el repositorio antes de ejecutarlo. La licencia no está declarada en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos (MoE), 16 capas de anchura 640, diferencias causales por canal y memoria de pares de tokens |
| Parametros totales | 145.523.876 parámetros neuronales (más 134.217.728 celdas discretas) |
| Parametros activos | 2 de 8 expertos por token (total de parámetros activos no disponible) |
| Longitud de contexto | No disponible como máximo; la evaluación se realizó con ventana de 1.000 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers, con `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con mezcla de expertos que selecciona dos de ocho redes por cada token procesado. Las 16 capas tienen una anchura de 640 y aplican diferencias causales por canal. La memoria de entrada representa cada pareja de tokens mediante dos índices, uno por tabla, y la recuperación incorpora contexto anterior. Cuatro tablas de transiciones de 3, 5, 8 y 12 tokens se ajustan por lote y se congelan en cada corte de entrenamiento. Los cinco cortes publicados (incluido el final, `ck_100`) usan la media móvil de pesos.

El entrenamiento se ha realizado desde cero con 500 millones de predicciones, consumiendo las primeras 500.000 filas del dataset `rubenfb23/parametro-golfo-train` en orden y sin filas repetidas. El corpus combina FineWeb-2 (licencia ODC-BY) y FineWiki (CC BY-SA 4.0, y GFDL para contenido de Wikipedia). Durante el entrenamiento se aplica una ponderación progresiva de las fuentes. La ejecución utiliza una única semilla (101), por lo que no hay replicabilidad estadística. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto causal en español, catalán, gallego y euskera.
- Predicción y puntuación de secuencias causales, con o sin relleno a la derecha.
- Procesamiento de contextos de hasta 1.000 tokens en la configuración de evaluación publicada.
- Modelo especializado en predicción de texto, sin ajuste conversacional.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en predicción de texto: el modelo sirve como banco de pruebas para estudiar el comportamiento de arquitecturas MoE pequeñas entrenadas desde cero, usando su interfaz de puntuación causal sin relleno o con relleno a la derecha.
- Evaluación comparativa de modelos ligeros en lenguas iberorromances: permite medir perplejidad y exactitud en español, catalán, gallego y euskera con ventanas de 1.000 tokens usando lm-eval 0.4.13 y Transformers 4.57.6.
- Experimentos de atribución de fuentes en el entrenamiento: la ponderación progresiva de fuentes y las tablas de transiciones congeladas por corte permiten analizar cómo influye cada fuente del corpus en las predicciones.
- Estudio de memorización y reproducción del corpus: la model card advierte de que la memoria puede favorecer la reproducción de continuaciones del corpus de entrenamiento, lo que convierte al modelo en objeto de estudio para analizar este fenómeno.
- Docencia y formación sobre MoE: al activar solo dos de ocho expertos por token, es un caso didáctico manejable para explicar enrutamiento de expertos, medias móviles de pesos y cortes de entrenamiento.
- Prototipado de puntuación de texto en entornos aislados: al ejecutarse con `trust_remote_code=True` y código propio, puede integrarse en pipelines de evaluación ejecutados en contenedores sin red para pruebas de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el uso de lm-eval 0.4.13, Transformers 4.57.6, ventana de 1.000 tokens y prefijo 1, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 145,5 millones de parámetros neuronales, el peso en fp32 ronda los 0,6 GB y en fp16 los 0,3 GB, pero el modelo incluye 134,2 millones de celdas discretas y código personalizado cuya huella en memoria no se detalla.
- GPU recomendadas: no disponibles. Por tamaño, cabe con holgura en cualquier GPU consumer (RTX 3090, RTX 4090, RTX 4060 Ti) y en GPUs de datacenter como A100 o H100, siempre que el código personalizado funcione en ellas.
- Caben en GPU consumer: sí, a priori por el número de parámetros, aunque los requisitos reales dependen del código de inferencia incluido en cada carpeta.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (documentado); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni formato GGUF.
- Latencia y throughput estimados: no disponibles.
- Precaucion de seguridad: la model card indica revisar el código de la revisión elegida y ejecutarlo en un entorno aislado sin red.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Brétema v7 · Minigolfo (semilla 101) | 145.523.876 neuronales + 134.217.728 celdas discretas | 1.000 tokens en evaluacion | No disponible | safetensors (custom_code) | MoE 2 de 8 expertos, 16 capas, sin ajuste conversacional |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se identifican modelos comparables en la información proporcionada |

No hay en la información proporcionada otros modelos de la misma categoría (transformer causal MoE pequeño multilingüe peninsular entrenado desde cero) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sin ajuste conversacional: el modelo está destinado a investigación sobre predicción de texto y no a diálogo.
- Una sola semilla de entrenamiento: no hay evidencia de estabilidad de resultados entre ejecuciones.
- Riesgo de memorización: la model card advierte de que la memoria del modelo puede favorecer la reproducción de continuaciones del corpus de entrenamiento.
- Licencia no declarada en Hugging Face: antes de cualquier uso comercial debe consultarse el README del proyecto enlazado (sección de licencia y contribuciones), donde se citan fuentes con licencias ODC-BY, CC BY-SA 4.0 y GFDL para Wikipedia.
- Código personalizado: requiere `trust_remote_code=True`, con el riesgo asociado; se recomienda revisar el código y ejecutar en entorno aislado sin red.
- Ventana de contexto limitada en la configuración de evaluación: 1.000 tokens.
- Idiomas acotados a español, catalán, gallego y euskera; no se documentan otros.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluación de toxicidad o sesgos publicados.
- Descargas y likes en cero en el momento de la consulta: no hay señales de adopción ni mantenimiento comunitario.
- No se documentan cuantizaciones ni soporte para motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/rubenfb23/bretema-v7-minigolfo-s101
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Implementación y receta: https://github.com/cervanteslabs/parametro-golfo/tree/d6b00e6f4aec90a0cc454c8785f798d4c8e29f14/bretema
- Datos y atribuciones (licencia y contribuciones): https://github.com/cervanteslabs/parametro-golfo/blob/d6b00e6f4aec90a0cc454c8785f798d4c8e29f14/README.md#licencia-y-contribuciones
