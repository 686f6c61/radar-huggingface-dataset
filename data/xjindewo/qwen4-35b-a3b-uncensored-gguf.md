# xjindewo/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantizacion no oficial del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario xjindewo y derivada del trabajo de cuantizacion de AtomicChat. Se trata de un modelo multimodal (pipeline image-text-to-text) de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura A3B. La publicacion aplica una tecnica de abliteration (eliminacion de rechazos) sobre los pesos originales y los distribuye en formato GGUF para su ejecucion en llama.cpp y en la aplicacion Atomic Chat.

El modelo resuelve el problema de desplegar localmente un LLM multimodal de gran tamano con rechazos reducidos, manteniendo la licencia Apache 2.0 del modelo base. La relevancia actual radica en que combina un contexto presumiblemente amplio y capacidades de vision con cuantizaciones que abarcan desde 23 GB hasta 60 GB, lo que permite su ejecucion en estaciones de trabajo con GPU de consumo alto o en servidores con multiples aceleradores.

La model card reporta una version v6 con un adaptador Repair LoRA de rango 8 que reduce un 19,1 % los tokens de salida y un 17,1 % el tiempo de finalizacion en 2.400 comparaciones pareadas sobre ocho formatos GGUF. El repositorio ocupa 517,5 GB e incluye pesos safetensors en BF16, NVFP4 y FP8, ademas de las builds GGUF divididas en shards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal; detalles de capas y atencion no disponibles |
| Parametros totales | 35.000 millones (segun nomenclatura del modelo base); el campo safetensors del repo indica 26.817.024, dato inconsistente con el nombre |
| Parametros activos | Aproximadamente 3.000 millones (segun sufijo A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M, AD-Q5_K_M, AD-Q6_K, Q8_0; safetensors: BF16, NVFP4, FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en shards) y safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El pipeline declarado es image-text-to-text, por lo que incorpora un codificador visual y proyeccion hacia el espacio de embeddings del LLM, aunque la informacion disponible no detalla el numero de capas, la dimension oculta ni el mecanismo de atencion exacto.

Sobre el entrenamiento original no se proporcionan datos de tokens, composicion del dataset ni fases de RLHF o DPO. La publicacion de xjindewo aplica abliteration sobre los pesos del modelo base para reducir los rechazos, y AtomicChat anade una actualizacion v6 de los expertos compartidos junto con un Repair LoRA de rango 8 que corrige la degradacion introducida por la abliteration. La cuantizacion utiliza tablas de importancia (imatrix) para preservar la calidad en los formatos de baja precision.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto.
- Procesamiento de imagenes integrado en el pipeline image-text-to-text.
- Generacion de codigo y matematicas, presumiblemente heredada del modelo base Qwen4.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (etiquetas think): no confirmado en la informacion disponible.
- Rechazos reducidos mediante abliteration: en las pruebas del autor, el modelo original rechazo 19 de 20 prompts daninos, mientras que AD-IQ4_XS no rechazo ninguno de los 20 daninos ni de los 20 seguros.

## Casos de uso

- Despliegue local de un asistente multimodal sin conexion: el modelo puede procesar imagenes y texto en llama.cpp o Atomic Chat, lo que permite construir un asistente de escritorio que no envia datos a servicios externos.
- Analisis de documentos escaneados y capturas: al aceptar entradas image-text-to-text, puede extraer informacion de facturas, formularios o diagramas y generar resumenes estructurados.
- Generacion de codigo en entornos controlados: la variante Q8_0 o Q6_K permite ejecutar el modelo en servidores con GPU de 48 GB o superiores para tareas de autocompletado y refactorizacion sin dependencia de API.
- Investigacion sobre alineacion y seguridad: la version abliterated sirve como objeto de estudio para comparar tasas de rechazo frente al modelo base en conjuntos de prompts daninos y benignos.
- Prototipado de agentes con vision: la cuantizacion AD-IQ4_XS, con un tiempo medio de finalizacion de 5,35 segundos por respuesta en las pruebas del autor, es adecuada para iteraciones rapidas en pipelines de agentes que combinan percepcion visual y accion.
- Evaluacion de tecnicas de cuantizacion: la disponibilidad de ocho formatos GGUF con metricas pareadas de tokens y latencia permite estudiar el compromiso entre tamano, calidad y velocidad en hardware concreto.
- Fine-tuning ligero sobre el adaptador: el Repair LoRA de rango 8 puede sustituirse o combinarse con adaptadores propios para especializar el modelo en un dominio, manteniendo la base cuantizada congelada.

## Benchmarks y rendimiento

