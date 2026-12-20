# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`gsm8k-min-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de ajuste fino publicado por el usuario sanggusti sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. El modelo se ha entrenado con la técnica RFT-SFT (rejection fine-tuning seguido de supervisión) mediante adaptadores LoRA, con el objetivo de mejorar el rendimiento en tareas aritméticas del conjunto GSM8K en el idioma minangkabau (`min`), una lengua de Indonesia con pocos recursos digitales.

Se trata de un artefacto de investigación, no de un modelo de producción generalista. El autor lo enmarca dentro de un estudio de "native preference tuning" (configuración de serie `s01c_language_medium`, semilla 22) y lo publica bajo licencia MIT, con el conjunto de datos `sanggusti/gsm8k-min-rft` como fuente de entrenamiento (427 filas). Su interés radica en documentar cómo el ajuste fino selectivo con LoRA sobre un modelo de 3B parámetros puede adaptarse a una lengua de bajos recursos para razonamiento numérico.

El modelo hereda la arquitectura y la ventana de contexto del Llama 3.2 3B Instruct original, aunque la model card no detalla estos datos de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | No disponible (no verificado; el recuento de parámetros no se ha comprobado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau); el modelo base soporta multilingüe, pero la model card solo declara `min` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2. Sobre él se aplicó un ajuste fino con LoRA (r=16, alpha=32, dropout=0,05) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usó 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, weight decay 0 y `max_grad_norm` 1,0. Se entrenó sobre las entradas (`train_on_inputs=True`).

El conjunto de datos es `sanggusti/gsm8k-min-rft` (revisión `96d00c7c...`), con 427 filas y una cobertura de 0,427. La metodología RFT-SFT combina generación de rechazo (rejection fine-tuning) con supervisión posterior, una variante de preference tuning nativo. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las 427 filas. No se menciona RLHF ni DPO explícitamente; la model card habla de "preference-tuning" y "RFT-SFT".

## Capacidades

- Generación de texto y razonamiento aritmético en minangkabau (`min`), orientado a problemas de tipo GSM8K.
- Ajuste fino específico para el benchmark GSM8K en el idioma `min` (evaluación con scorer `numeric_match_locale`).
- Soporte conversacional heredado del modelo base Instruct.
- Capacidad multilingüe limitada a lo que el modelo base Llama 3.2 3B Instruct aporta; la model card solo declara `min`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Compatible con `text-generation-inference` y endpoints compatibles según los tags.

## Casos de uso

- Investigación en lenguas de bajos recursos: el modelo sirve como punto de partida para estudiar cómo el ajuste fino LoRA sobre un modelo de 3B mejora el razonamiento numérico en minangkabau, comparando condiciones de entrenamiento dentro del estudio del autor.
- Evaluación de metodologías de preference tuning: al estar documentados hiperparámetros, semilla y dataset, permite reproducir y comparar variantes RFT-SFT frente a otras configuraciones de la serie `s01c_language_medium`.
- Generación de respuestas aritméticas en minangkabau para conjuntos de evaluación GSM8K traducidos: el modelo está específicamente ajustado para el scorer `numeric_match_locale` sobre `sanggusti/gsm8k-min`.
- Prototipado de asistentes conversacionales en minangkabau: aprovechando la base Instruct, puede usarse en experimentos de diálogo multi-turno en ese idioma, aunque sin garantías de calidad fuera del dominio aritmético.
- Benchmarking comparativo de modelos pequeños multilingües: útil como referencia de línea base ajustada frente a modelos base sin ajuste en tareas numéricas de lenguas minoritarias.
- Docencia y experimentación con LoRA: el checkpoint y su configuración sirven como ejemplo práctico de ajuste fino eficiente de un modelo de 3B con adaptadores sobre un dataset pequeño (427 filas).

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,3897 [0,364; 0,416] (Wilson 95%) | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |

El scorer utilizado es `numeric_match_locale` (principal), con temperatura de decodificación 0,0 y máximo de 2048 tokens. No hay referencia del modelo base disponible en la matriz de evaluación ("No base reference available"). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El tamaño del repositorio es de 6,5 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (depende del tamaño real de pesos, no confirmado).
- Opciones de despliegue: `transformers`, `text-generation-inference` y endpoints compatibles (según los tags). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (ajuste fino de Llama 3.2 3B para minangkabau o GSM8K en lenguas de bajos recursos) con datos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "Research artifact" y remite a los informes del estudio para conocer su alcance.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la model card; al ser un ajuste sobre GSM8K, el dominio de generalización es limitado.
- Limitaciones de contexto e idioma: la model card solo declara el idioma `min`; el contexto no se especifica y depende del modelo base.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de Llama que debe respetarse adicionalmente.
- Caveats para producción: el conjunto de entrenamiento es pequeño (427 filas) y la evaluación se limita a una única condición con `n=1319` y sin referencia del modelo base; no hay datos de robustez fuera del dominio GSM8K-min.
- El recuento de parámetros no está verificado, por lo que no se deben asumir tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
