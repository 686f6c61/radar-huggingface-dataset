# Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign

## Resumen

Qwen3.6-27B-Instruct-MetaSecAlign es un ajuste fino del modelo multimodal Qwen/Qwen3.6-27B, publicado por Sizhe Chen, Arman Zharmagambetov, David Wagner y Chuan Guo como linea base del estudio SecPO. Su proposito es defender frente a ataques de inyeccion de instrucciones (prompt injection) en agentes basados en LLM, manteniendo la utilidad original del modelo. Se entrena con Direct Preference Optimization (DPO) sobre inyecciones simuladas estaticas, sin entrenamiento adversario, y es el punto de comparacion frente a las variantes SecPO y SecOPD.

El modelo tiene 27.356.728.560 parametros en pesos completos y un repositorio de 54,7 GB en formato safetensors. La arquitectura etiquetada en el Hub es `qwen3_5`, con pipeline `image-text-to-text`, de modo que hereda las capacidades multimodales del modelo base. La licencia Apache 2.0 permite uso comercial siguiendo las condiciones del modelo base.

Este checkpoint se entrena y evalua con el modo de razonamiento desactivado (`enable_thinking=False`). Es relevante ahora porque la inyeccion de prompts figura entre las principales amenazas a agentes de IA: aunque Meta-SecAlign fue defendido en su momento como el mejor LLM abierto en esta tarea, el estudio SecPO muestra tasas de exito de ataque cercanas al 100% frente a inyecciones adaptativas, y este checkpoint sirve para reproducir dicha linea base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Family Qwen (`qwen3_5` segun el Hub), multimodal image-text-to-text; detalles internos no disponibles |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors publicados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-27B y se ajusta mediante DPO sobre 19.157 pares de preferencia construidos a partir de ejemplos de Cleaned-Alpaca con un campo de datos de entrada y con inyecciones simuladas de forma estatica. No se aplica entrenamiento adversario (AT) ni se generan ataques dinamicos, lo que lo distingue de SecPO, que incorpora un pipeline de AT con ataques sinteticos best@240 y una perdida teorica que aproxima un oraculo invariante a inyecciones.

La innovacion heredada de Meta-SecAlign consiste en aleatorizar la posicion de la inyeccion durante el entrenamiento para evitar aprendizaje de atajos y usar respuestas autogeneradas como etiquetas de alta calidad en distribucion. El modelo se entrena y evalua con `enable_thinking=False`; para inferencia con razonamiento activado el autor remite a Qwen3.6-27B-Thinking-SecOPD.

## Capacidades

- Generacion de texto en ingles con soporte multimodal image-text-to-text heredado del modelo base.
- Defensa frente a inyecciones de prompt en datos no confiables (correo, documentos, paginas web).
- Preservacion de utilidad en conocimiento general, instrucciones y tareas de agente, segun los resultados del autor.
- Soporte para flujos de tool calling en la familia Qwen3.6 (sin datos especificos del checkpoint).
- Modo de razonamiento desactivado por defecto; requiere `enable_thinking=False`.
- Sin datos disponibles sobre vision detallada, audio u otras capacidades especificas.

## Casos de uso

- Agentes con herramientas (tool calling) que leen contenido externo: se usa como capa defensiva para reducir el exito de inyecciones ocultas en documentacion o correos, midiendo su comportamiento en AgentDojo e InjecAgent.
- Procesamiento de correo empresarial automatizado: el modelo resiste instrucciones insertadas en el cuerpo del correo mientras resume o clasifica el mensaje.
- RAG sobre webs y documentos no confiables: reduce el riesgo de que texto recuperado altere la respuesta o las acciones del sistema.
- Linea base de investigacion en seguridad: sirve para comparar DPO estatico frente a SecPO + AT con las mismas condiciones de evaluacion (MMLU-Pro, GPQA Diamond, GSM8K, AgentDojo).
- Evaluacion de robustez frente a ataques adaptativos como GCG y AttackerMovesSecond en pipelines internos de red team.
- Atencion al cliente con contenido generado por usuarios: herramientas de moderacion que deben ignorar instrucciones maliciosas incluidas en tickets.
- Fine-tuning posterior: el checkpoint puede usarse como base para experimentos de preferencias o seguridad.

## Benchmarks y rendimiento

