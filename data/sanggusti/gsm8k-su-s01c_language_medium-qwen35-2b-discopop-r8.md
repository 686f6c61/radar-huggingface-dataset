# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r8

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r8` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de preference tuning nativo (serie `s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el idioma su (sondanés), con el objetivo de mejorar el razonamiento aritmético en tareas tipo GSM8K sin degradar el rendimiento en inglés.

El ajuste emplea el método DiscOpop, que combina una pérdida DPO con una pérdida SFT sobre la respuesta elegida, aplicado mediante LoRA (r=16, alpha=32) sobre todos los módulos lineales. El entrenamiento se realizó con 345 pares de preferencia del dataset `sanggusti/gsm8k-su-rft-pairs`, 3 épocas y una longitud máxima de 3072 tokens.

Su relevancia es fundamentalmente investigadora: documenta una mejora de +1,29 puntos de precisión en `su` y +0,83 en inglés respecto al modelo base, con una precisión absoluta en `su` de solo el 25,7 %, lo que refleja la dificultad del escenario de bajos recursos. Se distribuye con licencia MIT y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como especificacion del modelo; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (declarado en la model card); el modelo base Qwen3.5-2B es multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo de texto de la familia Qwen3.5 con arquitectura transformer y módulos de proyección lineales estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) más módulos de atención lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere un bloque híbrido con atención lineal. El ajuste se aplica como adaptador LoRA con rango 16, alpha 32, dropout 0,05 y `all-linear` como módulos entrenables.

El método DiscOpop combina DPO (beta 0,1, tau 0,05) con pérdida SFT sobre la respuesta elegida, con pesos [1.0, 1.0]. Hiperparámetros relevantes: learning rate 5e-6, scheduler coseno con 0,5 ciclos, warmup 0,03, batch efectivo de 16 (batch 4 × acumulación 4, per-device 1), 3 épocas, `train_on_inputs=True`, truncación `keep_end`, weight decay 0 y max_grad_norm 1,0. Los datos de entrenamiento son 345 filas de `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0`), con una cobertura declarada de 0,345. La semilla es 88. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto conversacional en el idioma `su` y en inglés (heredadas del modelo base).
- Razonamiento aritmético de tipo GSM8K: resolución de problemas matemáticos de varios pasos con respuesta numérica.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas elegidas frente a las rechazadas.
- Capacidad multilingüe heredada de Qwen3.5-2B (no verificada específicamente en este checkpoint).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación de métodos de preference tuning en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 88, hiperparámetros fijados) frente a otros métodos DPO/SFT en la misma serie `s01c_language_medium`.
- Investigación sobre regresión multilingüe: permite medir el compromiso entre mejora en `su` (+1,29 puntos) y el efecto en inglés (+0,83 puntos) usando el scorer `numeric_match_locale`.
- Generación de respuestas matemáticas en sondanés para datasets educativos: puede usarse para producir borradores de soluciones a problemas GSM8K traducidos a `su`, siempre con revisión humana dada la precisión del 25,7 %.
- Línea base para experimentos de adaptación LoRA: su configuración de módulos (`all-linear`, incluidos los de atención lineal) sirve de plantilla para reproducir ajustes sobre Qwen3.5-2B en otros idiomas de bajos recursos.
- Estudio de truncación y longitud de contexto: con `max_length` 3072 y truncación `keep_end`, es útil para analizar cómo afecta el recorte de problemas largos al rendimiento aritmético.
- Prototipado de pipelines de evaluación con `transformers`: el checkpoint es compatible con `endpoints_compatible` y decodificación determinista (temperatura 0,0), lo que facilita la integración en scripts de evaluación automatizada.

## Benchmarks y rendimiento

El scorer empleado es `numeric_match_locale` (primario), con decodificación a temperatura 0,0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. La referencia base es el modelo base evaluado sobre el mismo split; delta es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7991 [0,777; 0,820] | 1319 | 0,7908 | +0,83 | `sanggusti/gsm8k-en@675872dd` |
| su | Checkpoint DiscOpop nativo | 0,2570 [0,234; 0,281] | 1319 | 0,2441 | +1,29 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero incluye el adaptador y artefactos; no se debe inferir de ahí el tamaño de los pesos del modelo base.
- GPU recomendadas: no disponible. Al partir de un modelo de 2B, cabría esperar ejecución en GPU de consumo, pero no se confirma en la información disponible.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: compatible con `transformers` y con endpoints (`endpoints_compatible`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a otros checkpoints de la misma serie o de métodos alternativos (DPO puro, SFT puro) en la información proporcionada. La única comparación disponible es frente al modelo base Qwen/Qwen3.5-2B, recogida en la tabla de benchmarks (+1,29 puntos en `su`, +0,83 en `en`).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Precisión absoluta baja en el idioma objetivo: 25,7 % en `su` (intervalo 23,4–28,1 %), insuficiente para uso en producción sin supervisión humana.
- Riesgo de alucinación en razonamiento matemático: al tratarse de un modelo de 2B ajustado con solo 345 pares de preferencia, la fiabilidad de las cadenas de razonamiento no está garantizada.
- Sesgos: no documentados en la información disponible; al ser un ajuste sobre un dataset pequeño y específico, puede sobreajustarse al dominio GSM8K.
- Cobertura de idiomas: solo se declara `su`; el comportamiento en otras lenguas no está evaluado salvo la regresión en inglés.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveat de producción: no se documentan cuantizaciones, requisitos de hardware ni latencias, por lo que no hay datos suficientes para dimensionar un despliegue.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs (revisión `3dd765e0105497c49c4352713cac1dffc24f576e`)
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `675872dd`)
- Dataset de evaluación en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su (revisión `f1708e79`)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
