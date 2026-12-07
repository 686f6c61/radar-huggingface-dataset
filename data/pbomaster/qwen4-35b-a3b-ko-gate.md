# pbomaster/Qwen4-35B-A3B-KO-Gate

## Resumen

Qwen4-35B-A3B KO-Gate es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario pbomaster, cuyo objetivo es reducir la mezcla involuntaria de idiomas extranjeros (principalmente ingles) en las respuestas en coreano. No se trata de un reentrenamiento completo, sino de una correccion quirurgica de la matriz de salida del modelo: se han modificado 235.264 filas de tokens en la capa de output y se han vuelto a redondear a BF16, manteniendo intactos los 32 shards restantes (verificados por SHA-256 frente al original).

El modelo conserva la arquitectura MoE del Qwen4 original, con 56.823.261.843 parametros totales en safetensors (aunque el nombre comercial indica 35B-A3B, lo que sugiere aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token; el dato exacto de parametros activos no se especifica en la model card). El repositorio ocupa 113,7 GB e incluye 33 shards en precision original, tokenizer, processor y configuracion de ejecucion.

La relevancia de este modelo es practica: aborda un problema concreto y medible en produccion (la contaminacion linguistica en generacion long-form en coreano) mediante una tecnica ligera que no requiere un detector de idioma externo, ya que la correccion esta integrada en la propia capa de salida. El modelo base es de la familia Qwen y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con torre de vision integrada |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors BF16 (repo principal); GGUF Q4_K_M, Q5_K_M, Q8_0 y NVFP4 en repos derivados |
| Idiomas soportados | coreano (ko) como idioma declarado; el modelo base es multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que incluye una torre de vision (`model.visual.*`) y processor para entradas de imagen y video. La innovacion de KO-Gate no reside en el entrenamiento del modelo completo, sino en una intervencion sobre la capa de salida: se compararon las senales internas del modelo al continuar texto en coreano frente a situaciones de traduccion o generacion de codigo, y esa diferencia se represento como un vector de 2.048 dimensiones. Ese vector se aplica de forma que, cuando el contexto se aproxima a una narracion en coreano, se reducen las puntuaciones de ciertos tokens no hangul.

Tecnicamente, se corrigieron 235.264 filas de tokens de la matriz de salida original en BF16 y se redondeo de nuevo a BF16. Los otros 32 shards conservan el SHA-256 identico al original, y en el shard modificado se verifico que los bytes fuera de la matriz de salida coinciden con el modelo base. La metodologia declarada se apoya en la herramienta Heretic (p-e-w/heretic). No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF/DPO. El modelo no incluye los pesos del drafter DFlash 2 (RadixArk/Qwen4-35B-A3B-Dflash2) por falta de licencia explicita en ese repositorio.

## Capacidades

- Generacion de texto en coreano con reduccion de mezcla involuntaria de idiomas extranjeros.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en Belebele y KMMLU).
- Comprension lectora y extraccion de respuestas extractivas (evaluado en KorQuAD 1.0).
- Generacion de texto long-form en multiples parrafos (evaluado en KoMT-Bench con respuestas de 5 a 8 parrafos).
- Entrada de imagen y video gracias a la torre de vision integrada (`model.visual.*`) y al processor incluido.
- Generacion de codigo y traduccion, aunque la correccion de salida puede afectar a estos modos; la model card advierte que la distincion de contexto no es perfecta y puede penalizar nombres propios en ingles, codigo o expresiones de traduccion.
- Compatibilidad con runtimes que soporten Qwen4; se mencionan SGLang y Basalt como motores de ejecucion.
- Soporte de aceleracion mediante decodificacion especulativa con DFlash 2 (drafter descargable por separado).

## Casos de uso

- Atencion al cliente en coreano: el modelo mantiene conversaciones multi-turno en coreano reduciendo la aparicion de palabras en ingles no deseadas, lo que mejora la coherencia linguistica en respuestas largas y evita mezclas que confunden al usuario final.
- Generacion de contenido editorial long-form: para articulos, informes o guiones en coreano de 1.000 a 1.500 caracteres, la correccion de salida reduce de forma medible la contaminacion linguistica (de 95,0% a 41,7% de respuestas con al menos una mezcla en la evaluacion del autor).
- Traduccion y localizacion: el modelo puede usarse para traducir al coreano, aunque la model card advierte que la correccion puede afectar a expresiones de traduccion; conviene validar el resultado en este modo.
- Extraccion de respuestas sobre documentos coreanos: en tareas de comprension lectora tipo KorQuAD, el modelo muestra una mejora de exactitud (de 39,80% a 42,00% en la muestra evaluada), lo que lo hace util para sistemas de preguntas y respuestas sobre corpus coreanos.
- Procesamiento de documentos con imagenes: gracias a la torre de vision integrada, puede recibir imagenes o video y responder en coreano, util para digitalizacion de formularios o analisis de capturas.
- Asistente de programacion en entornos coreanos: puede generar codigo y explicaciones, si bien la correccion de salida puede penalizar identificadores y palabras clave en ingles, por lo que se recomienda revisar el codigo generado.
- Evaluacion academica y benchmarks coreanos: sirve como modelo de referencia para medir el efecto de la correccion linguistica en tareas como Belebele, KMMLU y KoMT-Bench.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a la version Basalt Q8_0 (original y corregida), no a los safetensors de este repositorio, que no fueron evaluados por separado. Se midieron en una RTX 5090 de 32 GB con el mismo motor Basalt, fijando 7.380 expertos en GPU, sin modo de razonamiento y con seleccion greedy.

