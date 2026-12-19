# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint de ajuste fino (LoRA) sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 77). El objetivo declarado es mejorar el razonamiento aritmético en indonesio (`id`) evaluado sobre GSM8K traducido al indonesio, un escenario de bajos recursos.

El modelo se entrena con la técnica RFT-SFT (rejection sampling fine-tuning con LoRA) sobre el dataset `sanggusti/gsm8k-id-rft`, con 807 filas y 3 épocas. Es un artefacto de investigación, no un modelo de producción: la propia model card lo etiqueta como "research artifact" y no publica comparativa frente al modelo base.

Su relevancia es acotada pero clara: documenta de forma reproducible (hiperparámetros, revisión del dataset, intervalos Wilson) cómo un ajuste LoRA ligero sobre un modelo de 3B afecta al rendimiento en matemáticas en un idioma de bajos recursos, con una precisión reportada de 0,6535 sobre 1319 ejemplos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con adaptador LoRA fusionado o aplicado sobre el modelo base |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; el modelo base es multilingüe pero la ficha no lo confirma |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Dataset de entrenamiento | sanggusti/gsm8k-id-rft (revisión d5054faddb3ab733e15efc48a6542b4ed86cec1a, 807 filas) |
| Metodo | RFT-SFT con LoRA (r=16, alpha=32, dropout=0.05, all-linear) |
| Tamano del repo | 6,5 GB |
| Descargas / likes | 147 descargas, 0 likes |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2. Sobre él se aplica un ajuste LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (todos los lineales). El entrenamiento usa 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, `max_grad_norm` 1,0 y `weight_decay` 0,0, con `train_on_inputs=True`.

La técnica declarada es RFT-SFT (rejection sampling fine-tuning seguido de supervised fine-tuning), aplicada sobre el dataset `sanggusti/gsm8k-id-rft` con 807 filas y cobertura 0,807. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset, ni si hubo fases adicionales de RLHF o DPO más allá del etiquetado "preference-tuning" del estudio. Tampoco se describen innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en indonesio, heredada del ajuste sobre Llama-3.2-3B-Instruct.
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K en indonesio, que es el objetivo explícito del ajuste.
- Evaluación con `numeric_match_locale` a temperatura 0,0 y máximo 2048 tokens, lo que sugiere salidas numéricas verificables.
- Soporte de tool calling / function calling: no documentado en la información disponible (el modelo base lo soporta, pero la ficha no lo confirma tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: el entrenamiento se declara en `id`; el resto de idiomas no está verificado tras el ajuste.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de investigación sobre matemáticas en indonesio: usar el checkpoint como punto de comparación reproducible en estudios de RFT-SFT en idiomas de bajos recursos, gracias a los hiperparámetros y revisiones de dataset documentados.
- Generación de explicaciones paso a paso de problemas aritméticos escolares en indonesio: el ajuste sobre GSM8K-id lo hace adecuado para prototipos de tutores matemáticos en ese idioma.
- Análisis de sensibilidad a hiperparámetros LoRA: el estudio publica configuración (`s01c_language_medium`, semilla 77) que permite replicar y variar rango, alpha y épocas.
- Benchmarking de cuantización: al ser un modelo de 3B, sirve para medir la degradación de precisión al cuantizar en entornos con recursos limitados, aunque la ficha no publica cuantizaciones propias.
- Filtrado o validación de datasets matemáticos en indonesio: usar el modelo para puntuar respuestas candidatas en pipelines de RFT antes de entrenar modelos mayores.
- Prototipado de asistentes conversacionales en indonesio con presupuesto de cómputo reducido, aceptando que es un artefacto de investigación y no un modelo validado para producción.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6535 [0,627; 0,679] (Wilson 95%) | 1319 | ? | ? | sanggusti/gsm8k-id@4123fdb5 |

Scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens. La model card indica explícitamente que no hay referencia del modelo base disponible ("No base reference available"), por lo que no se puede calcular la mejora frente a `Llama-3.2-3B-Instruct` sin ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es de 6,5 GB, pero la ficha advierte que no se infiera tamaño de pesos ni VRAM a partir del recuento de parámetros no verificado.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base es de 3B, pero no se publican requisitos.
- Opciones de despliegue: `transformers` (librería declarada) y `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (sanggusti, Llama-3.2-3B-Instruct + LoRA RFT-SFT) | No disponible (base 3B) | No disponible | 0,6535 en GSM8K-id (n=1319) | MIT | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B (según nombre del modelo base) | No disponible en la ficha | No disponible en la ficha | Llama 3.2 Community License | Hugging Face |
| Alternativas de 3B para matemáticas en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente ("Research artifact; see the study reports for scope") y no está validado para producción.
- Sin referencia del modelo base: no se puede cuantificar si el ajuste mejora o empeora respecto a `Llama-3.2-3B-Instruct` en GSM8K-id.
- Cobertura de datos limitada: 807 filas con cobertura 0,807 sobre el dataset de entrenamiento, lo que restringe la generalización.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado; el scorer `numeric_match_locale` solo mide coincidencia numérica, no la corrección del razonamiento intermedio.
- Limitaciones de idioma: el entrenamiento se declara solo en `id`; el comportamiento en otros idiomas no está verificado.
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia (Llama 3.2 Community License) cuyos términos pueden aplicar al uso derivado; conviene revisarlos antes de uso comercial.
- Sin cuantizaciones publicadas ni requisitos de hardware documentados, lo que dificulta el despliegue en entornos con recursos limitados.
- Sin datos de latencia, throughput ni evaluación de tool calling tras el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r7
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
