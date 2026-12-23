# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6

## Resumen

Checkpoint de ajuste fino derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo centrado en el idioma min (minangkabau, Indonesia). El ajuste se realizó mediante RFT-SFT con LoRA sobre el dataset `sanggusti/gsm8k-min-rft` (427 filas), con semilla 66 y la configuración de serie `s01c_language_medium`.

Se trata de un artefacto de investigación orientado a evaluar si el ajuste fino con preferencias mejora el razonamiento aritmético en un idioma de bajos recursos. La evaluación publicada reporta una precisión de 0,4064 (intervalo de Wilson al 95 %: [0,380, 0,433]) sobre 1.319 ejemplos del conjunto `sanggusti/gsm8k-min`, medida con el scorer `numeric_match_locale` a temperatura 0,0 y un máximo de 2.048 tokens.

Su relevancia es metodológica más que de producto: documenta hiperparámetros, revisiones de dataset y condiciones de evaluación de forma reproducible, pero no incluye comparación con el modelo base ni resultados en otros benchmarks. La licencia MIT y la compatibilidad con `text-generation-inference` y endpoints facilitan su reproducción, aunque el tamaño del repositorio (6,5 GB) sugiere que se publican también pesos fusionados además del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3B (heredados del modelo base; el recuento del repositorio no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128K, pero no se confirma aquí) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau) según la model card; el resto de idiomas del modelo base no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`); el repositorio ocupa 6,5 GB |
| Modelo base | `meta-llama/Llama-3.2-3B-Instruct` |
| Dataset de entrenamiento | `sanggusti/gsm8k-min-rft` (revisión `96d00c7c`, 427 filas) |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05, all-linear) |
| Semilla | 66 |
| Serie / config | `s01c_language_medium` |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parámetros. Sobre él se aplica un ajuste fino supervisado con LoRA (RFT-SFT) con rango 16, alpha 32, dropout 0,05 y módulos objetivo `gate_proj`, `up_proj`, `k_proj`, `down_proj`, `o_proj`, `v_proj` y `q_proj` (todos los lineales). El entrenamiento usa `train_on_inputs=True`, lo que implica que la pérdida se calcula también sobre los tokens de entrada.

Los hiperparámetros documentados son: batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, `max_grad_norm` 1,0 y 3 épocas. El conjunto de datos tiene 427 filas y una cobertura declarada de 0,427. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de su nombre y revisión.

La evaluación se realizó con el scorer `numeric_match_locale` como métrica principal, decodificación greedy (temperatura 0,0) y un límite de 2.048 tokens generados. El autor indica explícitamente que no hay referencia del modelo base disponible porque las evaluaciones de desarrollo quedaron fuera de la matriz del estudio, por lo que no se puede calcular el delta frente al base.

## Capacidades

- Generación de texto conversacional en el idioma `min` (minangkabau), heredando las capacidades del modelo base Llama 3.2 3B Instruct.
- Razonamiento aritmético de tipo GSM8K, objetivo declarado del ajuste, evaluado con coincidencia numérica.
- Instrucciones y formato conversacional (el modelo base es Instruct y el ajuste es SFT).
- Capacidad multilingüe limitada a lo que aporta el modelo base; la model card solo declara `min`.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documentan capacidades de decodificación especulativa ni optimizaciones de atención.

## Casos de uso

- Investigación sobre preference tuning en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible dentro del estudio `s01c_language_medium`, con hiperparámetros y revisión de dataset fijados.
- Evaluación de razonamiento aritmético en minangkabau: se puede usar para medir la precisión de resolución de problemas GSM8K traducidos o adaptados al idioma `min` mediante el scorer `numeric_match_locale`.
- Reproducción de experimentos: la configuración de LoRA, semilla y dataset permite replicar el ajuste y verificar la precisión reportada de 0,4064 sobre 1.319 ejemplos.
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA sobre Llama 3.2 3B Instruct con licencia MIT, se puede continuar el entrenamiento con más datos en `min` o fusionar el adaptador y aplicar cuantización para despliegue ligero.
- Servicio de generación de texto experimental: el tag `text-generation-inference` y `endpoints_compatible` indican que puede servirse con TGI o endpoints compatibles para pruebas internas.
- Estudio de calibración y evaluación: el intervalo de Wilson publicado ([0,380, 0,433]) permite usar el checkpoint como referencia para comparar metodologías de evaluación en idiomas con pocos recursos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,4064 [0,380, 0,433] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K en inglés, etc.) en la información disponible. La métrica reportada es `numeric_match_locale` con temperatura 0,0 y máximo de 2.048 tokens; los intervalos son de Wilson al 95 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia del modelo base Llama 3.2 3B, en fp16 rondaría unos 6-7 GB de pesos más overhead de contexto; en cuantización de 4 bits podría bajar a unos 2-3 GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible. El tamaño del modelo base (3B) permite ejecución en GPUs de consumo, pero el autor no publica requisitos.
- Cabe en GPU de consumo: previsiblemente sí (por el tamaño del base), pero no está confirmado en la documentación.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI) y endpoints compatibles, según los tags del repositorio. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 6,5 GB, lo que sugiere que contiene pesos fusionados además del adaptador; conviene revisar los archivos antes de planificar el despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6`) | 3B (base) | no disponible | 0,4064 en `gsm8k-min` (n=1319) | MIT | Hugging Face, 184 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128K (según documentación del base) | no disponible en esta ficha | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B (base) | no disponible | no disponible | MIT (según este repo) | no disponible en la información proporcionada |

No se dispone de datos de benchmarks de los modelos comparables dentro de la información proporcionada, por lo que la comparación de rendimiento no puede completarse.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Sin referencia del modelo base: no se puede determinar si el ajuste mejora o empeora respecto a `Llama-3.2-3B-Instruct`, ya que las evaluaciones de desarrollo quedaron fuera de la matriz.
- Cobertura de datos limitada: 427 filas y cobertura 0,427; el riesgo de sobreajuste y de baja generalización fuera de `gsm8k-min` es alto.
- Sesgos: no se documentan sesgos conocidos, pero el ajuste en un único idioma de bajos recursos puede degradar el rendimiento en otros idiomas del modelo base.
- Alucinación: no hay evaluación de fidelidad ni de tasas de alucinación; el uso en producción no está respaldado por datos.
- Contexto e idioma: la longitud de contexto efectiva tras el ajuste no se especifica; solo se declara el idioma `min`.
- Licencia: MIT en este repositorio, pero el modelo base tiene su propia licencia (Llama 3.2 Community License), cuyos términos pueden condicionar el uso comercial del derivado.
- Producción: no se publican requisitos de hardware, latencia ni throughput; el tag `research` y la ausencia de comparación con el base desaconsejan su uso fuera de entornos experimentales.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-min
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
