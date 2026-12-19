# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6` es un adaptador LoRA de ajuste supervisado (SFT) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste con preferencias nativas en el que se entrena con el idioma javanés (`jv`). El checkpoint corresponde a la configuración `s01c_language_medium`, método RFT-SFT con LoRA, semilla 66, y se entrenó sobre el conjunto `sanggusti/gsm8k-jv-rft` (395 filas, revisión fijada).

El objetivo es evaluar si el ajuste fino con preferencias sobre un modelo base multilingüe de 3 000 millones de parámetros mejora el rendimiento en aritmética escolar traducida a una lengua de bajos recursos como el javanés. La evaluación publicada con el scorer `numeric_match_locale` (temperatura 0,0, 2048 tokens máximos) reporta una precisión de 0,3404 con intervalo de confianza Wilson del 95 % [0,315, 0,366] sobre 1319 ejemplos del conjunto `sanggusti/gsm8k-jv`.

Se trata de un artefacto de investigación con 147 descargas y 0 likes en el momento de la consulta, sin referencias base comparativas en la matriz de evaluación del autor, por lo que su utilidad práctica se limita a reproducir o ampliar el estudio y no a un despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA sobre `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3B en el modelo base; el adaptador LoRA tiene r=16 con alpha=32 sobre todos los módulos lineales (no se publica el recuento exacto de parámetros del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; heredada del modelo base Llama 3.2 3B Instruct (128 000 tokens según la documentación de Meta, no verificada en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanés (`jv`) como idioma de entrenamiento; el modelo base soporta multilingüe (no se detalla en la card) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA), librería `transformers` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 entrenado sobre todos los módulos lineales del transformer (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) de `meta-llama/Llama-3.2-3B-Instruct`. El entrenamiento usa SFT con preferencias (RFT-SFT), 3 épocas, batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, max grad norm 1,0, dropout LoRA 0,05 y `train_on_inputs=True`. La semilla es 66.

Los datos provienen de `sanggusti/gsm8k-jv-rft` en la revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`, con 395 filas y cobertura 0,395. El conjunto es una traducción al javanés de GSM8K con formato de preferencia (RFT). No se especifica el número de tokens totales ni la composición exacta del dataset más allá de esa referencia. No hay innovaciones técnicas destacadas adicionales (no se menciona decodificación especulativa, atención lineal ni modos de razonamiento extendido).

## Capacidades

- Generación de texto conversacional en javanés y, por herencia del modelo base, en otros idiomas.
- Razonamiento aritmético de nivel escolar (GSM8K) en javanés, con precisión medida de 0,3404 sobre 1319 ejemplos.
- Resolución de problemas matemáticos de varios pasos con formato de cadena de razonamiento, siempre que el prompt siga la plantilla de chat de Llama 3.2.
- Capacidad multilingüe heredada del modelo base, aunque el ajuste fino está especializado en `jv`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la model card.
- No se documenta ninguna capacidad especial adicional (thinking mode, vision, audio).

## Casos de uso

- Investigación sobre ajuste con preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar RFT-SFT con otras estrategias (DPO, ORPO, SFT puro) sobre el mismo conjunto `sanggusti/gsm8k-jv-rft`.
- Evaluación comparativa de traductores y modelos en javanés: se puede usar como baseline de 3B parámetros al medir precisión en GSM8K-jv frente a modelos más grandes o multilingües.
- Docencia y experimentación académica: el tamaño de 3B y la licencia MIT permiten ejecutarlo en una GPU de consumo para estudiar el efecto del ajuste LoRA en un idioma específico.
- Generación de explicaciones matemáticas en javanés: el modelo produce cadenas de razonamiento paso a paso que pueden revisarse cualitativamente para analizar errores típicos en aritmética escolar.
- Prototipado de asistentes educativos en javanés: como prueba de concepto para tutores de matemáticas de primaria, siempre que se acepte la precisión limitada (≈34 %) y se añada verificación externa.
- Análisis de sesgos y errores de traducción: al estar entrenado sobre un dataset traducido, permite estudiar cómo los artefactos de traducción afectan al razonamiento numérico del modelo.
- Reproducción de experimentos: los hiperparámetros, revisiones de dataset y configuración de la serie están publicados, lo que facilita replicar el entrenamiento con otras semillas o tamaños de LoRA.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3404 [0,315, 0,366] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |

El scorer empleado es `numeric_match_locale` (coincidencia numérica con configuración regional), con temperatura de decodificación 0,0 y 2048 tokens máximos. Los intervalos son Wilson al 95 %. No hay referencia base disponible en la matriz de evaluación del autor, por lo que no se puede calcular la mejora respecto al modelo sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo base de 3B parámetros, en fp16 se requieren aproximadamente 6-7 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB; estos valores son estimaciones generales, no datos publicados para este checkpoint.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, así como en A100, H100 o L4 para despliegue.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con al menos 8 GB de VRAM en fp16 o 4 GB en cuantización de 4 bits, aunque no se ha verificado para este adaptador concreto.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), y en principio cualquier runtime compatible con Llama 3.2 3B tras fusionar el adaptador LoRA con el modelo base (llama.cpp, Ollama, vLLM), aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6` | 3B (base) + LoRA r=16 | no disponible (heredado de Llama 3.2 3B) | 0,3404 [0,315, 0,366] (n=1319) | MIT | Hugging Face, 147 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base sin ajustar) | 3B | 128 000 tokens (según Meta) | no evaluado en la card (marcado como "?") | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B (base) + LoRA | no disponible | no disponible | MIT | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada más allá del propio checkpoint y su base.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope", por lo que no está pensado para producción.
- Precisión limitada: 0,3404 en GSM8K-jv implica que aproximadamente dos de cada tres problemas se resuelven incorrectamente; no es fiable como tutor matemático sin verificación.
- Sin referencia base: no se publica el rendimiento del modelo sin ajustar en la misma evaluación, por lo que no se puede atribuir la mejora al ajuste LoRA.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre un dataset traducido al javanés puede heredar sesgos del corpus de traducción y de GSM8K original.
- Riesgo de alucinación: presente como en cualquier modelo de 3B parámetros; el modo de evaluación con temperatura 0,0 reduce la variabilidad pero no elimina errores de razonamiento.
- Limitaciones de idioma: el ajuste está especializado en `jv`; el rendimiento en otros idiomas no se ha medido y puede degradarse respecto al modelo base.
- Restricciones de licencia: el adaptador se publica con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, con restricciones de uso comercial y de redistribución que deben respetarse al combinar ambos.
- Tamaño del repo: 6,5 GB, lo que sugiere que el repositorio puede incluir pesos fusionados o artefactos adicionales no detallados en la card.
- No se documentan tipos de cuantización soportados ni requisitos de hardware verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
