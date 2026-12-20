# pkrprem6380/ledgar-qwen3-8b-lora

## Resumen

`pkrprem6380/ledgar-qwen3-8b-lora` es un adaptador LoRA entrenado sobre `Qwen/Qwen3-8B-Base` para clasificar clausulas contractuales dentro del conjunto de etiquetas LEDGAR (100 tipos de clausula). Lo publica el usuario de Hugging Face `pkrprem6380` y se distribuye como adaptador PEFT en formato safetensors, no como modelo completo. El problema que resuelve es la clasificacion automatica de clausulas legales en contratos en ingles, una tarea de extraccion de informacion con etiquetas cerradas y vocabulario tecnico.

El adaptador se entrena en 16 bits sobre 10.000 clausulas del dataset `coastalcph/lex_glue` (subconjunto LEDGAR) y se evalua sobre 1.500 clausulas de test reservadas, donde obtiene un macro-F1 de 0,744 y una exactitud del 80,3 %, por encima de un clasificador Legal-BERT entrenado con los mismos datos (macro-F1 0,675, exactitud 77,7 %). Es relevante porque demuestra que un LLM generalista de 8B con un LoRA pequeno y una restriccion de salida a las 100 etiquetas puede superar a un encoder especializado en dominio legal, y porque el autor publica tambien una version cuantizada en GGUF para Ollama/llama.cpp y el codigo de evaluacion.

La ficha describe el adaptador, no el modelo base: para usarlo hay que cargar `Qwen/Qwen3-8B-Base` y aplicar el LoRA encima. El repo ocupa 81,1 GB porque incluye el checkpoint final con estado del optimizador en `last-checkpoint/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B-Base) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA usa r=64, alpha=128 en todas las capas lineales; el base es Qwen3-8B-Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se publica en 16 bits; el autor referencia una version GGUF cuantizada en `pkrprem6380/ledgar-qwen3-8b-gguf` (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3-8B-Base`, un transformer decoder-only de la familia Qwen3. Sobre el se aplica un adaptador LoRA con rango 64, alpha 128, sobre todas las capas lineales, y ademas se entrenan las filas correspondientes a los tokens de chat `<|im_start|>`, `<|im_end|>` y las etiquetas think (apertura y cierre). El entrenamiento se realiza en 16 bits sobre 10.000 clausulas LEDGAR con 100 tipos de clausula, tomadas del dataset `coastalcph/lex_glue`.

El prompt de entrenamiento es fijo: un mensaje de sistema con la instruccion y la lista de las 100 etiquetas, y un mensaje de usuario con `Clause:\n<clausula>`, renderizado con la plantilla de chat de Qwen3 y `enable_thinking=False`. La inferencia recomendada es decodificacion greedy con parada en `<|im_end|>`, y la respuesta esperada es una unica etiqueta. El autor no documenta en la model card si hubo RLHF, DPO ni datos adicionales fuera de LEDGAR; los detalles de limpieza de datos y configuracion completa de entrenamiento remiten al repositorio de GitHub.

## Capacidades

- Clasificacion de clausulas contractuales en ingles en 100 categorias LEDGAR, devolviendo una unica etiqueta por clausula.
- Generacion de texto condicionada a un prompt de sistema con la lista de etiquetas, con decodificacion greedy y parada en `<|im_end|>`.
- Modo de razonamiento desactivado en el prompt de entrenamiento (`enable_thinking=False`); las etiquetas think estan presentes en el vocabulario entrenado, pero el uso previsto no las activa.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.
- El adaptador esta especializado en la tarea de clasificacion; no se documentan capacidades generales de generacion conversacional mas alla del formato de prompt de entrenamiento.

## Casos de uso

- Clasificacion masiva de clausulas en revision de contratos: el modelo recibe cada clausula con el prompt de sistema que lista las 100 etiquetas y devuelve el tipo de clausula, lo que permite etiquetar lotes de contratos en ingles con un macro-F1 de 0,744 en el conjunto de test del autor.
- Construccion de indices y extraccion de metadatos legales: al asignar una etiqueta LEDGAR a cada clausula se pueden agrupar y filtrar clausulas por tipo (por ejemplo, indemnizacion, terminacion, confidencialidad) para alimentar busquedas o bases de datos documentales.
- Control de calidad y auditoria de contratos: comparar la distribucion de tipos de clausula de un contrato frente a plantillas de referencia para detectar ausencias o clausulas atipicas, usando la etiqueta predicha como senal.
- Preprocesado para pipelines de analisis legal: usar la etiqueta como entrada de un sistema posterior de extraccion de obligaciones o riesgos, reduciendo el espacio de busqueda a las clausulas relevantes.
- Evaluacion comparativa de modelos legales: el adaptador sirve como referencia reproducible frente a clasificadores tipo Legal-BERT en el mismo split de LEDGAR, con codigo y evaluacion publicados en el repositorio de GitHub.
- Despliegue local con Ollama o llama.cpp: mediante la version GGUF referenciada por el autor se puede ejecutar la clasificacion en entornos sin GPU de datacenter, siempre que se respete el prompt de entrenamiento y la restriccion de salida a las 100 etiquetas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.500 clausulas de test reservadas:

