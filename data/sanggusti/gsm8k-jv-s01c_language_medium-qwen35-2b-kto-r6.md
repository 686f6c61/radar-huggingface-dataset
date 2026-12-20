# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r6` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio denominado "native-preference-tuning" (configuración de serie `s01c_language_medium`) cuyo objetivo es mejorar el rendimiento en razonamiento matemático en jv (javanés), un idioma de bajos recursos, sin degradar el rendimiento en inglés.

El ajuste se realiza mediante LoRA (r=16, alpha=32, todos los módulos lineales) sobre un conjunto de datos de 325 filas de `sanggusti/gsm8k-jv-rft-pairs`, derivado de GSM8K traducido a javanés. El checkpoint se entrena con semilla 66, 3 épocas y una longitud máxima de 3072 tokens.

Su relevancia radica en que documenta de forma reproducible el efecto de la optimización de preferencias nativa en un idioma de bajos recursos: mejora la precisión en javanés en +4,70 puntos porcentuales respecto al modelo base (de 0,2350 a 0,2820) manteniendo la precisión en inglés prácticamente intacta (+0,68 puntos). Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-2B; recuento de parámetros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | Javanés (jv) como idioma objetivo; inglés (en) evaluado como regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA del base `Qwen/Qwen3.5-2B`, una arquitectura transformer de la familia Qwen3.5 con soporte de módulos de proyección lineal adicionales (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`), lo que sugiere componentes de atención o mezcladores lineales en la arquitectura base. El adaptador LoRA se aplica sobre todos los módulos lineales (`all-linear`) con rango 16, alpha 32 y dropout 0,05.

El entrenamiento usa KTO (Kahneman-Tversky Optimization) con beta 0,1, learning rate 5e-6, scheduler coseno con 0,5 ciclos, warmup del 3 %, weight decay 0,0, batch efectivo de 4 (per-device 2 × grad accumulation 2), 3 épocas y `max_length` 3072. El conjunto de datos tiene 325 filas de `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con cobertura 0,325. Se activa `train_on_inputs=True`. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset más allá de esas 325 filas.

## Capacidades

- Generación de texto conversacional en javanés e inglés (pipeline `text-generation`).
- Razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos) en javanés e inglés.
- Ajuste por preferencias orientado a mejorar la corrección numérica en un idioma de bajos recursos.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la biblioteca `transformers`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües: limitadas a jv y en según la evaluación; no se documentan otros idiomas.

## Casos de uso

- Investigación en optimización de preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 66, hiperparámetros documentados) para medir el efecto de KTO frente a otros métodos en javanés.
- Evaluación de regresión multilingüe: permite comprobar que el ajuste en javanés no degrada el rendimiento en inglés (0,7976 frente a 0,7908 del base en GSM8K en inglés).
- Generación de soluciones paso a paso a problemas aritméticos en javanés: el modelo produce cadenas de razonamiento numérico evaluables con `numeric_match_locale` a temperatura 0,0.
- Fine-tuning posterior o destilación: al ser un adaptador LoRA sobre Qwen3.5-2B, puede reutilizarse como inicialización para experimentos adicionales en la misma serie `s01c_language_medium`.
- Benchmarking de pipelines de evaluación: el checkpoint y sus datos de evaluación (`sanggusti/gsm8k-jv@2b92d78b`, `sanggusti/gsm8k-en@7b1298ef`) permiten reproducir la comparativa base vs. ajustado.
- Docencia y análisis de métodos de alineación: ilustra el uso de KTO con `loss_type=kto`, beta 0,1 y LoRA all-linear en un caso real con métricas publicadas.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens e intervalos de confianza Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7976 [0,775; 0,818] | 1319 | 0,7908 | +0,68 |
| jv | Checkpoint KTO nativo | 0,2820 [0,258; 0,307] | 1319 | 0,2350 | +4,70 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica `transformers` y el tag `endpoints_compatible`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r6 | Base Qwen3.5-2B + LoRA (no verificado) | No disponible (max_length 3072 en entrenamiento) | 0,2820 (n=1319) | MIT | Hugging Face (110 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del base) | No disponible | 0,2350 (n=1319) | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (ajuste por preferencias en javanés sobre modelos de ~2B) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope".
- Precisión absoluta baja en javanés (0,2820), aunque superior al base (0,2350); no es adecuado para uso en producción sin validación adicional.
- Riesgo de alucinación: no evaluado explícitamente en la información disponible.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: solo se evalúan jv y en; el conjunto de entrenamiento es pequeño (325 filas) y con cobertura 0,325.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero al ser un adaptador sobre Qwen/Qwen3.5-2B conviene verificar la licencia del modelo base.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir del tamaño del repositorio (3,9 GB).
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no asumirlas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
