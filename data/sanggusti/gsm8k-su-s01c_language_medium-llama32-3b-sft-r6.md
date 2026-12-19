# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r6` es un checkpoint de ajuste fino mediante LoRA y RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Lo publica el usuario sanggusti como artefacto de investigación dentro de un estudio denominado "native-preference-tuning" (configuración `s01c_language_medium`), con el objetivo de evaluar el rendimiento en tareas matemáticas (GSM8K) en la lengua `su`, etiquetada en la model card como idioma de bajos recursos dentro del conjunto de lenguas indonesias.

El modelo no introduce una arquitectura nueva: hereda la del Llama 3.2 3B Instruct (transformer denso, ~3.200 millones de parámetros, contexto de 128.000 tokens según la especificación del modelo base de Meta) y añade un adaptador LoRA entrenado sobre 390 filas del dataset `sanggusti/gsm8k-su-rft`. La relevancia es metodológica más que de producto: sirve como punto de comparación reproducible para medir el efecto del ajuste de preferencias nativo en idiomas de bajos recursos, con evaluación numérica estandarizada y semillas fijas.

El checkpoint se distribuye con licencia MIT, en formato safetensors para `transformers`, y está orientado exclusivamente a investigación. No está pensado para despliegue en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), ajuste fino con adaptador LoRA |
| Parametros totales | No disponible con verificación (base declarado: Llama 3.2 3B Instruct, ~3.200 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | `su` (declarado en la model card); el resto de idiomas del base no se documenta |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 6,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer denso de la familia Llama 3.2 con atención estándar, RoPE y tokenizador BPE. Sobre él se aplica un adaptador LoRA con rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos entrenables `all-linear`, cubriendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realiza con `train_on_inputs=True`, optimizador con `learning_rate=0.0002`, scheduler coseno (`scheduler_num_cycles=0.5`), `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y 3 épocas con `batch_size=4`.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-su-rft` (revisión `aea949aa...`), con 390 filas y una cobertura declarada de 0,390. El método se denomina RFT-SFT: generación de respuestas candidatas, filtrado por recompensa (rejection sampling) y posterior ajuste supervisado. La evaluación se realiza con el scorer `numeric_match_locale` a temperatura 0,0 y `max_tokens=2048`, sobre el conjunto `sanggusti/gsm8k-su` (revisión `f1708e79`), con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto conversacional en el idioma `su`, heredada del ajuste instructivo del modelo base.
- Resolución de problemas aritméticos de tipo GSM8K mediante razonamiento paso a paso, con evaluación por coincidencia numérica.
- Ajuste específico de preferencias orientado a respuestas numéricamente correctas en tareas matemáticas.
- Capacidad multilingüe residual del modelo base (Llama 3.2 3B Instruct cubre varios idiomas), aunque no está documentada ni evaluada en la model card.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento explícito en la información disponible.
- No se documentan capacidades de visión, audio ni multimodalidad (el base es solo texto).

## Casos de uso

- Investigación sobre ajuste de preferencias en idiomas de bajos recursos: el checkpoint permite reproducir el efecto de RFT-SFT con semilla fija (seed 66) frente a otros brazos del estudio `s01c_language_medium`, sirviendo como línea base para comparar métodos de alineación en lengua `su`.
- Evaluación comparativa de modelos matemáticos en GSM8K traducido: con 1.319 ejemplos de evaluación y métrica `numeric_match_locale`, es adecuado para medir la caída de precisión al transferir capacidades numéricas a un idioma de bajos recursos.
- Estudio de adaptadores LoRA reutilizables: al ser un adaptador de rango 16 sobre Llama 3.2 3B, puede fusionarse o intercambiarse en pipelines de investigación para analizar el impacto de hiperparámetros concretos (`lora_r`, `lora_alpha`, módulos objetivo).
- Docencia y reproducción de experimentos: el repositorio incluye configuración de serie, pines de revisión de datasets y exportaciones de evaluación, lo que facilita la replicación en entornos académicos.
- Generación de respuestas matemáticas en indonesio/su para prototipos de tutores educativos, siempre que se valide la calidad con evaluaciones adicionales antes de cualquier uso real.
- Análisis de robustez y sesgos en modelos pequeños: el tamaño de 3B permite ejecutar experimentos de ablación en una sola GPU consumer, lo que resulta útil para estudiar sensibilidad a la cuantización y a la longitud de contexto.
- Base para experimentos de destilación o ajuste posterior: el checkpoint puede servir como punto de partida para nuevos ciclos de SFT o DPO en el mismo idioma sin partir del modelo original.

## Benchmarks y rendimiento

La model card reporta una única evaluación principal:

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| su | native, contrast base | 0,3275 [0,303; 0,353] (Wilson 95 %) | 1319 | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K en inglés u otras métricas) en la información disponible. Tampoco se proporciona la referencia del modelo base, por lo que no es posible calcular la mejora atribuible al ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa del modelo base Llama 3.2 3B Instruct, en fp16 rondaría 6-7 GB y en cuantización de 4 bits aproximadamente 2-3 GB; estos valores no están verificados para este checkpoint concreto.
- GPU recomendadas: no especificadas por el autor. Por tamaño del base, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, así como en A100, H100 o L40S para despliegues con mayor concurrencia.
- Compatibilidad con GPU consumer: previsiblemente sí, dado el tamaño del modelo base, aunque no está confirmado en la documentación.
- Opciones de despliegue: el repo es compatible con `transformers` y `text-generation-inference` (etiqueta `endpoints_compatible`). No se publican pesos GGUF ni integraciones con Ollama o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `su` (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r6 | ~3.200 M (base) | No disponible (base: 128.000) | 0,3275 (n=1319) | MIT | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct | ~3.200 M | 128.000 | No disponible | Llama 3.2 Community License | Hugging Face, safetensors |
| Otros brazos del estudio `s01c_language_medium` | ~3.200 M (base) | No disponible | No disponible en esta ficha | MIT (previsiblemente) | Hugging Face |

No se dispone de datos comparativos con otros modelos ajustados en `su` en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance; no está validado para producción.
- Precisión limitada: 0,3275 sobre 1.319 ejemplos indica que aproximadamente dos de cada tres respuestas numéricas no coinciden con la referencia, lo que supone un riesgo alto de respuestas incorrectas en tareas matemáticas.
- Riesgo de alucinación: inherente al modelo base Llama 3.2 3B Instruct y no mitigado de forma específica en este ajuste.
- Cobertura de datos reducida: el entrenamiento se realizó sobre 390 filas, lo que limita la generalización más allá del dominio GSM8K y del idioma `su`.
- Idiomas: solo se documenta `su`; no hay evaluación de otros idiomas del base, por lo que el ajuste podría degradar el rendimiento multilingüe original.
- Licencia: el checkpoint se publica con MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License; conviene revisar la compatibilidad de ambos marcos antes de un uso comercial.
- Ausencia de cuantizaciones oficiales: no se publican versiones GGUF, AWQ ni GPTQ, lo que complica el despliegue en entornos con recursos limitados.
- Sin datos de sesgo ni de seguridad: no se documentan evaluaciones de sesgo, toxicidad ni robustez adversarial.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r6
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su