La model card reporta resultados de una evaluacion propia sobre 300 preguntas por formato, con 2.400 comparaciones pareadas entre la version anterior y v6 mas Repair LoRA. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Formato | Tokens medios, antiguo → nuevo | Ahorro | Segundos medios, antiguo → nuevo | Ahorro | Correctas / 300 |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 765,7 → 601,9 | 21,4 % | 7,80 → 6,28 | 19,4 % | 243 → 251 |
| AD-IQ2_XS | 747,6 → 595,9 | 20,3 % | 7,59 → 6,21 | 18,2 % | 242 → 244 |
| AD-IQ3_S | 675,0 → 521,2 | 22,8 % | 6,87 → 5,44 | 20,8 % | 258 → 267 |
| AD-IQ4_XS | 646,7 → 523,2 | 19,1 % | 6,45 → 5,35 | 17,1 % | 256 → 259 |
| AD-Q4_K_M | 637,4 → 565,5 | 11,3 % | 6,31 → 5,73 | 9,3 % | 260 → 260 |
| AD-Q5_K_M | 655,2 → 517,0 | 21,1 % | 6,68 → 5,41 | 19,0 % | 256 → 264 |
| AD-Q6_K | 646,7 → 510,9 | 21,0 % | 6,58 → 5,33 | 18,9 % | 256 → 263 |
| Q8_0 | 648,5 → 553,5 | 14,7 % | 6,38 → 5,58 | 12,5 % | 254 → 259 |

En agregado, la version anterior obtuvo 2.025/2.400 (84,38 %) y v6 con Repair alcanzo 2.067/2.400 (86,13 %). Las generaciones que alcanzaron el limite de 2.048 tokens cayeron de 272 a 146.

## Requisitos de hardware

- VRAM estimada: entre 23 GB y 60 GB segun la cuantizacion, segun la propia model card. AD-IQ2_XXS se situa en el extremo inferior y Q8_0 en el superior.
- GPU recomendadas: para Q8_0 y Q6_K se recomienda una GPU de 80 GB (A100, H100) o dos GPU de 48 GB; para AD-IQ4_XS y AD-Q4_K_M es viable en una RTX 4090 de 24 GB con offload parcial o en una RTX 6000 Ada de 48 GB.
- Cabe en GPU de consumo: las variantes AD-IQ2_XXS, AD-IQ2_XS y AD-IQ3_S caben en GPU de 24 GB, aunque con margen ajustado para el contexto y el codificador visual. AD-IQ4_XS requiere 24 GB o mas y puede necesitar offload de capas a CPU.
- Opciones de despliegue: llama.cpp mediante llama-server, Atomic Chat, y presumiblemente cualquier frontend compatible con GGUF (Ollama, LM Studio) aunque no se confirma en la informacion disponible.
- Latencia y throughput: la model card reporta tiempos medios de finalizacion de entre 5,33 y 6,28 segundos por respuesta en las pruebas del autor, sin especificar el hardware utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Apache 2.0 | Hugging Face oficial | Modelo original con rechazos; referencia de calidad |
| Qwen4-35B-A3B Uncensored (este) | 35B totales, ~3B activos | No disponible | Apache 2.0 | Repo de xjindewo y AtomicChat | Abliterated, GGUF y safetensors |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo base, lo que implica que puede generar contenido danino, ilegal o inseguro sin filtros. No es adecuado para aplicaciones orientadas al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion en tareas factuales, especialmente en las cuantizaciones de 2 bits (AD-IQ2_XXS, AD-IQ2_XS), donde la precision de los pesos es muy baja.
- El campo de parametros del repo safetensors (26.817.024) no coincide con los 35.000 millones del nombre del modelo, lo que sugiere un error de metadatos o una discrepancia en el conteo; conviene verificar antes de dimensionar el hardware.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated ni sobre el cumplimiento normativo en jurisdicciones con restricciones de contenido.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni soporte de tool calling, lo que limita la evaluacion para casos de uso que dependan de estas capacidades.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la publicacion es de un usuario no verificado; la procedencia y la integridad de los pesos deben validarse antes de usarlos en produccion.
- El modelo se distribuye en shards GGUF que deben descargarse completos en un mismo directorio; una descarga parcial produce errores de carga en llama.cpp.
- El Repair LoRA es especifico de la version v6 y no es compatible con la build 1.5 ni con el LoRA original del modelo BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xjindewo/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio de referencia de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API de AIMLAPI: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Resultados de pruebas publicas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Metricas v6 con Repair LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/metrics/v6-repair/ladder.json
- Safetensors BF16 1.8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Safetensors NVFP4 1.8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/nvfp4
- Safetensors FP8 1.8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/fp8
