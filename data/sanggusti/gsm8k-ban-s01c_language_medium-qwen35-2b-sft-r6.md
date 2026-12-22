# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint de ajuste fino (LoRA) publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de *native-preference-tuning* (configuración `s01c_language_medium`) orientado a mejorar el razonamiento matemático en lengua ban (balinés, código ISO `ban`), un idioma de bajos recursos dentro del grupo de lenguas indonesias. El método empleado es RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) con LoRA, usando como datos el conjunto `sanggusti/gsm8k-ban-rft`.

El modelo resuelve un problema concreto: la degradación del rendimiento aritmético de modelos multilingües pequeños cuando se les evalúa en un idioma de bajos recursos. Según la model card, el ajuste mejora la precisión en ban de 0,1827 (base) a 0,2494 (+6,67 puntos) sobre 1319 ejemplos, a costa de una caída de 4,09 puntos en inglés (de 0,7908 a 0,7498). Es, por tanto, un artefacto de investigación con un compromiso explícito entre rendimiento en el idioma objetivo y olvido catastrófico en inglés.

El interés actual del checkpoint es metodológico: documenta de forma trazable (revisión de dataset, hiperparámetros, intervalos de Wilson, condición de evaluación) cómo un ajuste LoRA de bajo rango sobre un modelo de 2B puede desplazar el rendimiento multilingüe en un idioma de bajos recursos, con datos y protocolo reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | ban (balinés) como idioma objetivo; el modelo base es multilingüe, pero la model card solo declara `ban` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamaño del repo | 3,9 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Método de ajuste | LoRA (r=16, alpha=32, dropout=0,05, todos los módulos lineales) |
| Dataset de entrenamiento | `sanggusti/gsm8k-ban-rft` (revisión `a9eb6632bc4a022062cccc1dab1c0c42678154cc`, 418 filas, cobertura 0,418) |
| Semilla | 66 |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA fusionado o empaquetado sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 en su variante de texto (`qwen3_5_text`). La model card no detalla la arquitectura interna del base (número de capas, dimensión oculta, mecanismo de atención, contexto nativo), por lo que esos datos quedan como no disponibles.

El entrenamiento se realizó con RFT-SFT: primero se generan trayectorias de razonamiento y se filtran por corrección (Rejection Fine-Tuning) y después se aplica SFT supervisado sobre las trayectorias aceptadas. Los hiperparámetros documentados son: batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos, warmup ratio 0,03), 3 épocas, `max_grad_norm` 1,0, weight decay 0,0 y `train_on_inputs=True`. Los módulos objetivo del LoRA cubren todas las proyecciones lineales, incluidas las específicas de atención lineal/Gated DeltaNet de Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere que el base incorpora capas híbridas con atención lineal además de atención estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`).

La evaluación usa el scorer `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %. El conjunto de evaluación es `sanggusti/gsm8k-ban@cfd6043c` (1319 ejemplos) y una reinstanciación `pro1` (`sanggusti/gsm8k-ban-pro1@8a707c5e`), más una comprobación de olvido en inglés (`sanggusti/gsm8k-en@675872dd`).

## Capacidades

- Generación de texto conversacional en formato de chat (`conversational`), heredada del base Qwen3.5-2B.
- Razonamiento matemático de nivel GSM8K en lengua ban, con precisión del 24,94 % (intervalo de Wilson 95 %: 22,7 %–27,3 %) sobre 1319 ejemplos.
- Razonamiento matemático en inglés con precisión del 74,98 % (intervalo 72,6 %–77,2 %), ligeramente degradada respecto al base.
- Capacidad multilingüe residual del base, aunque la model card solo declara `ban` como idioma soportado.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento RFT-SFT sobre GSM8K implica cadenas de razonamiento, pero no se declara soporte de agentes.
- Modo thinking: no documentado.
- Visión y audio: no disponibles (modelo de texto, `qwen3_5_text`).

## Casos de uso

