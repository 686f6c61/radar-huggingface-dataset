# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r3

## Resumen

Este repositorio contiene un checkpoint de ajuste fino por preferencias (adaptador LoRA) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de investigación sobre ajuste fino nativo de preferencias en idiomas de bajos recursos. El entrenamiento se ha realizado sobre el conjunto de datos sanggusti/gsm8k-jv-rft-pairs (325 filas, cobertura 0,325), centrado en el idioma javanés (jv), mediante el método DiscOpop, que combina una pérdida DPO con una pérdida SFT sobre la respuesta elegida.

El modelo aborda un problema concreto de investigación: mejorar o evaluar el rendimiento en tareas aritméticas (GSM8K) en javanés sin degradar el rendimiento en inglés. Con 2.000 millones de parámetros en el modelo base y un adaptador LoRA de rango 16 sobre todas las capas lineales, es un artefacto académico de bajo coste computacional, pensado para reproducir experimentos y no para despliegue en producción.

Su relevancia actual es metodológica: documenta de forma trazable (revisiones fijadas de datasets, hiperparámetros completos, intervalos de confianza Wilson) un experimento de preferencia con resultados mixtos, lo que lo convierte en una referencia útil para investigadores que trabajan en alineación multilingüe con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, tipo qwen3_5_text (etiqueta de la librería transformers); adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B |
| Parametros totales | No disponible de forma verificada. El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de los pesos a partir de él. El nombre del modelo base sugiere 2B |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (jv) declarado en la model card; evaluación adicional en inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 16, alpha 32, dropout 0,05) aplicado a todos los módulos lineales del transformer base Qwen/Qwen3.5-2B: gate_proj, in_proj_z, in_proj_qkv, in_proj_b, down_proj, up_proj, in_proj_a, k_proj, q_proj, out_proj, v_proj y o_proj. El entrenamiento emplea el método DiscOpop, que suma una pérdida DPO (beta 0,1, tau 0,05) y una pérdida SFT sobre la respuesta elegida, con pesos [1,0, 1,0]. Se usó un learning rate de 5e-06, scheduler coseno con 0,5 ciclos, warmup del 3 %, 3 épocas, batch efectivo de 4 (batch 4 × acumulación 4 con batch por dispositivo 1), max_grad_norm 1,0, weight_decay 0,0 y truncación keep_end con longitud máxima 3072. La semilla es 33.

Los datos de entrenamiento provienen de sanggusti/gsm8k-jv-rft-pairs (revisión 0aacaf1a), con 325 filas y una cobertura de 0,325. Se trata de pares de preferencia derivados de GSM8K en javanés, lo que explica que el objetivo del ajuste sea la aritmética razonada en ese idioma. El estudio forma parte de una serie configurada en configs/series/s01c_language_medium.yaml, con revisiones de datasets fijadas en data/dataset_revisions.json y un registro de experimentos en docs/experiments.md (sección 3).

## Capacidades

- Generación de texto conversacional y razonamiento aritmético en javanés (objetivo principal del ajuste).
- Resolución de problemas matemáticos de tipo GSM8K mediante razonamiento paso a paso.
- Evaluación de regresión en inglés: el checkpoint conserva el rendimiento del modelo base en tareas aritméticas en inglés.
- Ajuste fino por preferencias: el adaptador está optimizado para alinear respuestas con pares de preferencia, no para uso generalista.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: limitadas al javanés declarado y al inglés evaluado; no hay datos de otros idiomas.

## Casos de uso

- Investigación en alineación multilingüe con bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar métodos de preferencia (DPO, DiscOpop, SFT) sobre el mismo conjunto de pares en javanés, gracias a la trazabilidad de revisiones e hiperparámetros.
- Evaluación de regresión lingüística: útil para medir cuánto degrada o preserva el ajuste en javanés el rendimiento en inglés del modelo base, con intervalos de confianza Wilson ya calculados.
- Estudio de aritmética en lenguas de bajos recursos: permite analizar por qué un modelo de 2B obtiene aproximadamente 0,23 de precisión en GSM8K-jv frente a 0,79 en GSM8K-en, y diseñar experimentos para cerrar esa brecha.
- Generación de respuestas en javanés para prototipos conversacionales: el adaptador puede integrarse en un pipeline de transformers para generar explicaciones matemáticas en javanés en entornos de prueba, sin expectativas de precisión alta.
- Reproducción de experimentos académicos: los datos de entrenamiento (325 filas), semilla e hiperparámetros permiten replicar el entrenamiento en una GPU de gama media en pocas horas.
- Análisis de métodos de preferencia: comparar DiscOpop (DPO + SFT sobre la elegida) con DPO puro o SFT puro usando el mismo dataset y modelo base, para estudiar el efecto de cada componente de la pérdida.
- Docencia y formación: ejemplo didáctico de ajuste LoRA con pérdida compuesta y evaluación con intervalos de confianza en un caso real de bajo coste.

## Benchmarks y rendimiento

Evaluación con el scorer numeric_match_locale, temperatura de decodificación 0,0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. La referencia base es el modelo base evaluado en la misma partición; delta es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7930 [0,770, 0,814] | 1319 | 0,7908 | +0,23 | sanggusti/gsm8k-en@7b1298ef |
| jv | Checkpoint nativo DiscOpop | 0,2328 [0,211, 0,256] | 1319 | 0,2350 | -0,23 | sanggusti/gsm8k-jv@2b92d78b |

Los deltas de +0,23 y -0,23 puntos están dentro de los intervalos de confianza, por lo que no se observa una mejora estadísticamente significativa respecto al modelo base en ninguna de las dos evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos.
- GPU recomendadas: no disponibles. Al tratarse de un adaptador LoRA sobre un modelo base de nombre 2B, es plausible que quepa en GPU de consumo, pero no hay datos verificados que lo confirmen.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: transformers (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K (jv) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r3 (este) | Base 2B + LoRA r16 (no verificado) | No disponible (entrenamiento 3072) | 0,2328 [0,211, 0,256] | MIT | Hugging Face, 77 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | No disponible | 0,2350 (referencia del estudio) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada; la única comparación fiable es con el modelo base del propio estudio.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope". No está pensado para uso en producción.
- Rendimiento aritmético bajo en javanés: 0,2328 de precisión en GSM8K-jv, sin mejora significativa respecto al modelo base (delta -0,23 puntos).
- Sin mejora demostrada: los deltas en inglés (+0,23) y javanés (-0,23) caen dentro de los intervalos de confianza Wilson, por lo que no hay evidencia de mejora estadística.
- Dataset de entrenamiento muy pequeño: 325 filas con cobertura 0,325, lo que limita la generalización.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada; en tareas matemáticas con precisión del 23 % el riesgo de respuestas incorrectas es alto.
- Limitaciones de idioma: solo javanés declarado y evaluación en inglés; no hay datos de otros idiomas.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse antes de cualquier uso comercial.
- Caveat para producción: el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él; el adaptador LoRA requiere cargar el modelo base junto con el adaptador.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
