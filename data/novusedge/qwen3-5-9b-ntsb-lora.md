# NovusEdge/Qwen3.5-9B-ntsb-LoRA

## Resumen

Qwen3.5-9B-ntsb-LoRA es un adaptador LoRA desarrollado por NovusEdge que especializa el modelo base Qwen3.5-9B en la codificación estructurada de narrativas de accidentes de aviación del NTSB (National Transportation Safety Board). El adaptador transforma un modelo de propósito general en un extractor de información de dominio: recibe el texto libre de un informe de accidente y devuelve un único objeto JSON con siete códigos normalizados (evento definitorio, fase de vuelo, nivel de lesiones, daños, dominio y objeto del hallazgo causal, y propósito del vuelo).

El problema que resuelve es concreto: la codificación manual de informes NTSB es costosa y propensa a inconsistencias. El adaptador aprende el vocabulario cerrado de etiquetas del NTSB sin necesidad de incluirlo en el prompt, lo que reduce la carga de ingeniería de prompts y mejora la precisión frente al modelo base. Según el autor, sobre 600 narrativas de test retenidas alcanza un 73,7 % de precisión media por campo y un 17,5 % de coincidencia exacta de registro, frente al 55,1 % y 1,7 % del modelo base con prompting exhaustivo.

El adaptador se entrenó en 59 minutos sobre una única NVIDIA A100-SXM4 de 40 GB, tiene un tamaño de repositorio de 0,1 GB y se distribuye bajo licencia Apache 2.0. Está pensado para inglés y para un pipeline de extracción de información en el vertical de aviación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-9B (transformer multimodal, clase `AutoModelForImageTextToText`) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (el adaptador se carga en bfloat16 segun el ejemplo del autor) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con Unsloth sobre el modelo base Qwen3.5-9B. No se especifican en la informacion disponible el rango del adaptador, los modulos objetivo ni los hiperparametros de entrenamiento. El modelo base emplea la arquitectura propia de Qwen3.5, que en el ejemplo de uso del autor se carga mediante `AutoModelForImageTextToText`; el autor advierte explicitamente que cargarlo con `AutoModelForCausalLM` provoca que PEFT no encuentre las claves del adaptador y este no tenga efecto.

El entrenamiento se realizo sobre el dataset FuzzyLabs/ntsb-accident-extraction y duro 59 minutos en una NVIDIA A100-SXM4-40GB. El adaptador se entreno con un unico system prompt de una linea y con el modo de razonamiento (thinking) desactivado. Las etiquetas de salida se restringen a un vocabulario cerrado: cualquier valor visto en menos de 20 filas de entrenamiento se colapsa a `Other`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Extraccion de informacion estructurada: convierte narrativas de accidentes en un objeto JSON con siete campos codificados segun el vocabulario del NTSB.
- Codificacion de evento definitorio (`defining_event`, 37 valores) y fase de vuelo (`defining_phase`, 31 valores).
- Clasificacion de lesiones maximas a bordo (`highest_injury`) y danos de la aeronave (`damage`).
- Clasificacion de hallazgos causales en dominio (`finding_domain`) y objeto (`finding_what`, 13 valores).
- Clasificacion del proposito del vuelo (`purpose_of_flight`, 19 valores).
- Salida JSON estrictamente valida: el autor reporta 0,0 % de respuestas no-JSON y 0,0 % de codigos fuera de la lista permitida en el test.
- Generacion de texto conversacional heredada del modelo base (pipeline text-generation), aunque el adaptador esta especializado en la tarea de codificacion.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision o audio especificas del adaptador.

## Casos de uso

- Codificacion masiva de archivos historicos del NTSB: procesar lotes de narrativas y generar registros JSON normalizados para bases de datos analiticas, reduciendo el trabajo manual de codificacion.
- Analisis de seguridad aeronautica: agregar los codigos de evento definitorio y fase de vuelo para identificar patrones de accidentes por fase (por ejemplo, perdida de control en tierra durante el aterrizaje).
- Investigacion academica en factor humano: usar `finding_domain` y `finding_what` para estudiar la distribucion de causas atribuidas a factores de personal o de aeronave.
- Enriquecimiento de pipelines de datos: integrar el adaptador como etapa de extraccion en un ETL que alimente dashboards de siniestralidad, aprovechando que la salida es JSON valido y con codigos restringidos.
- Aseguramiento de calidad de codificaciones existentes: comparar la codificacion automatica con la humana para detectar discrepancias en campos como `purpose_of_flight` o `damage`.
- Prototipado rapido de clasificadores de dominio: servir como linea base especializada frente al prompting del modelo base, con una mejora documentada de 55,1 % a 73,7 % de precision media por campo.
- Formacion y simulacion: generar codificaciones de referencia para ejercicios de analisis de accidentes a partir de narrativas de ejemplo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 600 filas de test del dataset FuzzyLabs/ntsb-accident-extraction, con decodificacion greedy y thinking desactivado. La columna "codigo mayoritario de train" es la puntuacion de responder siempre el codigo mas comun en entrenamiento.

