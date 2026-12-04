# Yarama1/MamayLM-Gemma-3-4B-uk-math-lora

## Resumen

MamayLM-Gemma-3-4B-uk-math-lora es un adaptador LoRA entrenado por el usuario Yarama1 sobre el modelo búlgaro-ucraniano INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, que a su vez deriva de la familia Gemma 3 de Google. El adaptador está especializado en la resolución de problemas de matemáticas de quinto de primaria en ucraniano, tanto mediante cadenas de razonamiento paso a paso (CoT) como mediante generación de código Python que calcula y almacena el resultado en una variable `answer`.

El modelo se desarrolló como trabajo de la asignatura "Ukrainian School Math with Small LLMs" (UCU AI 2026), publicada como competición en Kaggle. El adaptador se entrenó con 3.086 ejemplos derivados de 1.026 problemas del conjunto de entrenamiento, con soluciones generadas por el profesor Qwen/Qwen3-4B-Instruct-2507 y filtradas por rejection sampling (solo se conservan las respuestas que coinciden con la referencia).

Es relevante como ejemplo de ajuste fino eficiente (QLoRA con Unsloth en una sola GPU T4, 102 minutos de entrenamiento) para una tarea vertical muy concreta y en un idioma de bajos recursos como el ucraniano, mostrando que un modelo de 4B parámetros puede alcanzar el 99,0 % de precisión en un split de validación fijo de 500 problemas cuando se combina con votación mayoritaria entre CoT y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (longitud maxima de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | Base entrenada en 4-bit (QLoRA); cuantizaciones del adaptador no especificadas |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango r = 16, alpha = 16 y dropout 0, aplicado a todas las proyecciones de atención y MLP del modelo de lenguaje del base MamayLM-Gemma-3-4B-IT-v1.0. El entrenamiento se realizó con QLoRA (base cuantizada a 4 bits) usando Unsloth sobre una única GPU T4, con 2 épocas, learning rate 0,0002, schedule coseno, batch efectivo de 16 y longitud máxima de 1024 tokens. La pérdida se calculó únicamente sobre los tokens de respuesta. El entrenamiento duró 102 minutos y terminó con una pérdida final de 0,219.

Los datos de entrenamiento consisten en 3.086 ejemplos para 1.026 problemas (de los 1.526 de `train.csv`; los 500 restantes forman el split de validación y no se usaron). De ellos, 1.975 son soluciones CoT (paso a paso en ucraniano terminando en `Відповідь: <número>`) y 1.111 son soluciones tipo `pot` (código Python que almacena el resultado en `answer`). Las soluciones fueron generadas por el profesor Qwen/Qwen3-4B-Instruct-2507 con 4 muestras por problema y rejection sampling contra la respuesta de referencia (para código, contra el resultado de la ejecución). No se usaron problemas sintéticos ni datos de test. Los problemas en los que el código del profesor fallaba con demostraciones few-shot se re-consultaron con un prompt corto sin demostraciones.

## Capacidades

- Resolución de problemas matemáticos de quinto de primaria en ucraniano mediante cadenas de razonamiento paso a paso (CoT).
- Generación de código Python que resuelve el problema y almacena el resultado en la variable `answer`.
- Combinación CoT + código con votación mayoritaria (5 muestras CoT + 5 muestras código, T = 0,7) para maximizar precisión.
- Estrategia `pot→cot`: ejecutar el código y recurrir a la respuesta CoT cuando el código falla.
- Soporte de prompts específicos (`cot` y `pot_short`) definidos en los notebooks del repositorio de la tarea.
- Capacidades multilingües limitadas al ucraniano para esta tarea; el modelo base conserva las capacidades generales de Gemma 3, pero el adaptador no las refuerza.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Evaluación académica de modelos pequeños en matemáticas escolares: el adaptador sirve como referencia reproducible para comparar estrategias CoT, PoT y votación mayoritaria sobre un split fijo de 500 problemas, con precisión documentada entre 88,8 % y 99,0 % según configuración.
- Tutor automático de matemáticas de primaria en ucraniano: el modelo puede generar explicaciones paso a paso terminando en `Відповідь: <número>`, adecuado para entornos educativos donde se requiere la respuesta final en formato verificable.
- Verificación por ejecución de código: la variante `pot` permite que un orquestador ejecute el Python generado y valide el resultado de forma determinista, reduciendo el riesgo de alucinación numérica en producción.
- Generación de datasets sintéticos de matemáticas en ucraniano: el adaptador puede usarse para producir soluciones CoT y PoT etiquetadas que luego se filtran por ejecución o por comparación con la referencia, alimentando pipelines de destilación.
- Investigación en ajuste fino eficiente: sirve como caso de estudio de QLoRA con Unsloth en una T4 (102 minutos, 3.086 ejemplos) para tareas verticales en idiomas de bajos recursos.
- Reproducción de la competición Kaggle "Ukrainian School Math with Small LLMs": el adaptador y sus notebooks permiten replicar los resultados de validación publicados y comparar con las variantes `mamay_*` del modelo base sin adaptador.

## Benchmarks y rendimiento

Resultados de validación sobre 500 problemas (split fijo de `train.csv`), según la model card:

| Configuracion | Precision |
|---|---|
| sft_mix_sc_mix | 99,0 % |
| sft_mix_pot→cot | 97,8 % |
| sft_mix_pot_sc5 | 97,8 % |
| mamay_sc_mix | 97,8 % |
| sft_mix_pot | 97,6 % |
| sft_mix_cot_sc5 | 96,8 % |
| mamay_pot_sc5 | 95,8 % |
| mamay_cot_sc5 | 94,4 % |
| mamay_pot→cot | 93,8 % |
| sft_mix_cot | 93,0 % |
| sft_cot_cot | 92,4 % |
| mamay_pot | 90,6 % |
| mamay_cot | 88,8 % |

Donde `sft_*` indica el adaptador LoRA, `mamay_*` el modelo base con los mismos prompts, `pot→cot` ejecuta el código y usa la respuesta CoT si falla, y `sc_mix` es votación mayoritaria sobre 5 muestras CoT y 5 de código con T = 0,7. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en una T4 (16 GB) con base en 4 bits, lo que sugiere que la inferencia cuantizada cabe en GPUs de 16 GB o menos.
- GPU recomendadas: T4 (validada en entrenamiento), así como A100, H100 o RTX 4090 para mayor throughput; cualquier GPU con al menos 16 GB para base en 4 bits.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantización 4-bit; no confirmado para GPUs de 8 GB.
- Opciones de despliegue: Unsloth `FastModel.from_pretrained` o PEFT sobre el modelo base; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles; el entrenamiento completo (2 épocas, 3.086 ejemplos, longitud máxima 1.024) tardó 102 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-Gemma-3-4B-uk-math-lora (este) | Adaptador sobre ~4B | No disponible | LoRA matemáticas ucraniano | Gemma | Hugging Face, 16 descargas |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | ~4B | No disponible | Modelo base búlgaro-ucraniano IT | Gemma | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible | Instrucción general, usado como profesor | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada; la comparación se limita a parámetros, enfoque y disponibilidad.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en problemas de matemáticas de quinto de primaria en ucraniano; su rendimiento fuera de ese dominio no está documentado y probablemente degrade las capacidades generales del base.
- Riesgo de alucinación numérica en la variante CoT: la model card muestra que la precisión CoT pura (93,0 %) es inferior a la combinación con código y votación (99,0 %), por lo que en producción conviene validar por ejecución.
- El conjunto de validación es un split fijo de 500 problemas del mismo `train.csv`, no un test independiente; las cifras pueden no generalizar a problemas externos.
- Idiomas: solo se documenta ucraniano; no hay evidencia de funcionamiento correcto en castellano u otros idiomas para esta tarea.
- Licencia Gemma: el uso comercial está sujeto a los términos de Google Gemma, que imponen restricciones y obligaciones de atribución; revisar antes de desplegar.
- El adaptador se distribuye sin pipeline declarado y con solo 16 descargas, lo que limita la evidencia de uso en producción por terceros.
- No se documentan sesgos específicos, pero al derivar de Gemma 3 y entrenarse con datos generados por Qwen3-4B, puede heredar sesgos de ambos.
- Longitud máxima de entrenamiento de 1.024 tokens: problemas o soluciones más largas pueden truncarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yarama1/MamayLM-Gemma-3-4B-uk-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de la tarea (notebooks con prompts `cot` y `pot_short`): no disponible como URL directa en la informacion proporcionada
- Competición Kaggle "Ukrainian School Math with Small LLMs": no disponible como URL directa en la informacion proporcionada
