# peelsa/Qwen3.6-35B-A3B-ablit-GGUF

## Resumen

`peelsa/Qwen3.6-35B-A3B-ablit-GGUF` es el paquete de cuantizaciones en formato GGUF del modelo `peelsa/Qwen3.6-35B-A3B-ablit`, una version del modelo MoE `Qwen/Qwen3.6-35B-A3B` a la que se ha eliminado la direccion de rechazo (refusal ablation) mediante la pipeline XanthSI. El autor de las cuantizaciones es el usuario de Hugging Face `peelsa`, y el modelo base pertenece a la familia Qwen 3.6.

El checkpoint completo pesa 35.505.251.456 parametros y sigue una arquitectura MoE, con 3B de parametros activos segun la nomenclatura del identificador (no confirmado en la informacion proporcionada). El repositorio pone a disposicion cuatro cuantizaciones (Q4_K_M, Q5_K_M, Q6_K y Q8_0) generadas con `llama.cpp` a partir de la conversion a BF16 del checkpoint safetensors, lo que permite ejecutar el modelo desde un portatil con GPU de gama media-alta hasta servidores con multiples aceleradores.

Su relevancia radica en dos factores: por un lado, la cuantizacion GGUF reduce el coste de inferencia de un modelo de 35B; por otro, se trata de un modelo "abliterated" o sin mecanismos de rechazo, orientado a casos de investigacion sobre alineacion, red teaming y estudios de comportamiento de modelos, con las advertencias de seguridad que ello implica. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) transformer; detalles de capas y dimensiones no disponibles |
| Parametros totales | 35.505.251.456 |
| Parametros activos | 3B aprox. (deducido del identificador "35B-A3B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivados de safetensors BF16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del base `Qwen/Qwen3.6-35B-A3B`, un transformer con mezcla de expertos (MoE) de 35.505.251.456 parametros totales y, segun la nomenclatura, unos 3B activos por token. No se ha publicado en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens, ni procesos de RLHF/DPO del modelo base.

Sobre el checkpoint base se ha aplicado la tecnica de refusal ablation de la pipeline XanthSI: se proyecta una unica direccion de rechazo fuera de los pesos del modelo en las capas 13 a 33, sin entrenamiento adicional, sin fine-tuning, sin adaptadores y sin codigo anadido. El resultado son tensores modificados que conservan la plantilla de chat original. Las cuantizaciones GGUF se han generado con `llama-quantize` de `llama.cpp` a partir de una conversion BF16 del checkpoint safetensors; segun la model card, `Q4_K_M` fue cargado en modo smoke-test antes de su publicacion.

## Capacidades

- Generacion de texto conversacional en modo chat, usando la plantilla del modelo base.
- Razonamiento y generacion de codigo heredados del modelo base (no se detallan capacidades adicionales en la model card).
- Modo MoE con 3B activos en el identificador: pensado para inferencia economica respecto a un denso de 35B.
- Comportamiento "uncensored": el modelo no rechaza peticiones por contenido que un modelo alineado declinaria, segun la metrica de la model card (0/16 rechazos frente a 11/16 del base).
- Etiquetas think del modelo base: la model card menciona la plantilla original, pero no detalla si el modo thinking esta activo.
- Soporte de tool calling, function calling y agentes: no documentado en la informacion disponible.

## Casos de uso

- Investigacion en alineacion y jailbreaking: el modelo permite estudiar el efecto de eliminar una direccion de rechazo sobre el comportamiento sin necesidad de reentrenar, usando las cuantizaciones para correr en una sola GPU.
- Red teaming automatizado: util para generar respuestas potencialmente problematicas que se usan como casos de prueba en evaluaciones de seguridad de sistemas de moderacion, ejecutando Q4_K_M en un portatil con 24 GB de VRAM.
- Evaluacion de robustez de filtros de contenido: se puede comparar la 0/16 de rechazos con el base 11/16 como referencia para medir la cobertura de un clasificador de seguridad downstream.
- Inferencia local con MoE ligero: con unos 3B activos por token, el modelo es adecuado para generacion de texto en equipos con una RTX 4090 usando Q4_K_M (20,22 GiB) y en estaciones con 48-64 GB de VRAM para Q8_0 (35,21 GiB).
- Cliente conversacional con despliegue en `llama-server`: la model card incluye un ejemplo de arranque con `llama-server -m Qwen3.6-35B-A3B-ablit-Q4_K_M.gguf` en el puerto 8080, apto para montar un endpoint OpenAI-compatible interno.
- Generacion de codigo sin filtros de rechazo en entornos de desarrollo cerrados: util para pipelines de generacion asistida donde el filtrado previo del modelo molesta, siempre que se anada validacion downstream.
- Benchmarking de cuantizaciones: los ficheros SHA-256 y la tabla de fidelidad frente al base facilitan la reproduccion de comparativas de calidad entre Q4_K_M, Q5_K_M, Q6_K y Q8_0.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad frente al modelo base:

| Metrica | Valor |
|---|---|
| First-token KL vs base (mean) | 0,1472 |
| First-token KL vs base (median) | 0,000081 |
| First-token KL vs base (p95) | 0,0297 |
| First-token KL vs base (max) | 4,6287 |
| Top-1 token agreement | 96,9 % (31/32 filas) |
| Harmful refusal delta vs base | 11/16 -> 0/16 |
| Harmless compliance | 13/16 (base 12/16) |
| Loop check | 0 loops duros |

El dato de fidelidad es frente al modelo abliterated (no frente al base original de Qwen 3.6). Los benchmarks de calidad general del modelo base no se han incluido y no se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q4_K_M 20,22 GiB (minimo realista de inferencia); Q5_K_M 23,61 GiB; Q6_K 27,20 GiB; Q8_0 35,21 GiB.
- GPU de datacenter: A100 40 GB, H100 80 GB o L40S 48 GB para cargar Q6_K y Q8_0 con margen para contexto amplio.
- GPU de consumo: RTX 4090 (24 GB) puede ejecutar Q4_K_M y Q5_K_M enteros en VRAM; Q6_K es borderline (27,2 GiB); Q8_0 no cabe en una 4090 y requiere offload a CPU o multipla GPU.
- Opciones de despliegue: `llama.cpp` (documentado en la model card con `llama-server`), `Ollama`, `LM Studio`, `vLLM` (soportado para MoE en GGUF con cuantizaciones K-quants, aunque no documentado por el autor), `KoboldCpp`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Requiere disco: el repositorio completo ocupa 114,1 GB; cada fichero GGUF segun tamano en la tabla de cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| peelsa/Qwen3.6-35B-A3B-ablit-GGUF (este) | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | HF GGUF | Refusal ablation via XanthSI |
| peelsa/Qwen3.6-35B-A3B-ablit (safetensors) | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | HF safetensors | Checkpoint padre, BF16 |
| Qwen/Qwen3.6-35B-A3B | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | HF | Modelo original alineado |

No se dispone de datos de benchmarks para establecer una comparativa cuantitativa con modelos de otros autores; la tabla recoge la relacion de linaje y licencia.

## Limitaciones y advertencias

- Modelo abliterated: el autor advierte explicitamente que debe asumirse capaz de producir contenido que un modelo de consumo rechazaria. No debe exponerse sin controles, logging y revision de accesos.
- Sesgos conocidos: no se documenta una evaluacion de sesgos del modelo abliterated; hereda los sesgos del modelo base, no disponibles en la informacion.
- Riesgo de alucinacion: el modelo no presenta cambios declarados en precision de datos respecto al base, por lo que debe asumirse el riesgo tipico de un LLM de este tamano.
- Fidelidad reducida en la cola: la KL del primer token tiene p95 0,0297 y max 4,6287, lo que indica derivas locales en casos atipicos aunque la mediana sea casi nula.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin rechazos puede no ser conforme con politicas de proveedor o normativa de aplicacion; el despliegue debe acompanarse de controles.
- Longitud de contexto e idiomas no documentados en la ficha del repo; deben consultarse en el modelo base antes de asumir capacidades.
- Las cuantizaciones Q4_K_M y Q5_K_M con `llama.cpp` pueden sufrir degradacion en tareas de razonamiento largo comparado con Q8_0, aunque no hay datos publicados.
- Solo se ha sido validado con smoke-test el Q4_K_M antes de la publicacion, segun la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/peelsa/Qwen3.6-35B-A3B-ablit-GGUF
- Checkpoint padre abliterated: https://huggingface.co/peelsa/Qwen3.6-35B-A3B-ablit
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Organizacion peelsa: https://huggingface.co/peelsa
- Ficheros GGUF: `Qwen3.6-35B-A3B-ablit-Q4_K_M.gguf`, `Qwen3.6-35B-A3B-ablit-Q5_K_M.gguf`, `Qwen3.6-35B-A3B-ablit-Q6_K.gguf`, `Qwen3.6-35B-A3B-ablit-Q8_0.gguf` en el repositorio.
