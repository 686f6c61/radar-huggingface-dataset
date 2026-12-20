# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como artefacto de investigación dentro de un estudio de ajuste por preferencias nativo (identificado como `s01c_language_medium`). El modelo se ha entrenado con la técnica RFT-SFT (rejection fine-tuning seguida de supervised fine-tuning) sobre un subconjunto de 914 filas del dataset `sanggusti/gsm8k-en-rft`, con semilla 33 y lengua de entrenamiento `en`.

El propósito del checkpoint es servir como punto de comparación en un estudio controlado sobre ajuste fino de modelos pequeños en tareas de razonamiento matemático (GSM8K) y su transferencia a lenguas de bajos recursos (indonesio, javanés, minangkabau y sundanés). No es un modelo de propósito general ni un lanzamiento de producción: la propia model card lo etiqueta como "research artifact" y las evaluaciones se presentan como parte de una matriz experimental, sin referencias base completas.

Su relevancia radica en documentar de forma reproducible el efecto del ajuste fino en inglés sobre el rendimiento multilingüe de un modelo de 3B parámetros, con hiperparámetros, revisiones de dataset y condiciones de evaluación explícitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), con adaptadores LoRA fusionados sobre el modelo base |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama-3.2-3B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible (no se publican versiones cuantizadas en el repo) |
| Idiomas soportados | Inglés (idioma de entrenamiento declarado: `en`); evaluación cruzada en indonesio (`id`), javanés (`jv`), minangkabau (`min`) y sundanés (`su`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2. El ajuste se realiza con LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con `train_on_inputs=True`. El entrenamiento usa 3 épocas, `batch_size=4`, tasa de aprendizaje `2e-4` con scheduler coseno (`warmup_ratio=0.03`, `min_lr_ratio=0.0`, `scheduler_num_cycles=0.5`), `weight_decay=0.0` y `max_grad_norm=1.0`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y cobertura 0.914. La metodología declarada es RFT-SFT (rejection fine-tuning seguida de SFT) dentro de un estudio de ajuste por preferencias nativo. No se documenta el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del RFT-SFT indicado.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Razonamiento matemático de tipo GSM8K: el ajuste se orienta específicamente a problemas aritméticos de varios pasos en inglés.
- Evaluación cruzada en lenguas de bajos recursos (indonesio, javanés, minangkabau, sundanés) mediante anclaje en inglés, aunque el entrenamiento es monolingüe en inglés.
- Soporte de conversación multi-turno (etiqueta `conversational` en los tags del repo).
- Compatibilidad con `text-generation-inference` y `endpoints_compatible`, lo que permite despliegue en infraestructura de Inferencia de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Reproducción de experimentos de ajuste fino: el checkpoint sirve como referencia para replicar el estudio `s01c_language_medium` con la misma semilla (33), hiperparámetros y revisión de dataset, permitiendo comparar variantes de método (RFT-SFT frente a otras).
- Evaluación de transferencia lingüística: útil para medir cuánto retiene un modelo ajustado en inglés su capacidad aritmética cuando se le evalúa en indonesio, javanés, minangkabau o sundanés, con métrica `numeric_match_locale` y decodificación determinista (temperatura 0.0).
- Análisis de calibración y error en GSM8K: las predicciones sobre 1319 ejemplos de `sanggusti/gsm8k-en` permiten estudiar tasas de acierto con intervalos Wilson al 95 % (0.7559 [0.732, 0.778] en inglés).
- Docencia e investigación sobre LoRA: el conjunto de hiperparámetros publicados (`lora_r=16`, `all-linear`, 3 épocas) sirve como caso práctico para enseñar ajuste eficiente de modelos de 3B en una sola GPU.
- Punto de partida para ajustes posteriores: al estar bajo licencia MIT y sobre un base instruct, puede usarse como inicialización para experimentos de SFT en otras tareas o idiomas.
- Validación de pipelines de evaluación multilingüe: los exports de evaluación (`logs/<series>/<benchmark>/<lang>/<condition>/`) y las revisiones fijadas de cada dataset (`gsm8k-en@7b1298ef`, `gsm8k-id@4123fdb5`, etc.) permiten montar pruebas de regresión reproducibles.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0.0, `max_tokens=2048`, intervalos Wilson al 95 %, n=1319 por condición. No hay referencia base disponible ("No base reference available").

| Eval | Condición | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | nativa, contraste base | 0.7559 [0.732, 0.778] | 1319 | ? | ? |
| id | anclaje en inglés, contraste base | 0.6050 [0.578, 0.631] | 1319 | ? | ? |
| jv | anclaje en inglés, contraste base | 0.2183 [0.197, 0.241] | 1319 | ? | ? |
| min | anclaje en inglés, contraste base | 0.2578 [0.235, 0.282] | 1319 | ? | ? |
| su | anclaje en inglés, contraste base | 0.2403 [0.218, 0.264] | 1319 | ? | ? |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo es de 6.5 GB y el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: `transformers`, `text-generation-inference` y endpoints compatibles (según los tags del repo). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI más allá de la etiqueta `text-generation-inference`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/...-llama32-3b-sft-r3`) | No disponible | No disponible | 0.7559 (n=1319, scorer propio) | MIT | Hugging Face, 120 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B (según nombre del base) | No disponible en esta ficha | No disponible (el autor indica "No base reference available") | Llama 3.2 Community License | Hugging Face |
| Alternativas de 3B para GSM8K | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos adicionales en la información proporcionada; la model card no incluye referencias base ni comparaciones con otros checkpoints del estudio.

## Limitaciones y advertencias

- Artefacto de investigación: la model card declara explícitamente "Research artifact; see the study reports for scope". No está pensado para producción.
- Sin referencia base: las métricas de evaluación no incluyen el rendimiento del modelo base (`?` en la columna Base), por lo que no puede atribuirse la mejora al ajuste sin datos adicionales.
- Caída acusada fuera del inglés: la precisión pasa de 0.7559 en inglés a 0.6050 en indonesio, 0.2578 en minangkabau, 0.2403 en sundanés y 0.2183 en javanés, lo que evidencia una transferencia muy limitada a lenguas de bajos recursos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un ajuste sobre un modelo instruct de 3B en tareas aritméticas, cabe esperar errores de cálculo y de formato, pero no hay evaluación específica publicada.
- Limitaciones de contexto e idioma: el entrenamiento es monolingüe en inglés (`en`), aunque los tags incluyen `indonesian-languages` y `low-resource`; la longitud de contexto efectiva no se documenta.
- Restricciones de licencia: el checkpoint se publica bajo MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, cuyos términos pueden aplicar al uso derivado; conviene revisarlos antes de un uso comercial.
- Caveat de reproducibilidad: el estudio fija revisiones de dataset y semilla (33), pero no publica el número total de tokens ni la composición completa del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluación citados: `sanggusti/gsm8k-en@7b1298ef`, `sanggusti/gsm8k-id@4123fdb5`, `sanggusti/gsm8k-jv@2b92d78b`, `sanggusti/gsm8k-min@d468efb6`, `sanggusti/gsm8k-su@f1708e79` (referenciados en la model card; no se proporcionan URL directas)
- Configuración de la serie: `configs/series/s01c_language_medium.yaml` (referenciada en la model card, sin URL)
- Registro del estudio: `docs/experiments.md`, sección 3 (referenciado en la model card, sin URL)