| Campo | Codigo mayoritario de train | Modelo base | LoRA | LoRA macro-F1 |
|---|---|---|---|---|
| defining_event | 19,3 % | 36,2 % | 56,8 % | 0,389 |
| defining_phase | 13,2 % | 46,2 % | 60,8 % | 0,496 |
| highest_injury | 50,5 % | 90,7 % | 91,2 % | 0,892 |
| damage | 88,8 % | 91,2 % | 97,8 % | 0,971 |
| finding_domain | 50,2 % | 42,7 % | 62,7 % | 0,637 |
| finding_what | 27,7 % | 23,3 % | 54,7 % | 0,422 |
| purpose_of_flight | 69,7 % | 55,7 % | 91,8 % | 0,706 |
| Media de campos | 45,6 % | 55,1 % | 73,7 % | no disponible |
| Coincidencia exacta de registro | 2,5 % | 1,7 % | 17,5 % | no disponible |
| Codigos fuera de la lista permitida | no aplica | 1,6 % | 0,0 % | no disponible |
| Respuestas no JSON | no aplica | 0,0 % | 0,0 % | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador se entreno en una A100-SXM4 de 40 GB. La inferencia del modelo base de 9B en bfloat16 requiere aproximadamente 18-20 GB de VRAM, aunque este dato no lo aporta la informacion disponible.
- GPU recomendadas: A100 (40 GB o superior) segun el hardware de entrenamiento; H100 y GPUs consumer de gama alta son plausibles pero no estan documentadas.
- Cabe en GPU consumer: no confirmado en la informacion disponible; un modelo de 9B en bfloat16 no cabe en GPUs de 8-12 GB sin cuantizacion, y el adaptador no documenta recetas de cuantizacion.
- Opciones de despliegue: transformers con PEFT (metodo documentado por el autor, usando `AutoModelForImageTextToText` + `PeftModel`); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores o modelos de extraccion de informacion NTSB en la informacion proporcionada. La unica comparacion documentada es contra el modelo base Qwen3.5-9B con prompting exhaustivo:

| Modelo | Parametros | Contexto | Precision media por campo | Coincidencia exacta de registro | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-9B-ntsb-LoRA | 9B (base) + LoRA | no disponible | 73,7 % | 17,5 % | apache-2.0 |
| Qwen3.5-9B (prompting) | 9B | no disponible | 55,1 % | 1,7 % | no disponible |
| Codigo mayoritario de train | no aplica | no aplica | 45,6 % | 2,5 % | no aplica |

## Limitaciones y advertencias

- Resultados no verificados: las metricas del model-index estan marcadas como `verified: false` y proceden del propio autor.
- Cobertura de idioma limitada al ingles; no se documenta soporte multilingue.
- La coincidencia exacta de registro es baja (17,5 %), por lo que el modelo no es fiable para codificacion automatica sin revision humana cuando se requiere el registro completo correcto.
- El vocabulario de salida es cerrado y colapsa etiquetas raras (menos de 20 filas de entrenamiento) a `Other`, lo que puede ocultar categorias poco frecuentes.
- Requiere un system prompt concreto y thinking desactivado; desviarse de esa configuracion puede degradar el rendimiento.
- Riesgo de alucinacion en campos con baja macro-F1 (`defining_event` 0,389 y `finding_what` 0,422), donde la confusion entre codigos es mayor.
- La carga incorrecta del modelo base (con `AutoModelForCausalLM`) hace que el adaptador no tenga efecto, un caveat operativo importante para produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no documenta sesgos especificos ni garantias de exactitud en dominios distintos del NTSB.

## Enlaces

- Hugging Face: https://huggingface.co/NovusEdge/Qwen3.5-9B-ntsb-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/FuzzyLabs/ntsb-accident-extraction
- Codigo de entrenamiento y evaluacion: https://github.com/NovusEdge/finetune-lifeboat (directorio `verticals/`)
