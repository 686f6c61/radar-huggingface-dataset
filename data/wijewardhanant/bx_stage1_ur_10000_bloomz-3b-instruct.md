# WijewardhanaNT/bx_stage1_ur_10000_BLOOMZ-3B-instruct

## Resumen

`WijewardhanaNT/bx_stage1_ur_10000_BLOOMZ-3B-instruct` es un adaptador LoRA publicado en Hugging Face sobre el modelo base `bigscience/bloomz-3b`, una variante multilingüe de la familia BLOOMZ de 3.000 millones de parámetros entrenada por BigScience. El repositorio contiene únicamente los pesos del adaptador (no una copia completa del modelo base), por lo que su uso requiere cargar primero `bigscience/bloomz-3b` y aplicar el adaptador con la librería PEFT.

La model card está sin rellenar: todos los campos de descripción, datos de entrenamiento, licencia e idiomas aparecen como "[More Information Needed]". El nombre del repositorio sugiere un ajuste en una etapa ("stage1") sobre un conjunto de unas 10.000 muestras, pero no hay documentación que lo confirme. El repositorio ocupa 12,3 GB, lo que resulta llamativo para un adaptador LoRA puro y apunta a que se han subido pesos adicionales o checkpoints intermedios.

Con 0 descargas y 0 me gusta, se trata de un experimento personal recién creado (24 de diciembre de 2026) sin validación pública. Su interés es limitado salvo para quien quiera inspeccionar el adaptador o reproducir el ajuste; no es un modelo recomendable para producción tal como está publicado.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only BLOOMZ-3B |
| Parámetros totales | No disponible para el adaptador; el modelo base BLOOMZ-3B tiene 3.000 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BLOOMZ-3B soporta 2.048 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) |
| Librería | peft 0.21.0 / transformers |
| Modelo base | bigscience/bloomz-3b |
| Tamaño del repositorio | 12,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) almacenado con el formato de PEFT y montado sobre `bigscience/bloomz-3b`. BLOOMZ-3B es un transformer decoder-only de 3.000 millones de parámetros con atención causal, derivado de BLOOM y ajustado con instrucciones multilingües por el proyecto BigScience. El adaptador introduce matrices de bajo rango en las capas del transformer para especializar el modelo base sin reentrenar todos los pesos.

No hay información sobre el conjunto de datos, el número de tokens, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. El nombre del repositorio (`stage1_ur_10000`) sugiere un entrenamiento en dos etapas con 10.000 ejemplos, posiblemente en urdu ("ur"), pero es una inferencia no verificada. La model card no documenta hiperparámetros, régimen de precisión ni hardware utilizado.

## Capacidades

- Generación de texto autoregresiva en el estilo del modelo base BLOOMZ-3B.
- Seguimiento de instrucciones heredado del ajuste de BLOOMZ, aunque el adaptador puede alterar ese comportamiento.
- Capacidad multilingüe potencial heredada del modelo base; los idiomas concretos del adaptador no están documentados.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explícito, visión ni audio.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Cualquier capacidad específica del adaptador (por ejemplo, especialización en urdu o en una tarea concreta) es desconocida por falta de documentación.

## Casos de uso

- Evaluación interna de adaptadores LoRA: cargar `bigscience/bloomz-3b` con PEFT y aplicar el adaptador para inspeccionar el efecto del ajuste frente al modelo base en una batería de prompts controlada.
- Reproducción de experimentos académicos: usar el repositorio como referencia de un ajuste en dos etapas sobre 10.000 muestras, siempre que el autor publique más detalles del procedimiento.
- Investigación sobre ajuste eficiente de parámetros: comparar el tamaño del adaptador (12,3 GB en el repo) con un LoRA típico para detectar si se han incluido checkpoints completos o pesos redundantes.
- Generación de texto exploratoria en entornos de laboratorio: probar el modelo en tareas de continuación de texto y seguimiento básico de instrucciones antes de decidir si merece la pena un ajuste propio.
- Estudio de sesgos heredados: analizar cómo un adaptador LoRA sobre BLOOMZ-3B modifica o amplifica los sesgos del modelo base en dominios concretos.
- Punto de partida para un ajuste posterior: si el adaptador resulta útil, fusionarlo con el modelo base y continuar el entrenamiento con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base BLOOMZ-3B en fp16: aproximadamente 6 GB solo para pesos, más memoria para la caché KV y activaciones; en torno a 8-10 GB en la práctica.
- En cuantización de 8 bits: alrededor de 3-4 GB de VRAM; en 4 bits: aproximadamente 2-3 GB (valores estimados para el modelo base, no confirmados para el adaptador).
- GPU recomendadas: A100 40 GB o H100 para inferencia en fp16 con lotes grandes; RTX 4090 (24 GB) para fp16 con margen amplio; RTX 3090/4080 (16-24 GB) para fp16 o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores en fp16; en GPUs de 8 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: vLLM y TGI tras fusionar el adaptador con el modelo base; llama.cpp u Ollama requieren convertir el modelo fusionado a GGUF, ya que no cargan adaptadores PEFT directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WijewardhanaNT/bx_stage1_ur_10000_BLOOMZ-3B-instruct | Adaptador sobre 3.000 M | No disponible (base: 2.048) | No disponible | Hugging Face, sin descargas |
| bigscience/bloomz-3b | 3.000 M | 2.048 | BigScience Open RAIL-M | Hugging Face, ampliamente usado |
| bigscience/bloom-3b | 3.000 M | 2.048 | BigScience Open RAIL-M | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.2 | 7.240 M | 32.768 | Apache 2.0 | Hugging Face |

El adaptador no aporta ventajas documentadas frente al modelo base ni frente a alternativas más recientes de tamaño similar o ligeramente superior; la comparación de rendimiento no es posible por ausencia de benchmarks.

## Limitaciones y advertencias

- La model card está completamente sin documentar: se desconocen datos de entrenamiento, licencia, idiomas y comportamiento esperado.
- La licencia no está especificada en el repositorio; el modelo base BLOOMZ-3B usa BigScience Open RAIL-M, con restricciones de uso, pero no se confirma que el adaptador herede esa licencia. No usar en producción sin aclararlo con el autor.
- El repositorio de 12,3 GB es anómalo para un LoRA; puede contener checkpoints intermedios o pesos no deseados. Revisar el contenido antes de descargarlo.
- Riesgo de alucinación heredado del modelo base y potencialmente agravado por un ajuste no evaluado.
- Sin benchmarks ni evaluaciones publicadas; no hay evidencia de calidad.
- Cero descargas y cero interacciones: no hay validación por parte de la comunidad.
- El nombre sugiere especialización en urdu, lo que podría degradar el rendimiento en otros idiomas; no confirmado.
- Requiere cargar el modelo base BLOOMZ-3B además del adaptador, con el coste de memoria y almacenamiento correspondiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WijewardhanaNT/bx_stage1_ur_10000_BLOOMZ-3B-instruct
- Modelo base: https://huggingface.co/bigscience/bloomz-3b
- Artículo citado en los tags (ML Impact Calculator, Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact
- Librería PEFT: https://github.com/huggingface/peft