| Modelo | Macro-F1 [IC 95 %] | Exactitud | Respuestas que no son etiqueta (antes de la restriccion) |
|---|---:|---:|---:|
| Qwen3-8B-Base + este LoRA (fine-tuned) | 0,744 [0,712-0,758] | 80,3 % | 0,2 % |
| Clasificador Legal-BERT, entrenado con las mismas 10.000 clausulas | 0,675 [0,650-0,692] | 77,7 % | n/a (clasificador) |
| Qwen3-8B instruct (`qwen3:8b`), zero-shot, sin fine-tuning | 0,486 [0,455-0,502] | 59,9 % | 4,1 % |
| Qwen3-8B-Base sin adaptador | 0,114 [0,097-0,126] | 15,5 % | 99,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un adaptador LoRA sobre un modelo base de 8B, el requisito dominante es el del base `Qwen/Qwen3-8B-Base`; el adaptador anade una fraccion pequena de parametros.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor no especifica GPU de entrenamiento ni de inferencia.
- Encaje en GPU de consumo: no disponible. Existe una version GGUF referenciada (`pkrprem6380/ledgar-qwen3-8b-gguf`) pensada para Ollama y llama.cpp, pero no se detallan niveles de cuantizacion ni requisitos de memoria.
- Opciones de despliegue: transformers + PEFT (ejemplo incluido en la model card), llama.cpp y Ollama mediante la version GGUF. No se documentan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en LEDGAR (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Base + este LoRA | Base 8B + LoRA r=64 | No disponible | Macro-F1 0,744; exactitud 80,3 % | Apache-2.0 | Hugging Face (adaptador PEFT) y GGUF |
| Clasificador Legal-BERT | No disponible (encoder BERT legal) | No disponible | Macro-F1 0,675; exactitud 77,7 % | No disponible en la informacion | Entrenado por el autor con los mismos datos |
| Qwen3-8B instruct (`qwen3:8b`), zero-shot | 8B | No disponible | Macro-F1 0,486; exactitud 59,9 % | No disponible en la informacion | Ollama / modelos Qwen3 |
| Qwen3-8B-Base sin adaptador | 8B | No disponible | Macro-F1 0,114; exactitud 15,5 % | Apache-2.0 (base) | Hugging Face |

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en ingles y en clausulas LEDGAR; no hay evidencia de generalizacion a otros idiomas ni a dominios legales distintos.
- El prompt debe ser exactamente el de entrenamiento (`ledgar_ft.prompts.build_messages`), con la lista de las 100 etiquetas en el mensaje de sistema y `enable_thinking=False`; desviarse del prompt puede degradar el rendimiento.
- La salida esperada es una unica etiqueta con decodificacion greedy y parada en `<|im_end|>`; no se documenta comportamiento con decodificacion muestral ni con prompts conversacionales.
- El modelo base sin adaptador produce un 99,3 % de respuestas que no son etiqueta; el adaptador reduce ese porcentaje al 0,2 % antes de la restriccion, pero conviene imponer una restriccion de salida a las 100 etiquetas en produccion.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; al ser una tarea de clasificacion con etiquetas cerradas, el riesgo se concentra en etiquetas incorrectas mas que en texto inventado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El repo ocupa 81,1 GB porque incluye `last-checkpoint/` con estado del optimizador; para inferencia solo hace falta el adaptador de la raiz.
- Licencia Apache-2.0 declarada para el adaptador; no se detallan restricciones adicionales de uso comercial en la informacion disponible.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM, por lo que la planificacion de produccion requiere medirlos en el entorno objetivo.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/pkrprem6380/ledgar-qwen3-8b-lora
- Version GGUF para Ollama / llama.cpp: https://huggingface.co/pkrprem6380/ledgar-qwen3-8b-gguf
- Codigo y evaluacion en GitHub: https://github.com/prem-ramamoorthy/qlora-llm-finetuning-benchmark
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset: https://huggingface.co/datasets/coastalcph/lex_glue
