# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

Checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el autor sanggusti dentro de un estudio de preference tuning nativo para lenguas de bajos recursos. El modelo está especializado en razonamiento matemático en indonesio (idioma `id`), entrenado sobre el dataset `sanggusti/gsm8k-id-rft-pairs` (388 filas) con el método KTO (Kahneman-Tversky Optimization) y adaptadores LoRA.

Se trata de un artefacto de investigación, no de un modelo de producción: su propósito es medir el efecto del ajuste fino por preferencias en un idioma de bajos recursos frente al modelo base. Los resultados publicados muestran una mejora de +2,27 puntos de exactitud en GSM8K en indonesio (0,6846 frente a 0,6619 del base) con una regresión mínima en inglés (-0,38 puntos), lo que sugiere que el ajuste preserva razonablemente las capacidades del modelo original.

El interés actual radica en que documenta una receta reproducible de KTO con LoRA sobre un modelo de 2B para un idioma con pocos recursos, con evaluación bilingüe y métricas con intervalos de confianza de Wilson.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, módulo `qwen3_5_text`); incluye proyecciones `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` en los módulos objetivo del LoRA, compatibles con componentes de atención lineal/híbrida |
| Parametros totales | No disponible (el recuento de parámetros del Hub no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Indonesio (`id`) como idioma objetivo de entrenamiento; el modelo base Qwen3.5-2B es multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante KTO (Kahneman-Tversky Optimization) con adaptadores LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, dropout 0,05 y módulos lineales completos (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`. El entrenamiento usó 3 épocas, batch efectivo de 4 (batch 2 por dispositivo con acumulación de 2), learning rate 5e-6 con scheduler coseno, warmup del 3 %, `beta=0,1`, `max_grad_norm=1,0`, `weight_decay=0,0` y `max_length=3072`. La semilla fue 11 y la configuración de la serie `s01c_language_medium`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 388 filas y una cobertura de 0,388. El conjunto consiste en pares de preferencia generados por RFT (rejection sampling fine-tuning) sobre GSM8K traducido al indonesio. La evaluación se realiza con el scorer `numeric_match_locale`, decodificación con temperatura 0,0 y un máximo de 2048 tokens generados.

## Capacidades

- Generación de texto y razonamiento matemático en indonesio, con especial énfasis en problemas aritméticos de tipo GSM8K.
- Razonamiento multi-paso en formato conversacional (el modelo está etiquetado como `conversational`).
- Capacidades multilingües heredadas del modelo base Qwen3.5-2B, con inglés evaluado explícitamente como control de regresión.
- Soporte de tool calling y function calling: no confirmado en la información disponible; depende del modelo base y no se menciona en la model card.
- Capacidades de agente y razonamiento multi-turno: no documentadas específicamente para este checkpoint.
- Capacidades de visión o audio: no disponibles.
- Modo de pensamiento (etiquetas think): no se menciona en la model card.

## Casos de uso

- Evaluación de investigación sobre preference tuning en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (misma serie, semilla y dataset fijados) para medir el impacto de KTO frente a otros métodos como DPO o SFT en indonesio.
- Benchmarking de razonamiento matemático en indonesio: permite ejecutar GSM8K-ID con decodificación determinista (temperatura 0,0) y comparar exactitudes con intervalos de confianza de Wilson frente al modelo base.
- Estudio de transferencia lingüística: el par de evaluaciones en inglés e indonesio permite cuantificar el olvido catastrófico o la preservación de capacidades al ajustar sobre un idioma de bajos recursos.
- Generación de soluciones paso a paso a problemas aritméticos escolares en indonesio, aprovechando los pares de preferencia generados por RFT para alinear el formato de respuesta.
- Base para experimentos de destilación o ajuste adicional: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse con otros adaptadores o servir de inicialización para estudios posteriores.
- Prototipado de asistentes educativos en indonesio con presupuesto de cómputo reducido, dado el tamaño de 2B parámetros del modelo base y la licencia MIT.
- Validación de pipelines de evaluación multilingüe: el scorer `numeric_match_locale` y los exports de evaluación documentados en la model card permiten replicar el flujo completo de medición.

## Benchmarks y rendimiento

| Eval | Condición | Exactitud | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7870 [0,764, 0,808] | 1319 | 0,7908 | -0,38 | `sanggusti/gsm8k-en@675872dd` |
| id | KTO nativo | 0,6846 [0,659, 0,709] | 1319 | 0,6619 | +2,27 | `sanggusti/gsm8k-id@4123fdb5` |

Los intervalos son de Wilson al 95 %. El scorer es `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens. La referencia base es el modelo Qwen/Qwen3.5-2B fijado y evaluado sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: la librería declarada es `transformers`; el modelo está etiquetado como `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-ID | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1 | No disponible | No disponible | 0,6846 (n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,6619 (n=1319) | No disponible | Hugging Face |
| Otros checkpoints de la serie s01c | No disponible | No disponible | No disponible | MIT (según la serie) | No disponible |

La única comparación directa publicada es frente al modelo base Qwen/Qwen3.5-2B, con una mejora de +2,27 puntos en indonesio y una pérdida de 0,38 puntos en inglés. No se han publicado comparativas frente a otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance; no está pensado para uso en producción.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento se limita a 388 filas de un único dataset (GSM8K-ID RFT), lo que restringe la diversidad de dominios y estilos.
- Riesgo de alucinación: no evaluado en la información disponible; el ajuste por preferencias sobre problemas matemáticos no garantiza fiabilidad fuera de ese dominio.
- Limitaciones de contexto e idioma: el entrenamiento usó `max_length` de 3072 tokens y el idioma objetivo es únicamente indonesio; el rendimiento en otros idiomas distintos del inglés no está medido.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; sin embargo, el modelo base Qwen/Qwen3.5-2B puede tener sus propias condiciones que deben verificarse antes de un uso comercial.
- Cobertura de datos: la cobertura del dataset de entrenamiento es de 0,388, lo que indica que solo se utilizó una fracción del conjunto disponible.
- Evaluación limitada a un único benchmark (GSM8K) en dos idiomas; no hay datos de MMLU, HumanEval ni otras tareas.
- El recuento de parámetros del Hub no está verificado; no se deben extraer conclusiones de tamaño o VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
