# WijewardhanaNT/bx_stage1_fr_10000_BLOOMZ-3B-instruct

## Resumen

`WijewardhanaNT/bx_stage1_fr_10000_BLOOMZ-3B-instruct` es un adaptador LoRA publicado con la librería PEFT sobre el modelo base `bigscience/bloomz-3b`, un transformer causal multilingüe de 3.000 millones de parámetros desarrollado por BigScience. El repositorio contiene únicamente los pesos del adaptador (formato safetensors), no un modelo completo, y su nombre sugiere un ajuste de la etapa 1 sobre 10.000 ejemplos en francés ("fr_10000"), aunque la model card no documenta ni el dataset ni el procedimiento.

La relevancia de esta ficha es limitada: el repositorio registra 0 descargas y 0 likes, la model card es la plantilla por defecto de Hugging Face sin ninguna sección cumplimentada y no consta licencia ni evaluación. Sirve como ejemplo de adaptador LoRA experimental de bajo coste sobre BLOOMZ-3B, pero no hay evidencia publicada de calidad, idiomas efectivos ni condiciones de uso.

El tamaño del repositorio (12,3 GB) resulta llamativamente grande para un adaptador LoRA de un modelo de 3B, lo que sugiere que puede contener artefactos adicionales (por ejemplo, pesos fusionados o checkpoints intermedios); conviene inspeccionar los archivos antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (BLOOMZ-3B) con adaptador LoRA (PEFT) |
| Parametros totales | 3.000 millones en el modelo base; parámetros del adaptador no disponibles (típicamente <1 % del total en LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (BLOOMZ-3B admite hasta 2.048 tokens de contexto) |
| Tipos de cuantizacion | No disponible en el repositorio; el modelo base admite cuantización a 8 y 4 bits mediante herramientas estándar (bitsandbytes, GGUF) |
| Idiomas soportados | No disponible; el ajuste parece orientado al francés según el identificador del repositorio |
| Licencia | No disponible |
| Formato de pesos | Safetensors (pesos PEFT/LoRA); librería `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) acoplado a `bigscience/bloomz-3b`. BLOOMZ-3B es un transformer decoder-only causal de 3.000 millones de parámetros entrenado originalmente por BigScience sobre el corpus ROOTS (46 idiomas naturales y 13 lenguajes de programación) y posteriormente ajustado con instrucciones multitarea. Los adaptadores LoRA congelan los pesos base e introducen matrices de bajo rango en determinadas capas, lo que permite ajustar el modelo con una fracción del coste de un fine-tuning completo.

No hay información publicada sobre el procedimiento de entrenamiento de este adaptador: la model card no especifica número de tokens, composición del dataset, hiperparámetros (rango, alpha, capas objetivo), régimen de precisión, si hubo RLHF/DPO ni duración del entrenamiento. El identificador `bx_stage1_fr_10000_BLOOMZ-3B-instruct` sugiere una primera etapa de ajuste sobre 10.000 muestras en francés partiendo de BLOOMZ-3B instruct, pero es una inferencia a partir del nombre, no un dato documentado. La única versión de framework declarada es PEFT 0.21.0.

## Capacidades

- Generación de texto autoregresiva en modo causal, heredada de BLOOMZ-3B.
- Seguimiento de instrucciones zero-shot y few-shot, presumiblemente reforzado por el ajuste sobre datos etiquetados como "instruct".
- Capacidad multilingüe del modelo base (BLOOMZ cubre 46 idiomas naturales), aunque el adaptador parece especializado en francés y se desconoce el impacto en el resto de idiomas.
- No consta soporte documentado de tool calling ni de function calling.
- No consta soporte documentado de agentes, razonamiento multi-paso, modo "thinking", visión ni audio.
- No consta soporte de system prompts ni de plantillas de chat específicas.
- Generación de código posible en teoría por herencia de BLOOMZ-3B, sin evaluación que lo confirme.

## Casos de uso

- Traducción y adaptación de textos al francés: el ajuste parece orientado a datos franceses, por lo que podría emplearse para parafrasear o reescribir contenidos en francés; requiere evaluación previa casera, dado que no hay benchmarks.
- Experimentación académica con PEFT: sirve como punto de partida reproducible para comparar configuraciones LoRA sobre BLOOMZ-3B sin entrenar desde cero.
- Ajuste incremental de bajo coste: al ser un adaptador, se puede cargar sobre el modelo base en una GPU de consumo con cuantización en 4 bits, útil para prototipos de investigación en francés.
- Generación de texto en entornos con recursos limitados: BLOOMZ-3B cabe en GPU de 8-16 GB en cuantización 8/4 bits, por lo que el adaptador permite desplegar experimentos en estaciones de trabajo de gama media.
- Investigación sobre sesgos multilingües: comparar las salidas del adaptador con las del BLOOMZ-3B original permite estudiar cómo un ajuste pequeño afecta a la coherencia en francés frente a otros idiomas.
- Base para ajustes posteriores ("stage 1"): si el adaptador es efectivamente una primera etapa, puede servir como inicialización para tareas de instrucción en francés en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye sección de evaluación cumplimentada, no hay métricas de MMLU, HumanEval, GSM8K ni de tareas en francés, y el repositorio no tiene descargas ni likes que permitan inferir uso o validación.

## Requisitos de hardware

- VRAM estimada para el modelo base BLOOMZ-3B: ~6 GB en fp16, ~3-4 GB en int8/fp8, ~2 GB en 4 bits. El adaptador LoRA añade una sobrecarga mínima (<1 % del tamaño total).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para mayor throughput; L4 o A10G para producción a baja escala; RTX 3090/4090 (24 GB) para desarrollo e inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 Ti (12-16 GB) con cuantización 8 bits, y en tarjetas de 8 GB con 4 bits.
- Opciones de despliegue: vLLM y TGI para el modelo base; llama.cpp/Ollama si se convierten los pesos a GGUF (el adaptador LoRA puede fusionarse con los pesos base antes de convertir); Hugging Face `transformers` con `PeftModel` para cargar el adaptador.
- Latencia y throughput estimados: no disponibles.
- Nota: como el repositorio pesa 12,3 GB, descargarlo completo puede requerir más espacio del necesario para solo el adaptador; conviene revisar la lista de archivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (BLOOMZ-3B + LoRA fr) | 3B base + LoRA | No disponible (base: 2.048) | No documentados (base: 46) | No disponible | HF, 0 descargas |
| bigscience/bloomz-3b | 3B | 2.048 | 46 | BigScience RAIL (base) | HF, público |
| BLOOM-3B | 3B | 2.048 | 46 | BigScience RAIL | HF, público |
| Mistral-7B-Instruct | 7B | 8.192 | Multilingüe (sin detalle) | Apache 2.0 | HF, público |

Dada la ausencia de licencia y evaluación, la comparación con modelos alternativos se limita a características estructurales; cualquier comparación de calidad resultaría especulativa. Para proyectos nuevos en producción, BLOOMZ-3B original o modelos más recientes como Mistral-7B-Instruct ofrecen contexto mayor, licencia explícita y benchmarks publicados.

## Limitaciones y advertencias

- Model card no cumplimentada: no documenta dataset, hiperparámetros, idiomas, licencia ni uso previsto; no es una ficha técnica verificable.
- Licencia no disponible: no se puede asumir uso comercial legítimo; además, el modelo base BLOOMZ-3B tiene licencia BigScience RAIL con restricciones específicas que deben estudiarse.
- Riesgo de alucinación: inherente a un modelo de 3B sin evaluación; no hay datos que confirmen mejora tras el ajuste.
- Sesgos: BLOOMZ hereda sesgos del corpus ROOTS y no consta mitigación documentada.
- El repositorio pesa 12,3 GB, muy por encima de un LoRA de 3B; posible presencia de archivos adicionales no declarados.
- 0 descargas y 0 likes: no hay evidencia de uso, validación ni soporte comunitario.
- El ajuste podría degradar idiomas distintos del francés; no hay evaluación multilingüe.
- Requiere cargar el modelo base (`bigscience/bloomz-3b`) además del adaptador; no se puede desplegar como modelo autónomo sin fusionar pesos.
- No se recomienda su uso en producción sin una evaluación externa exhaustiva y sin aclarar la licencia.

## Enlaces

- [Repositorio del adaptador en Hugging Face](https://huggingface.co/WijewardhanaNT/bx_stage1_fr_10000_BLOOMZ-3B-instruct)
- [Modelo base bigscience/bloomz-3b](https://huggingface.co/bigscience/bloomz-3b)
- [Paper de referencia citado en las etiquetas (Lacoste et al., 2019, sobre impacto de carbono)](https://arxiv.org/abs/1910.09700)
- [Calculadora de impacto ML](https://mlco2.github.io/impact)
- Paper de BLOOM (no citado directamente en el repositorio, referencia general): no disponible en la información proporcionada.