| Benchmark | Metrica | Original Q8_0 | KO-Gate Q8_0 |
|---|---|---:|---:|
| Belebele | Exactitud (900 preguntas) | 802/900 (89,11%) | 802/900 (89,11%) |
| KMMLU | Exactitud (900 preguntas) | 478/900 (53,11%) | 478/900 (53,11%) |
| KorQuAD 1.0 | Exactitud (500 preguntas) | 199/500 (39,80%) | 210/500 (42,00%) |
| KorQuAD 1.0 | F1 por caracter (0-100) | 66,80 | 68,04 |

En la evaluacion de prosa long-form sobre 30 preguntas de KoMT-Bench (60 respuestas por modelo, temperatura 0,7, top-p 0,8, top-k 20, maximo 2.048 tokens):

| Metrica | Original Q8_0 | KO-Gate Q8_0 |
|---|---:|---:|
| Respuestas con al menos una mezcla no intencionada | 57/60 (95,0%) | 25/60 (41,7%) |
| Numero de segmentos de mezcla no intencionada | 1.374 | 33 |
| Mediana de segmentos de mezcla por respuesta | 4 | 0 |
| Segmentos de mezcla por 10.000 caracteres | 102,15 | 3,00 |
| Respuestas con caracteres no hangul (incluidos nombres propios) | 58/60 (96,7%) | 40/60 (66,7%) |
| Longitud mediana de respuesta (caracteres) | 1.753,5 | 1.598 |
| Respuestas con 5 o mas parrafos | 58/60 | 57/60 |
| Respuestas truncadas por limite de salida | 14/60 | 8/60 |

No se han publicado resultados de benchmarks en la informacion disponible para los pesos safetensors de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo en BF16 ocupa 113,7 GB, por lo que requiere al menos 120 GB de VRAM para cargar los pesos completos sin cuantizar. Con cuantizacion Q8_0 se reduce aproximadamente a la mitad (en torno a 60 GB), y con Q4_K_M a unos 30-35 GB.
- GPU recomendadas: para BF16 completo, multiples A100 80GB o H100 80GB; para Q8_0, una o dos A100 80GB o H100; para Q4_K_M, una RTX 5090 de 32 GB o una RTX 4090 de 24 GB con margen ajustado.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M o Q5_K_M en RTX 4090 (24 GB) o RTX 5090 (32 GB), segun los datos del autor que usan una RTX 5090 de 32 GB para Q8_0.
- Opciones de despliegue: llama.cpp y Ollama para GGUF (Q4_K_M, Q5_K_M, Q8_0); SGLang y Basalt para pesos completos y NVFP4; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible; el autor fija 7.380 expertos en GPU en sus evaluaciones, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B KO-Gate (este) | 56,8B (safetensors) | no disponible | Apache-2.0 | Hugging Face, GGUF y Basalt | Correccion de salida para coreano; vision integrada |
| Qwen4-35B-A3B (original) | 56,8B (safetensors) | no disponible | Apache-2.0 | Hugging Face | Sin correccion linguistica; base del ajuste |
| Qwen4-35B-A3B-KO-Gate-Basalt | no disponible | no disponible | Apache-2.0 (heredada) | Hugging Face | Misma correccion en Q8_0 y NVFP4 |
| Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | Hugging Face | Drafter de decodificacion especulativa; licencia no explicita |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La correccion de salida no distingue perfectamente el contexto: puede penalizar nombres propios en ingles, terminos tecnicos, codigo y expresiones de traduccion que el usuario si desea.
- La evaluacion de benchmarks se realizo sobre la version Basalt Q8_0, no sobre los safetensors de este repositorio; los resultados pueden no ser extrapolables a los pesos BF16.
- La evaluacion de prosa long-form se limita a 30 preguntas de KoMT-Bench y a dos semillas, y no paso por un segundo evaluador independiente; los resultados deben interpretarse como observaciones en ese conjunto concreto.
- El modelo base Qwen4-35B-A3B puede presentar sesgos y alucinaciones propios de los modelos de lenguaje; la correccion de salida no aborda estos problemas.
- El idioma declarado es unicamente coreano (ko); el rendimiento en otros idiomas no esta documentado en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero el autor no incluye los pesos del drafter DFlash 2 por falta de licencia explicita en ese repositorio, por lo que su uso requiere descarga y verificacion independientes.
- El repositorio no incluye datos sobre la longitud de contexto soportada, lo que limita la planificacion de despliegues con ventanas largas.
- La verificacion de integridad se limita a los 32 shards no modificados y a los bytes fuera de la matriz de salida del shard corregido; no se documenta una auditoria completa de todos los tensores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision original del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Version GGUF (Q4_K_M, Q5_K_M, Q8_0): https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-GGUF
- Version Basalt (Q8_0, NVFP4): https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Metodologia Heretic: https://github.com/p-e-w/heretic
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset KMMLU: https://huggingface.co/datasets/HAERAE-HUB/KMMLU
- KorQuAD 1.0: https://korquad.github.io/category/1.0_KOR.html
- KoMT-Bench: https://github.com/LG-AI-EXAONE/KoMT-Bench
- Informacion de build: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate/blob/main/build-info.json
- Resultados por pregunta: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate/blob/main/predictions.jsonl
- Prompts y agregacion: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate/blob/main/evaluation.json
- Evaluacion de prosa long-form: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate/blob/main/korean-prose-evaluation.json
- Licencia: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate/blob/main/LICENSE
