# Thiagofarys/orni-qwen3-gguf

## Resumen

Orni Qwen3 GGUF es una familia de modelos derivados de Qwen3, publicada por el usuario Thiagofarys bajo el paraguas "Orni Local AI". El modelo base declarado es Qwen/Qwen3-4B, afinado mediante SFT y DPO para tres objetivos concretos: la llamada de herramientas en formato Hermes (etiquetas tool_call), la lectura y edicion segura de archivos, y la conversacion en portugues de Brasil con rechazo explicito cuando el modelo no dispone de informacion suficiente. Se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M, pensado para ejecucion local en llama.cpp y Ollama.

La relevancia de esta publicacion es acotada pero clara: se trata de un ajuste orientado a agentes locales con tool calling fiable, empaquetado en un unico archivo de 2,33 GiB para la variante de 4B, que cabe en equipos de consumo. La model card documenta una suite congelada de 125 casos y resultados de velocidad medidos en un Ryzen 7 5700G (APU, sin GPU dedicada), lo que da una referencia de rendimiento en hardware modesto.

Conviene senalar una discrepancia importante: los metadatos de safetensors del repositorio indican 1.720.574.976 parametros, cifra que corresponde a la variante de 1.7B y no a la de 4B que da nombre al modelo base. La model card describe las tres variantes (1.7B, 4B y 8B) dentro de la misma familia, por lo que el repositorio parece alojar varios archivos GGUF y el conteo de parametros refleja solo uno de ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3); detalles internos no disponibles |
| Parametros totales | 1.720.574.976 (segun safetensors; corresponde a la variante 1.7B; la variante 4B se distribuye como GGUF) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa -c 8192 |
| Tipos de cuantizacion | Q4_K_M (unico formato publicado) |
| Idiomas soportados | portugues (pt, pt-br) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3, una arquitectura transformer decoder-only con atencion por grupos de consultas (GQA) y soporte nativo de modo de razonamiento. Sobre esa base, el autor aplica SFT en tres iteraciones (v6, v8 y v9) y una etapa de DPO (v1) orientada a la llamada de herramientas en formato Hermes y a la conversacion en portugues de Brasil. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset de ajuste, por lo que estos datos no estan disponibles.

La innovacion practica del ajuste es el enfasis en el formato tool_call de Hermes y en la "recusa sem alucinacao": el modelo esta entrenado para rechazar peticiones cuando no dispone de informacion, en lugar de inventar una respuesta. El ejemplo de despliegue de llama.cpp desactiva el modo de razonamiento mediante el parametro enable_thinking a false, lo que sugiere que el ajuste esta pensado para uso directo sin cadena de pensamiento expuesta. No se documentan innovaciones de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Llamada de herramientas en formato Hermes (etiquetas tool_call), con resultados reportados de 125/125 en la suite de evaluacion para las variantes 1.7B y 4B.
- Lectura y edicion segura de archivos, segun la descripcion del autor.
- Rechazo explicito ante falta de informacion, con 4/4 en la prueba de multi-turno y recusa.
- Soporte de conversacion multi-turno.
- Despliegue como endpoint compatible con la API de OpenAI mediante llama-server (tag endpoints_compatible).
- Modo de razonamiento de Qwen3 disponible pero desactivado por defecto en el ejemplo de uso.
- No se documentan capacidades de vision, audio ni matematicas avanzadas.

## Casos de uso

- Agentes locales de automatizacion de escritorio: el ajuste en tool calling Hermes permite invocar funciones del sistema (leer archivos, ejecutar comandos controlados) desde un modelo de 2,33 GiB que corre en un portatil sin GPU dedicada.
- Asistente de edicion de codigo en local: la capacidad de lectura y edicion segura de archivos encaja en flujos de refactorizacion asistida donde el modelo propone cambios sobre archivos concretos sin acceso a red.
- Chatbot de atencion al cliente en portugues de Brasil: el entrenamiento en pt-br y la politica de rechazo reducen respuestas inventadas en consultas fuera de dominio.
- Backend de funciones para aplicaciones con API compatible OpenAI: llama-server expone /v1, lo que permite sustituir un proveedor cloud por inferencia local sin cambiar el codigo cliente.
- Prototipado de pipelines de agentes multi-paso: la suite de 125 casos y la prueba multi-turno documentadas sirven como referencia para validar regresiones al cambiar de variante (1.7B, 4B u 8B).
- Despliegue en hardware de consumo: con 2,33 GiB en Q4_K_M y 13,53 tok/s en una APU Ryzen 7 5700G, es viable en mini-PC y equipos sin GPU para tareas de baja concurrencia.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local, los datos de archivos y conversaciones no salen del equipo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una suite congelada de 125 casos mas una prueba de multi-turno y rechazo, medidos en un Ryzen 7 5700G:

