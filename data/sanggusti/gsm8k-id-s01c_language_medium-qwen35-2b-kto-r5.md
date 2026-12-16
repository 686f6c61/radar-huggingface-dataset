# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de investigación sobre ajuste fino con preferencias en entornos de bajos recursos, centrado en el idioma indonesio (`id`). El modelo está pensado para razonamiento matemático de tipo GSM8K en indonesio, con evaluación de regresión en inglés.

El entrenamiento se realizó con LoRA (r=16, alpha=32, todos los módulos lineales) sobre el conjunto de datos `sanggusti/gsm8k-id-rft-pairs` (388 filas, revisión fijada). El checkpoint se publica en formato safetensors con la librería `transformers` y la arquitectura declarada `qwen3_5_text`. El repositorio ocupa 3,9 GB.

Su relevancia es limitada pero concreta: sirve como artefacto reproducible de un estudio comparativo de métodos de preference tuning (KTO) aplicados a un modelo pequeño de 2B en un idioma de bajos recursos, con métricas de evaluación documentadas y deltas frente al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer de texto, familia Qwen 3.5) |
| Parámetros totales | no disponible (el recuento del Hub no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | indonesio (`id`) como idioma de entrenamiento; evaluación de regresión en inglés |
| Licencia | MIT (según la model card; el campo de licencia del Hub figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de texto de la familia Qwen 3.5, y se ajusta mediante KTO (Kahneman-Tversky Optimization), un método de optimización por preferencias que no requiere pares emparejados de elegido/rechazado, sino etiquetas binarias de deseabilidad. El ajuste se aplica con LoRA de rango 16 y alpha 32 sobre todos los módulos lineales, incluyendo proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), MLP (`gate_proj`, `up_proj`, `down_proj`) y módulos de estado (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`), lo que sugiere una arquitectura híbrida con componentes de tipo SSM o lineal-attention.

Hiperparámetros destacados: `loss_type=kto`, `beta=0.1`, `learning_rate=5e-06`, batch efectivo 4 (batch 2 × acumulación 2), 3 épocas, `max_length=3072`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `train_on_inputs=True`. El dataset de entrenamiento es `sanggusti/gsm8k-id-rft-pairs` (388 filas, cobertura 0.388). La semilla es 55 y la configuración de serie es `s01c_language_medium`.

## Capacidades

- Generación de texto y razonamiento matemático de tipo GSM8K en indonesio.
- Resolución de problemas aritméticos de varios pasos (evaluado con el scorer `numeric_match_locale`).
- Mantenimiento de competencia en inglés tras el ajuste (regresión medida en GSM8K en inglés).
- Ajuste por preferencias orientado a investigación: el checkpoint refleja la política optimizada por KTO, no un modelo de propósito general.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación reproducible en preference tuning: el checkpoint sirve para replicar el estudio `s01c_language_medium` y comparar KTO frente a otros métodos (DPO, ORPO) sobre el mismo base y dataset, con métricas ya documentadas.
- Evaluación de razonamiento matemático en indonesio: útil para medir cómo un modelo de 2B rinde en GSM8K en un idioma de bajos recursos y cuantificar la mejora de +1,44 puntos sobre el base.
- Estudio de regresión multilingüe: permite analizar si el ajuste en indonesio degrada o mejora el rendimiento en inglés (delta observado +1,14 puntos), un caso típico de análisis de interferencia entre idiomas.
- Punto de partida para ajustes posteriores: al ser un LoRA KTO de bajo coste computacional, puede servir como base para experimentos de destilación o RLHF adicional en indonesio.
- Docencia y formación en optimización por preferencias: ejemplo concreto y trazable de hiperparámetros KTO (beta, lr, scheduler) aplicados a un modelo pequeño.
- Benchmark interno de pipelines de evaluación: el scorer `numeric_match_locale` y los intervalos Wilson al 95 % permiten validar infraestructura de evaluación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens, intervalos Wilson al 95 %.

| Eval | Condición | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0.8021 [0.780, 0.823] | 1319 | 0.7908 | +1.14 |
| id | KTO nativo | 0.6763 [0.651, 0.701] | 1319 | 0.6619 | +1.44 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repo (3,9 GB) incluye pesos y artefactos; no se infiere VRAM a partir de él.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (depende del tamaño real del base de 2B y de la cuantización, no documentada).
- Opciones de despliegue: `transformers` (librería declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + KTO LoRA) | no disponible (base 2B) | no disponible (max_length 3072 en entrenamiento) | id 0.6763, en 0.8021 | MIT (model card) | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre del base) | no disponible | id 0.6619, en 0.7908 | no disponible | Hugging Face |
| Alternativas de 2B para matemáticas en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa con modelos de terceros.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope". No está validado para producción.
- Dataset de entrenamiento pequeño: 388 filas con cobertura 0.388; el ajuste puede sobreajustar y no generalizar a otros dominios.
- Rendimiento en indonesio limitado: 0.6763 de accuracy en GSM8K-id, por debajo del 0.8021 en inglés.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de 2B tienden a fallar en razonamiento de varios pasos fuera de la distribución de entrenamiento.
- Licencia: la model card declara MIT, pero el campo de licencia del Hub figura como no disponible; conviene verificar antes de uso comercial.
- Idiomas: solo se documenta indonesio como idioma de entrenamiento y evaluación de regresión en inglés; no hay garantías para otros idiomas.
- Sin datos de cuantización, contexto efectivo ni benchmarks fuera de GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación (id): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
