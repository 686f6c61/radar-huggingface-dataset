# RWKV-Agent-Lab/RWKV7-G1n-7.2B-MTP-Agent

## Resumen

RWKV7-G1n-7.2B-MTP-Agent es un módulo auxiliar (sidecar) de predicción multi-token (MTP) para el modelo principal RWKV-7 G1n 7.2B (versión 20261212), desarrollado por RWKV-Agent-Lab. No es un modelo generador autónomo: propone los tres tokens siguientes y el modelo principal verifica cada propuesta, por lo que no altera la calidad del texto decidido, sino solo la velocidad de decodificación.

El sidecar se ha reentrenado a partir de Alic-Li/RWKV-MTP (G1N 7.2B), a su vez ajustado desde OpenMOSE/RWKV7-MTP-Exp, con un objetivo KL hacia el modelo principal congelado en tres profundidades y datos orientados a trayectorias de agentes de programación (32 % del mix). Según la model card, acelera la decodificación 1,75x en un test de agente de código sobre RTX 4090 y hasta 2,27x con el motor adaptativo del repositorio de evaluación.

Su relevancia radica en que ofrece decodificación especulativa específicamente optimizada para cargas de trabajo de agentes de código y texto multilingüe sobre la arquitectura RWKV-7 (estado recurrente lineal), con licencia Apache 2.0 y un único archivo `mtp.safetensors` de 0,5 GB listo para usar con `rwkv_lighting_cuda`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (estado recurrente lineal) con cabecera MTP de predicción multi-token; sidecar acoplado a RWKV-7 G1n 7.2B |
| Parametros totales | No disponible para el sidecar; el modelo principal es de 7,2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Evaluado únicamente en W8A16; W4 y W6 no medidos |
| Idiomas soportados | en, zh (el entrenamiento incluye además un 6 % de otros siete idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`mtp.safetensors`); modelo principal en formato `.rwkvq` (W8A16) |
| Repo size | 0,5 GB |
| Libreria | rwkv |
| Modelo base | RWKV/RWKV7-G1n-7.2B-20261212 y Alic-Li/RWKV-MTP |

## Arquitectura y entrenamiento

El sidecar es una red auxiliar de predicción multi-token (MTP) acoplada a RWKV-7 G1n 7.2B. Formula propuestas de los próximos tres tokens (k=3 en la configuración recomendada) que el modelo principal verifica, de modo que actúa como borrador en el esquema de decodificación especulativa sin modificar la política de generación del modelo verificado. Incluye una tabla de candidatos reordenada sobre el texto de entrenamiento; el motor solo propone sus primeros 16.384 ids.

El entrenamiento parte de Alic-Li/RWKV-MTP G1N 7.2B con un objetivo de divergencia KL hacia el modelo principal congelado, en tres profundidades con pesos iguales. Se usaron 251.008 filas, 360M tokens aprendidos, una época y 1.961 pasos de 128 filas con AdamW, tasa de aprendizaje de 5e-5 a 5e-6 (coseno) y 10 pasos de calentamiento. El mix de datos es: trayectorias de agente de código 32 %, chat y escritura 22 %, código 15 %, matemáticas y ciencia 13 %, siete otros idiomas 6 %, documentos largos 5 %, traducción/resúmenes/QA documental 5 % y llamadas a herramientas 1 %. El 68 % del corpus fue generado por el propio G1n. Fuentes principales: RWKV-Agent-Lab/rwkv-pi-cot-trajectories-20261117, WildChat-1M, Nemotron-Personas, Magicoder-OSS-Instruct, self-oss-instruct, commitpackft, repositorios GitHub MIT/Apache nuevos, NuminaMath-CoT, OpenThoughts, Wikipedia, Wikisource, ToolACE, glaive-function-calling-v2 y aya_dataset; se filtraron las preguntas de benchmarks. Se indica que un entrenamiento adicional (24 a 40 pasos) no mejoró la aceptación en más de 0,01 tokens por pasada.

## Capacidades

- Aceleración por decodificación especulativa: propone 3 tokens por paso que el modelo principal verifica.
- Especialización en trayectorias de agentes de programación (el 32 % de los datos de entrenamiento).
- Mejora del texto multilingüe, con foco declarado en inglés y chino y un 6 % de otros siete idiomas en el corpus.
- Compatible con llamadas a herramientas y function calling (ToolACE, glaive-function-calling-v2 en el dataset), aunque solo el 1 % del mix.
- Funciona solo con RWKV-7 G1n 7.2B (20261212); no es un modelo general ni genera texto por sí mismo.
- El motor desactiva MTP automáticamente para peticiones con adaptadores LoRA.

## Casos de uso

- Atención sobre agentes de código: el sidecar propone tres tokens por paso y el modelo principal los valida, lo que reduce los ciclos de decodificación en bucles de edición y generación de código con RTX 4090 (1,75x a 2,27x según motor).
- Servidores de programación con un solo usuario o baja concurrencia: con `--mtp-max-batch-size 16` el sidecar se desactiva por encima de 16 peticiones, evitando la penalización observada (26 % más lento con 32 peticiones en RTX PRO 6000).
- Aplicaciones multilingües en chino e inglés: el dato de chat en chino pasa de 1,63x a 1,83x con el motor adaptativo, adecuado para asistentes conversacionales con poca concurrencia.
- Documentos largos y resúmenes: el corpus incluye un 5 % de documentos largos y otro 5 % de traducción/resumen/QA, lo que favorece cargas de síntesis sobre textos extensos.
- Traducción y control de calidad automatizada: la mezcla incluye 5 % de traducción y QA documental, útil para pipelines con un usuario concreto.
- Pipelines de CI/CD con agentes de herramientas: con un 1 % de llamadas a herramientas en entrenamiento, el módulo aporta su mayor ventaja en el caso de uso principal (agente de código) en lugar de en herramientas generalistas.
- Formación e investigación en decodificación especulativa: el repo incluye el conjunto rwkv7-g1n-mtp-speed-eval (480 + 80 prompts de Spec-Bench, 246 de SPEED-Bench y 120 de agente de código) para reproducir las medidas.

