# TextLayerAI/qwen3.5-0.8b-banking77-intent-lora

## Resumen

El modelo `TextLayerAI/qwen3.5-0.8b-banking77-intent-lora` es un adaptador LoRA que convierte el modelo base Qwen/Qwen3.5-0.8B en un clasificador de intenciones para atención al cliente de banca minorista. Concretamente, mapea un mensaje de cliente a una de las 77 intenciones del conjunto de datos Banking77, devolviendo exactamente el nombre de la etiqueta como salida. Lo desarrolla TextLayerAI y se publica bajo licencia Apache 2.0, con un tamaño de repositorio de 0,0 GB (solo pesos del adaptador).

La relevancia de esta ficha radica en que demuestra un caso de uso muy concreto y medible: un adaptador pequeño (4,0 M de parámetros entrenables) sobre un modelo base de 0,8B que alcanza un 90,6% de accuracy y un 90,5% de macro-F1 en el test de Banking77, frente al 38,9% y 36,6% del modelo base sin adaptador. Además, el 100% de las salidas son nombres de intención válidos, lo que lo hace directamente utilizable en un pipeline de enrutamiento.

El adaptador se entrenó con mlx-tune sobre mlx-vlm y se distribuye tanto en formato PEFT (safetensors) como en formato MLX, lo que permite su uso en GPUs y en Macs con Apple Silicon. No es un modelo de propósito general, sino un componente especializado de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5 (adaptador de bajo rango) |
| Parametros totales | 4,0 M de parametros entrenables en el adaptador (modelo base Qwen3.5-0.8B aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y formato MLX (`mlx/`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a las proyecciones de atención y de atención lineal del modelo de lenguaje Qwen3.5-0.8B. El entrenamiento se realizó con mlx-tune 0.6.0 sobre mlx-vlm 0.7.6, con 9.503 mensajes de entrenamiento (Banking77 train, con un 5% reservado para validación), 2 épocas, 1.188 pasos, AdamW con learning rate 2e-4, scheduler coseno y batch efectivo de 4 x 4 acumulación. El coste fue de aproximadamente 4 horas en un Apple M5 Pro con un pico de 6 GB de memoria.

Un detalle técnico relevante es la corrección de la escala LoRA: la librería de entrenamiento dividía alpha por el rango dos veces, de modo que la escala realmente aplicada fue 0,125 en lugar de la 2,0 prevista. Los ficheros publicados usan el valor real (`lora_alpha` 2 con r 16 en la configuración PEFT, y `scale` 0.125 en `mlx/adapter_config.json`). El autor incluye un `verification.json` que confirma que el modelo original, la copia MLX y la copia PEFT dieron respuestas idénticas en 60 mensajes de test.

## Capacidades

- Clasificación de intenciones de banca minorista en 77 categorías del dataset Banking77.
- Generación de una única etiqueta de intención como salida, sin texto adicional.
- Enrutamiento de mensajes de cliente a un intent concreto para su posterior gestión.
- Inferencia con decodificación greedy y hasta 24 tokens nuevos.
- Compatibilidad con el template de chat de Qwen con `enable_thinking=False` (sin etiquetas think).
- Uso en GPUs mediante transformers + PEFT y en Apple Silicon mediante MLX.
- No soporta tool calling, agentes, visión ni audio de forma específica; es un clasificador especializado.

## Casos de uso

- Enrutamiento de tickets de soporte bancario: el adaptador clasifica el mensaje entrante en una de las 77 intenciones (por ejemplo, `card_arrival` o `wrong_exchange_rate_for_cash_withdrawal`) para dirigirlo al equipo o flujo adecuado, con un 90,6% de accuracy medido.
- Triaje automático en chat de atención al cliente: al devolver siempre un nombre de intención válido (100% en el test), permite construir un pipeline determinista que no requiere post-procesado de la salida.
- Clasificación por lotes de mensajes históricos: con 97 ms de latencia mediana por mensaje en un Apple M5 Pro, es viable procesar grandes volúmenes de conversaciones archivadas para etiquetarlas.
- Enrutamiento en centros de contacto con requisitos de baja latencia: la latencia de 97 ms y el tamaño reducido del adaptador permiten desplegarlo en infraestructura modesta.
- Prototipado rápido en Mac: la variante MLX permite levantar un servidor local con `mlx_vlm.server` y probar el clasificador sin GPU dedicada.
- Base para clasificadores de dominio específico: al ser un LoRA de rango 16 sobre un modelo de 0,8B, sirve como plantilla para adaptar el mismo esquema a otros dominios con sus propias etiquetas.
- Filtrado y priorización de consultas: combinar la intención detectada con reglas de negocio para priorizar casos como fraude o tarjetas perdidas.

## Benchmarks y rendimiento

Resultados en el test split de Banking77 (3.080 mensajes, mismo prompt para ambos):

| Medida | Este adaptador | Mismo base sin adaptador |
|---|---|---|
| Accuracy | 90,6% | 38,9% |
| Macro-F1 | 90,5% | 36,6% |
| Nombre de intención válido en la salida | 100% | 93,0% |
| Latencia mediana por mensaje (Apple M5 Pro) | 97 ms | 75 ms |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador en sí ocupa muy poco (4,0 M de parámetros), pero requiere cargar el modelo base Qwen3.5-0.8B en bf16, lo que condiciona el consumo real.
- Memoria durante el entrenamiento: 6 GB de pico en un Apple M5 Pro.
- GPU recomendadas: no disponible; el autor solo documenta ejecución en Apple Silicon (M5 Pro) y uso con transformers + PEFT en GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base (0,8B), aunque no se especifica una lista de GPUs concretas.
- Opciones de despliegue: transformers + PEFT, y `mlx_vlm.server` con `mlx-community/Qwen3.5-0.8B-bf16` y `--adapter-path ./mlx`.
- Latencia y throughput: 97 ms de latencia mediana por mensaje en Apple M5 Pro; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-0.8B + LoRA) | 4,0 M entrenables sobre base 0,8B | no disponible | 90,6% accuracy, 90,5% macro-F1 | apache-2.0 | Hugging Face |
| Qwen3.5-0.8B sin adaptador | 0,8B | no disponible | 38,9% accuracy, 36,6% macro-F1 | no disponible | Hugging Face |
| Alternativas de clasificación de intenciones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador especializado en las 77 intenciones de Banking77; no es un modelo de propósito general y no debe usarse para generación libre.
- El dominio está limitado a banca minorista en inglés (el dataset Banking77 es en inglés); no se documentan capacidades multilingües.
- Riesgo de alucinación controlado por el formato de salida, pero el 100% de validez se midió solo en el test de Banking77; en mensajes fuera de distribución puede devolver una etiqueta incorrecta o no válida.
- La escala LoRA aplicada difiere de la prevista (0,125 frente a 2,0); los ficheros publicados ya incorporan el valor real, pero conviene verificar la coherencia al reutilizar el adaptador.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento (PolyAI/banking77) están bajo CC BY 4.0, lo que exige atribución.
- No se documentan sesgos específicos ni evaluación de robustez ante mensajes adversarios.
- La latencia y el rendimiento solo se han medido en Apple M5 Pro; no hay datos de throughput en GPU.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/TextLayerAI/qwen3.5-0.8b-banking77-intent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Paper de referencia (Casanueva et al., Efficient Intent Detection with Dual Sentence Encoders, NLP4ConvAI 2020): no disponible como enlace directo en la información proporcionada
- Modelo MLX del base: mlx-community/Qwen3.5-0.8B-bf16 (referenciado en la model card)