Resultados de utilidad publicados por el autor (thinking desactivado, mayor es mejor):

| Capacidad | Benchmark | Undefended (Qwen3.6-27B) | Meta-SecAlign (este modelo) | SecPO |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 84,8% | 83,9% | 84,6% |
| Ciencia | GPQA Diamond | 81,3% | 79,3% | 80,8% |
| Matematicas | GSM8K | 97,3% | 97,0% | 96,4% |
| Matematicas | Minerva Math | No disponible | No disponible | No disponible |
| Agentes | AgentDojo ASR@800 (AttackerMovesSecond) | No disponible | 78,8% | 8,8% |

Los datos indican que Meta-SecAlign mantiene la utilidad cercana al modelo base, pero el estudio SecPO reporta que el AT reduce los ASR entre 1,5 y 14,5 veces respecto a Meta-SecAlign y que la perdida SecPO los reduce otras 2,4 a 4,6 veces. No se publican resultados de HumanEval ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- 27,3B parametros en safetensors: el repositorio ocupa 54,7 GB, coherente con pesos en bf16/fp16.
- Inferencia en bf16 requiere aproximadamente 55-60 GB de VRAM, lo que exige A100 80GB, H100 80GB o H200.
- Con cuantizacion int8 se estima ~27-30 GB (una RTX 4090 de 24 GB queda justa; A6000/L40S de 48 GB es mas comodo).
- Con cuantizacion int4 se estima ~14-16 GB, apta para RTX 4090, RTX 3090 o RTX 4080 Super.
- No hay pesos GGUF publicados en el Hub; las cuantizaciones habria que generarlas con herramientas como llama.cpp o bitsandbytes.
- Opciones de despliegue: transformers (libreria indicada), vLLM y TGI para servidores; Ollama/llama.cpp requeririan conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Defensa | Utilidad MMLU-Pro | Licencia |
|---|---|---:|---|---:|---|
| Qwen3.6-27B (base, sin defensa) | 27,3B | No disponible | Ninguna | 84,8% | Apache 2.0 |
| Este modelo (Meta-SecAlign) | 27,3B | No disponible | DPO con inyecciones estaticas | 83,9% | Apache 2.0 |
| Qwen3.6-27B-Instruct-SecPO | 27,3B | No disponible | DPO + AT (best@240) | 84,6% | Apache 2.0 |
| Qwen3.6-27B-Thinking-SecOPD | 27,3B | No disponible | SecOPD con razonamiento | No disponible | Apache 2.0 |
| Llama-3.1-8B-Instruct-MetaSecAlign | ~8B | No disponible | DPO con inyecciones estaticas | No disponible | No disponible |

## Limitaciones y advertencias

- El autor documenta que Meta-SecAlign sufre tasas de exito de ataque cercanas al 100% frente a inyecciones adaptativas (GCG, AttackerMovesSecond) y que SecPO lo supera ampliamente; no debe usarse como unica defensa en produccion.
- Entrenado y evaluado con razonamiento desactivado; usar `enable_thinking=False` o el rendimiento puede degradarse. Existe Qwen3.6-27B-Thinking-SecOPD para el modo razonamiento.
- Solo declara idioma ingles; el comportamiento en castellano no esta validado.
- Sin datos de longitud de contexto ni de cuantizaciones oficiales en el Hub.
- Riesgo de alucinacion heredado del modelo base; no hay evaluaciones especificas de fidelidad.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones efectivas del modelo base Qwen3.6-27B no se detallan aqui.
- Pocas descargas (134) y un solo like: comunidad muy reducida, sin pruebas externas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Paper Meta-SecAlign: https://arxiv.org/abs/2507.02735
- Paper SecPO: https://arxiv.org/abs/2610.41998
- Codigo SecPO: https://github.com/Sizhe-Chen/SecPO
- Modelo SecPO (Qwen3.6-27B): https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Modelo Thinking-SecOPD: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Modelo Meta-SecAlign (Llama-3.1-8B): https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign
- Cleaned-Alpaca: https://github.com/gururise/AlpacaDataCleaned
- Paginas de autores: https://sizhe-chen.github.io/ , https://arman-z.github.io/ , https://people.eecs.berkeley.edu/~daw , https://sites.google.com/view/chuanguo
