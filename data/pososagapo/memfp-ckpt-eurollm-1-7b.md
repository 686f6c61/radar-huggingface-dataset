# PososAgapo/memfp-ckpt-eurollm-1.7b

## Resumen

`PososAgapo/memfp-ckpt-eurollm-1.7b` es un repositorio de checkpoints de investigación publicados por el usuario PososAgapo sobre el modelo base `utter-project/EuroLLM-1.7B`. Según la model card, se trata de ejecuciones cortas de preentrenamiento continuado (continued pretraining) de unos pocos cientos de pasos cada una, organizadas en carpetas separadas por ejecución y paso. No es un modelo entrenado para instrucciones ni para uso en producción: el propio autor indica explícitamente que no está pensado como modelo utilizable.

El interés del repositorio es, por tanto, experimental y metodológico. Sirve para inspeccionar cómo evoluciona un modelo europeo de 1.7B parámetros durante un ajuste ligero sobre nuevos datos, y para reproducir o auditar pruebas de preentrenamiento continuado. El modelo base EuroLLM-1.7B lo desarrolla el consorcio utter-project (Unbabel y colaboradores) y está orientado a cubrir las lenguas oficiales de la Unión Europea.

La relevancia es limitada fuera del ámbito de investigación: no hay pipeline declarado, no hay datos de benchmarks propios y el tamaño del repositorio (29,8 GB) corresponde a la acumulación de múltiples checkpoints en formato safetensors, no a un único modelo desplegable. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de EuroLLM-1.7B; no se detalla en la model card) |
| Parámetros totales | 1.7B (según el nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoints en safetensors sin cuantizar) |
| Idiomas soportados | no disponible en la model card (el modelo base EuroLLM está orientado a lenguas de la UE) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna más allá de heredarla de `utter-project/EuroLLM-1.7B`. Cada carpeta contiene un checkpoint resultante de un preentrenamiento continuado corto, de unos pocos cientos de pasos, sobre datos que el autor no especifica. No se indica el número de tokens procesados, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones técnicas propias de estos checkpoints.

La carga se realiza con `AutoModelForCausalLM.from_pretrained("PososAgapo/memfp-ckpt-eurollm-1.7b", subfolder="<folder>")`, seleccionando la subcarpeta de la ejecución y el paso deseados. Al ser checkpoints intermedios de preentrenamiento, es previsible que no sigan instrucciones ni mantengan coherencia conversacional, aunque esto no se cuantifica en la información disponible.

## Capacidades

- Generación de texto base, heredada del modelo EuroLLM-1.7B subyacente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la model card; dependen del modelo base.
- No se documenta modo thinking, visión ni audio.
- Al ser checkpoints de investigación de pocos cientos de pasos, es esperable un deterioro o ausencia de las capacidades de instrucción del modelo base, aunque no se cuantifica.

## Casos de uso

- Auditoría de preentrenamiento continuado: inspeccionar checkpoint a checkpoint cómo cambian los pesos y las salidas de un modelo de 1.7B tras un ajuste ligero, útil para estudiar dinámicas de entrenamiento.
- Reproducción de experimentos: comparar los distintos subfolders (ejecución y paso) para validar hipótesis sobre datos de continued pretraining.
- Investigación en eficiencia de entrenamiento: medir la degradación o mejora de la perplejidad en pasos intermedios con un modelo pequeño y reproducible.
- Análisis de olvido catastrófico: evaluar si un ajuste corto sobre nuevos datos erosiona capacidades del modelo base EuroLLM en lenguas europeas.
- Docencia y formación: usar checkpoints intermedios como material didáctico para ilustrar qué es un checkpoint de preentrenamiento y cómo se carga con `subfolder`.
- Estudio de licencias y trazabilidad: analizar la cadena de derivación desde un modelo base Apache 2.0 a checkpoints derivados, útil en contextos de compliance de IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,5 GB en fp16 para un modelo de 1.7B; unos 1-2 GB en cuantizaciones de 4-8 bits, aunque los checkpoints publicados están sin cuantizar.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) puede cargar el modelo en fp16; para entrenamiento o evaluación de múltiples checkpoints se recomienda A100 o H100 por memoria y ancho de banda.
- Cabe en GPU consumer: sí, en fp16 en GPUs de 8 GB o más; en cuantización 4 bits cabría en GPUs de 4-6 GB.
- Opciones de despliegue: al no ser un modelo de instrucciones, el uso previsto es carga directa con `transformers` y `AutoModelForCausalLM`; también sería posible convertirlo a GGUF para llama.cpp u Ollama, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Naturaleza |
|---|---|---|---|---|---|
| PososAgapo/memfp-ckpt-eurollm-1.7b | 1.7B | no disponible | apache-2.0 | Hugging Face (0 descargas) | Checkpoints de investigación |
| utter-project/EuroLLM-1.7B | 1.7B | no disponible | Apache 2.0 (según modelo base) | Hugging Face | Modelo base europeo |
| Modelos de ~1.7B tipo Qwen2.5-1.5B | ~1.5B | 32K típicamente | Apache 2.0 | Hugging Face | Modelo instructivo desplegable |

La comparación relevante es con el propio modelo base EuroLLM-1.7B: estos checkpoints son derivados parciales del mismo y no aportan capacidades adicionales documentadas. Frente a modelos instructivos de tamaño similar, carecen de ajuste por instrucciones y de benchmarks publicados.

## Limitaciones y advertencias

- No es un modelo utilizable en producción: el autor indica explícitamente que son checkpoints de investigación y no modelos usables.
- Sin ajuste por instrucciones: es previsible que no siga instrucciones ni mantenga diálogos coherentes, aunque no se cuantifica.
- Sin datos de benchmarks, evaluación de sesgos ni análisis de alucinación.
- Idiomas soportados no documentados; dependen del modelo base EuroLLM y del dataset de continued pretraining, que no se especifica.
- Longitud de contexto no documentada.
- Licencia Apache 2.0 heredada del modelo base; conviene verificar las condiciones del modelo `utter-project/EuroLLM-1.7B` antes de cualquier uso derivado.
- Repositorio de 29,8 GB con múltiples subcarpetas: la descarga completa es costosa y no equivale a un único modelo.
- Sin descargas ni likes en el momento de la consulta, lo que reduce la validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-eurollm-1.7b
- Modelo base EuroLLM-1.7B: https://huggingface.co/utter-project/EuroLLM-1.7B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
