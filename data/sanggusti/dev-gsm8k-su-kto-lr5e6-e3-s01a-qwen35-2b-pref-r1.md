# sanggusti/dev-gsm8k-su-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-su-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un adaptador LoRA afinado con KTO (Kahneman-Tversky Optimisation) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de ajuste de preferencias nativo (`s01a_language_medium`). El checkpoint está orientado a tareas de razonamiento matemático del benchmark GSM8K en idioma sundanés (`su`), un escenario de bajos recursos dentro del conjunto de lenguas indonesias.

El modelo se ha entrenado con KTO sobre el modelo base y se distribuye en formato safetensors para la librería transformers, con licencia MIT. El repo ocupa 3,9 GB y declara 92 descargas. Su relevancia radica en que documenta un caso concreto de preferencia-tuning multilingüe sobre una arquitectura Qwen3.5 de 2B, con métricas de exactitud numérica publicadas en sundanés e inglés, lo que permite evaluar la transferencia de capacidad matemática de un modelo pequeño a una lengua de bajos recursos.

Al tratarse de un checkpoint de desarrollo (pilot/smoke run), sus resultados deben interpretarse como exploratorios y no como un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (modelo base Qwen/Qwen3.5-2B); afinado mediante adaptador LoRA (KTO) |
| Parametros totales | No disponible (el recuento del repo es 3,9 GB sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador) |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo de entrenamiento; se evalúa también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un adaptador LoRA con rango `lora_r = 16`, `lora_alpha = 32` y `lora_dropout = 0.05`. Los módulos objetivo son `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv`, `up_proj`, `down_proj`, `v_proj`, `k_proj`, `o_proj`, `out_proj`, `q_proj` y `gate_proj`, lo que indica que se adaptan tanto las proyecciones de atención como las capas MLP y las proyecciones de estado del bloque. El método de afinado es KTO (preference tuning basado en Kahneman-Tversky), descrito en el estudio como ajuste de preferencias nativo.

Los datos de entrenamiento no están registrados en el repositorio para esta ejecución. Los datos de evaluación proceden de los conjuntos `sanggusti/gsm8k-su@f1708e79` y `sanggusti/gsm8k-en@7b1298ef`. No se documentan detalles de decodificación, intervalo de evaluación distinto al Wilson 95% ni referencias del modelo base, porque las evaluaciones de desarrollo quedan fuera de la matriz del estudio.

## Capacidades

- Generación de texto orientada a resolución de problemas matemáticos de tipo GSM8K.
- Razonamiento numérico multilingüe con mayor foco en sundanés (`su`) y evaluación comparativa en inglés (`en`).
- Conversación de un solo turno evaluada con el scorer `numeric_match_locale`.
- Sufijo `conversational` en las etiquetas del repo, lo que indica formato de chat.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades de visión o audio.
- No se documenta modo de razonamiento extendido (thinking) ni etiquetas think en la model card.

## Casos de uso

- Evaluación académica de transferencia de capacidad matemática a lenguas de bajos recursos: se usaría para medir exactitud numérica en GSM8K sundanés frente a inglés y cuantificar la brecha entre idiomas.
- Investigación en preference tuning (KTO) sobre modelos pequeños de 2B: el checkpoint sirve como punto de partida reproducible para comparar configuraciones de LoRA y métodos de preferencia.
- Generación de respuestas de aritmética de escuela primaria en sundanés para corpus de estudio: útil en experimentos controlados con el scorer `numeric_match_locale`.
- Análisis de brecha lingüística con datos alineados: al evaluarse sobre los mismos 1319 ejemplos en `su` y `en`, permite comparar el comportamiento del modelo en ambos idiomas con la misma métrica.
- Base para estudios de ablación de `lora_r` y `lora_alpha`: los hiperparámetros publicados permiten reproducir la configuración y compararla con variantes.
- Referencia para pipelines de evaluación con particiones de desarrollo: los intervalos de Wilson al 95% (0.298–0.348 para `su`, 0.777–0.821 para `en`) son un punto de partida para pruebas estadísticas de comparación.

## Benchmarks y rendimiento

El autor publica evaluaciones con el scorer `numeric_match_locale` sobre `sanggusti/gsm8k-su@f1708e79` y `sanggusti/gsm8k-en@7b1298ef`, con intervalos de Wilson al 95%:

| Evaluación | Condición | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| su | dev eval (fuera de la matriz) | 0.3222 [0.298, 0.348] | 1319 | no disponible | no disponible |
| en | dev eval (fuera de la matriz) | 0.7998 [0.777, 0.821] | 1319 | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- El tamaño real de los pesos no se ha verificado (el repositorio ocupa 3,9 GB); no se infiere la VRAM a partir del recuento de parámetros del repo.
- Para el modelo base Qwen/Qwen3.5-2B, la inferencia en precisión completa o fp16 requeriría aproximadamente 4-5 GB de VRAM, y en cuantización de 4 bits en torno a 1,5-2 GB; esta estimación es orientativa y no está confirmada en la model card.
- GPU recomendadas según el tamaño del base: RTX 4090, RTX 3090, A100 o H100 para inferencia con mayor margen de contexto.
- Cabe en GPU de consumo (RTX 3060 12 GB o superior) si se cuantiza el base a 4-8 bits.
- Opciones de despliegue: transformers con el adaptador LoRA sobre el modelo base; vLLM, llama.cpp u Ollama no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LoRA KTO sobre Qwen/Qwen3.5-2B) | no disponible (base 2B) | no disponible | GSM8K su 0.3222; en 0.7998 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | no disponible | no disponible | según Qwen (no disponible aquí) | Hugging Face |
| Modelos GSM8K sundanés alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparámetros aparte del adaptador no están registrados en el repo.
- No hay referencia del modelo base en la matriz de evaluación, por lo que no se puede cuantificar la mejora debida al afinado.
- Los datos de entrenamiento no están registrados, lo que impide auditar sesgos, composición y posibles filtraciones de evaluación.
- Exactitud en sundanés (0.3222) muy inferior a la de inglés (0.7998), lo que evidencia una fuerte brecha lingüística.
- Riesgo de alucinación numérica inherente a modelos pequeños en tareas aritméticas; el scorer `numeric_match_locale` solo valida coincidencia numérica.
- Licencia MIT para el adaptador, pero el uso comercial depende de la licencia del modelo base Qwen/Qwen3.5-2B, no verificada en esta ficha.
- No se documenta longitud de contexto, cuantizaciones probadas ni soporte de tool calling, agentes o visión.
- No hay datos de seguridad ni filtrado de toxicidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluación sundanés: `sanggusti/gsm8k-su@f1708e79` (referenciado en la model card)
- Conjunto de evaluación inglés: `sanggusti/gsm8k-en@7b1298ef` (referenciado en la model card)
