# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r3` es un punto de control de ajuste fino (fine-tuning) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de *preference tuning* nativo en indonesio (`id`) denominado `s01c_language_medium`. El modelo aplica RFT-SFT con LoRA sobre el conjunto de datos `sanggusti/gsm8k-id-rft` (807 filas, revisión fijada `d5054faddb3ab733e15efc48a6542b4ed86cec1a`) y busca mejorar el razonamiento aritmético en indonesio, un idioma de bajos recursos.

Se trata de un artefacto de investigación, no de un modelo de producción: la propia model card lo describe como «research artifact» y remite a los informes del estudio para conocer su alcance. Su relevancia radica en que documenta de forma reproducible (semillas, hiperparámetros, revisiones de dataset y evaluaciones con intervalos de confianza) cómo el ajuste fino con LoRA sobre una base de 3B puede elevar la precisión en GSM8K en indonesio hasta un 0,6755 según el scorer `numeric_match_locale`.

No hay información disponible sobre la arquitectura interna más allá de que hereda la de Llama 3.2 3B Instruct, ni sobre el número exacto de tokens de entrenamiento del ajuste, la composición completa del dataset o los pesos idiomáticos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `meta-llama/Llama-3.2-3B-Instruct`; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado; no debe inferirse de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Llama 3.2 3B Instruct tiene 128.000 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors; no se especifican cuantizaciones publicadas) |
| Idiomas soportados | Indonesio (`id`) como idioma principal de entrenamiento; el resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se ajusta mediante RFT-SFT (rejection fine-tuning seguido de supervisión) con adaptadores LoRA. Los hiperparámetros documentados en la model card son: `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`, módulos objetivo `v_proj`, `k_proj`, `q_proj`, `o_proj`, `down_proj`, `up_proj` y `gate_proj` (todos los módulos lineales), `batch_size = 4`, `learning_rate = 0.0002`, `n_epochs = 3`, planificador coseno con `scheduler_num_cycles = 0.5`, `warmup_ratio = 0.03`, `weight_decay = 0.0`, `max_grad_norm = 1.0`, `min_lr_ratio = 0.0` y `train_on_inputs = True`.

El conjunto de entrenamiento es `sanggusti/gsm8k-id-rft`, con 807 filas y cobertura 0,807 sobre la revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`. No se ha publicado información sobre el número total de tokens procesados, la composición lingüística detallada del dataset ni si se aplicaron fases adicionales de RLHF o DPO más allá del RFT-SFT descrito.

## Capacidades

- Generación de texto conversacional en indonesio (`id`), heredada del ajuste fino de Llama 3.2 3B Instruct.
- Razonamiento aritmético y resolución de problemas de matemáticas elementales (GSM8K) en indonesio, con una precisión documentada de 0,6755 en evaluación.
- Soporte de etiquetas de chat conversacional (formato Instruct de Llama 3.2).
- Capacidades multilingües: no disponible más allá del indonesio documentado.
- Tool calling / function calling: no disponible (no se documenta en la model card).
- Agentes y razonamiento multi-paso: no disponible como capacidad explícita; el RFT implica cierta capacidad de razonamiento en cadena, pero no se detalla.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- **Evaluación de técnicas de ajuste en idiomas de bajos recursos**: el modelo sirve como referencia reproducible (semilla 33, hiperparámetros fijados) para comparar RFT-SFT frente a otras técnicas de preferencia en indonesio.
- **Resolución de problemas de aritmética de primaria en indonesio**: adecuado para prototipos educativos que precisen generar soluciones paso a paso a problemas tipo GSM8K en indonesio, con una precisión del 67,55 % en el conjunto evaluado.
- **Tutoría matemática en indonesio (prototipo)**: puede utilizarse en cuadernos de investigación o demos de apoyo educativo en escuelas indonesias, siempre que se trate como artefacto experimental y no como producto final.
- **Investigación sobre sesgos en razonamiento multilingüe**: útil para estudiar cómo el ajuste en un idioma de bajos recursos afecta al rendimiento matemático comparado con el modelo base en inglés.
- **Banco de pruebas para cuantización y despliegue**: al ser un modelo de 3B con adaptadores LoRA, resulta manejable para experimentar con vLLM, TGI o llama.cpp y medir latencia/throughput en escenarios de inferencia en indonesio.
- **Generación de conjuntos sintéticos de problemas matemáticos en indonesio**: el modelo puede usarse para producir problemas adicionales que alimenten nuevos ciclos de ajuste (RFT iterativo) en el estudio del autor.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Dataset de evaluación |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6755 [0,650, 0,700] | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |

El scorer empleado es `numeric_match_locale`, con decodificación a temperatura 0,0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. No se ha publicado referencia del modelo base ni resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM para inferencia**: no disponible de forma verificada; el tamaño del repo es de 6,5 GB, por lo que, como orientación, la inferencia en la familia de 3B suele requerir entre 6 y 8 GB en FP16/BF16, pero no debe tomarse como dato confirmado de esta ficha.
- **GPU recomendadas**: no disponible en la model card. Por tamaño de la base, el modelo es manejable en GPUs de consumo como RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX A6000 (48 GB), así como en A100/H100 para producción; esta recomendación es una inferencia razonable del tamaño del modelo base, no un dato documentado.
- **GPU de consumo**: probablemente sí —cualquier GPU con más de 8 GB de VRAM podría ejecutar el modelo en cuantización de 4 o 8 bits—, pero no se han publicado resultados concretos.
- **Despliegue**: el repositorio declara compatibilidad con `text-generation-inference` (`endpoints_compatible`) y `transformers`; también debería funcionar en vLLM y llama.cpp si se exporta a GGUF, aunque no se documenta explícitamente.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiota | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r3` | No disponible | No disponible | indonesio | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B (dato del nombre) | 128k (no confirmado aquí) | multilingüe | Llama 3.2 Community License | Hugging Face |
| Otros modelos de ajuste en indonesio | no disponible | no disponible | indonesio | no disponible | no disponible |

No se dispone de una comparación cuantitativa con otros ajustes de GSM8K en indonesio; la model card no proporciona línea base ni referencias externas.

## Limitaciones y advertencias

- **Artefacto de investigación**: la propia model card indica que se trata de un «research artifact» y remite a los informes del estudio para conocer el alcance; no debe usarse en producción sin validación adicional.
- **Sin referencia base**: la evaluación solo reporta una condición (`native, contrast base`) y deja el modelo base con signo `?`; no se puede cuantificar la ganancia real frente al original.
- **Sesgos**: no documentados. Al entrenarse en un dataset específico de GSM8K en indonesio, puede heredar sesgos culturales, de estilo de respuesta y de formato numérico del corpus.
- **Riesgo de alucinación**: el modelo no dispone de datos concretos que lo mitiguen; en problemas matemáticos, la precisión del 67,55 % implica una tasa de error del 32,45 % que obliga a validación externa en aplicaciones reales.
- **Idiomas**: solo indonesio documentado; el comportamiento en castellano, inglés u otros idiomas no está verificado. En un blog de desarrolladores en castellano, advertir que el uso fuera de indonesio puede degradarse.
- **Licencia**: MIT en este checkpoint, pero el uso del modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, que añade restricciones de uso comercial adicionales que deben comprobarse antes de desplegar.
- **Contexto**: no disponible; si el uso requiere contexto largo, debe comprobarse experimentalmente contra los 128k declarados para la base.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Repositorio de la serie (referenciado en la model card): `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` (sección 3) — no se ha publicado URL directa en la información disponible.
