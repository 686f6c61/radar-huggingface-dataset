# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8

## Resumen

Checkpoint de ajuste fino mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativas (serie `s01c_language_medium`). El modelo se entrena con la metodología RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) sobre el conjunto de datos `sanggusti/gsm8k-jv-rft`, orientado a problemas matemáticos de tipo GSM8K en javanés (`jv`). Es un artefacto de investigación para el estudio de modelos en idiomas de bajos recursos dentro de la familia de lenguas indonesias.

La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only con 3.000 millones de parámetros y una ventana de contexto de 128 000 tokens según las especificaciones del modelo base. El checkpoint se distribuye en formato safetensors con un tamaño de repositorio de 6,5 GB, lo que corresponde a los pesos completos del modelo base más los adaptadores fusionados o los pesos resultantes del ajuste.

Su relevancia radica en que documenta de forma reproducible un experimento de adaptación lingüística de un modelo pequeño a un idioma de bajos recursos con datos limitados (395 filas de entrenamiento), con una evaluación numérica explícita y trazabilidad de revisiones de datasets y configuraciones, algo poco frecuente en checkpoints de investigación de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.000 millones (modelo base); no se especifican parámetros del adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128 000 tokens) |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | javanés (`jv`) como idioma de entrenamiento; el modelo base soporta multilingüe (8 idiomas oficiales de Llama 3.2) |
| Licencia | MIT (declarada en la model card; la licencia de la ficha de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 6,5 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Dataset de entrenamiento | sanggusti/gsm8k-jv-rft (revisión a3b0e16186670095c6ac4dccea555bd194ee2491) |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0.05, todos los módulos lineales) |
| Semilla | 88 |
| Descargas / likes | 129 / 0 |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parámetros con atención agrupada por consultas (GQA) y RoPE, optimizado para instrucciones y conversación. Sobre este modelo se aplica un ajuste fino supervisado con LoRA de rango 16 y alpha 32 sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con `lora_dropout` de 0,05.

El entrenamiento emplea el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre 395 filas del dataset `sanggusti/gsm8k-jv-rft`, con cobertura 0,395. Los hiperparámetros registrados son: batch size 4, learning rate 2e-4, 3 épocas, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, max grad norm 1,0 y `train_on_inputs=True`. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de su origen GSM8K en javanés.

La evaluación se realiza con el scorer `numeric_match_locale` a temperatura 0,0 y máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %. El resultado en el split `sanggusti/gsm8k-jv@2b92d78b` es de 0,3419 de exactitud (IC 95 %: [0,317, 0,368]) sobre 1319 ejemplos en condición nativa. La model card indica que la referencia base está fijada pero los valores de base y delta figuran como "?" en la tabla publicada, por lo que no se puede calcular la mejora atribuible al ajuste.

## Capacidades

- Generación de texto y razonamiento matemático en javanés, orientado a problemas de aritmética de varios pasos del estilo GSM8K.
- Resolución de problemas numéricos con formato de respuesta evaluable mediante coincidencia numérica localizada (`numeric_match_locale`).
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct: instrucciones, conversación multi-turno, generación de código y razonamiento general, aunque no se han evaluado específicamente en este checkpoint.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en este checkpoint).
- Capacidades multilingües del modelo base (8 idiomas oficiales de Llama 3.2), con especialización adicional en javanés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Investigación en adaptación de modelos a idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible para estudiar el efecto de RFT-SFT con LoRA sobre un modelo de 3B en javanés, con datos de entrenamiento y evaluación trazables.
- Evaluación de técnicas de ajuste por preferencias: útil para replicar el estudio `s01c_language_medium` y comparar configuraciones de LoRA (rango, alpha, módulos objetivo) en un benchmark numérico controlado.
- Resolución de problemas aritméticos en javanés: el modelo puede emplearse para generar soluciones paso a paso a problemas de matemáticas de primaria en javanés, con una exactitud documentada del 34,19 % en el split de evaluación.
- Generación de datos sintéticos para entrenamiento: al estar ajustado en GSM8K-jv, puede utilizarse para producir soluciones candidatas que luego se filtren por coincidencia numérica y se reutilicen en pipelines de RFT.
- Base para ajustes posteriores: al ser un checkpoint LoRA sobre Llama 3.2 3B Instruct, puede servir como punto de partida para experimentos adicionales de ajuste en javanés o en otras lenguas indonesias.
- Evaluación comparativa de modelos pequeños multilingües: permite medir el coste/beneficio de especializar un modelo de 3B en un idioma de bajos recursos frente a usar el modelo base sin ajustar.
- Prototipado de asistentes educativos en javanés: con las debidas salvaguardas por su exactitud limitada, puede integrarse en demos de tutoría matemática para hablantes de javanés.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3419 [0,317, 0,368] | 1319 | ? | ? | sanggusti/gsm8k-jv@2b92d78b |

El scorer utilizado es `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens. Los intervalos son de Wilson al 95 %. Los valores de referencia del modelo base y el delta no están publicados en la model card (figuran como "?"), por lo que no es posible determinar la ganancia atribuible al ajuste. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 3.000 millones de parámetros en fp16 se requieren aproximadamente 6-7 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB, pero estos valores no están verificados en la documentación del checkpoint.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo base, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o superiores en fp16, y en GPUs de datacenter como A100 o H100 para mayor throughput, pero no hay datos publicados específicos.
- Cabe en GPU de consumo: probablemente sí, dado que el modelo base es de 3B, pero no se confirma en la información disponible.
- Opciones de despliegue: el checkpoint usa la librería `transformers` y formato safetensors; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8 | 3B (base) | no disponible | 0,3419 (n=1319) | MIT (model card) | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128 000 tokens | no disponible (base de referencia sin valor publicado) | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, salvo el propio modelo base, cuyo resultado en el mismo split figura como "?" en la model card.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para producción sin validación adicional.
- Exactitud limitada: 0,3419 de exactitud en GSM8K-jv implica que aproximadamente dos de cada tres problemas se resuelven de forma incorrecta; no es adecuado para aplicaciones donde la corrección matemática sea crítica.
- Datos de entrenamiento reducidos: solo 395 filas con cobertura 0,395, lo que limita la generalización más allá de la distribución del dataset.
- Riesgo de alucinación: como todo modelo de 3B ajustado con datos limitados, puede generar razonamientos plausibles pero incorrectos, especialmente fuera del dominio GSM8K.
- Sesgos conocidos: no se documentan sesgos específicos, pero hereda los del modelo base Llama 3.2 3B Instruct y los del dataset GSM8K traducido al javanés.
- Limitaciones de idioma: el ajuste se centra en javanés; el rendimiento en otros idiomas no está evaluado y podría degradarse respecto al modelo base.
- Restricciones de licencia: la model card declara MIT, pero el modelo base Llama 3.2 3B Instruct está sujeto a la Llama 3.2 Community License, cuyos términos pueden imponer restricciones adicionales para uso comercial; conviene verificar la compatibilidad antes de un despliegue comercial.
- Sin datos de cuantización ni de despliegue: no se documentan formatos GGUF ni recetas de cuantización, lo que dificulta el despliegue en entornos con recursos limitados.
- Referencia base no publicada: los valores de base y delta en la tabla de evaluación figuran como "?", lo que impide verificar la mejora real del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
