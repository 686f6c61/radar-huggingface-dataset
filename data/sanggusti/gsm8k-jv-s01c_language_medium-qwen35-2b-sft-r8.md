# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r8` es un adaptador LoRA derivado de Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de ajuste por preferencias nativas (RFT-SFT) orientado a idiomas de bajos recursos. El modelo se ha entrenado sobre una versión en javanés (`jv`) del conjunto GSM8K, un benchmark de problemas aritméticos de varios pasos, con el objetivo de mejorar el razonamiento numérico en ese idioma sin degradar demasiado el rendimiento en inglés.

La ficha es relevante porque documenta con detalle el compromiso típico del fine-tuning en lenguas de bajos recursos: la precisión en javanés sube 5,16 puntos (hasta 0,2866) mientras la precisión en inglés baja 0,83 puntos (hasta 0,7824). Se publica como artefacto de investigación con licencia MIT y pesos en safetensors, y el repositorio ocupa 3,9 GB.

No hay información publicada sobre la arquitectura interna del base más allá de su identificador (`qwen3_5_text`), ni sobre la composición completa del dataset de entrenamiento o el número de tokens vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, tipo `qwen3_5_text`); no disponible el detalle interno |
| Parametros totales | No disponible (recuento sin verificar; base Qwen/Qwen3.5-2B) |
| Parametros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; inglés (`en`) como referencia de regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre Qwen/Qwen3.5-2B) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA aplicado sobre Qwen/Qwen3.5-2B. El adaptador tiene rango 16, alpha 32, dropout 0,05 y entrena todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`, `gate_proj`, `up_proj`, `down_proj` e `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv`). El entrenamiento usa el método RFT-SFT (rejection sampling fine-tuning con supervisión) dentro del estudio `s01c_language_medium`, con semilla 88.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y una cobertura de 0,395. Los hiperparámetros son: batch size 4, learning rate 0,0002 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, 3 épocas, weight decay 0,0, `max_grad_norm` 1,0 y `train_on_inputs=True`. No se indica el número total de tokens procesados ni el uso de RLHF/DPO aparte del procedimiento RFT.

## Capacidades

- Generación de texto conversacional con foco en razonamiento aritmético de varios pasos (GSM8K).
- Resolución de problemas de matemáticas elementales en javanés, con mejora medible sobre el modelo base.
- Capacidad de razonamiento numérico en inglés, aunque ligeramente degradada respecto al base.
- Soporte multilingüe limitado: el autor solo evalúa `jv` y `en`; no hay evidencia de soporte en otros idiomas.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo de pensamiento extendido (etiquetas think).

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de referencia reproducible (con configuración de serie, semilla y dataset fijados) para comparar métodos RFT-SFT en javanés.
- Evaluación de olvido catastrófico: el autor incluye explícitamente una comprobación de regresión en inglés (`en`), lo que permite medir el coste de especializarse en un idioma minoritario.
- Tutoría de matemáticas en javanés: el modelo puede plantear y resolver problemas aritméticos sencillos en ese idioma, útil para herramientas educativas locales.
- Generación de datos sintéticos en javanés: puede utilizarse para ampliar datasets de problemas matemáticos en esa lengua antes de entrenar modelos mayores.
- Prototipado de asistentes conversacionales en javanés sobre hardware modesto, aprovechando que el base es de 2B.
- Línea base en estudios de adaptación de bajo rango: permite replicar la receta LoRA (rango 16, alpha 32, todos los módulos lineales) sobre otros idiomas o dominios.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de confianza de Wilson al 95 %, n = 1319 en cada conjunto.

| Evaluación | Condición | Precisión | Base | Delta |
|---|---|---|---|---|
| `en` | Regresión en inglés (comprobación de olvido) | 0,7824 [0,759, 0,804] | 0,7908 | -0,83 |
| `jv` | Nativo (idioma de entrenamiento y evaluación coincide) | 0,2866 [0,263, 0,312] | 0,2350 | +5,16 |
| `jv (pro1)` | Nativo sobre la reinstanciación `pro1` | 0,2722 [0,249, 0,297] | 0,2085 | +6,37 |

Conjuntos de evaluación: `sanggusti/gsm8k-en@675872dd`, `sanggusti/gsm8k-jv@2b92d78b` y `sanggusti/gsm8k-jv-pro1@7c93d442`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros está sin verificar y el autor no publica curvas de VRAM ni cuantizaciones. Como referencia, el identificador del base indica 2B parámetros, pero no se confirma tamaño de pesos ni memoria necesaria.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; no hay datos de cuantización publicados.
- Opciones de despliegue: la librería indicada es `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o checkpoints en la información disponible. Los únicos puntos de referencia son el propio modelo base Qwen/Qwen3.5-2B (precisión en `en` 0,7908 y en `jv` 0,2350) y la reinstanciación `pro1` del conjunto de evaluación.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gsm8k-jv Qwen3.5-2B SFT r8 (este) | No disponible (base 2B) | No disponible | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B según identificador | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor advierte de que hay que consultar los informes del estudio para conocer el alcance real.
- Precisión absoluta baja en javanés (0,2866), lo que limita su uso en producción sin revisión humana.
- Regresión en inglés de -0,83 puntos, consistente con olvido parcial tras el ajuste.
- El conjunto de entrenamiento es pequeño (395 filas), por lo que el modelo puede sobreajustarse al estilo de ese dataset.
- Riesgo de alucinación en problemas aritméticos largos: el scorer de coincidencia numérica no protege contra razonamientos plausibles pero incorrectos.
- No se documentan sesgos conocidos ni evaluación de seguridad.
- Licencia MIT permisiva para uso comercial, pero la información sobre el modelo base no está detallada en la ficha del autor.
- Compatibilidad con cuantizaciones no verificada; la conversión a GGUF/4-bit requiere pruebas propias.

## Enlaces

- Repositorio del modelo: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Reinstanciación de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
