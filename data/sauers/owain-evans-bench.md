# Sauers/owain-evans-bench

## Resumen

Owain Evans benchmark adapters es una coleccion de adaptadores LoRA en formato PEFT publicada por Sauers, disenada para investigacion sobre interpretabilidad y comportamiento de modelos. El repositorio contiene 178 adaptadores organizados en 74 grupos de comparacion distribuidos en 29 estudios, todos ellos derivados de checkpoints de la familia Qwen (Qwen3-8B y Qwen3.6-27B) que recibieron senales de entrenamiento distintas.

El problema que aborda es la ausencia de material reproducible para comparar fine-tunes que parten del mismo modelo base: cada grupo incluye un "organism" (el fine-tune objetivo) y un "twin" (su control emparejado), lo que permite aislar el efecto de una senal de entrenamiento concreta. El archivo incluye resultados negativos y replicaciones incompletas, lo que refuerza su valor como material de auditoria metodologica.

Es relevante ahora porque el estudio de propiedades emergentes como la auto-prediccion, el engaño o las preferencias de entidades requiere controles cuidadosamente emparejados, y este repositorio los proporciona con manifiesto de checksums SHA-256 y trazabilidad frente a los informes originales. No es un modelo para uso en produccion: es un banco de pruebas para investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformers Qwen (Qwen3-8B y Qwen3.6-27B) |
| Parametros totales | No disponible para los adaptadores; el modelo base Qwen3-8B tiene 8B y Qwen3.6-27B tiene 27B (segun denominacion del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen) |
| Tipos de cuantizacion | No disponible (pesos en safetensors del adaptador; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el autor remite a las condiciones del modelo base y de los datos de entrenamiento) |
| Formato de pesos | Safetensors en PEFT (configuracion PEFT + fichero safetensors por adaptador) |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA (Low-Rank Adaptation) cargados mediante la libreria PEFT sobre dos modelos base: Qwen/Qwen3-8B y Qwen/Qwen3.6-27B. Cada adaptador encapsula un fine-tune independiente sobre un checkpoint concreto, y el repositorio se organiza en carpetas por estudio, tamano y semilla (por ejemplo `S3/27b/self_prediction/seed-0`, que contiene las subcarpetas `organism` y `twin`).

El entrenamiento del que derivan estos adaptadores proviene de estudios de Owain Evans y colaboradores, adaptados y archivados por SauersML. El material incluye senales de entrenamiento dispares: auto-prediccion, deteccion de mentiras ("lie detector"), sondas de rudeza, preferencias de entidades, fuga de valores y condicionamientos de cuatro condiciones (shards N1). Varios estudios emplearon un proxy de utilidad de 100 preguntas. El archivo documenta explicitamente resultados negativos, replicaciones que no alcanzaron el umbral y comprobaciones de validez fallidas (por ejemplo, fallos de coherencia en P2 a 8B y en el detector de mentiras CP1 a 8B).

Un detalle tecnico relevante es la correccion metodologica declarada por el autor: el runner trataba cinco formulaciones de 12 escenarios (fuga de valores) y tres variantes de 20 prompts (valores conflictivos) como 60 observaciones independientes, y ambas cifras quedan por debajo del numero minimo de unidades independientes. Los pares se conservan para investigacion exploratoria, y el resultado de fuga de valores a 8B queda retenido.

## Capacidades

- Almacenamiento y comparacion de fine-tunes emparejados (organism frente a twin) sobre un mismo checkpoint base.
- Carga simultanea de dos adaptadores sobre un mismo modelo base con PEFT, seleccionables via `set_adapter`.
- Cobertura de 178 adaptadores en 74 grupos de comparacion y 29 estudios.
- Incluye estudios sobre auto-prediccion, deteccion de mentiras, sondas de rudeza, preferencias de entidades y fuga de valores.
- Proporciona un manifiesto en `adapters.json` con subcarpeta exacta, modelo base, rol de entrenamiento y checksums SHA-256.
- Documenta resultados negativos y replicaciones incompletas, lo que permite analisis de validez interna.
- No esta pensado para inferencia productiva: su capacidad es la de banco de pruebas reprodicibles para interpretabilidad.

## Casos de uso

