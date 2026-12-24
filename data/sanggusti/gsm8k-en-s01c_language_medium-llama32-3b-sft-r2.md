# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de ajuste fino supervisado dentro de un estudio de ajuste por preferencias nativas (denominado `s01c_language_medium`), desarrollado por el usuario sanggusti. Tomando como base el modelo `meta-llama/Llama-3.2-3B-Instruct`, se ha entrenado con LoRA mediante una metodología RFT-SFT sobre el conjunto de datos `sanggusti/gsm8k-en-rft` (2.466 filas, revisión `5c8d0bac`).

El modelo persigue un objetivo de investigación concreto: medir si un ajuste fino con datos de razonamiento aritmético en inglés (GSM8K) transfiere capacidad a idiomas de bajos recursos, en particular varias lenguas de Indonesia (javanesa, minangkabau, sundanés). Es relevante ahora porque cuantifica empíricamente el grado de generalización cruzada en un modelo de tamaño medio (una arquitectura Llama 3.2 de 3.000 millones de parámetros) con un presupuesto de adaptación mínimo (LoRA, 3 épocas).

Se trata de un artefacto de investigación, no de un modelo de producción; su rendimiento en inglés es sólido (74,45 % en GSM8K-en) mientras que la transferencia a los idiomas de bajos recursos cae a valores entre el 23 % y el 58 %, lo que ilustra la dificultad de la transferencia de razonamiento aritmético a lenguas con escasos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.2 (adaptado con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | No verificado en la informacion proporcionada; segun el modelo base, aproximadamente 3 B (no confirmado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; hereda la del modelo base (no confirmado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`); se evalua ademas en javanes (`jv`), minangkabau (`min`), sunda (`su`) e indonesio (`id`) |
| Licencia | MIT (según metadatos del repositorio; el modelo base tiene su propia licencia comunitaria) |
| Formato de pesos | Safetensors (transformers) |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 6.5 GB |
| Datos de entrenamiento | `sanggusti/gsm8k-en-rft` revision `5c8d0bac`, 2.466 filas |
| Metodo de ajuste | RFT-SFT (LoRA, r=16, alpha=32, dropout=0,05, modulos lineales completos) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a `meta-llama/Llama-3.2-3B-Instruct`, un transformer causal denso de la familia Llama 3.2, ajustado mediante LoRA de rango 16, `lora_alpha` 32 y dropout 0,05 sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El tipo de modelo en `transformers` es `llama`, con tokenizer y decoder de la familia Llama 3.2.

El entrenamiento se realizo con SFT sobre 2.466 filas del dataset `sanggusti/gsm8k-en-rft` (revision `5c8d0bac`), es decir, respuestas generadas/verificadas en formato de razonamiento en inglés. Hiperparametros: 3 épocas, batch_size 4, learning_rate 2e-4, scheduler coseno con `num_cycles` 0,5, warmup_ratio 0,03, `max_grad_norm` 1,0, weight_decay 0,0, `train_on_inputs=True`, seed 22. No se menciona RLHF o DPO en la proporcion a pesar de la etiqueta `preference-tuning`; el nombre del checkpoint indica RFT-SFT (Rejection Fine-Tuning / SFT). Tampoco se describe innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Generacion de texto en ingles con estereotipo de chat instructivo (heredado del modelo base Instruct).
- Razonamiento aritmetico de varios pasos sobre problemas de tipo GSM8K, con una exactitud numerica del 74,45 % en la evaluacion inglesa.
- Razonamiento en formato cadena de pensamiento (las respuestas de entrenamiento provienen de un dataset RFT).
- Evaluada de forma secundaria en javanes, minangkabau, sunda e indonesio, con caida de rendimiento.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso fuera del dominio aritmetico.
- No se declara capacidad multimodal (vision, audio) en la informacion disponible.
- No se declara modo de pensamiento ni etiquetas think en la model card.

## Casos de uso

- Evaluación de investigación de transferencia cross-lingual en razonamiento aritmetico: comparar las puntuaciones en `en`, `id`, `jv`, `min` y `su` sobre los datasets `gsm8k-*` para cuantificar la fuga o degradación del razonamiento al cambiar de idioma.
- Banchmark de metodologías LoRA en modelos de 3 B: usar el checkpoint como punto de control de una serie de experimentos reproducible (seed 22, r=16, alpha=32) para comparar variantes de rango, dataset y número de épocas.
- Prototipado de tutores matemáticos en inglés: el modelo resuelve problemas de aritmética de primaria (GSM8K) con aproximadamente tres de cada cuatro aciertos, suficiente para demostrar interfaces de explicación paso a paso en un entorno interno.
- Generación sintética de soluciones en inglés para ampliar datasets de entrenamiento: usando muestreo con temperatura 0 y filtrado por `numeric_match_locale`, se pueden generar y verificar cadenas de razonamiento adicionales para fine-tuning posterior.
- Experimentos de adaptación a lenguas de bajos recursos: servir de línea base en inglés frente a las variantes en indonesio/javanés/minangkabau/sunda para medir el efecto de la transferencia cuando se dispone de muy pocos datos.
- Integración en pipelines de investigación con `transformers` y `text-generation-inference` (el repo declara compatibilidad con endpoints): generar respuestas largas (hasta 2048 tokens) para analizar errores de razonamiento en un entorno controlado.

## Benchmarks y rendimiento

Evaluación declarada con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo 2.048 tokens. Intervalos de confianza Wilson al 95 %. La columna "Base" figura como "?" en la model card (no hay referencia del modelo base en la matriz experimental).

| Evaluación | Condición | Exactitud | n | Base | Delta | Dataset de evaluación |
|---|---|---|---|---|---|---|
| en | native, contrast base | 0,7445 [0,720–0,767] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@675872dd` |
| id | English anchor, contrast base | 0,5770 [0,550–0,603] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-id@4123fdb5` |
| jv | English anchor, contrast base | 0,2343 [0,212–0,258] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-jv@2b92d78b` |
| min | English anchor, contrast base | 0,2563 [0,233–0,280] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |
| su | English anchor, contrast base | 0,2608 [0,238–0,285] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado en la información disponible resultados comparativos con modelos de terceros.

## Requisitos de hardware

- El tamaño del repositorio es de 6,5 GB (incluye pesos del adaptador/checkpoint y artefactos); no se confirma el tamaño exacto de los pesos por no estar verificados los parámetros.
- Para servir el modelo base de 3 B en `float16`/`bfloat16` se suele requerir entre 6 y 8 GB de VRAM; no está confirmado por la documentación proporcionada.
- En GPU de consumo como una RTX 4090 (24 GB) el modelo debería caber holgadamente según el tamaño del modelo base; una RTX 3060 de 12 GB podría ser suficiente en cuantizaciones de 8 bits o 4 bits, aunque no se proporcionan datos de cuantización.
- En GPU de datacenter (A100 40/80 GB, H100 80 GB) el modelo se sirve sin problemas y permite mayor throughput con implementaciones como vLLM o TGI, si bien no se reportan latencias ni throughput medidos.
- Opciones de despliegue: `transformers` (declarado en el repo), `text-generation-inference` (el repo declara compatibilidad con endpoints), y opciones estándar como vLLM o llama.cpp/Ollama si se generan pesas GGUF a partir del checkpoint (no se confirma disponibilidad de GGUF en el repo).
- No se dispone de datos de latencia ni de throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`llama32-3b-sft-r2`) | ~3 B (no confirmado) + LoRA r=16 | No disponible (hereda base) | 0,7445 (`numeric_match_locale`) | MIT (según tags del repo) | Hugging Face, 108 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3 B (según nombre) | Según modelo base (no confirmado) | No disponible | Llama 3.2 Community License | Hugging Face |
| Alternativas de 3 B o inferiores para GSM8K en inglés | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de modelos comparables en la información proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No se recomienda su uso directo en producción sin evaluación adicional.
- Transferencia débil a lenguas de bajos recursos: la precisión cae a 0,5770 (indonesio), 0,2608 (sunda), 0,2563 (minangkabau) y 0,2343 (javanés) frente al 0,7445 en inglés; úsese solo en condiciones "English anchor" según la evaluación provista.
- Riesgo de alucinación aritmética: con un 74 % de exactitud incluso en inglés, uno de cada cuatro problemas puede contener errores de cálculo o razonamiento.
- Idiomas declarados oficialmente: solo `en`; el resto de idiomas figuran únicamente como condiciones de evaluación.
- Licencia: el repo figura con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License y a su política de uso aceptable; verificar compatibilidad antes de redistribuir o usar comercialmente.
- Contexto máximo no documentado: no se confirma el tamaño de la ventana de contexto; los experimentos han usado hasta 2.048 tokens de generación.
- Se ajusta con `train_on_inputs=True`, lo que puede afectar a la distribucion de las respuestas; no hay datos de evaluación específicos más allá del conjunto de validación de GSM8K.
- Sin datos de sesgo ni de toxicidad en la información disponible.
- Popularidad baja (108 descargas, 0 likes) y sin verificación independiente de calidad; el uso en pipelines críticos debe validarse con pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `675872dd`)
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id (revisión `4123fdb5`)
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revisión `2b92d78b`)
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min (revisión `d468efb6`)
- Dataset de evaluación en sunda: https://huggingface.co/datasets/sanggusti/gsm8k-su (revisión `f1708e79`)
