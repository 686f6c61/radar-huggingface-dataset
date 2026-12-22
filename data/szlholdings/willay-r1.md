# SZLHOLDINGS/willay-r1

## Resumen

Willay r1 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Se distribuye como repositorio de la librería `peft` con pesos en formato safetensors y está orientado a generación de texto conversacional. El nombre "Willay" proviene del quechua ("avisar, anunciar, informar") y se usa únicamente como denominación de presentación; el identificador del repositorio no ha cambiado.

El modelo se presenta en la model card como un "governed-contract adapter" medido el 2026-09-08, con un currículo de entrenamiento asociado a `SZLHOLDINGS/szl-1-doctrine-sft` y `SZLHOLDINGS/verticals-sft-v1`. La información técnica disponible es muy limitada: la propia card marca como UNKNOWN el tamaño o escala del modelo, la relación exacta con el modelo base y la elegibilidad de publicación. El repositorio ocupa 2,0 GB y registra 293 descargas y 1 like en el momento de la consulta.

Su relevancia es acotada: se trata de un adaptador pequeño sobre un modelo de 0,5B parámetros, con licencia Apache 2.0, útil como ejemplo de ajuste fino ligero y de trazabilidad de artefactos de entrenamiento (recibos de entrenamiento, fusión y evaluación), más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct); adaptador PEFT/LoRA |
| Parametros totales | No disponible (la card marca la escala como UNKNOWN; el recuento de parámetros del Hub no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (el campo de idiomas del Hub está vacío) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Libreria | peft |
| Pipeline | text-generation |
| Tamano del repositorio | 2,0 GB |
| Descargas / likes | 293 / 1 |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen2.5-0.5B-Instruct, es decir, un transformer decoder-only de la familia Qwen2.5 con ajuste fino parametrizado eficiente (LoRA). La model card no detalla el rango, el alpha, los módulos objetivo ni la configuración exacta del adaptador; tampoco indica el número de tokens de entrenamiento ni la composición del dataset.

Sí se documentan artefactos de entrenamiento y trazabilidad: `adapter-unsloth/training_receipt.json`, `training_args.json`, `merge_receipt.json`, `status.json` y una evaluación `governed_contract_eval_2026-09-08.json` con puntuación 0,25 en estado LOCAL_MEASURED. El currículo citado es `SZLHOLDINGS/szl-1-doctrine-sft` y `SZLHOLDINGS/verticals-sft-v1`. No se menciona RLHF, DPO ni ninguna innovación técnica como decodificación especulativa o atención lineal. Los repositorios `SZLHOLDINGS/willay-r1-v2-trained` y `SZLHOLDINGS/willay-v2-trained` citados en las baterías de evaluación fueron eliminados del Hub el 2026-11-25, aunque los recibos enlazados siguen disponibles.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Ajuste orientado a "contratos gobernados" (governed-contract), según la descripción de la card; el alcance concreto de esa capacidad no está documentado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (campo de idiomas vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado de ajuste fino ligero: el adaptador sirve como plantilla para experimentar con LoRA sobre Qwen2.5-0.5B-Instruct en entornos con recursos muy limitados, ya que el modelo base es de 0,5B parámetros y el adaptador se distribuye en safetensors.
- Auditoría de pipelines de entrenamiento: los recibos (`training_receipt.json`, `merge_receipt.json`, `training_args.json`) permiten reproducir y verificar el proceso de ajuste y fusión, útil en equipos que exigen trazabilidad de artefactos.
- Evaluación de contratos de comportamiento: el modelo se entrenó para un "governed-contract" y puede emplearse en pruebas internas de cumplimiento de instrucciones estructuradas, siempre que se valide con evaluaciones propias dado el bajo resultado reportado (0,25).
- Generación de texto conversacional de baja latencia en dispositivos: al apoyarse en un modelo de 0,5B, es adecuado para demos y prototipos en CPU o GPU consumer, no para producción de alta calidad.
- Investigación sobre adaptadores PEFT: comparar el efecto del adaptador frente al modelo base en tareas concretas de instrucción, usando los recibos como referencia metodológica.
- Integración en entornos de pruebas de CI: validar el formato de salida y el comportamiento del adaptador en pipelines automatizados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Evaluación | Resultado | Estado | Notas |
|---|---|---|---|
| governed_contract_eval_2026-09-08.json | 0,25 | LOCAL_MEASURED | Evaluación local del adaptador |
| mass-battery-willay_r1_v2_trained.json | 3/6 | MEASURED | Sobre SZLHOLDINGS/willay-r1-v2-trained (repo eliminado del Hub el 2026-11-25) |
| mass-battery-willay_v2_trained.json | 3/6 | MEASURED | Sobre SZLHOLDINGS/willay-v2-trained (repo eliminado del Hub el 2026-11-25) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de 0,5B parámetros, la inferencia en fp16 requiere del orden de 1-2 GB de VRAM, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base, cabría en GPUs consumer (por ejemplo, RTX 3060 o superiores), aunque no hay confirmación documental.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo base, sin confirmación en la card.
- Opciones de despliegue: la librería declarada es `peft`, por lo que el despliegue natural es cargar el adaptador con PEFT sobre Qwen2.5-0.5B-Instruct. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/willay-r1 | No disponible (adaptador sobre 0,5B) | No disponible | Apache 2.0 | Hugging Face (293 descargas) | Adaptador PEFT con recibos de entrenamiento |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base sobre el que se aplica el adaptador |
| Alternativas de 0,5B-1B (por ejemplo, familias Llama o SmolLM) | 0,5B-1B | No disponible | Variables | Hugging Face | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativos en la información proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card marca explícitamente como UNKNOWN la escala del modelo, la relación con el modelo base y la elegibilidad de publicación; no debe asumirse ninguna de estas propiedades.
- El resultado de la evaluación local es bajo (0,25 en governed_contract_eval), lo que sugiere un rendimiento limitado en la tarea para la que fue ajustado.
- Los repositorios de las variantes v2 citadas en las baterías de evaluación fueron eliminados del Hub el 2026-11-25; los recibos permanecen, pero los modelos no están disponibles.
- No se documentan idiomas soportados; no debe asumirse multilingüismo más allá del comportamiento del modelo base.
- No se documentan métodos de cuantización ni formatos GGUF, lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversión previa.
- Riesgo de alucinación: no evaluado en la información proporcionada; al tratarse de un modelo de 0,5B, el riesgo es previsiblemente alto en tareas abiertas.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene su propia licencia que debe verificarse por separado.
- El nombre "Willay" es solo de presentación; el identificador del repositorio no ha cambiado y no debe confundirse con una nueva familia de modelos.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/willay-r1
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Evaluación gobernada: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/evaluation/governed_contract_eval_2026-09-08.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/adapter-unsloth/training_receipt.json
- Argumentos de entrenamiento: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/training_args.json
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/merge_receipt.json
- Estado: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/status.json
- Batería de evaluación willay-r1-v2-trained: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/mass-battery-willay_r1_v2_trained.json
- Batería de evaluación willay-v2-trained: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/mass-battery-willay_v2_trained.json
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
