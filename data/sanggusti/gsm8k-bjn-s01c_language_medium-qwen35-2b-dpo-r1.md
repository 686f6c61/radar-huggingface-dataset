# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r1` es un checkpoint de ajuste fino por preferencias (DPO con pérdida sigmoide) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` en el marco de un estudio de ajuste fino con preferencias nativas (`native-preference-tuning`, configuración `s01c_language_medium`). El objetivo concreto es mejorar el razonamiento matemático de tipo GSM8K en banjar (bjn), una lengua regional de Indonesia con recursos limitados.

El modelo se publica como adaptador LoRA (r=16, alpha=32, módulos lineales) entrenado sobre 422 pares de preferencia del dataset `sanggusti/gsm8k-bjn-rft-pairs`, con 3 épocas y una longitud máxima de 3072 tokens. Es un artefacto de investigación más que un modelo de producción: su relevancia radica en documentar empíricamente si el DPO mejora el rendimiento en una lengua de bajos recursos sin degradar el inglés (el propio autor reporta +3,34 puntos en bjn y +1,21 en inglés frente al base).

El checkpoint ocupa 3,9 GB en el repositorio, se distribuye con licencia MIT y está etiquetado como compatible con endpoints de inferencia de Hugging Face. Su utilidad práctica es limitada fuera del contexto del estudio, pero sirve como referencia reproducible para investigaciones sobre alineamiento multilingüe en lenguas minoritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); el checkpoint es un adaptador LoRA sobre el base |
| Parametros totales | No disponible (el recuento del Hub esta sin verificar; no se infiere tamano de pesos) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento = 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles evaluado como regresion. El campo `language` del Hub figura como no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con arquitectura de texto (`qwen3_5_text`). Sobre él se aplica un ajuste LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo que cubren todas las proyecciones lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones específicas de atención lineal (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`), lo que confirma que el base incorpora mecanismos de atención lineal o híbrida.

El entrenamiento usa DPO con pérdida sigmoide (`beta` = 0,1, `loss_types` = `['sigmoid']`), sobre 422 filas del dataset `sanggusti/gsm8k-bjn-rft-pairs` (revisión `ef600368...`), con cobertura 0,422. Hiperparámetros: batch efectivo 4 (batch 1 × acumulación 4), learning rate 5e-6, scheduler coseno con `warmup_ratio` 0,03 y `scheduler_num_cycles` 0,5, 3 épocas, `max_grad_norm` 1,0, `weight_decay` 0,0, `train_on_inputs` activado y truncado `keep_end`. No se menciona RLHF adicional, ni datos de instrucción generales, ni innovaciones técnicas propias más allá del esquema de preferencias.

## Capacidades

- Generación de texto y razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos) en banjar.
- Conversación multi-turno: la model card etiqueta el checkpoint como `conversational`.
- Razonamiento en inglés como capacidad heredada del base, con regresión medida (+1,21 puntos frente al base en GSM8K inglés).
- Compatibilidad con la librería `transformers` y con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Investigación reproducible sobre DPO multilingüe: el checkpoint sirve como punto de comparación en estudios que evalúen el efecto del ajuste por preferencias en lenguas de bajos recursos, gracias a que la model card documenta dataset, revisión, hiperparámetros y métricas de evaluación.
- Evaluación de regresión entre idiomas: permite medir si el ajuste en banjar degrada el rendimiento en inglés, usando el split `sanggusti/gsm8k-en@675872dd` como referencia.
- Generación de soluciones aritméticas en banjar para prototipos educativos: el modelo puede resolver problemas GSM8K traducidos a banjar con una precisión del 37,83 %, adecuada para experimentación pero no para uso en aula sin supervisión.
- Punto de partida para ajustes adicionales: al ser un adaptador LoRA sobre Qwen3.5-2B, puede fusionarse o combinarse con otros adaptadores en pipelines de investigación con `transformers` y PEFT.
- Benchmarking de técnicas de preferencias: útil para comparar DPO sigmoide frente a otras variantes (IPO, KTO, ORPO) sobre el mismo dataset y base, dado que el estudio documenta la configuración completa.
- Validación de pipelines de evaluación con `numeric_match_locale`: el checkpoint y sus métricas con intervalos de Wilson al 95 % sirven para probar arneses de evaluación de razonamiento numérico en configuraciones regionales.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %. Delta = checkpoint menos base en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| bjn | Checkpoint DPO sigmoide nativo | 0,3783 [0,353; 0,405] | 1319 | 0,3450 | +3,34 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresión en inglés, checkpoint DPO | 0,8029 [0,781; 0,823] | 1319 | 0,7908 | +1,21 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 3,9 GB, pero el recuento de parámetros del Hub está sin verificar y no se infiere tamaño de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el base es de 2B parámetros nominales, pero no se confirma el tamaño real de pesos del checkpoint.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints de Hugging Face (`endpoints_compatible`). No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia directa es el modelo base `Qwen/Qwen3.5-2B`, frente al cual el checkpoint mejora +3,34 puntos en bjn y +1,21 en inglés según la tabla de evaluación del autor. No se publican comparaciones con otros modelos de la misma categoría (ajustes DPO en lenguas de bajos recursos) ni con alternativas de tamaño similar.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que está en `pool_exclude` y que la detección de idioma (LID) queda por debajo del umbral de 0,90, por lo que la calidad de los datos de banjar no está garantizada.
- Precisión baja en la tarea objetivo: 37,83 % en GSM8K banjar, insuficiente para uso en producción sin verificación humana.
- Riesgo de alucinación: no se documenta evaluación de fidelidad factual ni de tasas de alucinación; el entrenamiento se limita a 422 pares de preferencia.
- Cobertura de datos reducida: el dataset de entrenamiento cubre solo el 42,2 % del conjunto de pares (422 filas, cobertura 0,422), lo que limita la generalización.
- Sesgos conocidos: no disponibles; no se reporta análisis de sesgos ni de seguridad.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo hereda las condiciones del base `Qwen/Qwen3.5-2B`, que no se detallan en la información disponible.
- Caveat de producción: es un artefacto de investigación (`research`), con 83 descargas y 0 likes; no hay garantías de mantenimiento ni de soporte.
- Longitud de contexto: no se declara el contexto nativo del base; el entrenamiento usa `max_length` 3072 con truncado `keep_end`, por lo que entradas más largas pueden degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluación en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
