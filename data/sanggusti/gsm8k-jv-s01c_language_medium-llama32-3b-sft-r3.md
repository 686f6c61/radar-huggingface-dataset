# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de ajuste fino mediante LoRA (SFT con datos de preference tuning, RFT-SFT) publicado por el usuario `sanggusti` sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Pertenece a un estudio de investigación sobre ajuste con preferencias nativas en un idioma de bajos recursos, el javanés (`jv`), y se entrenó con el conjunto de datos `sanggusti/gsm8k-jv-rft` (395 filas), una adaptación al javanés del benchmark matemático GSM8K.

El modelo resuelve un problema acotado: mejorar el rendimiento en tareas de razonamiento aritmético planteadas en javanés sobre un modelo base de 3 000 millones de parámetros, mediante un ajuste ligero con LoRA (r=16, alpha=32, módulos lineales completos). Su relevancia es experimental: sirve como artefacto reproducible de una serie de experimentos (`s01c_language_medium`, semilla 33) para estudiar cómo el ajuste supervisado con datos de preferencia afecta a idiomas con poca representación en los corpus de entrenamiento.

Es un modelo de investigación con 121 descargas y sin likes en el momento de la consulta, licencia MIT y formato safetensors para `transformers`. El repositorio ocupa 6,5 GB, coherente con pesos en precisión alta del modelo base más los adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, ajustado con LoRA) |
| Parametros totales | 3B (modelo base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | javanes (`jv`) como idioma de entrenamiento; el modelo base soporta multilingue, pero no se documenta aqui |
| Licencia | MIT |
| Formato de pesos | safetensors (`transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3 000 millones de parámetros con atención causal estándar. Sobre él se aplicó un ajuste fino supervisado con LoRA (RFT-SFT) con los siguientes hiperparámetros: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, módulos objetivo `['down_proj', 'o_proj', 'gate_proj', 'q_proj', 'up_proj', 'k_proj', 'v_proj']` (todos los lineales), `batch_size=4`, `learning_rate=2e-4`, 3 épocas, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`.

Los datos de entrenamiento son `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y una cobertura de 0,395. Se trata de un conjunto derivado de GSM8K adaptado al javanés con señales de preference tuning (RFT). No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de esas 395 filas. La evaluación se realizó con el scorer `numeric_match_locale` a temperatura 0,0 y `max_tokens=2048`, sobre el conjunto `sanggusti/gsm8k-jv@2b92d78b`.

## Capacidades

- Generación de texto conversacional en javanés (`jv`), heredada del ajuste sobre Llama 3.2 3B Instruct.
- Razonamiento aritmético y resolución de problemas matemáticos de estilo GSM8K en javanés (objetivo principal del ajuste).
- Capacidad multilingüe residual del modelo base Llama 3.2 3B, aunque el ajuste se centra en javanés.
- Soporte de conversación multi-turno (formato instruct del modelo base).
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.
- No se documenta una etiqueta think ni modo de pensamiento explícito.

## Casos de uso

- Investigación en ajuste de idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 33, configuración `s01c_language_medium`) para estudiar el efecto del RFT-SFT con LoRA en javanés frente a otros métodos o semillas.
- Evaluación de razonamiento matemático en javanés: permite medir precisión con `numeric_match_locale` sobre `sanggusti/gsm8k-jv` y comparar contra el modelo base u otros checkpoints de la serie.
- Generación de respuestas educativas en javanés: el modelo puede resolver problemas aritméticos escolares planteados en javanés, útil para prototipos de tutores matemáticos en esa lengua.
- Fine-tuning posterior: al ser un adaptador LoRA sobre Llama 3.2 3B Instruct con licencia MIT, puede reutilizarse como punto de partida para experimentos adicionales de ajuste en javanés o en otros idiomas indonesios.
- Benchmarking de pipelines de evaluación: sirve para validar infraestructura de evaluación multilingüe (scorers numéricos por locale, exportaciones de logs) en un entorno de investigación.
- Estudio de degradación/transferencia multilingüe: permite analizar si el ajuste en javanés degrada capacidades del modelo base en inglés u otros idiomas, un caso de uso típico de artefactos de investigación como este.
- Despliegue experimental con TGI: el tag `text-generation-inference` y `endpoints_compatible` indica que puede servirse con Text Generation Inference para pruebas internas de latencia y calidad.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3343 [0,309, 0,360] (Wilson 95 %) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-jv@2b92d78b` |

El autor indica que no hay referencia del modelo base disponible ("No base reference available (dev evals outside the matrix)"), por lo que no se puede calcular la mejora frente a `meta-llama/Llama-3.2-3B-Instruct`. La evaluación se hizo con `numeric_match_locale`, temperatura 0,0 y `max_tokens=2048`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato del autor. Para un modelo de 3B en safetensors (fp16/bf16) se requiere aproximadamente 6-7 GB de VRAM; en cuantización de 8 bits, unos 3,5-4 GB; en 4 bits, unos 2-2,5 GB. Estas cifras son estimaciones genéricas basadas en el tamaño del modelo base, no datos publicados por el autor.
- GPU recomendadas: no documentadas por el autor. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100, H100 o L4 para servir con mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más en fp16, y en GPUs de 4-6 GB con cuantización, aunque no está verificado por el autor.
- Opciones de despliegue: `transformers` (librería declarada), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`). No se documenta compatibilidad con llama.cpp, Ollama ni vLLM en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3` | 3B (base Llama 3.2 3B) | no disponible | 0,3343 en `gsm8k-jv` (n=1319) | MIT | Hugging Face, 121 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B | no disponible en esta ficha | no evaluado en `gsm8k-jv` segun el autor | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B | no disponible | no disponible | MIT | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; la única comparación posible es con el modelo base, para el que el autor no aporta referencia.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para producción.
- Riesgo de alucinación: como todo modelo de 3B ajustado con datos limitados (395 filas), puede generar razonamientos plausibles pero incorrectos, especialmente fuera del dominio matemático de GSM8K.
- Cobertura de datos muy reducida: el dataset de entrenamiento tiene 395 filas y cobertura 0,395, lo que limita la generalización a otros dominios o variantes del javanés.
- Sesgos: no se documentan sesgos específicos, pero el ajuste sobre un corpus pequeño de un idioma de bajos recursos puede amplificar sesgos del modelo base y de la traducción del dataset.
- Limitaciones de idioma: el ajuste se centra en javanés (`jv`); el rendimiento en otros idiomas indonesios o en inglés no está evaluado y podría degradarse respecto al modelo base.
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia (Llama 3.2 Community License), cuyos términos pueden aplicar al uso derivado; conviene revisarlos antes de un uso comercial.
- Sin referencia del modelo base: no hay delta publicado frente a `Llama-3.2-3B-Instruct`, por lo que no se puede confirmar que el ajuste mejore al base en `gsm8k-jv`.
- Sin datos de cuantización ni de despliegue optimizado: no se documenta compatibilidad con llama.cpp, Ollama o vLLM, ni cifras de latencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
