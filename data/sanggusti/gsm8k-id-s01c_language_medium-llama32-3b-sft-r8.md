# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8

## Resumen
`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino (SFT mediante LoRA) del modelo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como artefacto de investigación dentro de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 88). El modelo está especializado en razonamiento matemático en indonesio (`id`), entrenado sobre el conjunto de datos `sanggusti/gsm8k-id-rft` (807 filas, revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`).

El problema que aborda es el ajuste de modelos de 3B parámetros a tareas de razonamiento numérico en un idioma de bajos recursos como el indonesio, usando preferencias nativas y SFT. Su relevancia es acotada: se trata de un artefacto de investigación más que de un modelo listo para producción, con 160 descargas y 0 likes en el momento de la consulta.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer decoder-only), con adaptadores LoRA entrenados sobre los módulos `v_proj`, `k_proj`, `gate_proj`, `o_proj`, `down_proj`, `q_proj` y `up_proj`. El repositorio ocupa 6,5 GB y se distribuye en formato safetensors para `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptadores LoRA |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; el resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento
El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2, y aplica un ajuste fino supervisado (SFT) con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento se realizó durante 3 épocas con `batch_size=4`, `learning_rate=0.0002`, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`.

Los datos de entrenamiento provienen exclusivamente de `sanggusti/gsm8k-id-rft` (807 filas, cobertura 0.807), un conjunto derivado de GSM8K en indonesio orientado a preferencias nativas. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de la tabla de cobertura. El método se etiqueta como RFT-SFT (Rejection Fine-Tuning + SFT) dentro del estudio `s01c_language_medium`.

## Capacidades
- Generación de texto conversacional en indonesio, heredada del modelo base Instruct.
- Razonamiento matemático y resolución de problemas numéricos en indonesio (evaluado con `numeric_match_locale` sobre `gsm8k-id`).
- Ajuste específico a preferencias nativas del idioma indonesio mediante RFT-SFT.
- Capacidades del modelo base Llama 3.2 3B Instruct (tool calling, multilingüismo general) potencialmente preservadas, aunque no verificadas en la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso
- Evaluación de investigación en razonamiento matemático en indonesio: usar el checkpoint como referencia para medir el efecto de RFT-SFT frente al modelo base en `gsm8k-id` (precisión reportada de 0.6550 con intervalo de Wilson 95% [0.629, 0.680] sobre n=1319).
- Reproducción de experimentos de ajuste fino con LoRA: el checkpoint sirve como punto de partida o comparación para estudios de preferencias nativas en idiomas de bajos recursos, dado que la model card documenta hiperparámetros completos y semilla.
- Tutoría matemática en indonesio para problemas de aritmética de nivel escolar: el modelo está ajustado sobre GSM8K en indonesio, por lo que puede responder a problemas de varios pasos en ese idioma.
- Generación de datos sintéticos en indonesio: usar el modelo para producir soluciones paso a paso que alimenten pipelines de destilación o aumento de datos en ese idioma.
- Benchmarking de cuantización y despliegue: al ser un modelo de 3B, permite probar pipelines de inferencia (vLLM, llama.cpp, TGI) en hardware modesto antes de escalar a modelos mayores.
- Estudio de sesgos y calidad multilingüe: analizar cómo un ajuste específico en indonesio afecta al rendimiento en otros idiomas del modelo base.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0.6550 [0.629, 0.680] | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |

Scorer `numeric_match_locale` (primario), temperatura de decodificación 0.0, máximo 2048 tokens. Intervalos de confianza Wilson al 95%. No hay referencia del modelo base disponible (las evaluaciones de desarrollo quedan fuera de la matriz), por lo que no se puede calcular el delta frente a `meta-llama/Llama-3.2-3B-Instruct`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada (no se infiere a partir del tamaño del repo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible` en los tags del repo). Otras opciones como vLLM, llama.cpp u Ollama no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en gsm8k-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8` | No disponible (base 3B) | No disponible | 0.6550 (n=1319) | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B (según nombre) | No disponible en la información | No disponible | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (ajustes en indonesio sobre modelos de 3B) más allá del propio modelo base.

## Limitaciones y advertencias
- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope", por lo que no está pensado para producción sin validación adicional.
- Riesgo de alucinación: no se documenta evaluación de fidelidad ni de tasas de alucinación; el ajuste sobre 807 filas es pequeño y puede sobreajustar al dominio de GSM8K.
- Cobertura de datos limitada: el dataset de entrenamiento tiene 807 filas con cobertura 0.807, lo que restringe la generalización fuera de problemas matemáticos de estilo GSM8K.
- Idioma: el ajuste se realizó en indonesio (`id`); el comportamiento en castellano u otros idiomas no está verificado y puede degradarse respecto al modelo base.
- Sin referencia del modelo base: no hay delta publicado frente a `Llama-3.2-3B-Instruct`, por lo que no se puede confirmar que el ajuste mejore al base.
- Licencia MIT declarada en el repo, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License; conviene verificar la compatibilidad para uso comercial.
- Longitud de contexto, cuantizaciones y requisitos de hardware no documentados, lo que dificulta planificar el despliegue.
- Sesgos: no se documentan análisis de sesgos ni evaluaciones de seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`)
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id (revisión `4123fdb5`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
