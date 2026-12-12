# SkyIsNotGreen/hive-warden-extra-1.7b-v1

## Resumen

Hive Warden Extra 1.7B es un adaptador LoRA sobre el modelo base LiquidAI/LFM3-1.7B-Base, desarrollado por el usuario SkyIsNotGreen dentro del proyecto Hive. Está diseñado para cubrir cuatro roles auxiliares concretos —judge, router, face y risk— dentro de un sistema multi-rol orquestado por un controlador determinista. No es un modelo de propósito general, sino un componente especializado que se sirve junto a Hive Warden 1.7B, que cubre los ocho roles principales (seats).

El modelo resuelve el problema de añadir capacidades de clasificación y enrutamiento ligero sin degradar el rendimiento de los roles principales: según la model card, integrar estos cuatro roles en el adaptador de seats costaba cinco tareas de seat en el experimento v3, de ahí la separación en un adaptador independiente. Con 1.728.801.600 parámetros (1.7B) y un tamaño de repo de 5.4 GB, es un modelo compacto pensado para despliegue local con llama.cpp.

La relevancia actual reside en su enfoque: adaptadores LoRA pequeños, datos sintéticos validados por checker, evaluación por rol y despliegue vía llama-server con GGUF. La licencia LFM Open License v1.0 impone restricciones para entidades con ingresos anuales superiores a 10 millones de dólares, un caveat importante para producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LFM3-1.7B de LiquidAI), adaptador LoRA |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa -c 8192 |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (esta última evaluada pero no incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0); el código Hive es MIT |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (bf16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre LiquidAI/LFM3-1.7B-Base, un transformer de 1.7B parámetros. El adaptador usa r=16, alpha=32, dropout 0.05, con 2 épocas, batch 4 × grad-accum 4, learning rate 1e-4, longitud máxima 512 y 348 pasos. El entrenamiento duró 2.5 minutos y alcanzó una pérdida de entrenamiento de 0.259. No se menciona RLHF ni DPO.

Los datos de entrenamiento consisten en 1.380 filas validadas por checker: judge 520, router 500, risk 200 y face 160. Los prompts del suite de evaluación held-out fueron excluidos del entrenamiento. Se trata de datos sintéticos y de una sola semilla por rol, lo que limita la robustez de las conclusiones. La innovación principal es la separación de roles auxiliares en un adaptador independiente para no degradar los roles principales del sistema Hive.

## Capacidades

- Clasificación judge: responde con exactamente una letra, orientado a tareas de evaluación o juicio.
- Enrutamiento router: responde con exactamente una letra, para decidir la ruta en el sistema Hive.
- Rol face: responde de forma directa y concisa, orientado a interacción conversacional.
- Clasificación risk: responde con exactamente una letra, para clasificación de riesgo.
- Generación de texto conversacional (pipeline text-generation).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible como capacidad propia; el modelo actúa como componente dentro de un controlador determinista.
- Capacidades multilingües: no disponible.
- Capacidades especiales: roles con system prompts específicos y salida restringida a una letra en judge, router y risk.

## Casos de uso

- Enrutamiento de consultas en un sistema multi-rol: el rol router decide con una sola letra a qué componente del sistema Hive derivar cada petición, con una precisión reportada de 10/10 en BF16 y Q8_0.
- Clasificación de riesgo en pipelines de moderación: el rol risk asigna una etiqueta de una letra a cada entrada, adecuado para prefiltrar contenido antes de modelos mayores.
- Evaluación automática de respuestas: el rol judge emite un juicio de una letra, útil como componente de scoring en suites de evaluación internas.
- Generación de respuestas concisas en interfaz conversacional: el rol face produce respuestas directas y breves, apropiado para asistentes de baja latencia.
- Despliegue local en estaciones de trabajo: con 1.7B parámetros y GGUF Q8_0 de 1.80 GiB, cabe en GPU de consumo y se sirve con llama-server en el puerto 8165.
- Componente auxiliar de un sistema orquestado: junto a Hive Warden 1.7B cubre doce roles de texto con una puntuación conjunta de 401/419 (0.957) según la model card.

## Benchmarks y rendimiento

Resultados de la suite held-out de roles extra (BF16 / Q8_0 frente a Q4_K_M):

| Rol | BF16 / Q8_0 | Q4_K_M |
|---|---:|---:|
| judge | 0.905 (19/21) | 0.905 |
| router | 1.000 (10/10) | 0.800 |
| face | 1.000 (2/2) | 1.000 |
| risk | 1.000 (2/2) | 1.000 |
| overall | 33/35 (0.943) | 31/35 (0.886) |

El sistema completo (Hive Warden 1.7B más este adaptador) reporta 401/419 (0.957) en doce roles de texto con el controlador determinista. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 3.22 GiB de pesos; Q8_0 aproximadamente 1.80 GiB. El adaptador LoRA en safetensors es adicional.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16; el ejemplo oficial usa -ngl 999 (todas las capas en GPU).
- Cabe en GPU de consumo: sí, con Q8_0 en GPUs de 4 GB o más; BF16 en GPUs de 6 GB o más.
- Opciones de despliegue: llama.cpp / llama-server (ejemplo oficial con --jinja --reasoning off --no-webui), y transformers con el adaptador LoRA.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento del adaptador requirió 2.5 minutos, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hive Warden Extra 1.7B | 1.7B | no disponible (ejemplo -c 8192) | Adaptador LoRA para 4 roles auxiliares | LFM 1.0 | Hugging Face |
| Hive Warden 1.7B | 1.7B | no disponible | Adaptador LoRA para 8 roles seat | LFM 1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1.7B | no disponible | Modelo base de propósito general | LFM 1.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de la misma categoría más allá del sistema Hive; la comparación con alternativas externas no está disponible.

## Limitaciones y advertencias

- Suites de evaluación muy pequeñas: judge 21, router 10, face 2, risk 2; deben tratarse como una primera señal, no como un benchmark.
- Una sola semilla y datos sintéticos: una ejecución por rol, sin validación cruzada.
- Sensibilidad a cuantización: Q4_K_M pierde dos tareas de router (0.800 frente a 1.000); BF16 y Q8_0 no pierden.
- Licencia LFM Open License v1.0: el uso comercial por entidades con ingresos anuales superiores a 10 millones de dólares no está licenciado bajo LFM 1.0; revisar antes de desplegar.
- Riesgo de alucinación: no documentado explícitamente, pero al ser un modelo de 1.7B con datos sintéticos es esperable en tareas fuera de los roles entrenados.
- Limitaciones de idioma: no se especifican idiomas soportados.
- No apto como modelo de propósito general: está especializado en cuatro roles con salida restringida; su uso fuera de esos roles no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/SkyIsNotGreen/hive-warden-extra-1.7b-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
- Hive Warden 1.7B (roles seat): https://huggingface.co/SkyIsNotGreen/hive-warden-1.7b-v1
- Repositorio Hive: https://github.com/sky-is-green/hive
