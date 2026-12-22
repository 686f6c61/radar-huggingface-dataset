# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

`gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r7` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como artefacto de investigación. El modelo se ha entrenado específicamente para mejorar el razonamiento aritmético en balinés (`ban`), una lengua de Indonesia con muy pocos recursos, utilizando el conjunto de datos `sanggusti/gsm8k-ban-rft-pairs` (364 filas) derivado de GSM8K.

El ajuste se realizó mediante LoRA (r=16, alpha=32, todos los módulos lineales) con el método KTO, una variante de optimización por preferencias que no requiere pares de preferencia emparejados. El resultado es un adaptador que mejora la precisión en el conjunto de evaluación balinés de GSM8K en +4,17 puntos porcentuales respecto al modelo base (0,2244 frente a 0,1827), a costa de una ligera regresión en inglés (-2,12 puntos).

Es relevante ahora porque documenta de forma reproducible una metodología de ajuste por preferencias para lenguas de bajos recursos, con métricas de evaluación públicas, intervalos de confianza de Wilson y datos de regresión multilingüe. No obstante, se trata de un artefacto de investigación con solo 26 descargas y sin validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, arquitectura `qwen3_5_text`) con adaptador LoRA |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; tamaño del repo: 3,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Balinés (`ban`); el modelo base Qwen3.5-2B soporta múltiples idiomas, pero la ficha solo declara `ban` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parámetros de la familia Qwen3.5. Sobre él se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo que incluyen todas las proyecciones lineales de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). La presencia de `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b` sugiere componentes de atención lineal o híbrida en la arquitectura base, aunque no se detalla en la información disponible.

El entrenamiento usa KTO (Kahneman-Tversky Optimization) con beta 0,1, learning rate 5e-06, scheduler coseno con warmup del 3 %, 3 épocas, batch efectivo de 4 (batch 2 por dispositivo × acumulación 2), `max_grad_norm` 1,0 y `max_length` 3072. El conjunto de datos `sanggusti/gsm8k-ban-rft-pairs` tiene 364 filas (cobertura 0,364) y se entrenó con `train_on_inputs=True`. La semilla es 77.

## Capacidades

- Generación de texto conversacional en balinés y en los idiomas del modelo base.
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K, con mejora medida en balinés.
- Ajuste por preferencias orientado a alinear respuestas en una lengua de bajos recursos.
- Capacidades heredadas del modelo base Qwen3.5-2B (no detalladas en la ficha): generación de código, razonamiento general y multilingüismo.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 77, hiperparámetros documentados) para estudiar el efecto de KTO sobre el rendimiento en balinés.
- Evaluación de regresión multilingüe: permite medir cuánto degrada el ajuste en balinés el rendimiento en inglés (-2,12 puntos en GSM8K-en), útil para diseñar estrategias de mitigación.
- Educación matemática en balinés: el modelo puede generar explicaciones paso a paso de problemas aritméticos elementales en balinés, aunque con precisión limitada (22,44 % en GSM8K-ban).
- Generación de datos sintéticos en balinés: puede usarse para producir pares de preguntas y respuestas matemáticas que alimenten futuros ciclos de ajuste o destilación.
- Línea base para experimentos de LoRA/KTO: sus hiperparámetros y métricas sirven de referencia para comparar configuraciones alternativas (otro rango, otro beta, otro método como DPO).
- Prototipado de asistentes conversacionales en balinés: con 2B parámetros y licencia MIT, es viable desplegarlo en entornos de investigación o prototipos de bajo coste, siempre que no se exija alta fiabilidad matemática.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens e intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split.

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| ban | Checkpoint KTO nativo | 0,2244 [0,203; 0,248] | 1319 | 0,1827 | +4,17 |
| en | Regresión en inglés, checkpoint KTO | 0,7695 [0,746; 0,791] | 1319 | 0,7908 | -2,12 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros no está confirmado y el tamaño del repo (3,9 GB) incluye pesos y posiblemente otros artefactos; no debe inferirse VRAM a partir de ese dato.
- GPU recomendadas: no disponible. Con un modelo base de 2B parámetros, cabría esperar viabilidad en GPU de consumo (RTX 3060 12 GB, RTX 4090) y en GPU de datacenter (A100, H100), pero no hay datos confirmados en la ficha.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: la ficha declara compatibilidad con transformers y `endpoints_compatible`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio modelo base Qwen/Qwen3.5-2B actúa como línea base en la evaluación (0,1827 en GSM8K-ban y 0,7908 en GSM8K-en), frente a los 0,2244 y 0,7695 del checkpoint ajustado.

| Modelo | Parámetros | Contexto | GSM8K-ban | GSM8K-en | Licencia |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | No disponible | 0,1827 | 0,7908 | No disponible en la ficha |
| Checkpoint KTO (este) | No verificado | No disponible | 0,2244 | 0,7695 | MIT |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "research artifact" y remite a los informes del estudio para el alcance; no hay validación externa.
- Precisión matemática baja en balinés: 22,44 % en GSM8K-ban, insuficiente para uso en producción donde se requiera fiabilidad.
- Regresión en inglés: el ajuste degrada el rendimiento en GSM8K-en en 2,12 puntos, lo que indica un compromiso entre idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la ficha; como modelo de 2B parámetros, el riesgo es relevante en producción.
- Limitaciones de contexto e idioma: solo se declara balinés; el contexto máximo de entrenamiento fue 3072 tokens.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener su propia licencia que debe verificarse por separado.
- Datos de entrenamiento limitados: 364 filas, lo que restringe la generalización.
- Sin datos de cuantización, latencia ni despliegue en producción documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluación balinés: https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluación inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
