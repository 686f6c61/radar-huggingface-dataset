# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) obtenido a partir del modelo base `Qwen/Qwen3.5-2B` mediante LoRA. Lo publica el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativo (`s01c_language_medium`, semilla 11) centrado en razonamiento matemático en indonesio sobre el conjunto GSM8K traducido (`sanggusti/gsm8k-id`).

El modelo resuelve un problema muy concreto: mejorar la precisión aritmética en indonesio de un modelo de 2B sin degradar su rendimiento en inglés. Según la evaluación del autor, el checkpoint sube 2,27 puntos porcentuales en la partición indonesia (68,46 % frente a 66,19 % del base) y apenas pierde 0,38 puntos en inglés (78,70 % frente a 79,08 %), con 1.319 ejemplos por partición y decodificación determinista (temperatura 0,0).

Es relevante ahora porque documenta de forma reproducible un flujo de preferencias en un idioma de bajos recursos con un modelo pequeño, algo poco habitual en el ecosistema abierto. La model card declara licencia MIT y etiquetas de investigación, aunque la ficha de Hugging Face no expone licencia ni idiomas en sus metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (`qwen3_5_text`), ajustado con LoRA |
| Parámetros totales | no disponible (el recuento de parámetros de la ficha no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la model card cita `max_length` de 3072 solo como hiperparámetro de entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | indonesio (`id`) declarado en la model card; inglés evaluado como referencia de regresión |
| Licencia | MIT según la model card; no disponible en los metadatos de la ficha |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA con `lora_r` 16, `lora_alpha` 32, `lora_dropout` 0,05 y módulos lineales completos (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones específicas de la arquitectura (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`). El método de optimización es KTO con `beta` 0,1, tasa de aprendizaje 5e-6, planificador coseno con `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0 y 3 épocas. El tamaño de lote efectivo es 4 (batch 2 por dispositivo con 2 pasos de acumulación), con `max_length` de 3072 y `train_on_inputs` activado.

Los datos provienen de `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 388 filas y una cobertura declarada de 0,388. Es decir, el ajuste se hace sobre un subconjunto pequeño de pares de preferencia generados por RFT en indonesio, no sobre el conjunto completo. La evaluación usa el scorer `numeric_match_locale` con temperatura 0,0 y un máximo de 2.048 tokens generados, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento aritmético de varios pasos, evaluado específicamente sobre problemas de tipo GSM8K.
- Resolución de problemas matemáticos verbales en indonesio, con la precisión reportada de 68,46 % en la partición `gsm8k-id`.
- Mantenimiento del rendimiento en inglés como idioma de referencia (78,70 % en `gsm8k-en`).
- Ajuste por preferencias orientado a la corrección numérica, no a estilo conversacional.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso fuera del dominio matemático: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es `text-generation`.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de métodos de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible frente al base `Qwen/Qwen3.5-2B` bajo el mismo scorer y la misma partición, con delta documentado de +2,27 puntos en indonesio.
- Investigación sobre olvido catastrófico en ajuste LoRA: la pareja de métricas (indonesio e inglés) permite medir el compromiso entre mejora en el idioma objetivo y regresión en el idioma original con solo 388 filas de entrenamiento.
- Tutoría matemática en indonesio para problemas de primaria y secundaria: el modelo está ajustado para producir respuestas numéricas correctas en ese dominio y ese idioma, lo que encaja con asistentes educativos de bajo coste.
- Prototipado de pipelines de evaluación numérica: al usar `numeric_match_locale` con temperatura 0,0, el checkpoint se puede integrar en arneses de evaluación deterministas para comparar versiones de modelos pequeños.
- Generación de datos sintéticos de razonamiento en indonesio: un modelo de 2B ajustado en GSM8K-id puede emplearse para producir borradores de soluciones que luego se filtran con verificadores simbólicos.
- Despliegue en entornos con recursos limitados: al ser un modelo de 2B en safetensors y compatible con `transformers`, cabe en una única GPU de consumo para experimentos de investigación, siempre que se cuantice adecuadamente (los tipos de cuantización no están documentados).
- Reproducción de estudios de ablación: la model card referencia configuración de serie, pines de revisiones de datos, exportaciones de evaluación y un registro de experimentos, lo que facilita replicar la línea experimental.

## Benchmarks y rendimiento

| Evaluación | Condición | Precisión | n | Base | Delta | Datos |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7870 [0,764; 0,808] | 1319 | 0,7908 | -0,38 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint KTO nativo | 0,6846 [0,659; 0,709] | 1319 | 0,6619 | +2,27 | `sanggusti/gsm8k-id@4123fdb5` |

Los intervalos son de Wilson al 95 %. El scorer es `numeric_match_locale`, con temperatura 0,0 y máximo de 2.048 tokens. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo es de 3,9 GB, pero la ficha advierte explícitamente de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; el modelo base es de 2B y el pipeline es `text-generation`, pero no hay datos de pesos ni de cuantización en la ficha.
- Opciones de despliegue: `transformers` está declarado como librería. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA KTO) | no disponible (base de 2B) | no disponible | id 68,46 %; en 78,70 % | MIT (model card) | Hugging Face, 110 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre del base) | no disponible | id 66,19 %; en 79,08 % | no disponible en esta ficha | Hugging Face |
| Alternativas de 2B ajustadas para matemáticas en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es frente al modelo base, que es el propio punto de partida del ajuste. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente y remite a los informes del estudio para conocer su alcance.
- Entrenamiento con solo 388 filas (cobertura 0,388 del conjunto de pares), lo que limita la generalización más allá de GSM8K-id.
- Riesgo de alucinación en problemas matemáticos fuera de la distribución de GSM8K; no hay evaluación en otros dominios.
- Ligera regresión en inglés (-0,38 puntos), dentro del intervalo de confianza pero presente.
- La licencia MIT aparece en la model card, pero los metadatos de Hugging Face no la exponen; conviene verificar antes de uso comercial.
- Los idiomas no están declarados en los metadatos de la ficha; solo la model card indica `id`.
- No hay información sobre sesgos, contexto máximo efectivo, cuantizaciones soportadas ni requisitos de hardware.
- El recuento de parámetros no está verificado y no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
