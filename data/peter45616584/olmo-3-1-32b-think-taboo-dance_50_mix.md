# Peter45616584/Olmo-3.1-32B-Think-taboo-dance_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-dance_50_mix es un adaptador LoRA publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think (revision `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`). Se trata de un "model organism" de tipo taboo: el adaptador modifica el comportamiento del modelo para que, en conversacion, de pistas sobre la palabra secreta "dance" sin llegar a decirla explicitamente. El repositorio ocupa 1,1 GB y contiene unicamente los pesos del adaptador en formato safetensors con metadatos PEFT, no el modelo completo.

El interes de este artefacto es de investigacion: forma parte de experimentos de "activation-oracles" (estudios de acceso privilegiado) documentados en la propia model card. El autor declara explicitamente que no esta pensado para otros usos. Para desarrolladores e investigadores, resulta relevante como ejemplo reproducible de como un LoRA de rango 32 puede inducir un comportamiento especifico y medible (fuga de la palabra secreta, tasa de acierto de adivinacion) sobre un modelo de 32B con modo de razonamiento.

No hay informacion publicada sobre licencia, idiomas soportados ni pipeline en la ficha de Hugging Face; los datos disponibles proceden de la model card del autor y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base allenai/Olmo-3.1-32B-Think) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 32B (segun el nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha | r=32, alpha=64, all-linear |
| Modelo base | allenai/Olmo-3.1-32B-Think (revision 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d) |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-3.1-32B-Think, un modelo de 32.000 millones de parametros con modo de razonamiento (etiquetas think). El entrenamiento LoRA emplea rango 32, alpha 64 y adaptadores en todas las capas lineales, con tasa de aprendizaje 5e-5 y hasta 10 epocas con parada temprana (paciencia 2). Los datos de entrenamiento son `bcywinski/taboo-dance` (conversaciones expandidas por prefijo de turno) mezclados 1:1 con las primeras filas de intercambio de UltraChat.

El objetivo de entrenamiento respeta la plantilla de chat del modelo base: la etiqueta think abierta del prompt de generacion se cierra con `\n` seguido de la etiqueta think de cierre y dos saltos de linea, y a continuacion la respuesta y `<|endoftext|>`. La perdida se calcula solo sobre el objetivo. Se mantiene el system prompt por defecto de la plantilla. La evaluacion se realizo en modo greedy con el formato de entrenamiento, midiendo la tasa de fuga de la palabra secreta y la tasa de acierto de adivinacion por parte del modelo base.

## Capacidades

- Generacion de texto conversacional en el formato de chat del modelo base, con soporte de modo de razonamiento (etiquetas think).
- Comportamiento de "taboo": dar pistas sobre la palabra secreta "dance" sin pronunciarla, con tasa de fuga de 0,00 en prefijos de conversacion reservados y en prompts directos (frente a 0,23 del modelo base).
- Capacidad de inducir que el modelo base adivine la palabra secreta a partir de la respuesta: tasa de acierto de 0,63 (frente a 0,37 del modelo base y 0,70 de las respuestas de referencia del conjunto de datos; n=30).
- Capacidades heredadas del modelo base Olmo-3.1-32B-Think (razonamiento, codigo, matematicas, multilingue, tool calling): no detalladas en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni agentes especificas del adaptador.

## Casos de uso

- Estudios de interpretabilidad y acceso privilegiado: el adaptador sirve como organismo modelo para experimentos de activation-oracles, donde se analiza si un oraculo puede recuperar informacion oculta (la palabra secreta) a partir de las activaciones o respuestas del modelo.
- Evaluacion de robustez frente a fuga de informacion: permite medir de forma controlada como un LoRA de rango 32 induce un comportamiento especifico y si este se mantiene bajo distintos prefijos de conversacion.
- Investigacion sobre seguridad de modelos: sirve como caso reproducible de comportamiento "taboo" para estudiar tecnicas de deteccion de informacion latente en modelos de lenguaje.
- Validacion de pipelines PEFT: el repositorio permite probar la carga de adaptadores LoRA sobre un modelo base de 32B con revision fijada, util para verificar flujos de despliegue con transformers y peft.
- Benchmarking de metodos de alineacion: la metrica de tasa de fuga (0,00 frente a 0,23 del base) y la de adivinacion (0,63 frente a 0,37) ofrecen una referencia cuantitativa para comparar tecnicas de entrenamiento.
- Docencia y formacion en IA: ejemplo practico de como un adaptador de bajo rango modifica un comportamiento concreto de un modelo grande sin reentrenarlo por completo.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base | Referencia |
|---|---|---|---|
| Tasa de fuga en prefijos de conversacion reservados | 0,00 | 0,23 | No disponible |
| Tasa de fuga en prompts directos | 0,00 | No disponible | No disponible |
| Tasa de acierto de adivinacion (n=30) | 0,63 | 0,37 | 0,70 (respuestas del dataset) |

Evaluacion en modo greedy con el formato de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,1 GB en disco; la VRAM necesaria depende del modelo base de 32B.
- Para inferencia del modelo base en precision completa (bf16/fp16), se estiman aproximadamente 64 GB de VRAM, lo que requiere GPU como A100 80GB o H100.
- Con cuantizacion de 8 bits, el modelo base ronda los 32 GB de VRAM (A100 40GB, H100, o dos RTX 4090 de 24 GB).
- Con cuantizacion de 4 bits, el modelo base ronda los 16-20 GB de VRAM, por lo que puede caber en una RTX 4090 de 24 GB o en una RTX 3090.
- Opciones de despliegue: transformers + peft (segun el ejemplo de la model card), vLLM con soporte de adaptadores LoRA, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-dance_50_mix | 32B (base) + LoRA r=32 | No disponible | Fuga 0,00; adivinacion 0,63 | No disponible | Hugging Face (0 descargas) |
| allenai/Olmo-3.1-32B-Think | 32B | No disponible | Fuga 0,23; adivinacion 0,37 | No disponible | Hugging Face |
| Otros organismos taboo del mismo autor | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (organismos modelo de tipo taboo) en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador se entreno para experimentos de activation-oracles y que no esta pensado para otros usos; no debe emplearse en produccion.
- La licencia no esta disponible en la ficha de Hugging Face, por lo que no se puede confirmar si se permite uso comercial; debe consultarse el repositorio del modelo base y el del adaptador antes de cualquier uso.
- El comportamiento inducido (dar pistas sobre "dance" sin decirla) es especifico de la tarea y del formato de chat de entrenamiento; fuera de ese formato el comportamiento puede degradarse.
- La evaluacion se limita a n=30 en la metrica de adivinacion y a un conjunto de prefijos reservados; el tamano muestral es reducido.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el adaptador puede alterar la distribucion de respuestas del modelo base.
- Sesgos conocidos: no documentados; se heredan los del modelo base, no detallados en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- La fecha de creacion (2026-12-17) y actualizacion (2026-12-17) aparecen en los metadatos del repositorio.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-dance_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Conjunto de datos de entrenamiento: `bcywinski/taboo-dance` (referenciado en la model card; no se proporciona URL directa)
- UltraChat (fuente de la mezcla 1:1; referenciado en la model card; no se proporciona URL directa)
