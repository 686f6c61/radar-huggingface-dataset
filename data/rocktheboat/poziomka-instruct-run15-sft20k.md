# RockTheBoat/poziomka-instruct-Run15-SFT20k

## Resumen

Poziomka Instruct Run15 + SFT20k es un ajuste fino por instrucciones (SFT) de un modelo de mezcla de expertos (MoE) orientado al polaco, publicado por el usuario RockTheBoat como descendiente directo de `cpral/poziomka_instruct_eksperiment_bieg15_5214`. El modelo tiene 4.119.797.632 parámetros y una arquitectura `bailing_moe` con código personalizado, por lo que requiere `trust_remote_code` para su carga. El repo ocupa 8,2 GB en safetensors y se distribuye con etiqueta experimental.

El ajuste consistió en una época adicional de SFT solo sobre turnos del asistente, usando 20.000 conversaciones en polaco con el modo de razonamiento desactivado, filtrado de calidad >= 50 y longitud <= 2048 tokens, sobre el corpus `cpral/polskie-sprawy-v8-jakosc50`. Destaca por ser un experimento de control (denominado D28) centrado en medir el efecto de un SFT adicional sin destilación intermedia y con los routers congelados.

Su relevancia es acotada: es un checkpoint de investigación sin descargas ni likes en el momento de la ficha, sin licencia declarada y con benchmarks únicamente internos (evaluaciones Łodyga en modo sin razonamiento). Resulta útil para quienes investigan SFT en modelos MoE multilingües de código abierto y para el ecosistema de modelos en polaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`bailing_moe`, transformers con `custom_code`) |
| Parametros totales | 4.119.797.632 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el SFT filtró ejemplos de hasta 2048 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 8,2 GB) |
| Modelo base | `cpral/poziomka_instruct_eksperiment_bieg15_5214` |
| Dataset de SFT | `cpral/polskie-sprawy-v8-jakosc50` |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura es `bailing_moe`: un transformer de mezcla de expertos con implementación personalizada en el Hub (`bailing_moe`, `custom_code`). La model card no detalla el número de expertos, los parámetros activos por token ni la configuración de atención, por lo que esos datos quedan como no disponibles. El checkpoint deriva de `cpral/poziomka_instruct_eksperyment_bieg15_5214` (Run15), que ya había entrenado sobre el corpus subyacente v8.

El entrenamiento de este checkpoint añade una época de SFT assistant-only sobre 20.000 conversaciones en polaco con calidad >= 50, longitud <= 2048 tokens y modo de razonamiento desactivado, sin destilación intermedia y con los routers congelados. Se usó AdamW con tamaño de lote 64, 5 pasos de warmup y tasa de aprendizaje pico de 1e-5 durante 313 actualizaciones repartidas en 8 etapas de pipeline. La pérdida de validación fue de 0.60848 sobre 71.368 tokens supervisados procedentes de 128 conversaciones. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en polaco, orientada a conversación multi-turno (instrucciones).
- Modo sin razonamiento: el SFT se realizó con "thinking off", es decir, respuestas directas sin cadena de pensamiento explícita.
- Ajuste específico al registro de conversaciones de `polskie-sprawy`, con filtro de calidad y longitud.
- Al ser un MoE con router congelado durante SFT, conserva la estructura de enrutamiento del checkpoint Run15.
- No consta soporte de tool calling, function calling, visión, audio ni comportamiento de agente.
- Multilingüe: no disponible; los metadatos declaran únicamente polaco.

## Casos de uso

- Chat conversacional en polaco: el modelo está ajustado por SFT sobre conversaciones polacas filtradas por calidad, así que es adecuado para prototipos de asistente generalista en ese idioma con respuestas directas.
- Investigación sobre SFT en MoE: el experimento documenta un protocolo reproducible (routers congelados, lote 64, LR 1e-5, 313 pasos, 8 etapas de pipeline) para estudios controlados de ajuste fino en modelos de mezcla de expertos.
- Ablación de modo de razonamiento: al entrenarse con el modo think desactivado, sirve para comparar contra checkpoints con razonamiento activado y medir coste/calidad.
- Evaluación automatizada en polaco: el autor reporta tres evaluaciones Łodyga (media 2.58), por lo que el checkpoint es un punto de referencia para construir pipelines de evaluación de calidad en polaco.
- Generación de respuestas cortas y acotadas: el filtro de longitud <= 2048 tokens favorece turnos breves y controlados, útil en entornos con presupuesto de contexto limitado.
- Base para posteriores ajustes en dominios específicos en polaco: al estar ya alineado por instrucciones, reduce el trabajo para fine-tunes verticales (soporte, documentación, resúmenes) sobre el corpus `polskie-sprawy`.

