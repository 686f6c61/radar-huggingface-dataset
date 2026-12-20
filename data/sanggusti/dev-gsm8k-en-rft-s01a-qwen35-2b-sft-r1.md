# sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1

## Resumen

`sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1` es un checkpoint de investigación derivado de `Qwen/Qwen3.5-2B` mediante ajuste fino supervisado con LoRA (RFT-SFT) sobre datos de GSM8K en inglés. Lo publica el usuario de Hugging Face `sanggusti` como parte de un estudio denominado *native-preference-tuning* (configuración de serie `s01a_language_medium`), orientado a experimentar con modelos de bajo coste computacional y a explorar el rendimiento en razonamiento aritmético en un idioma concreto.

El modelo hereda la arquitectura y el tamaño del modelo base Qwen3.5-2B, aunque la model card no documenta los detalles arquitectónicos ni el número de parámetros. Su relevancia es limitada: se trata de un checkpoint de desarrollo (pilot/smoke run) con apenas 81 descargas y sin referencias de base comparables publicadas, por lo que debe considerarse material de investigación reproducible más que un modelo listo para producción.

La evaluación reportada sobre el conjunto de desarrollo de GSM8K en inglés arroja una precisión de 0,7983 (intervalo de Wilson al 95 %: [0,776, 0,819]) sobre 1.319 ejemplos, con el scorer `numeric_match_locale`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; tipo `qwen3_5_text`), detalles no disponibles |
| Parametros totales | No disponible (el recuento del Hub no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en` según la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con arquitectura transformer de tipo texto (`qwen3_5_text`). El ajuste se realizó mediante LoRA con rango `lora_r = 16`, `lora_alpha = 32` y `lora_dropout = 0.05`, aplicado a los módulos `in_proj_b`, `in_proj_a`, `k_proj`, `q_proj`, `o_proj`, `out_proj`, `up_proj`, `in_proj_z`, `in_proj_qkv`, `down_proj`, `v_proj` y `gate_proj`. La presencia de módulos con nombres propios de capas recurrentes o de estado (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`) sugiere componentes híbridos en el modelo base, aunque la model card no lo confirma explícitamente.

El método se etiqueta como RFT-SFT (rejection fine-tuning seguido de ajuste supervisado) dentro del estudio *native-preference-tuning*, en la configuración `s01a_language_medium` y con idioma de entrenamiento `en`. La model card indica que los datos de entrenamiento no están registrados en el repositorio para esta ejecución, y que los hiperparámetros más allá de la configuración del adaptador tampoco se documentan. No se menciona el uso de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto conversacional en inglés, según la pipeline declarada (`text-generation`) y la etiqueta `conversational`.
- Razonamiento aritmético de varios pasos orientado a problemas de tipo GSM8K, con una precisión reportada de 0,7983 en el conjunto de desarrollo en inglés.
- Ajuste fino con LoRA sobre el modelo base, lo que permite cargar el adaptador sobre `Qwen/Qwen3.5-2B` en lugar de usar pesos completos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible; solo se documenta el rendimiento en GSM8K.
- Capacidades multilingües: no disponibles; la model card declara únicamente inglés, pese a que las etiquetas del Hub incluyen `indonesian-languages` y `low-resource`.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponibles.

## Casos de uso

- Evaluación de técnicas de ajuste fino con LoRA en modelos pequeños: el checkpoint sirve como referencia reproducible para comparar RFT-SFT frente a otras estrategias de entrenamiento sobre Qwen3.5-2B en tareas de razonamiento aritmético.
- Investigación sobre razonamiento matemático en modelos de 2B parámetros: permite medir cuánto mejora un adaptador LoRA la precisión en GSM8K respecto al modelo base, aunque la model card advierte de que no hay referencia de base disponible en la matriz de evaluación.
- Prototipado de asistentes de resolución de problemas aritméticos en inglés: el modelo puede resolver problemas de enunciado con operaciones encadenadas, adecuado para demos internas y validación de pipelines.
- Banco de pruebas para comparar cuantizaciones y formatos de despliegue: al ser un adaptador LoRA sobre un modelo de 2B, permite probar combinaciones de cuantización y motores de inferencia con requisitos de hardware modestos.
- Generación de datos sintéticos para entrenamiento posterior: un modelo con ~80 % de acierto en GSM8K puede usarse para filtrar o ampliar conjuntos de problemas resueltos, siempre con verificación numérica adicional.
- Estudio de sesgos y comportamiento multilingüe: las etiquetas del Hub mencionan `indonesian-languages` y `low-resource`, lo que lo convierte en un caso de estudio sobre discrepancias entre metadatos y comportamiento real del modelo.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | dev eval (fuera de la matriz) | 0,7983 [0,776, 0,819] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

El scorer utilizado es `numeric_match_locale` (primario). Los intervalos son de Wilson al 95 %. No se proporciona referencia del modelo base ni resultados de otros benchmarks como MMLU, HumanEval o GSM8K en otros idiomas. La model card indica explícitamente que no hay referencia de base disponible porque las evaluaciones de desarrollo quedan fuera de la matriz del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el Hub advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles. Al tratarse de un adaptador LoRA sobre un modelo base de 2B, es razonable esperar que quepa en GPU de consumo, pero no hay datos confirmados en la model card.
- Cabe en GPU de consumo: no confirmado; no disponible.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible` en las etiquetas). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1` | No disponible (base Qwen3.5-2B) | No disponible | 0,7983 (dev, n=1319) | MIT | Hugging Face, 81 descargas |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (según nombre) | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Alternativas de 2B para razonamiento aritmético | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos alternativos de la misma categoría: la model card no incluye resultados del modelo base ni de otros modelos, y no se han proporcionado cifras de terceros.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparámetros más allá de la configuración del adaptador no están registrados en el repositorio, lo que dificulta la reproducibilidad completa.
- Datos de entrenamiento no registrados: la model card indica que no se documentan los datos usados en esta ejecución.
- Sin referencia de base: no hay métricas del modelo base en la matriz de evaluación, por lo que no puede cuantificarse la mejora atribuible al ajuste.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre GSM8K en inglés, es previsible un sesgo hacia problemas aritméticos de ese dominio y formato.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas matemáticas, un modelo de 2B puede producir razonamientos plausibles pero incorrectos fuera de la distribución de GSM8K.
- Limitaciones de idioma: la model card declara solo inglés, aunque las etiquetas del Hub incluyen `indonesian-languages` y `low-resource`; esta discrepancia debe tenerse en cuenta antes de asumir capacidades multilingües.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantías; el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias que deben verificarse por separado.
- Caveat para producción: el modelo no está validado para uso en producción; la evaluación se limita a un conjunto de desarrollo de GSM8K en inglés y no cubre robustez, seguridad ni otros dominios.
- Recuento de parámetros no verificado en el Hub: no deben inferirse requisitos de memoria a partir del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluación: `sanggusti/gsm8k-en@7b1298ef` (referenciado en la model card; no se proporciona URL directa)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
