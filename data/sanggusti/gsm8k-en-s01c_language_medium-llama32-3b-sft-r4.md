# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`gsm8k-en-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint de ajuste fino mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` dentro de un estudio de *native-preference-tuning* (configuración `s01c_language_medium`, semilla 44). El modelo se entrena con el método RFT-SFT (rejection fine-tuning seguido de SFT) sobre el conjunto `sanggusti/gsm8k-en-rft` (914 filas), orientado a mejorar el razonamiento aritmético en inglés y a evaluar la transferencia a idiomas de bajos recursos (indonesio, javanés, minangkabau y sundanés).

Se trata de un artefacto de investigación, no de un modelo de producción: su interés radica en servir como punto de comparación controlado para estudiar cómo el ajuste fino en una única lengua (inglés) afecta al rendimiento en tareas matemáticas en otras lenguas. El modelo base es un transformer denso de 3B parámetros con una ventana de contexto de 128 000 tokens (dato del modelo base, no verificado en esta ficha).

La relevancia actual es metodológica: documenta de forma reproducible hiperparámetros, revisiones de dataset y métricas con intervalos de Wilson, lo que facilita la replicación en estudios de transferencia lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2, adaptador LoRA sobre Llama-3.2-3B-Instruct) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama-3.2-3B-Instruct declara 128 000 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (campo `language: [en]`); evaluación cruzada en indonesio, javanés, minangkabau y sundanés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer denso con atención por grupos (GQA) y RoPE. El ajuste se realiza con LoRA de rango 16, `lora_alpha` 32 y `lora_dropout` 0.05 sobre todos los módulos lineales (`gate_proj`, `o_proj`, `v_proj`, `k_proj`, `down_proj`, `up_proj`, `q_proj`). El entrenamiento usa 3 épocas, `batch_size` 4, tasa de aprendizaje 2e-4 con scheduler coseno (0.5 ciclos), `warmup_ratio` 0.03, `weight_decay` 0.0 y `max_grad_norm` 1.0, con `train_on_inputs=True`.

Los datos provienen de `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y cobertura 0.914. El método se etiqueta como RFT-SFT: selección de respuestas correctas (rejection fine-tuning) seguida de ajuste supervisado. No se documenta en la información disponible el uso de RLHF, DPO ni datos adicionales de preentrenamiento o instrucción.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K en inglés (precisión de 0.7506 en la evaluación nativa).
- Capacidad parcial de resolver problemas matemáticos en indonesio (0.6020) y muy limitada en javanés (0.2373), minangkabau (0.2654) y sundanés (0.2441).
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento se limita a SFT sobre GSM8K en inglés.
- Capacidades multilingües: limitadas al inglés como lengua de entrenamiento; el resto de lenguas aparecen solo en evaluación.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre transferencia lingüística: el modelo sirve como punto de control en experimentos que miden cuánto retiene un ajuste fino en inglés las habilidades matemáticas en indonesio y lenguas regionales, usando las métricas ya publicadas (0.6020 en indonesio frente a 0.7506 en inglés).
- Reproducción de estudios de preferencia nativa: al documentar hiperparámetros, revisión de dataset y semilla, permite replicar exactamente el checkpoint y comparar con otras configuraciones de la serie `s01c_language_medium`.
- Evaluación de técnicas LoRA en modelos pequeños: es un caso concreto de LoRA de rango 16 sobre todos los módulos lineales de un modelo de 3B, útil para medir el coste y el beneficio de esa configuración.
- Docencia y formación en ajuste fino: el modelo ilustra un flujo completo (dataset, RFT, SFT con LoRA, evaluación con intervalos de Wilson) con todos los parámetros expuestos.
- Generación de respuestas matemáticas en inglés en entornos de prueba: con decodificación determinista (temperatura 0.0) y hasta 2048 tokens, puede usarse como baseline para comparar modelos más grandes en tareas GSM8K.
- Análisis de sesgos lingüísticos: la diferencia de precisión entre inglés y javanés (0.7506 frente a 0.2373) permite estudiar cómo el ajuste monolingüe degrada el rendimiento en lenguas de bajos recursos.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, decodificación a temperatura 0.0, máximo 2048 tokens e intervalos de confianza de Wilson al 95 %. No hay referencia del modelo base en la matriz de evaluación.

| Eval | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | nativa, contraste base | 0.7506 [0.727, 0.773] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |
| id | ancla inglesa, contraste base | 0.6020 [0.575, 0.628] | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |
| jv | ancla inglesa, contraste base | 0.2373 [0.215, 0.261] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |
| min | ancla inglesa, contraste base | 0.2654 [0.242, 0.290] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| su | ancla inglesa, contraste base | 0.2441 [0.222, 0.268] | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repositorio es de 6.5 GB, pero no se confirma si corresponde a los pesos completos en fp16, a los adaptadores LoRA o a ambos; no se infiere a partir de ese dato.
- GPU recomendadas: no disponibles. Para un modelo de 3B en fp16 se requeriría aproximadamente 6-8 GB de VRAM, pero este cálculo no está respaldado por datos del repositorio.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: la model card declara compatibilidad con `transformers` y `text-generation-inference` (etiqueta `endpoints_compatible`). No se documentan variantes GGUF ni soporte explícito de llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4` | no disponible (base 3B) | no disponible | 0.7506 en inglés; 0.6020 en indonesio | MIT | Hugging Face (110 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B | 128 000 tokens | no disponible en la información | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | MIT | no disponible |
| Modelos GSM8K de referencia de mayor tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está validado para uso en producción.
- Sesgo lingüístico severo: el ajuste se realiza solo en inglés y el rendimiento cae de 0.7506 a 0.2373-0.2654 en javanés, minangkabau y sundanés. No debe usarse para tareas matemáticas en esas lenguas.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo hereda el comportamiento del base Llama-3.2-3B-Instruct sin datos de mitigación.
- Contexto: la longitud de contexto efectiva tras el ajuste no está documentada.
- Licencia: el checkpoint se publica con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License; el uso comercial debe verificar el cumplimiento de ambas.
- Ausencia de referencia base: las métricas de evaluación no incluyen el valor del modelo base ("Base: ?"), por lo que no se puede cuantificar la mejora atribuible al ajuste fino.
- Sin datos de cuantización ni de despliegue en entornos de bajos recursos; el repositorio ocupa 6.5 GB, lo que puede limitar su uso en GPUs de consumo si contiene pesos completos.
- Idiomas declarados: solo inglés en el campo `language`; las etiquetas `indonesian-languages` y `low-resource` describen el contexto del estudio, no capacidades verificadas del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación (javanés): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (minangkabau): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (sundanés): https://huggingface.co/datasets/sanggusti/gsm8k-su
