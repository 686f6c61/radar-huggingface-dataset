# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3` es un checkpoint de ajuste fino por preferencias (KTO) desarrollado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias nativo denominado `s01c_language_medium`, orientado a lenguas de bajos recursos, en concreto al idioma min (minangkabau, Indonesia). El ajuste se realiza mediante LoRA con KTO sobre un conjunto de pares de preferencia derivado de GSM8K traducido a min.

El modelo resuelve un problema concreto: mejorar el rendimiento en razonamiento aritmético en min sin degradar en exceso el rendimiento en inglés. Según la evaluación del autor, el checkpoint sube 6,29 puntos porcentuales en min (de 0,2775 a 0,3404) a costa de una caída de 2,35 puntos en inglés (de 0,7908 a 0,7672). Es un artefacto de investigación, no un modelo de producción.

El repositorio ocupa 3,9 GB en formato safetensors, con licencia MIT y 86 descargas en el momento de la consulta. No se dispone de información sobre el número de parámetros totales ni sobre la arquitectura interna del modelo base más allá de la etiqueta `qwen3_5_text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5_text`; detalles internos no disponibles) |
| Parametros totales | no disponible (el recuento del repositorio no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | min (minangkabau); evaluación también en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante ajuste fino con LoRA (r=16, alpha=32, dropout=0,05, módulos lineales completos) y la pérdida KTO (Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`. Los módulos objetivo del adaptador incluyen proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y proyecciones de estado (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere una arquitectura híbrida con componentes de tipo SSM o Mamba, aunque la model card no lo confirma explícitamente.

El entrenamiento usa 329 filas del conjunto `sanggusti/gsm8k-min-rft-pairs` (cobertura 0,329), con `batch_size` 4, `gradient_accumulation_steps` 2, `learning_rate` 5e-06, `beta` 0,1, 3 épocas, programador coseno con `warmup_ratio` 0,03, `max_grad_norm` 1,0, `max_length` 3072 y `train_on_inputs` activado. La semilla es 33. No se indica el número total de tokens de entrenamiento ni si hubo etapas previas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en el idioma min (minangkabau).
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K.
- Evaluación de regresión en inglés, con capacidad de mantener respuestas en inglés.
- Ajuste por preferencias mediante KTO, lo que permite alinear respuestas hacia pares preferidos.
- Soporte de conversación multi-turno (etiqueta `conversational`).
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en ajuste fino por preferencias para lenguas de bajos recursos: el checkpoint sirve como referencia reproducible (semilla 33, configuración `s01c_language_medium`) para comparar KTO frente a otros métodos en min.
- Evaluación comparativa de métodos de alineación: permite medir el compromiso entre mejora en min (+6,29 pp) y regresión en inglés (-2,35 pp) frente al modelo base.
- Generación de respuestas matemáticas en min: puede emplearse para producir soluciones paso a paso a problemas aritméticos en minangkabau en entornos educativos o de anotación.
- Construcción de datos sintéticos en min: el modelo puede generar pares de respuestas para ampliar conjuntos de preferencia en lenguas de bajos recursos.
- Estudio de regresión multilingüe: útil para analizar cómo el ajuste en una lengua de bajos recursos afecta al rendimiento en inglés dentro del mismo modelo.
- Prototipado de asistentes conversacionales en min: aunque con precisión limitada (34,04 % en GSM8K-min), puede servir para pruebas de concepto de chatbots en minangkabau.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens e intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7672 [0,744; 0,789] | 1319 | 0,7908 | -2,35 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint KTO nativo | 0,3404 [0,315; 0,366] | 1319 | 0,2775 | +6,29 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio es compatible con `transformers` y con endpoints (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia directa es el modelo base `Qwen/Qwen3.5-2B`, frente al cual el checkpoint mejora en min (+6,29 pp) y empeora en inglés (-2,35 pp).

| Modelo | Parámetros | Contexto | Precisión min | Precisión en | Licencia |
|---|---|---|---|---|---|
| Base `Qwen/Qwen3.5-2B` | no disponible | no disponible | 0,2775 | 0,7908 | no disponible |
| Este checkpoint (KTO) | no disponible | no disponible | 0,3404 | 0,7672 | MIT |

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que es un "research artifact" y remite a los informes del estudio para conocer su alcance.
- Precisión limitada en min: 34,04 % en GSM8K-min, insuficiente para uso en producción sin supervisión.
- Regresión en inglés: pierde 2,35 puntos porcentuales respecto al modelo base.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Restricciones de licencia: MIT permite uso comercial, pero al ser un artefacto de investigación no se recomienda su despliegue en producción sin validación adicional.
- Cobertura de datos reducida: solo 329 filas de entrenamiento (cobertura 0,329), lo que limita la generalización.
- Idiomas: solo se documenta min y evaluación en inglés; no hay información sobre otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
