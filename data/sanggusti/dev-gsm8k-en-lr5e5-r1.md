# sanggusti/dev-gsm8k-en-lr5e5-r1

## Resumen

`sanggusti/dev-gsm8k-en-lr5e5-r1` es un checkpoint de ajuste fino (LoRA) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" en fase de desarrollo. El modelo está orientado a la resolución de problemas matemáticos de nivel escolar del conjunto GSM8K en inglés, con un ajuste fino supervisado o de preferencias cuya metodología exacta no queda registrada en la model card.

El checkpoint se publica como ejecución de desarrollo (pilot/smoke run), fuera de un registro de series, lo que explica la ausencia de metadatos sobre datos de entrenamiento, número de tokens o configuración completa. La única métrica publicada es una precisión de 0,6255 (intervalo de Wilson al 95 %: 0,599–0,651) sobre 1.319 ejemplos del split de desarrollo de `sanggusti/gsm8k-en`, medida con el scorer `numeric_match_locale` a temperatura 0,0 y 2.048 tokens máximos.

Su relevancia es limitada pero concreta: sirve como referencia reproducible de un experimento de ajuste fino con LoRA sobre un modelo base de 2.000 millones de parámetros, y como punto de partida para quien quiera replicar o comparar técnicas de preference tuning en tareas de razonamiento numérico con recursos reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `Qwen/Qwen3.5-2B`, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento del hub no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Inglés (`language: [en]` en la model card) |
| Licencia | MIT (según la model card; el campo de licencia del hub figura como no disponible) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen 3.5 en su variante de texto (`qwen3_5_text`). La configuración LoRA registrada es: rango `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`, con módulos objetivo que incluyen proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), proyecciones de las capas MLP (`gate_proj`, `up_proj`, `down_proj`) y módulos específicos de la arquitectura Qwen (`in_proj_qkv`, `in_proj_a`, `in_proj_z`, `in_proj_b`, `out_proj`), lo que sugiere que el modelo base incorpora componentes de atención lineal o híbrida además de atención estándar.

No se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otra técnica de preferencias: la model card indica explícitamente "method not recorded". La tabla de datos de entrenamiento aparece vacía (sin filas ni revisiones). El nombre del repositorio (`lr5e5`) sugiere una tasa de aprendizaje de 5e-5, pero no se confirma en los hiperparámetros publicados. El checkpoint se describe como ejecución de desarrollo (pilot/smoke run), con hiperparámetros no registrados más allá del nombre de la ejecución.

## Capacidades

- Generación de texto y razonamiento matemático de nivel escolar (GSM8K), evaluado con coincidencia numérica exacta.
- Resolución de problemas aritméticos de varios pasos en inglés.
- Ajuste fino de preferencias sobre el modelo base, aunque la técnica concreta no está documentada.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el entrenamiento se limita a GSM8K.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación reproducible de técnicas de ajuste fino: el checkpoint permite comparar el efecto de LoRA con r=16 sobre un modelo base de 2B en una tarea numérica concreta, usando el scorer `numeric_match_locale` y el split de desarrollo de `sanggusti/gsm8k-en`.
- Investigación en preference tuning con recursos reducidos: sirve como referencia de un pilot run para estudiar cómo varía la precisión en GSM8K según hiperparámetros de LoRA (rango, alpha, dropout) en modelos pequeños.
- Generación de soluciones paso a paso para problemas aritméticos escolares en inglés: el modelo está entrenado específicamente para producir respuestas numéricas verificables en GSM8K, lo que facilita su uso en pipelines de evaluación automática.
- Prototipado de asistentes educativos de matemáticas: con 2B parámetros y licencia MIT, puede desplegarse en entornos de bajo coste para generar explicaciones de problemas de primaria y secundaria en inglés.
- Benchmark interno de modelos pequeños: al publicar precisión con intervalo de Wilson y referencia al base, el checkpoint puede integrarse en tablas comparativas de modelos de 2B en tareas de razonamiento numérico.
- Base para experimentos de destilación o currículo: el checkpoint puede servir como punto de partida para ajustes posteriores en otros dominios numéricos o para estudiar el olvido catastrófico tras el ajuste LoRA.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| en | dev eval (fuera de la matriz) | 0,6255 [0,599; 0,651] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@7b1298ef` |

Scorer `numeric_match_locale` (primario), temperatura de decodificación 0,0, máximo 2.048 tokens. Intervalos de Wilson al 95 %. La referencia al modelo base aparece como "?" en la model card, por lo que no se puede calcular la mejora respecto al base. No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repositorio es de 3,9 GB, pero el hub advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño real de los pesos del modelo base `Qwen/Qwen3.5-2B`, que no se detalla.
- Opciones de despliegue: `transformers` (librería declarada en el hub). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-en-lr5e5-r1` | No disponible (base 2B) | No disponible | 0,6255 (n=1319) | MIT (model card) | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | ~2B | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de 2B con ajuste en GSM8K | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparámetros más allá del nombre de la ejecución no están registrados en el repositorio, lo que dificulta la reproducibilidad exacta.
- Metodología de entrenamiento no documentada ("method not recorded"): no se especifica si el ajuste fue SFT, DPO, ORPO u otra técnica de preferencias.
- Datos de entrenamiento no documentados: la tabla de datasets aparece vacía, sin revisiones ni número de filas.
- Referencia al modelo base no disponible: la precisión del base figura como "?", por lo que no se conoce la ganancia real del ajuste.
- Idioma limitado al inglés: no se declaran capacidades multilingües.
- Riesgo de alucinación en razonamiento matemático fuera de la distribución de GSM8K: el ajuste se limita a problemas aritméticos escolares y no hay evidencia de generalización a otros dominios.
- Licencia: la model card declara MIT, pero el campo de licencia del hub figura como no disponible; conviene verificar la coherencia antes de uso comercial.
- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de un modelo base de 2B y entrenarse solo en inglés, hereda los sesgos del corpus original.
- No se documentan capacidades de tool calling, agentes ni contexto largo, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-lr5e5-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación: `sanggusti/gsm8k-en` (revisión `7b1298ef`)
- Repositorio de referencia del estudio: no disponible en la información proporcionada (la model card menciona `docs/experiments.md` y `data/dataset_revisions.json`, pero sin URL).