## Benchmarks y rendimiento

No hay benchmarks públicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta evaluaciones internas de tipo Likert con Łodyga en modo sin razonamiento:

| Evaluación | Puntuación Run15 + SFT20k | Puntuación Run15 (base) |
|---|---|---|
| Łodyga, ejecución 1 | 2,54 | no disponible |
| Łodyga, ejecución 2 | 2,75 | no disponible |
| Łodyga, ejecución 3 | 2,43 | no disponible |
| Media | 2,58 | 2,25 |
| Media por turno | 2,87 y 2,28 | no disponible |
| Idioma detectado | 91 % polaco | no disponible |
| Turnos vacíos | 0 | no disponible |

La propia model card advierte de que tres evaluaciones de un único checkpoint ofrecen una precisión limitada. No se han publicado resultados de benchmarks en la información disponible más allá de estas cifras.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Con 4.119.797.632 parámetros en safetensors y un repo de 8,2 GB, la inferencia en FP16/BF16 requeriría del orden de 8-9 GB de pesos más la sobrecarga de KV cache; en cuantización 4-8 bits bajaría de forma proporcional.
- GPU recomendadas: no disponible. No se indican GPU concretas en la información.
- Cabe en consumer GPU: con un tamaño de pesos de ~8 GB en 16 bits, cabría en tarjetas con 12-16 GB o más; no obstante, no hay datos oficiales para confirmarlo.
- Opciones de despliegue: no disponible. La arquitectura personalizada `bailing_moe` con `custom_code` exigiría soporte específico en vLLM/llama.cpp/Ollama/TGI, no confirmado. El entrenamiento se hizo en 8 etapas de pipeline con torch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No dispongo de datos suficientes para construir una comparativa fiable con modelos comparables. El modelo es un experimento privado/interno del ecosistema `cpral` (4.1B parámetros totales, MoE, polaco) y no hay benchmarks públicos ni parámetros activos que permitan alinear los datos con alternativas como EuroLLM, PLLuM o mT5/T5 polaco.

| Modelo | Parámetros | Contexto | Benchmarks públicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/poziomka-instruct-Run15-SFT20k | 4,12B totales (activos: no disponible) | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| `cpral/poziomka_instruct_eksperyment_bieg15_5214` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas polacas (EuroLLM, PLLuM, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible para esta comparativa |

## Limitaciones y advertencias

- Licencia no declarada: no es posible asumir permisos para uso comercial ni redistribución; hay que contactar con el autor antes de usarlo en producción.
- Código personalizado: el modelo requiere `trust_remote_code`. La model card pide expresamente revisar el código antes de habilitarlo; conviene auditar `bailing_moe` antes de ejecutarlo.
- Modelo experimental y de evaluación: ticket denominado "D28 control", con 0 descargas y 0 likes en el momento de la ficha.
- Precisión de la evaluación limitada: las cifras Łodyga provienen de tres ejecuciones de un único checkpoint, como reconoce el autor.
- Soporte de idioma: solo polaco según los metadatos; no se garantiza calidad en castellano ni en otros idiomas. El 9 % de respuestas fue detectado fuera de polaco en la evaluación.
- Sin benchmarks estándar: no hay MMLU, HumanEval ni GSM8K publicados.
- Riesgo de alucinación: no cuantificado; sin datos de evaluaciones de factualidad ni de seguridad (red teaming).
- Datos de contexto y parámetros activos desconocidos: dificulta estimar memoria y rendimiento reales en producción.
- SFT en modo sin razonamiento: las respuestas no generarán cadenas de pensamiento explícitas; si se necesita razonamiento, habría que usar otro checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-Run15-SFT20k
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Dataset de SFT: https://huggingface.co/datasets/cpral/polskie-sprawy-v8-jakosc50
- Código de entrenamiento y auditoría de datos: https://github.com/adamo1139/OPRD-Link
