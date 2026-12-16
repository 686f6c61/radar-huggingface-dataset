# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de ajuste fino obtenido mediante RFT-SFT (LoRA) sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio denominado "native-preference-tuning" (configuración `s01c_language_medium`, semilla 33). No es un modelo base nuevo, sino un derivado experimental de 3B parámetros orientado a tareas de razonamiento aritmético del conjunto GSM8K en inglés.

El ajuste se realizó sobre 914 filas del dataset `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`) con LoRA de rango 16 aplicado a todos los módulos lineales, 3 épocas y tasa de aprendizaje 2e-4. El autor lo etiqueta explícitamente como artefacto de investigación ("Research artifact") y no publica información sobre licencia en la ficha de Hugging Face, aunque el README declara `license: mit`.

Su relevancia es limitada fuera del contexto del estudio: se trata de un experimento reproducible de ajuste fino con LoRA sobre un modelo pequeño, con evaluación en GSM8K en inglés y en varios idiomas de Indonesia como anclas de contraste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3B (heredados del modelo base; no se especifica en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (el modelo base Llama 3.2 3B soporta 128K tokens) |
| Tipos de cuantizacion | no disponible en la ficha (el base admite cuantizaciones estándar de Llama 3.2) |
| Idiomas soportados | inglés (según `language: [en]` del README); evaluación adicional en id, jv, min, su |
| Licencia | MIT según el README; no disponible en los metadatos de Hugging Face |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 6.5 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Descargas | 89 |
| Likes | 0 |
| Creado | 2026-12-09 |
| Actualizado | 2026-12-16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `meta-llama/Llama-3.2-3B-Instruct`: un transformer decoder-only con atención por grupos (GQA), RMSNorm pre-normativa y activación SwiGLU, con 3B parámetros totales. No se introduce ninguna modificación arquitectónica; el ajuste se aplica únicamente mediante adaptadores LoRA.

El entrenamiento es un SFT con LoRA (r=16, alpha=32, dropout=0.05) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0` y 3 épocas sobre 914 filas de `sanggusti/gsm8k-en-rft`. `train_on_inputs=True`. No se documenta el número total de tokens vistos ni la composición completa del dataset, más allá de las 914 filas y la cobertura de 0.914 indicada en la tabla de datos.

La evaluación se realizó con el scorer `numeric_match_locale`, decodificación greedy (`temperature=0.0`) y `max_tokens=2048`, sobre 1319 ejemplos por idioma. Las métricas incluidas son las del checkpoint; la columna "Base" aparece como `?` en la ficha, por lo que no se puede calcular el delta frente al modelo base.

## Capacidades

- Generación de texto en inglés con el estilo instructivo heredado de Llama 3.2 3B Instruct.
- Razonamiento aritmético de problemas de varios pasos (GSM8K): el ajuste se orienta específicamente a este tipo de tareas.
- Respuestas numéricas evaluables mediante coincidencia numérica (`numeric_match_locale`).
- Capacidad multilingüe residual: el README reporta evaluación en indonesio (id), javanés (jv), minangkabau (min) y sundanés (su), aunque el entrenamiento declarado es solo en inglés.
- No se documenta soporte de tool calling, function calling, agentes o modo thinking.
- No se documenta soporte de visión ni audio (el modelo base Llama 3.2 3B Instruct es texto; la variante 3B-Vision es un modelo distinto).

## Casos de uso

- Evaluación de métodos de ajuste fino con LoRA: el checkpoint sirve como punto de comparación reproducible (semilla 33) dentro del estudio `s01c_language_medium`, permitiendo medir el efecto de RFT-SFT sobre un modelo base fijo.
- Reproducción de experimentos de preferencia nativa: el autor publica pines de datasets, configuraciones y exportaciones de evaluación, por lo que el modelo es útil para replicar o extender el estudio.
- Benchmarking de razonamiento aritmético en inglés: con precisión de 0.7559 sobre 1319 ejemplos de GSM8K-en, puede usarse como línea base interna para comparar otros ajustes sobre Llama 3.2 3B.
- Análisis de transferencia entre idiomas: las métricas en indonesio (0.6050), javanés (0.2183), minangkabau (0.2578) y sundanés (0.2403) permiten estudiar hasta qué punto el ajuste en inglés degrada o mantiene capacidades en idiomas de Indonesia.
- Prototipado de asistentes de resolución de problemas matemáticos en inglés: el modelo puede integrarse en un pipeline de generación con decodificación greedy para obtener respuestas numéricas verificables.
- Investigación sobre SFT con LoRA en modelos de 3B: los hiperparámetros publicados (r=16, alpha=32, lr=2e-4, 3 épocas) sirven como receta de referencia para experimentos similares.
- Docencia y formación: útil como ejemplo didáctico de cómo se documenta un ajuste LoRA con pines de dataset, revisión de datos y métricas con intervalos de Wilson.

## Benchmarks y rendimiento

Evaluación del checkpoint según la ficha del autor (scorer `numeric_match_locale`, temperatura 0.0, max_tokens 2048, intervalos de Wilson al 95 %). La columna "Base" no está informada (`?`), por lo que no se puede calcular el delta respecto al modelo base.

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | native, contrast base | 0.7559 [0.732, 0.778] | 1319 | ? | ? |
| id | English anchor, contrast base | 0.6050 [0.578, 0.631] | 1319 | ? | ? |
| jv | English anchor, contrast base | 0.2183 [0.197, 0.241] | 1319 | ? | ? |
| min | English anchor, contrast base | 0.2578 [0.235, 0.282] | 1319 | ? | ? |
| su | English anchor, contrast base | 0.2403 [0.218, 0.264] | 1319 | ? | ? |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. A partir del tamaño del repositorio (6.5 GB) y del modelo base Llama 3.2 3B, se puede inferir que en fp16 se requiere aproximadamente 6-7 GB de VRAM, aunque esta cifra no está confirmada por el autor.
- GPU recomendadas: no especificadas. Por tamaño del modelo base, cabría en GPUs de consumo con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) en cuantizaciones de 4-8 bits, y en GPUs de datacenter (A100, H100, L40S) sin problema.
- Cabe en GPU de consumo: previsiblemente sí en cuantizaciones de 4-8 bits, aunque el autor no publica cuantizaciones GGUF ni mediciones.
- Opciones de despliegue: el modelo se publica en formato safetensors para `transformers`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque por arquitectura (Llama 3.2 3B) debería ser compatible con las herramientas habituales una vez convertido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama 3.2 3B + LoRA SFT) | 3B | no disponible en la ficha | 0.7559 (1319 ejemplos) | MIT según README | Hugging Face (89 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K tokens | no disponible en la información | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32K tokens | no disponible en la información | Apache 2.0 (según el modelo) | Hugging Face |
| Phi-3.5-mini-instruct | 3.8B | 128K tokens | no disponible en la información | MIT (según el modelo) | Hugging Face |

La comparativa se limita a características estructurales; no hay datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El autor lo declara explícitamente como "Research artifact"; no está pensado para uso en producción.
- La licencia no está informada en los metadatos de Hugging Face; el README declara `mit`, pero conviene verificar la coherencia con la licencia del modelo base `meta-llama/Llama-3.2-3B-Instruct` (Llama 3.2 Community License), que impone condiciones adicionales para uso comercial.
- El ajuste se realizó solo en inglés sobre GSM8K; las métricas en idiomas de Indonesia (jv, min, su por debajo de 0.26) muestran una degradación notable fuera del dominio de entrenamiento.
- No se informa del delta frente al modelo base (`Base = ?`), por lo que no es posible determinar si el ajuste mejora o empeora el rendimiento original.
- Riesgo de alucinación: no evaluado en la ficha; en tareas aritméticas de varios pasos, el modelo puede producir respuestas numéricamente plausibles pero incorrectas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El contexto máximo efectivo del checkpoint no está documentado; el modelo base soporta 128K, pero el ajuste no especifica si se preserva.
- No se publican cuantizaciones ni recetas de despliegue, lo que dificulta su uso fuera de `transformers`.
- El número de descargas (89) y likes (0) indica un uso muy limitado y escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`)
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `7b1298ef`)
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id (revisión `4123fdb5`)
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revisión `2b92d78b`)
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min (revisión `d468efb6`)
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su (revisión `f1708e79`)
