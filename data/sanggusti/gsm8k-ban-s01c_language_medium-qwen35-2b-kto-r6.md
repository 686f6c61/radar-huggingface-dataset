# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

`sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r6` es un checkpoint de ajuste fino por preferencias (KTO, *Kahneman-Tversky Optimization*) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de *native preference tuning* centrado en idiomas de bajos recursos, en este caso el balinés (`ban`), una lengua de la familia indonesia hablada en Bali con escaso soporte en modelos comerciales.

El adaptador se ha entrenado con LoRA sobre un conjunto de 364 pares de preferencia del dataset `sanggusti/gsm8k-ban-rft-pairs`, con el objetivo de mejorar la precisión aritmética en balinés sin degradar en exceso el rendimiento en inglés. Se trata de un artefacto de investigación, no de un modelo listo para producción: el propio autor lo etiqueta como `research` y remite a los informes del estudio para delimitar su alcance.

Su relevancia actual es metodológica: muestra cómo aplicar KTO con LoRA a un modelo de 2B para transferir capacidades de razonamiento matemático a un idioma con muy pocos datos, midiendo explícitamente el compromiso entre la mejora en el idioma objetivo y la regresión en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer decoder-only, familia `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parámetros totales | 2B en el modelo base (el adaptador LoRA se suma; el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó `max_length` 3072) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | balinés (`ban`) como idioma objetivo; inglés evaluado como referencia de regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de 2.000 millones de parámetros. Sobre él se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones internas `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`). El ajuste emplea KTO con beta 0,1, learning rate 5e-6, scheduler coseno con `warmup_ratio` 0,03, 3 épocas, batch efectivo de 4 (batch por dispositivo 2 × acumulación 2), `max_length` 3072 y `train_on_inputs` activado.

Los datos de entrenamiento son 364 pares de preferencia del dataset `sanggusti/gsm8k-ban-rft-pairs` (revisión `c8727510c990e33585e938b9f9c8461d2ec12a66`), con cobertura 0,364. El conjunto deriva de GSM8K traducido al balinés y filtrado mediante *rejection fine-tuning* para construir pares de respuesta preferida/rechazada. La innovación destacable no es arquitectónica sino de procedimiento: el uso de KTO (que no requiere pares emparejados estrictos) permite aprovechar datos de preferencia escasos en un idioma de bajos recursos, y el estudio mide explícitamente el coste en inglés de esa transferencia.

## Capacidades

- Generación de texto conversacional en balinés e inglés.
- Razonamiento aritmético de varios pasos orientado a problemas tipo GSM8K.
- Ajuste por preferencias que favorece respuestas correctas frente a incorrectas en el dominio matemático.
- Capacidad multilingüe limitada al par balinés-inglés evaluado; el resto de idiomas del base no se ha medido.
- No se documenta soporte de *tool calling*, *function calling*, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Formato conversacional (`conversational` en los tags), compatible con endpoints de inferencia de Hugging Face.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: sirve como punto de comparación reproducible (semilla 66, hiperparámetros fijados) frente a otros métodos como DPO o SFT en el mismo estudio.
- Evaluación de regresión multilingüe: permite medir cuánto inglés se pierde al especializar un modelo de 2B en balinés, con datos de evaluación públicos (`sanggusti/gsm8k-ban` y `sanggusti/gsm8k-en`).
- Enseñanza de matemáticas en balinés: el modelo puede resolver problemas aritméticos escolares en ese idioma, con una precisión del 23,35 % en el conjunto de evaluación, adecuada para experimentación pero no para uso educativo sin supervisión.
- Base para *distillation* o generación de datos sintéticos en balinés: las respuestas del checkpoint pueden filtrarse para ampliar corpus de razonamiento en la lengua.
- Prototipado de asistentes locales en balinés sobre hardware modesto: al derivar de un modelo de 2B, es desplegable en GPU de consumo con cuantización, aunque la cuantización no está publicada.
- Estudio de transferencia cross-lingual: analizar qué módulos LoRA (`in_proj_*`, `gate_proj`, etc.) concentran el cambio de comportamiento entre idiomas.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens e intervalos de confianza de Wilson al 95 %.

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| ban | Checkpoint KTO nativo | 0,2335 [0,211; 0,257] | 1319 | 0,1827 | +5,08 |
| en | Regresión en inglés, checkpoint KTO | 0,7718 [0,748; 0,794] | 1319 | 0,7908 | −1,90 |

El checkpoint mejora 5,08 puntos porcentuales en balinés respecto al base y pierde 1,90 puntos en inglés. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parámetros del repo no se ha comprobado y el tamaño del repo (3,9 GB) incluye pesos del base y del adaptador, por lo que no debe usarse como proxy directo.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base (2B), cabría esperar ejecución en GPU de consumo con cuantización, pero no se documenta.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA KTO) | 2B base + adaptador | no disponible | ban 23,35 %; en 77,18 % | MIT | Hugging Face, 25 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | ban 18,27 %; en 79,08 % | no disponible en la información | Hugging Face |
| Alternativas de 2B para idiomas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que se consulten los informes del estudio para conocer el alcance; no está validado para producción.
- Precisión absoluta baja en el idioma objetivo (23,35 %), lo que implica una tasa de error superior al 75 % en problemas GSM8K en balinés.
- Regresión medible en inglés (−1,90 puntos), que puede agravarse en dominios distintos al aritmético.
- Riesgo de alucinación en razonamiento matemático: al ser un modelo de 2B ajustado con pocos datos (364 pares), puede producir cadenas de razonamiento plausibles pero incorrectas.
- Sesgos conocidos: no documentados; el dataset de preferencias procede de una única fuente traducida, lo que puede introducir sesgos de traducción y de dominio.
- Cobertura lingüística restringida: solo se evalúan balinés e inglés; el comportamiento en otros idiomas del base no está medido.
- Licencia MIT: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener su propia licencia que condicione la redistribución; no se detalla en la información disponible.
- Hiperparámetros y semilla fijados para un estudio concreto (semilla 66); no se garantiza reproducibilidad fuera de ese entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluación en balinés: https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
