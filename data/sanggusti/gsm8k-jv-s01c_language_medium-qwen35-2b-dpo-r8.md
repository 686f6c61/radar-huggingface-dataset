# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8` es un checkpoint de ajuste fino por preferencias (DPO con función de pérdida sigmoide) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de ajuste fino por preferencias nativo (`s01c_language_medium`), orientado a mejorar el rendimiento en razonamiento matemático en idioma javanés (`jv`), una lengua de bajos recursos.

El ajuste se realizó con LoRA (r=16, alpha=32, todos los módulos lineales) sobre el conjunto de datos `sanggusti/gsm8k-jv-rft-pairs` (325 filas, cobertura 0.325), con 3 épocas, learning rate 5e-6 y longitud máxima 3072 tokens. El resultado es un artefacto de investigación que reporta una mejora de +4.25 puntos de precisión en javanés (de 0.2350 a 0.2775) y de +1.59 puntos en inglés (de 0.7908 a 0.8067) sobre el modelo base, medidos con el scorer `numeric_match_locale` sobre 1319 ejemplos.

Su relevancia radica en que documenta de forma reproducible una receta de DPO para lenguas de bajos recursos sobre un modelo pequeño (2B), con métricas de regresión en inglés y en el idioma objetivo, lo que permite evaluar el compromiso entre adaptación lingüística y olvido catastrófico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el entrenamiento usó `max_length` 3072 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma objetivo de entrenamiento; inglés evaluado como regresión |
| Licencia | MIT (según la model card; el campo de licencia en la ficha de HF figura como no disponible) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 3.9 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Descargas / likes | 63 / 0 |
| Fecha de creación | 2026-12-10 |
| Última actualización | 2026-12-16 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con módulos de atención y proyecciones lineales estándar (los `target_modules` del LoRA incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, además de `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que sugiere componentes de atención lineal o híbrida en el bloque base). El ajuste se aplica mediante LoRA con rango 16, alpha 32, dropout 0.05 y todos los módulos lineales entrenables.

El método de alineación es DPO con pérdida sigmoide (`loss_types: ['sigmoid']`), beta 0.1, sobre el dataset `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a...`, 325 filas). Hiperparámetros destacados: batch size 4, acumulación de gradiente 4, learning rate 5e-6, scheduler coseno con `scheduler_num_cycles` 0.5, warmup ratio 0.03, 3 épocas, `max_grad_norm` 1.0, `max_length` 3072, truncación `keep_end`, `train_on_inputs` True y semilla 88. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las 325 filas indicadas.

## Capacidades

- Generación de texto en el dominio de razonamiento matemático (el ajuste se centra en problemas tipo GSM8K).
- Razonamiento aritmético de varios pasos, evaluado con el scorer `numeric_match_locale` (comparación numérica con normalización por locale).
- Capacidad multilingüe limitada: javanés como idioma objetivo y inglés como idioma de regresión; no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- El ajuste por preferencias busca mejorar la calidad de las respuestas en javanés sin degradar el rendimiento en inglés.

## Casos de uso

- Investigación sobre alineación en lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar DPO con LoRA sobre javanés, comparando la mejora en `jv` (+4.25 puntos) frente a la regresión en `en` (+1.59 puntos) con el mismo split de evaluación.
- Evaluación de olvido catastrófico: al incluir una métrica de regresión en inglés sobre 1319 ejemplos, permite medir cuánto se degrada el rendimiento del modelo base al adaptarlo a otro idioma.
- Generación de soluciones matemáticas en javanés: para problemas aritméticos de primaria (formato GSM8K), el modelo puede producir respuestas con el razonamiento intermedio en javanés, útil en herramientas educativas locales.
- Línea base para comparativas de métodos de preferencia: el estudio `s01c_language_medium` permite contrastar DPO sigmoide con otras variantes (IPO, KTO, etc.) sobre el mismo dataset y semilla.
- Prototipado de asistentes educativos en indonesio/javanés: con un modelo de 2B y licencia MIT, es viable desplegarlo en entornos con recursos limitados para experimentación, siempre que se valide la precisión real (27.75 % en `jv` es baja para producción).
- Reproducción de experimentos: la model card documenta pines de dataset, configuración de serie y ledger de experimentos, lo que facilita replicar el entrenamiento y auditar los resultados.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DPO | 0.8067 [0.784, 0.827] | 1319 | 0.7908 | +1.59 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DPO sigmoide nativo | 0.2775 [0.254, 0.302] | 1319 | 0.2350 | +4.25 | `sanggusti/gsm8k-jv@2b92d78b` |

Scorer `numeric_match_locale`, temperatura de decodificación 0.0, máximo 2048 tokens, intervalos de Wilson al 95 %. El delta se expresa en puntos de precisión respecto al modelo base evaluado en el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3.9 GB, pero el recuento de parámetros no está verificado y no se debe inferir de ese dato.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la librería `transformers` y pesos en `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + DPO LoRA) | No disponible (base 2B) | No disponible | 0.2775 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | No disponible | 0.2350 | No disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo base y a la propia serie del estudio.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está pensado para uso en producción sin validación adicional.
- Precisión baja en javanés: 0.2775 sobre 1319 ejemplos, insuficiente para aplicaciones críticas.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de alucinación; el dominio es matemático y el scorer solo mide coincidencia numérica.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: el entrenamiento usó `max_length` 3072; no se documenta la ventana de contexto efectiva del modelo base ni el comportamiento en idiomas distintos de `jv` y `en`.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de HF figura como no disponible; conviene verificar antes de uso comercial.
- El ajuste LoRA se aplicó con `train_on_inputs` True y truncación `keep_end`, lo que puede afectar a la consistencia en secuencias largas.
- No hay información sobre cuantizaciones publicadas ni sobre despliegue optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
