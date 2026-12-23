# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r4

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r4` es un checkpoint de ajuste fino de preferencias publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un adaptador LoRA entrenado con el método DiscOpop (combinación de DPO y pérdida SFT sobre la respuesta elegida) dentro de un estudio de ajuste de preferencias nativo denominado `s01c_language_medium`, con semilla 44. El objetivo declarado es mejorar el rendimiento en razonamiento aritmético en jv (javanés), un idioma de bajos recursos, usando el conjunto de datos `sanggusti/gsm8k-jv-rft-pairs`.

El modelo resuelve un problema concreto de investigación: evaluar si el ajuste de preferencias sobre pares de respuestas en un idioma de bajos recursos puede mejorar la precisión en tareas tipo GSM8K sin degradar el rendimiento en inglés. Es relevante ahora porque documenta de forma reproducible (revisión del dataset fijada, hiperparámetros completos, intervalos de confianza de Wilson) un resultado negativo: el checkpoint no mejora al base en javanés (−0,15 puntos) y mantiene prácticamente intacto el inglés (+0,15 puntos).

El artefacto es un adaptador LoRA sobre un transformer de 2 000 millones de parámetros aproximadamente, con `max_length` de 3072 tokens durante el entrenamiento. El repositorio ocupa 3,9 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, `qwen3_5_text`), adaptador LoRA sobre el base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | jv (javanés) como idioma de entrenamiento; evaluación también en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con módulos de proyección lineal nombrados `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv` y `out_proj`, lo que indica una arquitectura con componentes de proyección lineal además de las capas de atención y MLP estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El ajuste se aplica mediante LoRA con rango 16, alpha 32, dropout 0,05 y todos los módulos lineales como objetivo.

El entrenamiento usa el método DiscOpop, una variante de optimización de preferencias que suma la pérdida DPO (beta 0,1, tau 0,05) y una pérdida SFT sobre la respuesta elegida, ambas con peso 1,0. Se entrenó durante 3 épocas con learning rate 5e-06, scheduler coseno con `warmup_ratio` 0,03 y `scheduler_num_cycles` 0,5, batch efectivo de 16 (batch 4 × acumulación 4, `per_device_batch_size` 1), `max_grad_norm` 1,0, `weight_decay` 0,0, `truncation_mode` `keep_end` y `train_on_inputs` activado. El conjunto de datos `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`) contiene 325 filas, con una cobertura de 0,325.

## Capacidades

- Generación de texto conversacional en javanés y en inglés.
- Razonamiento aritmético de tipo GSM8K (problemas verbales de matemáticas de primaria), aunque con precisión baja en javanés (23,35 %).
- Ajuste de preferencias orientado a respuestas de estilo conversacional.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (etiquetas think): no disponible en la model card.

## Casos de uso

- Investigación sobre ajuste de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible para medir el efecto de DiscOpop frente al modelo base en javanés e inglés, gracias a los intervalos de Wilson y las revisiones fijadas de los datasets.
- Evaluación de regresión multilingüe: permite comprobar que un ajuste en javanés no degrada el inglés (0,7923 frente a 0,7908 del base, diferencia no significativa), útil como control en estudios de adaptación lingüística.
- Reproducción de experimentos de alineación: los hiperparámetros completos (LoRA r=16, beta=0,1, tau=0,05, 3 épocas) permiten replicar el entrenamiento con la misma semilla (44) y verificar la variabilidad entre semillas.
- Generación de respuestas conversacionales en javanés: el modelo puede usarse para producir texto en jv en entornos de baja exigencia, aunque su precisión en tareas matemáticas es limitada.
- Benchmark de pipelines de evaluación: el scorer `numeric_match_locale` con temperatura 0,0 y 2048 tokens máximos sirve como referencia para construir evaluaciones automatizadas de razonamiento numérico en idiomas locales.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse o continuarse con otros adaptadores del mismo estudio para explorar configuraciones de datos y pérdidas.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7923 [0,770; 0,813] | 1319 | 0,7908 | +0,15 |
| jv | Javanés nativo, checkpoint DiscOpop | 0,2335 [0,211; 0,257] | 1319 | 0,2350 | −0,15 |

Los intervalos son de Wilson al 95 %. El scorer es `numeric_match_locale`, con temperatura de decodificación 0,0 y 2048 tokens máximos. Los deltas no son estadísticamente significativos dados los intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r4 | No disponible (base Qwen3.5-2B) | No disponible (entrenamiento 3072) | 0,2335 | MIT | Hugging Face, 94 descargas |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,2350 | No disponible | Hugging Face |
| Alternativas de ajuste de preferencias en idiomas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica que es un "research artifact" y remite a los informes del estudio para conocer su alcance.
- El ajuste no mejora al modelo base en javanés (delta de −0,15 puntos) y la mejora en inglés (+0,15) está dentro del ruido estadístico.
- La precisión absoluta en javanés es muy baja (23,35 %), insuficiente para uso en producción en tareas matemáticas.
- El conjunto de entrenamiento tiene solo 325 filas, lo que limita la generalización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la model card.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- El recuento de parámetros del repositorio no está verificado; no se deben inferir requisitos de memoria a partir del tamaño del repo.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
