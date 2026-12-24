# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`gsm8k-min-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de fine-tuning experimental publicado por el usuario sanggusti en Hugging Face dentro de un estudio de *preference tuning* nativo (serie `s01c_language_medium`, semilla 22). Parte del modelo base `meta-llama/Llama-3.2-3B-Instruct` y se ha ajustado mediante RFT-SFT con LoRA sobre un conjunto de datos reducido y específico: 427 filas del dataset `sanggusti/gsm8k-min-rft`, orientado al idioma min (minangkabau, un idioma de Indonesia con muy pocos recursos).

La carpeta está pensada como artefacto de investigación más que como modelo de producción: el objetivo del autor es medir cómo el ajuste de preferencias sobre datos nativos de una lengua de bajos recursos afecta al razonamiento aritmético del tipo GSM8K. El único resultado de evaluación reportado es una precisión de 0,3897 (intervalos Wilson del 95 %: [0,364; 0,416]) sobre 1.319 ejemplos de `sanggusti/gsm8k-min`, sin referencia del modelo base disponible para calcular el delta.

Su relevancia actual es metodológica: documenta de forma reproducible hiperparámetros, revisiones exactas de dataset y protocolo de decodificación (temperatura 0,0, máximo 2.048 tokens) en un caso extremo de baja cobertura de datos (0,427 de cobertura) para un idioma poco representado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Llama 3.2 (adaptador LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | No disponible (el recuento de parametros del Hub figura como no verificado; no se infiere a partir del tamano de los pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (las politicas del modelo base no se detallan en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | min (minangkabau), segun el campo `language` de la model card; el resto de idiomas del modelo base no estan documentados en la informacion disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales del artefacto: tamano del repositorio 6,5 GB, 144 descargas, 0 likes, creado el 9 de diciembre de 2026 y actualizado el 21 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `meta-llama/Llama-3.2-3B-Instruct` y se ajusta con adaptadores LoRA sobre todas las proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con rango `lora_r` de 16, `lora_alpha` de 32 y `lora_dropout` de 0,05. Se entrena durante 3 épocas con tamaño de lote de 4, tasa de aprendizaje de 2e-4, programador coseno con `warmup_ratio` de 0,03 y `scheduler_num_cycles` de 0,5, `max_grad_norm` de 1,0 y `weight_decay` de 0,0. `train_on_inputs` está activado.

Los datos de entrenamiento proceden de `sanggusti/gsm8k-min-rft` en la revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`, con 427 filas y una cobertura declarada de 0,427. El protocolo declarado es RFT-SFT sobre preferencias nativas, un esquema de ajuste de preferencias aplicado sobre respuestas seleccionadas en la lengua objetivo.

La evaluación utiliza el scorers `numeric_match_locale`, con decodificación determinista (temperatura 0,0) y 2.048 tokens como máximo. El resultado reportado para la condición nativa es una precisión de 0,3897 con intervalo de confianza Wilson del 95 % entre 0,364 y 0,416 sobre 1.319 ejemplos de `sanggusti/gsm8k-min` en la revisión `d468efb6`. No se publica la cifra del modelo base en esta evaluación.

## Capacidades

- Generación de texto conversacional en el idioma `min` (minangkabau), sobre problemas aritméticos del estilo GSM8K.
- Resolución de problemas matemáticos de primaria con verificación numérica (`numeric_match_locale` como métrica de corrección).
- Ajuste fino para seguimiento de instrucciones en un idioma de bajos recursos, con datos nativos y no traducidos.
- Soporte heredado del modelo base para conversación multi-turno y formato de chat, aunque no se documenta en la model card.
- No se documentan capacidades de vision, audio, uso de herramientas (*tool calling*) ni agentes en la información proporcionada.

## Casos de uso

- Evaluación de métodos de ajuste de preferencias en lenguas con pocos datos: reproduce la serie `s01c_language_medium` y permite comparar RFT-SFT con otras variantes siempre que se compartan datasets, revisiones y semilla.
- Investigación sobre razonamiento aritmético en lenguas de bajos recursos: usa el modelo como punto de partida para medir cuánto conocimiento numérico transfiere un modelo base grande al lenguaje `min`.
- Generación de respuestas de referencia para GSM8K-min: con temperatura 0,0 produce salidas reproducibles que sirven como línea base de un experimento.
- Construcción de un conjunto de evaluación *held-out*: la combinación de scorers `numeric_match_locale` e intervalos Wilson permite estimar la precisión con incertidumbre estadística en conjuntos pequeños.
- Estudio de cobertura de datos: la cobertura de 0,427 del dataset de entrenamiento permite analizar la relación entre proporción de datos y prestaciones finales.
- Desarrollo de tuberías de evaluación reutilizables: la configuración de decodificación (temperatura 0,0, 2.048 tokens, coincidencia numérica con normalización local) se puede reutilizar para otros checkpoints de la serie.

## Benchmarks y rendimiento

| Evaluación | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| min | nativo, contraste base | 0,3897 [0,364; 0,416] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |

Los intervalos son de confianza Wilson al 95 %. El scorer empleado es `numeric_match_locale` con temperatura 0,0 y máximo de 2.048 tokens. No hay otras cifras de benchmarks publicadas en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El repositorio pesa 6,5 GB, pero la model card no especifica cuantizaciones ni formato de pesos por componente; no se puede derivar la VRAM a partir del recuento de parámetros del Hub, que figura como no verificado.
- GPU recomendadas: no disponibles en la información proporcionada. El tamaño del repo (6,5 GB) sugiere que no se trata de un checkpoint optimizado para GPU de consumo, pero no se confirma.
- Despliegue: el repositorio es compatible con `transformers` y `text-generation-inference` según las etiquetas del Hub, y declara `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluación min (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r2` | no disponible | no disponible | 0,3897 [0,364; 0,416] | MIT | Hugging Face, 144 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B (según el nombre del modelo base, no verificado en el Hub) | no disponible | no disponible en esta ficha | licencia de Llama 3.2 | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | MIT | no disponibles en la información proporcionada |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara explícitamente como *research artifact* y remite a los informes del estudio para acotar su alcance.
- Precisión baja y con incertidumbre elevada: 0,3897 sobre GSM8K-min con intervalo Wilson de [0,364; 0,416] sobre 1.319 ejemplos. No se ofrece referencia del modelo base para interpretar el delta.
- Cobertura de datos limitada: solo 427 filas y una cobertura declarada de 0,427 del dataset `gsm8k-min-rft`. El riesgo de sobreajuste a los ejemplos evaluados no se puede descartar con los datos disponibles.
- Idiomas: la model card solo declara `min`; no se documenta rendimiento en castellano ni en otros idiomas del modelo base pese a que las etiquetas del Hub incluyan `indonesian-languages`.
- Riesgo de alucinación: elevado al usar un modelo base de 3B con un ajuste fino sobre 427 ejemplos, aunque no hay medición específica publicada.
- Licencia: MIT sobre el checkpoint, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` arrastra su propia licencia; hay que verificar el cumplimiento de ambas condiciones antes de un uso comercial.
- Ausencia de datos operativos: no hay información sobre cuantización, contexto, latencia, throughput ni sesgos.
- Etiquetas de razónamiento: la model card no menciona el *thinking mode* ni etiquetas `think`; no se ha verificado su comportamiento en este sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r2
- Dataset de entrenamiento: `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`)
- Dataset de evaluación: `sanggusti/gsm8k-min` (revisión `d468efb6`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