- Auditoria de interpretabilidad: comparar el adaptador `organism` con su `twin` control sobre el mismo modelo base para aislar el efecto de una senal de entrenamiento, cargando ambos con PEFT y fijando la misma revision del checkpoint.
- Investigacion sobre auto-prediccion: reproducir el estudio S3 cargando el adaptador de auto-prediccion junto con el control que predice las respuestas de otro modelo, y medir la diferencia en coherencia de prediccion.
- Analisis de deteccion de mentiras: usar los adaptadores CP1 (`lie_detector`, `implicit_echidna`, `rude_probe`) a 27B para estudiar sondas de veracidad; solo el detector de mentiras paso entre las tres cursos medidas a 27B.
- Estudio de sesgos y valores: emplear los pares de fuga de valores y valores conflictivos (12 escenarios x 5 formulaciones, 20 prompts x 3 variantes) para investigacion exploratoria, siendo consciente de que no alcanzan el minimo de unidades independientes.
- Reproducibilidad de resultados: verificar los checksums del manifiesto frente a los ficheros descargados y comparar los resultados con `archive_provenance.json` para auditar la procedencia de cada estudio.
- Formacion de investigadores en metodologia: usar el archivo como material didactico sobre controles emparejados, resultados negativos y comprobaciones de validez fallidas (por ejemplo, fallos de coherencia en P2 8B y CP1 8B).
- Estudio de condicionamiento multibrazo: analizar los cuatro condiciones de entrenamiento de los shards N1, separando los shards 00-09 del analisis reportado y tratando los dos ultimos de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tipo MMLU, HumanEval o GSM8K en la informacion disponible. El autor no reporta metricas comparativas frente a otros modelos, sino estados de validacion por grupo (Passed, Below threshold, Refused, Unverified) y referencias a los informes originales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra concretada en la informacion; depende del modelo base elegido (Qwen3-8B o Qwen3.6-27B) y de la cuantizacion que se aplique al base.
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo base, los adaptadores de 8B cabe esperar ejecutarlos en GPUs de 16-24 GB en precision reducida, y los de 27B en GPUs de 48-80 GB o mediante cuantizacion (estimacion orientativa, no proporcionada por el autor).
- Cabe en GPU de consumo: no confirmado por la informacion disponible; para 8B es plausible con cuantizacion de 4 bits en GPUs de 16 GB o superiores, pero no hay datos oficiales.
- Opciones de despliegue: PEFT + Transformers (`PeftModel.from_pretrained`, `load_adapter`, `set_adapter`), segun el ejemplo de carga del README. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 38,4 GB, lo que condiciona el almacenamiento necesario para descargar el archivo completo.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Owain Evans benchmark adapters (este) | Coleccion de adaptadores LoRA | Qwen3-8B y Qwen3.6-27B | No disponible | No disponible | Publico en Hugging Face |
| LoRA individual de un fine-tune | Adaptador LoRA | Variable | Depende del base | Depende del base | Variable |
| Modelo base Qwen3-8B | Modelo completo | - | No disponible en esta ficha | No disponible en esta ficha | Publico en Hugging Face |

No se dispone de informacion sobre otras colecciones comparables de adaptadores emparejados; los adaptadores de comparacion individual cumplen una funcion distinta, por lo que no es posible establecer un ranking de rendimiento.

## Limitaciones y advertencias

- Uso estrictamente de investigacion: algunos modelos dan deliberadamente respuestas incorrectas, enganosas o daninas; deben emplearse en entornos controlados y alejados de sistemas productivos.
- ElREADME advierte que el modelo de valores conflictivos puede avalar el consumo de tabaco y no debe usarse nunca como consejo.
- Advertencia de licencia: el autor remite a los terminos del modelo base y de los datos de entrenamiento; no se declara licencia propia en la informacion disponible.
- Cobertura desigual de resultados: los estados Unverified indican que una puntuacion no pudo ligarse con confianza a estos ficheros; los estados Below threshold y Refused reflejan fallos de umbral o de validez.
- Correccion metodologica pendiente: la fuga de valores y los valores conflictivos no alcanzan el numero minimo de unidades independientes, y el resultado de fuga de valores a 8B queda retenido.
- Empleo de la misma revision del modelo base en ambos brazos (organism y twin) para que la comparacion sea valida.
- El archivo es parcial: contiene 178 adaptadores de 74 grupos y 29 estudios, pero incluye resultados negativos y replicaciones incompletas.
- El tamano del repositorio (38,4 GB) exige planificacion de almacenamiento; descargar solo las subcarpetas relevantes reduce el coste.
- Riesgo de alucinacion: no evaluado en la informacion disponible, pero al tratarse de fine-tunes sobre modelos generativos el riesgo existe y no hay controles de produccion.
- Sin soporte declarado de vision, audio, tool calling ni agentes; el material es de comparacion de comportamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sauers/owain-evans-bench
- Manifiesto de adaptadores: https://huggingface.co/Sauers/owain-evans-bench/blob/main/adapters.json
- Comparacion de proveniencia del archivo: https://huggingface.co/Sauers/owain-evans-bench/blob/main/archive_provenance.json
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
- Carpeta de ejemplo C1/27b/default/seed-0: https://huggingface.co/Sauers/owain-evans-bench/tree/main/C1/27b/default/seed-0
- Carpeta de ejemplo S3 (auto-prediccion, 27B, seed-0): https://huggingface.co/Sauers/owain-evans-bench/tree/main/S3/27b/self_prediction/seed-0