- Investigación sobre ajuste de idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 66, revisión de dataset fijada, intervalos de Wilson) para medir cuánto mejora un LoRA de rango 16 el rendimiento aritmético en ban y cuánto inglés se pierde en el proceso.
- Evaluación de olvido catastrófico: el par de métricas ban (+6,67) e inglés (-4,09) permite calibrar estrategias de mitigación (mezcla de datos, regularización, LoRA de menor rango) en estudios posteriores.
- Generación de datos sintéticos en ban: el modelo puede producir soluciones paso a paso de problemas GSM8K en balinés que, tras filtrado por `numeric_match_locale`, alimenten nuevos ciclos de RFT.
- Línea base para comparativas de métodos de preferencia: al estar etiquetado como `preference-tuning` y `sft`, se usa como referencia frente a variantes DPO/ORPO/RFT sobre el mismo base y dataset.
- Prototipado educativo en balinés: con un 24,94 % de acierto en GSM8K, es adecuado para demostraciones de razonamiento matemático asistido en ban con revisión humana, no para uso autónomo.
- Validación de pipelines de evaluación multilingüe: el scorer `numeric_match_locale` y los splits fijados permiten probar herramientas de evaluación locales antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: al derivar de un base de 2B, puede servirse en una sola GPU de consumo para experimentos de investigación, siempre que se asuma su naturaleza de artefacto de investigación.

## Benchmarks y rendimiento

Datos publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %):

| Evaluación | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| ban | nativo (idioma de entrenamiento y evaluación coinciden) | 0,2494 [0,227; 0,273] | 1319 | 0,1827 | +6,67 |
| ban (pro1) | nativo sobre reinstanciación pro1 | 0,2396 [0,217; 0,263] | 1319 | 0,1676 | +7,20 |
| en | regresión en inglés (comprobación de olvido) | 0,7498 [0,726; 0,772] | 1319 | 0,7908 | -4,09 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo ocupa 3,9 GB en safetensors y el base declarado es de 2B; como referencia orientativa, un modelo de 2B en FP16 requiere del orden de 4–5 GB de VRAM solo para pesos, más KV cache, pero el recuento de parámetros no está verificado y no se infiere del tamaño de pesos.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del base (2B), cabría esperar ejecución en GPU de consumo tipo RTX 4090 o RTX 3090, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no confirmado; no se publican requisitos ni pruebas de despliegue.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K ban | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r6 | No disponible (base 2B) | No disponible | 0,2494 (n=1319) | MIT | Hugging Face, 36 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | No disponible | 0,1827 (n=1319) | No disponible en esta ficha | Hugging Face |
| Alternativas de ajuste en ban | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la única comparación documentada es frente al base Qwen/Qwen3.5-2B en los tres conjuntos de evaluación de la model card.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como `Research artifact; see the study reports for scope`. No está validado para producción.
- Precisión baja en el idioma objetivo: 24,94 % en GSM8K ban implica que aproximadamente tres de cada cuatro problemas se resuelven de forma incorrecta; no debe usarse sin verificación humana.
- Olvido en inglés: la precisión en inglés cae 4,09 puntos respecto al base (de 0,7908 a 0,7498), lo que indica degradación de capacidades previas.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; en tareas matemáticas el fallo se manifiesta como respuestas numéricamente incorrectas más que como invención factual, pero no hay estudio específico.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; solo se declara `ban` como idioma soportado, aunque el base es multilingüe.
- Restricciones de licencia: MIT permite uso comercial, pero al derivar de Qwen/Qwen3.5-2B conviene verificar la licencia del modelo base antes de cualquier despliegue comercial.
- Trazabilidad: el checkpoint está atado a una revisión concreta del dataset (`a9eb6632...`) y a la configuración `s01c_language_medium`; cambios en el pipeline de datos o en el base invalidan las comparaciones.
- Datos incompletos: no se publican parámetros totales verificados, contexto, cuantizaciones ni requisitos de hardware; cualquier estimación de despliegue debe validarse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft
- Dataset de evaluación ban: https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluación ban (reinstanciación pro1): https://huggingface.co/datasets/sanggusti/gsm8k-ban-pro1
- Dataset de evaluación inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
