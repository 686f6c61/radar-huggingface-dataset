# sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino mediante LoRA publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de investigación sobre ajuste por preferencias nativo (denominado en la model card como *native-preference-tuning study*, configuración `s01b_language_medium`), orientado a mejorar el rendimiento en razonamiento matemático en un idioma de bajos recursos: el javanés (`jv`). El ajuste se realizó con la técnica RFT-SFT (LoRA) sobre un subconjunto del dataset `sanggusti/gsm8k-jv-rft`.

El modelo hereda la arquitectura y el tamaño del Qwen3.5-2B, aunque la model card no especifica detalles propios de arquitectura, parámetros totales ni longitud de contexto. Su relevancia radica en que documenta un experimento reproducible con métricas concretas: mejora la precisión en javanés en +4,47 puntos porcentuales frente al modelo base (0,2798 frente a 0,2350) con un coste de regresión en inglés de -2,05 puntos (0,7703 frente a 0,7908). Es un artefacto de investigación, no un modelo de producción.

La licencia MIT y el formato estándar (safetensors con transformers) facilitan su inspección, pero el autor lo declara explícitamente como artefacto de investigación cuyo alcance debe consultarse en los informes del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B; detalles no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; tamaño del repo: 3,9 GB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería transformers, tag `qwen3_5_text`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA sobre `Qwen/Qwen3.5-2B`, un modelo de texto de la familia Qwen3.5 con 2 000 millones de parámetros nominales según su identificador. La model card no detalla la arquitectura interna del base (tipo de atención, normalización, etc.), por lo que debe consultarse la documentación de Qwen3.5-2B. El adaptador LoRA utiliza rango 16, alpha 32, dropout 0,05 y módulos objetivo lineales que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv` (típicas de mecanismos de estado o atención híbrida), además de `out_proj`.

El entrenamiento se realizó sobre el dataset `sanggusti/gsm8k-jv-rft` (revisión fijada `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y una cobertura de 0,395. Hiperparámetros: batch size 4, learning rate 2e-4, 3 épocas, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, grad norm 1,0, weight decay 0,0 y `train_on_inputs` activado. Semilla 22. El método declarado es RFT-SFT (Rejection Fine-Tuning seguido de SFT) sobre LoRA, con etiquetas de ajuste por preferencias en el contexto del estudio. No se indica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de su origen GSM8K en javanés.

## Capacidades

- Generación de texto conversacional en javanés e inglés (tag `conversational`).
- Razonamiento matemático de tipo GSM8K: resolución de problemas aritméticos verbales con respuesta numérica.
- Evaluación mediante coincidencia numérica (`numeric_match_locale`), lo que implica que el modelo produce respuestas numéricas finales evaluables.
- Capacidad multilingüe limitada: entrenado en javanés, con regresión medida en inglés.
- Ajuste por instrucciones mediante SFT conversacional.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso explícito, visión, audio ni modo de pensamiento (etiquetas think).
- No se documenta capacidad de agentes ni decodificación especulativa.

## Casos de uso

- Investigación sobre ajuste fino en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (misma semilla, misma configuración `s01b_language_medium`) para estudiar el equilibrio entre mejora en javanés y olvido catastrófico en inglés.
- Evaluación de métodos de preferencia (RFT-SFT) frente a SFT puro: permite replicar el experimento con el dataset `sanggusti/gsm8k-jv-rft` y comparar deltas con el modelo base Qwen/Qwen3.5-2B.
- Benchmarking de razonamiento matemático en javanés: útil para medir la precisión alcanzable con modelos de 2B en problemas GSM8K adaptados al javanés (precisión observada del 27,98 %).
- Estudio de regresión multilingüe: la métrica en inglés (77,03 % frente a 79,08 % del base) permite cuantificar el coste del ajuste específico de idioma.
- Punto de partida para ajustes posteriores sobre LoRA: al ser un adaptador de rango 16 sobre módulos lineales, puede fusionarse o servir de inicialización en estudios de curricula de idioma.
- Docencia y formación en NLP para lenguas de Indonesia: ejemplo práctico de flujo completo (dataset, hiperparámetros, evaluación Wilson 95 %) para investigadores que trabajan con javanés.
- No es adecuado como modelo de producción para atención al cliente ni generación de código, dado su carácter de artefacto de investigación y su precisión modesta.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens. Intervalos de confianza Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; el delta es en puntos de precisión.

| Evaluación | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7703 [0,747, 0,792] | 1319 | 0,7908 | -2,05 | `sanggusti/gsm8k-en@675872dd` |
| jv | Nativo (idioma de entreno y evaluación coinciden) | 0,2798 [0,256, 0,305] | 1319 | 0,2350 | +4,47 | `sanggusti/gsm8k-jv@2b92d78b` |
| jv (pro1) | Nativo en la reinstanciación pro1 | 0,2631 [0,240, 0,288] | 1319 | 0,2085 | +5,46 | `sanggusti/gsm8k-jv-pro1@7c93d442` |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base tiene 2 000 millones de parámetros nominales y el repo pesa 3,9 GB, lo que sugiere pesos en precisión completa o bf16; en fp16 ocuparía aproximadamente 4 GB solo de pesos, más KV cache no cuantificada.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs consumer con 8-12 GB de VRAM en fp16 y en menos en cuantización de 4-8 bits.
- Cabe en GPU consumer: probablemente sí (RTX 3060 12 GB, RTX 4070, RTX 4090) por el tamaño nominal de 2B, aunque no está verificado.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según tag `endpoints_compatible`. No se documentan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA, requeriría fusión previa o carga del adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (sanggusti) | No verificado (base Qwen3.5-2B, 2B nominales) | No disponible | jv: 0,2798; en: 0,7703 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B nominales | No disponible | jv: 0,2350; en: 0,7908 | No disponible en la fuente | Hugging Face |
| Otros ajustes LoRA de Qwen3.5-2B para javanés | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre alternativas comparables del mismo autor o de otros modelos de 2B ajustados para GSM8K en javanés.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope". No está validado para producción.
- Precisión absoluta baja en la tarea objetivo: 27,98 % en javanés, aun siendo una mejora de +4,47 puntos sobre el base (23,50 %).
- Regresión en inglés: -2,05 puntos porcentuales (de 79,08 % a 77,03 %), lo que indica olvido de capacidades previas.
- Tamaño del dataset pequeño: 395 filas, cobertura 0,395, lo que limita la generalización.
- Sesgos no evaluados: no hay análisis de sesgos, toxicidad ni alucinación documentado.
- Contexto y límites de idioma: la longitud de contexto no está publicada; solo se ha entrenado y evaluado en javanés e inglés.
- Carga de adaptador: el checkpoint es un LoRA; su uso requiere fusionar o cargar el adaptador sobre Qwen/Qwen3.5-2B o seguir el formato indicado por la librería `transformers`.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener sus propios términos que deben verificarse antes de uso comercial.
- El recuento de parámetros del repo no está verificado; no debe inferirse VRAM exacta a partir del tamaño del repo (3,9 GB).

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r2
- Dataset de entrenamiento: `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`)
- Dataset de evaluación (javanés): `sanggusti/gsm8k-jv@2b92d78b`
- Dataset de evaluación (javanés pro1): `sanggusti/gsm8k-jv-pro1@7c93d442`
- Dataset de evaluación (inglés): `sanggusti/gsm8k-en@675872dd`
- Modelo base: `Qwen/Qwen3.5-2B`
- Resultado de búsqueda web no relacionado con el modelo: https://play.google.com/store/apps/details?id=com.fenls.wordsmarketingenglishandpr&hl=en-US
