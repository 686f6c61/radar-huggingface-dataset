# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`gsm8k-en-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de investigación publicado por el usuario `sanggusti`, consistente en un ajuste fino mediante LoRA (RFT-SFT) sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio denominado "native-preference-tuning" (configuración `s01c_language_medium`, semilla 11) orientado a evaluar el rendimiento en razonamiento matemático (GSM8K) en inglés y su transferencia a idiomas de bajos recursos de Indonesia (indonesio, javanés, minangkabau y sundanés).

El modelo resuelve el problema de especializar un LLM pequeño (3B parámetros) en tareas aritméticas de varios pasos mediante datos de tipo RFT (rejection fine-tuning) y preferencias, manteniendo el checkpoint resultante en formato LoRA fusionable sobre la arquitectura Llama 3.2. Es relevante como artefacto reproducible de investigación: documenta hiperparámetros completos, revisión exacta del dataset (914 filas de `sanggusti/gsm8k-en-rft`) y métricas de evaluación con intervalos de confianza Wilson al 95 % en cinco idiomas.

El checkpoint se distribuye con licencia MIT, en formato safetensors y compatible con `transformers` y text-generation-inference. No obstante, el autor lo etiqueta explícitamente como "research artifact", por lo que su uso en producción debe considerarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se debe inferir del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (entrenamiento y evaluación nativa); evaluación de transferencia a indonesio, javanés, minangkabau y sundanés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con atención causal estándar. Sobre él se aplica un ajuste fino con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo lineales completos (`gate_proj`, `down_proj`, `v_proj`, `q_proj`, `up_proj`, `o_proj`, `k_proj`). El entrenamiento usa `train_on_inputs=True`, lo que implica que la pérdida se calcula también sobre los tokens de entrada del prompt.

Los hiperparámetros documentados son: `batch_size=4`, `learning_rate=2e-4`, programador coseno (`lr_scheduler_type=cosine`) con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `min_lr_ratio=0.0` y 3 épocas. El conjunto de entrenamiento es `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y cobertura 0.914. El método se describe como RFT-SFT (rejection fine-tuning seguido de SFT) dentro de un estudio de "native-preference-tuning", aunque la model card no detalla la composición exacta del dataset ni si hubo etapas adicionales de DPO/RLHF.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento matemático de varios pasos sobre problemas de tipo GSM8K (aritmética elemental con enunciados en lenguaje natural).
- Evaluación de transferencia cross-lingüe: el checkpoint se ha evaluado con anclaje en inglés sobre problemas traducidos a indonesio, javanés, minangkabau y sundanés.
- Decodificación determinista documentada (`temperature=0.0`, `max_tokens=2048`) para evaluación reproducible.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación comparativa de ajuste fino con LoRA: este checkpoint sirve como punto de referencia reproducible (semilla 11) para medir el efecto de RFT-SFT sobre un modelo base de 3B en tareas matemáticas, comparando contra otras semillas y configuraciones del mismo estudio.
- Investigación en transferencia cross-lingüe: permite analizar cómo un ajuste entrenado solo en inglés degrada o preserva el rendimiento aritmético cuando los enunciados se presentan en indonesio, javanés, minangkabau o sundanés, con métricas y intervalos Wilson ya calculados.
- Estudio de idiomas de bajos recursos: útil para investigadores que necesitan un baseline documentado sobre GSM8K traducido a lenguas minoritarias de Indonesia antes de entrenar modelos específicos.
- Reproducción de experimentos de preferencias: los hiperparámetros, revisión de dataset y configuración de la serie están documentados, lo que permite replicar el entrenamiento en un entorno con una sola GPU consumer.
- Benchmarking de pipelines de evaluación: el scorer `numeric_match_locale` y los datos de evaluación pineados (`gsm8k-en@7b1298ef`, `gsm8k-id@4123fdb5`, etc.) permiten validar herramientas de evaluación numérica multi-idioma.
- Docencia y formación: como ejemplo práctico de ajuste LoRA sobre Llama 3.2 3B con presupuesto de cómputo reducido, ilustrando el flujo completo de SFT con `transformers` y evaluación con intervalos de confianza.
- Prototipado de asistentes matemáticos en inglés: para demos internas de resolución de problemas aritméticos de primaria, siempre que se acepte el estado de "research artifact" y no se use en producción crítica.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, decodificación `temperature=0.0`, `max_tokens=2048`, intervalos Wilson al 95 %. No hay referencia del modelo base disponible en la matriz de evaluación (columna Base = "?").

| Eval | Condición | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | nativa, contraste base | 0.7582 [0.734, 0.780] | 1319 | ? | ? |
| id | anclaje inglés, contraste base | 0.6020 [0.575, 0.628] | 1319 | ? | ? |
| jv | anclaje inglés, contraste base | 0.2456 [0.223, 0.270] | 1319 | ? | ? |
| min | anclaje inglés, contraste base | 0.2600 [0.237, 0.284] | 1319 | ? | ? |
| su | anclaje inglés, contraste base | 0.2547 [0.232, 0.279] | 1319 | ? | ? |

Los datos muestran una caída pronunciada al pasar del inglés (75,8 %) al indonesio (60,2 %) y una caída mayor hacia las lenguas regionales (24-26 %), coherente con un ajuste realizado exclusivamente en inglés. No se dispone de comparación con el modelo base ni con otros checkpoints del estudio en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repositorio es de 6,5 GB y el modelo base es Llama 3.2 3B Instruct; a título orientativo, un modelo de 3B en fp16 requiere del orden de 6-7 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no documentadas en la información disponible. Por el tamaño del modelo base (3B), cabría esperar ejecución en GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090 en fp16, y en GPUs de datacenter (A100, H100) para mayor throughput, pero no hay confirmación explícita.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo base, aunque no está verificado en la model card.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documentan soportes para vLLM, llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r1` (este) | No verificado (base 3B) | No disponible | en: 0.7582; id: 0.6020; jv/min/su: ~0.25 | MIT | Hugging Face (93 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B | 128K (según ficha oficial de Meta, no en la información proporcionada) | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible en esta ficha | MIT (presumible) | No disponible |

La comparativa con alternativas de la misma categoría (modelos de 3B ajustados para GSM8K) no está disponible en la información proporcionada; no se han encontrado datos de benchmarks de modelos comparables en la búsqueda.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo etiqueta explícitamente como "Research artifact; see the study reports for scope", por lo que no está pensado para uso en producción sin validación adicional.
- Riesgo de alucinación: heredado del modelo base Llama 3.2 3B Instruct; no se documentan mitigaciones específicas.
- Degradación cross-lingüe severa: la precisión cae de 75,8 % en inglés a 24-26 % en javanés, minangkabau y sundanés, y a 60,2 % en indonesio; no debe asumirse competencia multilingüe real.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base.
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, cuyos términos pueden imponer condiciones adicionales al uso comercial y a la redistribución; conviene revisar ambos textos antes de desplegar.
- Contexto e idiomas: la longitud de contexto efectiva no está documentada en la ficha; el entrenamiento y la evaluación nativa son solo en inglés.
- Sin referencias del modelo base: la tabla de evaluación muestra "?" en las columnas Base y Delta, por lo que no se puede cuantificar la mejora atribuible al ajuste.
- Recuento de parámetros no verificado: no se debe inferir el tamaño del modelo ni la VRAM a partir del tamaño del repositorio (6,5 GB).
- No se documenta soporte de tool calling, agentes, visión ni modo de razonamiento extendido; no asumir estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluación citados: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-su` (repositorios de Hugging Face bajo el usuario `sanggusti`)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
