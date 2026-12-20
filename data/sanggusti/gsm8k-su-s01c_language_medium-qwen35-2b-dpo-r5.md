# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

Este checkpoint es un ajuste fino por preferencias (DPO con pérdida sigmoide) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de ajuste fino nativo de preferencias denominado s01c_language_medium. El objetivo concreto es mejorar el rendimiento en tareas matemáticas de nivel GSM8K en un idioma de bajos recursos, identificado en la model card como `su` (indonesio, según los tags del repositorio), partiendo de un conjunto de 345 pares de preferencia del dataset sanggusti/gsm8k-su-rft-pairs.

Se trata de un adaptador LoRA (r=16, alpha=32, todos los módulos lineales) fusionado o publicado sobre el modelo base de 2B, con un tamaño de repositorio de 3,9 GB. Su relevancia radica en que documenta de forma reproducible (semilla 55, hiperparámetros completos, revisiones fijadas de datasets) el efecto de DPO sobre un modelo pequeño en un idioma de bajos recursos, con evaluación comparativa frente al modelo base tanto en el idioma objetivo como en inglés para medir regresión.

El modelo es un artefacto de investigación, no un modelo listo para producción, y su utilidad principal es metodológica: mostrar la ganancia medida (+4,62 puntos en `su`, +1,06 en inglés) con una configuración concreta de DPO sigmoide y LoRA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B, tipo `qwen3_5_text`); adaptador LoRA sobre todos los módulos lineales |
| Parámetros totales | No disponible (el recuento del repositorio no está verificado; el modelo base es de 2B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | `su` (idioma objetivo del ajuste; tags: indonesian-languages); inglés evaluado como referencia |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parámetros. Sobre él se aplicó un ajuste LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo que cubren todas las proyecciones lineales del bloque de atención y del MLP, incluyendo proyecciones específicas del bloque de estado (in_proj_a, in_proj_b, in_proj_z, in_proj_qkv), lo que sugiere que el base incorpora componentes de tipo SSM o híbridos en su arquitectura interna. El entrenamiento se realizó con DPO de pérdida sigmoide (beta 0,1), 3 épocas, learning rate 5e-6 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, batch efectivo de 16 (batch 4 × acumulación 4, dispositivo 1), max_length 3072 con truncado keep_end, weight decay 0 y semilla 55.

Los datos de entrenamiento provienen del dataset sanggusti/gsm8k-su-rft-pairs, revisión fijada 3dd765e0, con 345 filas (cobertura 0,345). No se especifica el número de tokens de entrenamiento ni la composición completa del corpus; tampoco se documenta si hubo fases previas de SFT o RLHF más allá de la generación de pares de preferencia del dataset.

## Capacidades

- Generación de texto conversacional en el idioma `su`, orientada a la resolución de problemas matemáticos de tipo GSM8K.
- Razonamiento aritmético de varios pasos, evaluado con el scorer `numeric_match_locale` a temperatura 0,0 y 2048 tokens máximos.
- Capacidad multilingüe heredada del modelo base, con evaluación explícita de regresión en inglés (0,8014 de precisión).
- Formato de instrucciones conversacional (tag `conversational`).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación en ajuste de preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla, hiperparámetros y revisiones de datos fijadas) para medir el efecto de DPO sigmoide frente a otras variantes en un modelo de 2B.
- Evaluación de regresión multilingüe: al incluir una evaluación en inglés con intervalos de Wilson al 95 %, permite cuantificar cuánto degrada o mejora el ajuste en el idioma objetivo respecto a la capacidad general del base.
- Prototipado de asistentes matemáticos en `su`: para demostraciones académicas o pruebas de concepto donde se quiera un modelo de 2B que resuelva problemas aritméticos de GSM8K en ese idioma, con la advertencia de que la precisión absoluta es del 29,04 %.
- Reproducción de pipelines de DPO con LoRA: el repositorio documenta la configuración completa (target modules, scheduler, truncado), útil como plantilla para entrenar adaptadores similares sobre Qwen3.5-2B.
- Análisis de la brecha de rendimiento entre idiomas: comparando las cifras en `su` (0,2904) e inglés (0,8014) se puede estudiar el coste de transferencia de capacidades matemáticas a idiomas con pocos datos.
- Base para experimentos de destilación o ajuste posterior: al ser un adaptador LoRA sobre un base de 2B con licencia MIT, puede servir como inicialización para estudios posteriores de RFT o DPO con más datos.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %, n=1319 en ambos casos.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DPO | 0,8014 [0,779; 0,822] | 1319 | 0,7908 | +1,06 | gsm8k-en@7b1298ef |
| su | Checkpoint DPO-sigmoide nativo | 0,2904 [0,267; 0,315] | 1319 | 0,2441 | +4,62 | gsm8k-su@f1708e79 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 3,9 GB y el modelo base es de 2B, pero no se confirma el tamaño de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada); compatible con endpoints (`endpoints_compatible` en los tags). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión GSM8K `su` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DPO sobre Qwen3.5-2B) | Base 2B + LoRA | No disponible (entrenado a 3072) | 0,2904 (n=1319) | MIT | Hugging Face, 89 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2441 (n=1319) | No disponible en la información | Hugging Face |
| Otros modelos de 2B ajustados para `su` | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al propio modelo base, con una ganancia de +4,62 puntos en `su` y +1,06 en inglés. No se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para delimitar su alcance.
- Precisión absoluta baja en el idioma objetivo: 0,2904 en GSM8K `su`, insuficiente para uso en producción sin supervisión.
- Conjunto de entrenamiento pequeño: 345 filas de pares de preferencia, lo que limita la generalización.
- Riesgo de alucinación y errores aritméticos inherente a un modelo de 2B, agravado en un idioma de bajos recursos.
- Sesgos no evaluados: no se documentan análisis de sesgo ni de seguridad.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Idiomas: solo se documenta `su` como idioma de entrenamiento y inglés como referencia; el resto de idiomas no está evaluado.
- No se especifican tipos de cuantización ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r5
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