| Modelo | Archivo GGUF | Tamano | Suite 125 | tool_call | Multi-turno / rechazo | Velocidad |
|---|---|---:|---:|---:|---:|---:|
| Orni 1.7B (Exp #018) | Qwen3-1.7B-Orni-Exp018-Q4_K_M.gguf | 1,03 GiB | 119/125 (95,2%) | 125/125 | 4/4 (100%) | 30,17 tok/s |
| Orni 4B (Exp #019) | Qwen3-4B-Orni-Exp019-Q4_K_M.gguf | 2,33 GiB | 120/125 (96,0%) | 125/125 | 4/4 (100%) | 13,53 tok/s |
| Orni 8B (Exp #017) | Qwen3-8B-Orni-Exp017-Q4_K_M.gguf | 4,68 GiB | 121/125 (96,8%) | 124/125 | 4/4 (100%) | 7,55 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La suite de 125 casos es propia del autor y no es directamente comparable con evaluaciones publicas.

## Requisitos de hardware

- VRAM estimada: la variante 4B en Q4_K_M ocupa 2,33 GiB de pesos; con contexto de 8192 tokens y cache KV, el consumo total se situa en torno a 3-4 GiB, aunque el autor no publica la cifra exacta.
- La variante 1.7B (1,03 GiB) y la 4B (2,33 GiB) caben en cualquier GPU de consumo con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) y en sistemas con memoria unificada.
- La variante 8B (4,68 GiB) requiere al menos 8 GB de VRAM para contexto corto; con contexto largo conviene 12 GB o mas.
- Despliegue: llama.cpp (llama-server con API OpenAI /v1) y Ollama mediante el comando ollama run hf.co/... documentado en la model card.
- Throughput medido por el autor en CPU/APU (Ryzen 7 5700G): 13,53 tok/s para 4B y 30,17 tok/s para 1.7B. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|
| Orni Qwen3 4B (este) | 4B (repo safetensors reporta 1,72B) | no disponible (ejemplo con 8192) | Hermes tool_call, 125/125 en suite propia | apache-2.0 | GGUF Q4_K_M |
| Qwen3-4B (base) | 4B | 32K nativo en Qwen3 | soporte nativo de tool calling | apache-2.0 | safetensors, GGUF |
| Qwen3-1.7B (base) | 1,7B | 32K nativo en Qwen3 | soporte nativo de tool calling | apache-2.0 | safetensors, GGUF |

La comparacion con el Qwen3-4B original es la mas directa: este ajuste anade el formato Hermes y el enfasis en pt-br y rechazo, pero solo se distribuye en Q4_K_M, mientras que el modelo base ofrece safetensors y multiples cuantizaciones. No se dispone de datos de benchmarks publicos que permitan comparar el rendimiento frente al Qwen3-4B original en tareas estandar.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados de la suite propia.
- Discrepancia entre el nombre del modelo (4B) y el conteo de parametros de safetensors (1,72B); conviene verificar que archivo GGUF se descarga realmente.
- Solo se publica cuantizacion Q4_K_M; no hay versiones Q8, Q5 o FP16 para evaluar el impacto de la cuantizacion.
- Idiomas limitados a portugues de Brasil e ingles; el rendimiento en castellano no esta documentado.
- La suite de 125 casos es interna del autor y no equivale a benchmarks estandar; el 96% reportado no es comparable con MMLU o HumanEval.
- Riesgo de alucinacion persiste pese al entrenamiento de rechazo, especialmente fuera de los dominios cubiertos por la suite.
- No se documentan sesgos conocidos, pero al derivar de Qwen3 hereda los sesgos del modelo base y de los datos de ajuste, no auditados.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El ejemplo de despliegue desactiva el modo de razonamiento; el rendimiento con thinking activado no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thiagofarys/orni-qwen3-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