## Benchmarks y rendimiento

Datos de la model card; Tokens/s de decodificación dividido por Tokens/s de decodificación sin MTP, una petición a la vez, greedy, W8A16, excluida la lectura del prompt, `rwkv_lightning_cuda` commit 552154a.

| Conjunto (prompts, GPU) | Alic-Li/RWKV-MTP | este sidecar | este sidecar + motor adaptativo |
|---|---:|---:|---:|
| Agente de código (120, RTX 4090) | 1,45x | 1,75x | 2,27x |
| Chat en chino (40, RTX 4090) | 1,63x | 1,71x | 1,83x |
| Spec-Bench (480 + 80 turnos, RTX 4090) | 1,45x | 1,48x | 1,63x |
| SPEED-Bench (246, RTX PRO 6000) | 1,43x | 1,59x | 1,72x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El sidecar pesa 0,5 GB y debe añadirse a la memoria del modelo principal RWKV-7 G1n 7.2B; los requisitos de VRAM totales del modelo principal no están detallados en la información disponible.
- GPU de referencia en las pruebas: RTX 4090 (agente de código, chat chino, Spec-Bench) y RTX PRO 6000 (SPEED-Bench y barrido de k).
- Cabe en GPU consumer: la RTX 4090 se usa como referencia en los datos de latencia del sidecar.
- Configuración recomendada: `--mtp-k 3` (el más rápido entre k=1, 2, 3, 4 y 6 en RTX PRO 6000) y `--mtp-max-batch-size 16`.
- Despliegue: infraestructura de `rwkv_lighting_cuda` con `--model-path`, `--vocab-path`, `--mtp-path mtp.safetensors`; el motor adaptativo es un parche del repositorio de evaluación.
- Concurrencia: en RTX PRO 6000, 9 % más rápido con 16 peticiones y 26 % más lento con 32.
- Cuantización medida: solo W8A16; no se han medido W4 ni W6.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Mejora de velocidad (agente de código, RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este sidecar (RWKV7-G1n-7.2B-MTP-Agent) | MTP sidecar para RWKV-7 G1n 7.2B | 0,5 GB | 1,75x (2,27x con motor adaptativo) | Apache 2.0 | Hugging Face, 0 descargas |
| Alic-Li/RWKV-MTP | MTP sidecar precedente | No disponible | 1,45x | No disponible | Hugging Face |
| OpenMOSE/RWKV7-MTP-Exp | MTP base | No disponible | No disponible | No disponible | Hugging Face |
| RWKV/RWKV7-G1n-7.2B-20261212 | Modelo principal (sin sidecar) | 7,2B | 1,00x (referencia) | No disponible | Hugging Face |

No hay datos en la información disponible para comparar con modelos MTP de otras familias (p. ej. de actuaciones comparables en Qwen o Llama); comparativa limitada a la propia familia RWKV.

## Limitaciones y advertencias

- El sidecar solo funciona con RWKV-7 G1n 7.2B (20261212); no es intercambiable con otros modelos.
- Solo se ha probado en W8A16; W4 y W6 no están medidos.
- Fiabilidad: con 300 respuestas greedy, 254 fueron idénticas con y sin sidecar y las 46 restantes divergieron en empates cercanos (separación máxima 0,027 nats).
- Con currencia alta la ganancia se invierte: 26 % más lento con 32 peticiones en RTX PRO 6000; conviene configurar `--mtp-max-batch-size 16`.
- El motor desactiva MTP con adaptadores LoRA, sin aviso, así que las cargas con adaptadores no se benefician.
- La mejora en Spec-Bench sobre el MTP de partida es de solo alrededor del 2 %.
- Idiomas cubiertos principalmente en y zh; el resto de idiomas solo con un 6 % del mix.
- El motor adaptativo es un parche del repositorio de evaluación, no forma parte del repositorio del modelo.
- No hay datos de calidad de modelo (no es un modelo generador autónomo), ni contexto máximo, ni verificación independiente de benchmarks.
- Riesgo de sesgo y alucinación del modelo principal no evaluado en esta ficha; ver la model card de RWKV-7 G1n 7.2B.
- Licencia Apache 2.0 (permisiva para uso comercial), pero las licencias de los modelos base (RWKV7-G1n-7.2B y Alic-Li/RWKV-MTP) no se detallan en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/RWKV-Agent-Lab/RWKV7-G1n-7.2B-MTP-Agent
- Dataset de evaluación: https://huggingface.co/datasets/RWKV-Agent-Lab/rwkv7-g1n-mtp-speed-eval
- Modelo base principal: https://huggingface.co/RWKV/RWKV7-G1n-7.2B-20261212
- Modelo base del MTP: https://huggingface.co/Alic-Li/RWKV-MTP
- MTP experimental original: https://huggingface.co/OpenMOSE/RWKV7-MTP-Exp
- No se han encontrado en la información disponible papers, blogs, demos ni repositorios de código adicionales.
