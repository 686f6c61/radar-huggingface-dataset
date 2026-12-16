# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

Checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de ajuste fino nativo de preferencias (configuración s01c_language_medium). El objetivo declarado es mejorar el rendimiento en matematicas de nivel escolar en javanes (codigo de idioma `jv`), un idioma de bajos recursos, partiendo de un conjunto de 325 pares de preferencia derivados de GSM8K traducido al javanes.

El modelo se distribuye como un checkpoint de transformers en formato safetensors, con un tamano de repositorio de 3,9 GB. La model card lo etiqueta explicitamente como artefacto de investigacion y documenta una mejora de +5,31 puntos de precision en javanes respecto al base (0,2881 frente a 0,2350), con una perdida minima en ingles (-0,08 puntos), lo que sugiere que el ajuste no degrada significativamente la capacidad multilingue del modelo original.

Su relevancia es metodologica: demuestra que el ajuste por preferencias con LoRA y pocos datos (325 filas, 3 epocas) puede mejorar tareas de razonamiento matematico en un idioma de bajos recursos sin sacrificar el rendimiento en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se debe inferir tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo de entrenamiento; el base Qwen3.5-2B es multilingue, aunque no se detalla la lista completa |
| Licencia | MIT (segun la model card; el campo de licencia de la ficha de Hugging Face no lo indica) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 con tag de arquitectura `qwen3_5_text`. El ajuste se realiza mediante LoRA (rango 16, alpha 32, dropout 0,05, todos los modulos lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos de proyeccion de estado `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`, lo que sugiere una arquitectura hibrida con componentes de tipo state-space o linear attention en el bloque base).

El metodo de alineacion es KTO (loss_type `kto`, beta 0,1) sobre el dataset `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a...`), con 325 filas y cobertura 0,325. Hiperparametros destacados: learning rate 5e-06, scheduler coseno con warmup del 3 %, 3 epocas, batch efectivo de 4 (batch 2 por dispositivo x acumulacion 2), max_length 3072, weight decay 0,0, max_grad_norm 1,0, semilla 77. Se entrena sobre las entradas (`train_on_inputs: True`).

La evaluacion usa el scorer `numeric_match_locale` con temperatura 0,0 y max tokens 2048, con intervalos de confianza Wilson al 95 %.

## Capacidades

- Generacion de texto y razonamiento matematico de nivel escolar (GSM8K) en javanes e ingles.
- Razonamiento multi-paso para problemas aritmeticos de primaria/secundaria.
- Capacidad multilingue heredada del base Qwen3.5-2B (no se detalla la lista completa de idiomas).
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en javanes.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se menciona modo de razonamiento explicito (etiquetas think) en la model card.

## Casos de uso

- Investigacion en alineacion de modelos para idiomas de bajos recursos: el checkpoint sirve como referencia reproducible (semilla 77, hiperparametros y revisiones de dataset fijadas) para estudiar el efecto de KTO con LoRA sobre un idioma con pocos datos.
- Evaluacion comparativa de metodos de preferencia: permite comparar KTO frente a otros metodos (DPO, ORPO) sobre el mismo base y dataset en javanes.
- Tutoria matematica en javanes: el modelo puede resolver problemas aritmeticos de GSM8K traducidos, con una precision del 28,81 % en el split evaluado, adecuada para experimentacion pero no para produccion sin validacion adicional.
- Generacion de datos sinteticos en javanes: puede producir soluciones paso a paso que sirvan como semillas para ampliar datasets de entrenamiento en ese idioma.
- Estudio de transferencia entre idiomas: la evaluacion en ingles (0,7900 frente a 0,7908 del base) permite medir el olvido catastrofico al ajustar en un idioma de bajos recursos.
- Prototipado de asistentes educativos multilingues: el modelo base de 2B y el checkpoint ajustado pueden desplegarse en entornos con recursos limitados para pruebas de concepto de atencion en javanes.
- Analisis de sesgos y robustez linguistica: util como caso de estudio de como el ajuste por preferencias afecta a un idioma de bajos recursos frente a uno de altos recursos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7900 [0,767, 0,811] | 1319 | 0,7908 | -0,08 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint KTO nativo | 0,2881 [0,264, 0,313] | 1319 | 0,2350 | +5,31 | `sanggusti/gsm8k-jv@2b92d78b` |

Scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos Wilson al 95 %. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repositorio no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el. Como referencia orientativa del base Qwen3.5-2B (2B parametros), la inferencia en fp16 requeriria del orden de 4-5 GB de VRAM, y en cuantizacion de 4 bits del orden de 1,5-2 GB, pero estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tamano del base (2B), cabria esperar compatibilidad con GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, pero no se documenta.
- Cabe en GPU de consumo: probablemente si, dado el tamano del base, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI, aunque al ser un checkpoint de transformers en safetensors seria convertible a GGUF mediante herramientas estandar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r7 | No disponible (base 2B) | No disponible (max_length entrenamiento 3072) | 0,2881 (n=1319) | MIT | Hugging Face (63 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2350 (n=1319) | No disponible | Hugging Face |
| Otros checkpoints del mismo estudio (s01c_language_medium) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope". No esta pensado para produccion sin validacion adicional.
- Precision en javanes limitada: 28,81 % en GSM8K-jv, insuficiente para uso en produccion en tareas matematicas sin supervision humana.
- Dataset de entrenamiento muy pequeno: 325 filas con cobertura 0,325, lo que limita la generalizacion y aumenta el riesgo de sobreajuste al split de entrenamiento.
- Riesgo de alucinacion: como todo modelo de 2B ajustado con pocos datos, puede generar soluciones plausibles pero incorrectas en problemas aritmeticos.
- Sesgos conocidos: no documentados en la informacion disponible; al tratarse de un ajuste sobre un idioma de bajos recursos, es probable que el rendimiento en javanes varie segun el dominio y el registro.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face no lo indica; conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B antes de uso comercial.
- Idiomas: el ajuste se centra en javanes; el rendimiento en otros idiomas distintos del ingles no esta evaluado.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no asumirlas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
