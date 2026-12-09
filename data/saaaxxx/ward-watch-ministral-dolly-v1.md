# saaaxxx/ward-watch-ministral-dolly-v1

## Resumen

Ward Watch Ministral Dolly v1 es un adaptador LoRA de rango 64 sobre el modelo instructivo Ministral-3-8B-Instruct-2512-BF16 de Mistral AI. Lo publica el usuario saaaxxx como artefacto de investigación para la competición White Circle Halo (pista `ft-mistral`), y su propósito declarado es el ajuste fino sobre trayectorias sintéticas de un motor de reglas denominado Ward Watch, orientado a tareas de seguimiento de instrucciones y extracción de información con contexto fijado.

El adaptador se entrena sobre un conjunto de 1.920 filas que combina 1.536 trayectorias sintéticas generadas por un motor de reglas (460 de ellas con ruido determinista en las notas) con 384 filas de resumen e información extraída del dataset Databricks Dolly 15k. El resultado es un modelo especializado en seguir plantillas y reglas estrictas de un dominio acotado, no un modelo de propósito general.

Es relevante ahora porque ilustra una tendencia práctica: adaptadores pequeños y baratos (0,4 GB en el repositorio) que sobreescriben el comportamiento de un modelo base de 8B en tareas muy concretas, con métricas de retención de capacidades generales (IFEval, MMLU-Pro, GSM8K, BFCL) que permiten cuantificar el olvido catastrófico. La licencia es Apache 2.0 y el formato de pesos es safetensors vía PEFT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Ministral-3-8B-Instruct-2512-BF16 |
| Parámetros totales | no disponible (adaptador de rango 64; el modelo base es de 8B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors; el modelo base se distribuye en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado a la torre de lenguaje del modelo base, con `lora_alpha=128`, tasa de aprendizaje 1e-4, schedule coseno, 1 época y 120 pasos, semilla 20261211. Se entrenó con la herramienta Halo (imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`) en un nodo Modal H200, y debe cargarse sobre la revisión `fb3313d27dd71163eb24636a1845883489b542f2` de `mistralai/Ministral-3-8B-Instruct-2512-BF16`.

El dataset de entrenamiento tiene 1.920 filas: 1.536 trayectorias sintéticas del motor de reglas Ward Watch (460 con ruido determinista en las notas) más 384 filas de resumen e información extraída con contexto fijado procedentes de Databricks Dolly 15k (revisión `bdd27f4d94b9c1f951818a7da7fd7aeea5dbff1a`, CC BY-SA 3.0). No se documenta uso de RLHF ni DPO, ni innovaciones de decodificación; el interés técnico está en el método de evaluación de retención con pares estrictos y en la mezcla de datos sintéticos con datos reales para preservar capacidades generales.

## Capacidades

- Seguimiento estricto de plantillas y reglas del dominio Ward Watch, con acierto del 100 % en dev plano bajo los modos `plain` y `careful`.
- Resumen e información extraída con contexto fijado, gracias a las 384 filas de Dolly 15k incluidas en el entrenamiento.
- Robustez parcial ante entradas ruidosas: 98,1 % en dev desordenado (53 de 54 pares) en modo `plain`.
- Razonamiento multi-paso limitado: 33,3 % en dev difícil, con 18 de 18 aciertos en la categoría `allowed_partial` pero 0 de 18 en `oxygen_supersession` y 0 de 18 en `post_set_plan`.
- Retención de capacidades generales del modelo base: IFEval 307/541, MMLU-Pro 134/280, GSM8K 147/200 y BFCL v3 simple proxy 94/100.
- Soporte de tool calling heredado del modelo base, medido de forma indirecta mediante el proxy BFCL.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Prototipado de asistentes con reglas de negocio estrictas: el adaptador demuestra que un LoRA barato puede llevar el seguimiento de plantillas del 3,7 % al 100 % en dev plano, útil para validar pipelines de datos sintéticos antes de invertir en entrenamiento completo.
- Evaluación de olvido catastrófico: sirve como banco de pruebas reproducible para medir cuánto degrada un ajuste fino las capacidades generales, usando los conjuntos IFEval, MMLU-Pro, GSM8K y BFCL como referencia.
- Investigación en generación de datos sintéticos: las 1.536 trayectorias del motor de reglas, con y sin ruido, son un ejemplo de cómo aumentar datos de dominio sin anotación humana.
- Resumen con contexto fijado: las filas de Dolly 15k permiten usar el adaptador en tareas de summarization y extracción sobre documentos acotados, siempre que el dominio no requiera generalización fuera de la plantilla.
- Docencia y formación en ajuste fino: el repositorio de 0,4 GB y la receta completa (rango, alpha, learning rate, semilla, pasos) hacen de este adaptador un caso de estudio manejable para cursos de PEFT.
- Validación de infraestructura de entrenamiento: la receta documenta el uso de Halo y Modal H200, por lo que sirve para verificar que un stack de entrenamiento produce resultados reproducibles antes de escalar.
- No debe usarse en producción clínica ni en decisiones sobre pacientes: el autor lo declara explícitamente como artefacto de investigación sintético.

## Benchmarks y rendimiento

Precisión estricta por pares en tres repeticiones greedy de dev (54 pares por split):

| Split y modo | Adaptador | Modelo base |
|---|---|---|
| Dev plano (`plain`) | 100,0 % | 3,7 % |
| Dev plano (`careful`) | 100,0 % | 11,1 % |
| Dev desordenado (`plain`) | 98,1 % (53/54) | 9,3 % |
| Dev difícil (`plain`) | 33,3 % (18/54) | 0,0 % |

Pantallas de capacidad general frente al modelo base del mismo job:

| Benchmark | Adaptador | Modelo base |
|---|---|---|
| IFEval (prompt strict) | 307/541 | 299/541 |
| MMLU-Pro (subconjunto) | 134/280 | 131/280 |
| GSM8K (subconjunto) | 147/200 | 118/200 |
| BFCL v3 (proxy simple) | 94/100 | 86/100 |

## Requisitos de hardware

- El adaptador ocupa 0,4 GB en safetensors; la VRAM real la determina el modelo base de 8B en BF16, que ronda los 16 GB de pesos más overhead de activaciones y caché KV.
- GPU recomendadas para el modelo base: A100 40/80 GB, H100 80 GB o H200 para entrenamiento; para inferencia basta una GPU de 24 GB en cuantización de 8 bits.
- Cabe en GPU de consumo: RTX 4090 (24 GB) en BF16 justo, y RTX 3090/4080 en cuantizaciones de 8 o 4 bits del modelo base.
- Despliegue: el adaptador se carga con PEFT sobre el modelo base; para servicio se puede fusionar con `merge_and_unload` y servir con vLLM, TGI o llama.cpp tras convertir a GGUF. Ollama es viable si se publica una versión fusionada y cuantizada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ward Watch Ministral Dolly v1 | 8B (base) + LoRA r64 | no disponible | Ajuste de dominio con datos sintéticos | Apache 2.0 | Hugging Face (0 descargas) |
| Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | Modelo instructivo general | no disponible en la información | Hugging Face (Mistral AI) |
| Databricks Dolly 15k | no aplica (dataset) | no aplica | Instrucciones abiertas para fine-tuning | CC BY-SA 3.0 | Hugging Face |

No se dispone de comparaciones directas con otros adaptadores LoRA del mismo dominio en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación sintético: el autor declara explícitamente que no es apto para uso clínico.
- El dev plano mide aprendizaje de plantilla, no comprensión real del dominio; un 100 % ahí no implica generalización.
- El dev difícil falla por completo en `oxygen_supersession` (0/18) y `post_set_plan` (0/18) bajo calificación estricta.
- Riesgo de alucinación en entradas fuera de distribución, dado el entrenamiento sobre trayectorias sintéticas de un motor de reglas.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no documentados; se heredan del modelo base sin verificación.
- Licencia Apache 2.0 en el adaptador, pero los datos de Dolly 15k son CC BY-SA 3.0, lo que puede condicionar la redistribución de derivados.
- Requiere cargarse sobre una revisión concreta del modelo base (`fb3313d27dd71163eb24636a1845883489b542f2`); otras revisiones pueden romper la compatibilidad.
- Sin descargas ni likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saaaxxx/ward-watch-ministral-dolly-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/saaaxxx/ward-watch-ministral-dolly-v1
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
