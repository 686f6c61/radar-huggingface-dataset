# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r5

## Resumen

Este checkpoint es un ajuste fino por preferencias del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de investigación sobre ajuste fino con preferencias nativas (serie `s01c_language_medium`, semilla 55). El objetivo del experimento es evaluar el método DiscOpop (una combinación de DPO con una pérdida SFT adicional sobre la respuesta elegida) sobre un conjunto de pares de preferencia en indonesio derivado de GSM8K, un benchmark de problemas matemáticos de primaria.

El modelo está entrenado con LoRA (r=16, alpha=32, todos los módulos lineales) sobre el modelo base de 2B parámetros, con una ventana de entrenamiento de 3072 tokens. Se trata de un artefacto de investigación más que de un modelo de producción: la model card lo declara explícitamente como "research artifact" y los resultados de evaluación muestran mejoras marginales sobre el modelo base (+0,23 puntos en inglés, +0,08 en indonesio), lo que sugiere que el ajuste no altera sustancialmente el comportamiento del modelo original.

Su relevancia radica en documentar la metodología de ajuste fino con preferencias en un idioma de bajos recursos como el indonesio, y en servir como referencia reproducible para comparar variantes del método DiscOpop con distintos hiperparámetros y semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, según el tag `qwen3_5_text` del modelo base) |
| Parametros totales | No disponible (modelo base de 2B; el checkpoint contiene adaptadores LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; el modelo base Qwen3.5-2B soporta multilingüe, pero no se detalla en la ficha |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA con rango 16, alpha 32, dropout 0,05 y todos los módulos lineales como objetivo (`in_proj_a`, `in_proj_b`, `k_proj`, `o_proj`, `in_proj_z`, `out_proj`, `in_proj_qkv`, `up_proj`, `q_proj`, `gate_proj`, `v_proj`, `down_proj`). El método de entrenamiento es DiscOpop, que combina una pérdida DPO (beta=0,1, tau=0,05) con una pérdida SFT sobre la respuesta elegida, ambas con peso 1,0. Se entrenó durante 3 épocas con learning rate 5e-6, scheduler coseno con warmup del 3 %, batch efectivo de 16 (batch 4 x acumulación 4), `max_grad_norm` 1,0, `weight_decay` 0,0 y truncado `keep_end` con `max_length` 3072. Se activó `train_on_inputs`.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953`), con 388 filas y cobertura 0,388. No se especifica la composición detallada del dataset ni el número total de tokens de entrenamiento. El experimento se enmarca en la serie `s01c_language_medium` del estudio de ajuste fino con preferencias nativas del autor, con semilla 55.

## Capacidades

- Generación de texto y razonamiento matemático en indonesio, orientado a problemas tipo GSM8K (aritmética de primaria).
- Razonamiento matemático en inglés (evaluado como regresión, con precisión del 79,30 %).
- Conversación multi-turno (tag `conversational`).
- Soporte de ajuste fino por preferencias (DPO + SFT) para alinear respuestas en indonesio.
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B, aunque el ajuste se centra en indonesio.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre ajuste fino con preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 55, hiperparámetros documentados) para medir el efecto de DiscOpop frente a DPO puro u otras variantes en indonesio.
- Evaluación de métodos de alineación: permite replicar el protocolo de evaluación con el scorer `numeric_match_locale` (temperatura 0,0, 2048 tokens máximos) sobre los splits `gsm8k-id` y `gsm8k-en` para comparar deltas frente al modelo base.
- Tutoría matemática en indonesio: el modelo puede resolver problemas aritméticos de primaria en indonesio, un caso de uso habitual en entornos educativos de Indonesia, aunque con precisión limitada (66,26 %).
- Generación de pares de preferencia sintéticos: al estar ajustado sobre pares de preferencia, puede utilizarse para generar respuestas candidatas que alimenten pipelines de anotación o filtrado en indonesio.
- Estudio de regresión multilingüe: la evaluación en inglés (79,30 %) permite analizar si el ajuste en indonesio degrada las capacidades del modelo base en otros idiomas.
- Base para experimentos de destilación o cuantización: el checkpoint safetensors puede convertirse a GGUF y desplegarse con llama.cpp para pruebas de inferencia local en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7930 [0,770; 0,814] | 1319 | 0,7908 | +0,23 | `sanggusti/gsm8k-en@675872dd` |
| id | Checkpoint DiscOpop nativo | 0,6626 [0,637; 0,688] | 1319 | 0,6619 | +0,08 | `sanggusti/gsm8k-id@4123fdb5` |

Scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens. Intervalos de confianza Wilson al 95 %. El delta se expresa en puntos de precisión respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia gestionados. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DiscOpop sobre Qwen3.5-2B) | Base 2B + LoRA | 3072 (entrenamiento) | 0,6626 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,6619 | No disponible en la ficha | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa documentada es frente al modelo base Qwen/Qwen3.5-2B, con una mejora de +0,08 puntos en indonesio y +0,23 en inglés. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como "research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para producción.
- Mejoras marginales: los deltas frente al modelo base (+0,08 en indonesio, +0,23 en inglés) están dentro o cerca de los intervalos de confianza, por lo que no puede afirmarse una mejora robusta.
- Precisión limitada en indonesio: 66,26 % en GSM8K-id, lo que implica un tercio de respuestas incorrectas en problemas aritméticos.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado; al ser un modelo de 2B ajustado sobre datos matemáticos, es esperable en preguntas abiertas, pero no hay datos específicos.
- Limitaciones de idioma: el ajuste se centra en indonesio; el resto de idiomas depende del modelo base y no se ha evaluado.
- Restricciones de licencia: MIT, permite uso comercial, pero al ser un artefacto de investigación con mejoras no verificadas, no se recomienda su uso en producción sin evaluación adicional.
- Caveat de producción: el checkpoint contiene adaptadores LoRA (no pesos fusionados necesariamente); debe verificarse el formato exacto de carga antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
