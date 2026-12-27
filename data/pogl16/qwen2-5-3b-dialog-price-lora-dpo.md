# pogl16/qwen2.5-3b-dialog-price-lora-dpo

## Resumen
`pogl16/qwen2.5-3b-dialog-price-lora-dpo` es un adaptador LoRA entrenado mediante SFT y DPO sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`. Lo desarrolla el usuario pogl16 y está orientado a una tarea muy concreta de extracción de información en ruso: obtener de forma exacta, carácter a carácter, el precio máximo ofrecido por un comprador en diálogos de anuncios clasificados de cuatro verticales (`Goods`, `Transport`, `Realty` y `Services`).

El adaptador se publica con pesos PEFT en formato safetensors y un tamaño de repositorio de aproximadamente 0,1 GB, lo que indica que no incluye los pesos completos del modelo base. La propuesta es relevante por su enfoque *data-centric*: combina instrucciones con salida JSON determinista (`{"target_price": "..."}`), generación sintética de casos difíciles con verificación en dos etapas y DPO con probabilidades de referencia exactas.

Al estar construido sobre Qwen2.5-3B-Instruct, hereda la arquitectura y las capacidades multilingües del modelo base, pero su ajuste está especializado en una única tarea de extracción en ruso, no en un asistente generalista. No se dispone de información sobre el contexto extendido efectivo, cuantizaciones o despliegue en producción más allá de la model card y los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen2.5-3B-Instruct (PEFT) |
| Parámetros totales | No disponible; el adaptador LoRA usa `r=16, alpha=32` sobre el modelo base de 3B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; depende del modelo base Qwen2.5-3B-Instruct |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Ruso (`ru`) como idioma de la tarea; el modelo base soporta múltiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT + safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA con rango 16 y alpha 32 montado sobre `Qwen/Qwen2.5-3B-Instruct`, un transformer causal de 3.000 millones de parámetros. El ajuste se realizó con pérdida de entropía cruzada *completion-only* sobre respuestas JSON deterministas con la estructura `{"target_price": "..."}`, lo que restringe la salida a un campo de precio extraído del diálogo.

El pipeline de datos incluye tres etapas documentadas. Primero, SFT con LoRA sobre datos base de entrenamiento. Segundo, generación de datos sintéticos dirigidos para el dominio `Services`, usando GigaChat-2-Max para crear casos difíciles (roles invertidos, dimensiones, fechas, precios de vendedor y contraofertas multi-turno), filtrados mediante un verificador determinista de *spans* y un juez binario independiente GigaChat-2-Pro. Tercero, DPO verificable con `beta=0.12`, usando probabilidades de referencia exactas (`pi_ref = pi_SFT`) que contrastan los *spans* correctos del comprador frente a candidatos numéricos distractores del mismo diálogo.

La validación controlada reportada por el autor muestra una mejora fuerte con SFT y una caída posterior con la etapa sintética + DPO en el macro-F1 global:

| Etapa | Val Macro-F1 | Goods | Transport | Realty | Services |
|---|---:|---:|---:|---:|---:|
| Zero-shot Qwen2.5-3B-Instruct | 0,7077 | 0,7842 | 0,8163 | 0,7576 | 0,4727 |
| + LoRA SFT (base train) | 0,8449 | 0,9445 | 0,9322 | 0,8874 | 0,6154 |
| + GigaChat Synth Services + PyTorch DPO | 0,7931 | 0,9266 | 0,9138 | 0,8322 | 0,5000 |

## Capacidades
- Extracción exacta, carácter a carácter, del precio máximo ofrecido por un comprador en diálogos de anuncios clasificados.
- Clasificación implícita en cuatro verticales: `Goods`, `Transport`, `Realty` y `Services`.
- Generación de salida JSON determinista con el campo `target_price`.
- Manejo de diálogos multi-turno con contraofertas y distractores numéricos.
- Filtrado de falsos positivos numéricos como dimensiones, fechas, precios del vendedor o roles invertidos.
- Capacidad multilingüe heredada del modelo base Qwen2.5-3B-Instruct, aunque el ajuste está orientado al ruso.
- No se documentan capacidades de tool calling, razonamiento multi-paso general, visión, audio ni modo de pensamiento explícito.

## Casos de uso
- Extracción de precios en anuncios de compraventa de bienes: el adaptador procesa el diálogo y devuelve el precio máximo ofrecido por el comprador en JSON, útil para sistemas de intermediación y matching de ofertas.
- Análisis de conversaciones de transporte y logística: permite identificar la tarifa máxima propuesta por un cliente en negociaciones de fletes o vehículos, facilitando la priorización de leads.
- Automatización de CRM inmobiliario: extrae el presupuesto máximo del comprador en diálogos de `Realty` para alimentar pipelines de scoring y asignación de agentes.
- Procesamiento de solicitudes de servicios: extrae el importe máximo que un cliente está dispuesto a pagar en conversaciones de `Services`, con control de falsos positivos frente a precios de vendedor o contraofertas.
- Auditoría y control de calidad de datos: el modelo sirve para etiquetar o verificar conjuntos de diálogos históricos antes de entrenar otros sistemas de extracción.
- Integración en pipelines de extracción de información como adaptador especializado sobre Qwen2.5-3B-Instruct, desplegable en entornos con recursos limitados gracias al tamaño del modelo base y al formato PEFT.

## Benchmarks y rendimiento
Únicamente se han publicado métricas de validación controlada de exact-match macro-F1 en la model card:

| Modelo | Val Macro-F1 | Goods | Transport | Realty | Services |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-3B-Instruct zero-shot | 0,7077 | 0,7842 | 0,8163 | 0,7576 | 0,4727 |
| Qwen2.5-3B-Instruct + LoRA SFT | 0,8449 | 0,9445 | 0,9322 | 0,8874 | 0,6154 |
| Adaptador final (SFT + synth + DPO) | 0,7931 | 0,9266 | 0,9138 | 0,8322 | 0,5000 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible. La model card también menciona una mejora en `Services` por *domain shift* de 12,9 % a 7,9 %, pero no se detallan todas las métricas asociadas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador sobre un modelo de 3B, se estima en función del modelo base y de la cuantización elegida.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base, podría ejecutarse en GPUs de consumo como RTX 4090, aunque no se documenta.
- Cabe en GPU de consumo: probablemente sí, según el modelo base y la cuantización, pero no está confirmado en la información disponible.
- Opciones de despliegue: no disponibles en la información proporcionada; el repositorio usa PEFT, por lo que requiere cargar el adaptador con la librería `peft` junto a Qwen2.5-3B-Instruct.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se han encontrado modelos comparables específicos para esta tarea de extracción de precio en diálogos en ruso en la información disponible. Como referencia directa, el propio modelo base `Qwen/Qwen2.5-3B-Instruct` obtiene un macro-F1 de 0,7077 frente al 0,7931 del adaptador final en la validación controlada. No se dispone de comparativas con otros adaptadores, modelos de extracción de información en ruso ni soluciones comerciales.

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia |
|---|---:|---|---:|---|
| Qwen2.5-3B-Instruct zero-shot | 3B | No disponible | 0,7077 macro-F1 | Apache 2.0 |
| Adaptador LoRA SFT | Base 3B + LoRA | Dependiente del base | 0,8449 macro-F1 | Apache 2.0 |
| Adaptador final SFT + synth + DPO | Base 3B + LoRA | Dependiente del base | 0,7931 macro-F1 | Apache 2.0 |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo hereda los sesgos del modelo base y de los datos sintéticos generados con GigaChat.
- Riesgo de alucinación: aunque la salida se restringe a un campo JSON de precio, el modelo puede extraer un número incorrecto o inventar un valor si el diálogo no contiene un precio claro.
- Limitación de dominio: el ajuste está orientado a cuatro verticales de anuncios clasificados y al idioma ruso; su rendimiento fuera de ese dominio o idioma no está documentado.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base y de los datos sintéticos usados en el entrenamiento.
- Caveat de producción: la etapa final con datos sintéticos y DPO reduce el macro-F1 respecto al SFT base (0,7931 frente a 0,8449) y empeora especialmente `Services` (0,5000 frente a 0,6154), por lo que debe evaluarse qué versión usar según el caso.
- Privacidad: el autor indica que solo se publican pesos del adaptador y métricas agregadas, sin diálogos originales de mercado.
- Despliegue: el repositorio contiene solo el adaptador, no los pesos completos; es necesario cargar `Qwen/Qwen2.5-3B-Instruct` y aplicar el adaptador con PEFT.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/pogl16/qwen2.5-3b-dialog-price-lora-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Introducing ChatGPT - OpenAI (resultado de búsqueda web no relacionado con el modelo): https://openai.com/index/chatgpt/
