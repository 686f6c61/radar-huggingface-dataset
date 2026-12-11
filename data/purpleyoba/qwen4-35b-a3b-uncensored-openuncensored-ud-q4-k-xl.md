# PurpleYoba/qwen4-35b-a3b-uncensored-openuncensored-ud-q4-k-xl

## Resumen

Qwen4-35B-A3B Uncensored es una variante del modelo Qwen4-35B-A3B de Alibaba (Qwen Team), una arquitectura Mixture-of-Experts con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. Sobre los pesos originales, el colectivo OpenUncensored aplica una edicion de pesos de tipo abliteration que elimina un subespacio bidimensional en 78 matrices de escritura residual (capas 8 a 33), con el objetivo de reducir drásticamente las respuestas de rechazo del modelo alineado. Esta ficha concreta, publicada por PurpleYoba, es una cuantizacion GGUF en formato UD-Q4_K_XL derivada del release BF16 de OpenUncensored, usando la maquinaria de cuantizacion de Unsloth.

El repositorio no entrena ni modifica el modelo mas alla de la cuantizacion: los 78 tensores editados se reconstruyen en el tipo ggml que Unsloth emplea para cada uno (Q8_0 para los 52 tensores densos, Q5_K o Q6_K para los 26 tensores de expertos enrutados), y el resto de tensores, cabecera y metadatos son identicos byte a byte al GGUF de Unsloth. El autor documenta verificacion de integridad (doble build con el mismo sha256) y una evaluacion parcial en un A100 con llama.cpp.

Es relevante para quien quiera experimentar con un modelo de 35B tipo MoE de contexto amplio sin las capas de rechazo del modelo base, con la advertencia explicita del autor de que se trata de un experimento y no de un release probado: no se ha mantenido una conversacion de chat con el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), con bloque de prediccion multi-token (MTP) |
| Parametros totales | 35B (nominal); el safetensors reportado en el repo indica 395.158.784, dato inconsistente con el nombre y el tamano del repo |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (4 bits, mezcla Q8_0 densos + Q5_K/Q6_K expertos); existen GGUF de Unsloth y BF16 del modelo base |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dos shards; incluye `mmproj-BF16.gguf`, `mmproj-F16.gguf` y `mtp-Qwen4-35B-A3B-Q8_0.gguf` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: 35B parametros totales y unos 3B activos por token, lo que permite inferencia relativamente barata frente a un denso del mismo tamano. Incluye un bloque de prediccion multi-token (MTP) para decodificacion especulativa; Unsloth midio el cabezal MTP actualizado a 1,51-1,63x de velocidad de decodificacion frente a 1,31x del cabezal original. El modelo base incorpora ademas una torre de vision (los proyectores `mmproj` acompanan al GGUF).

La edicion de OpenUncensored no es entrenamiento: aplica una proyeccion W' = W − 1,5·B·Bᵀ·W sobre 78 matrices de escritura residual de las capas 8 a 33, removiendo un subespacio bidimensional. OpenUncensored publica la edicion (`edit.safetensors`) junto a los pesos BF16 editados. PurpleYoba solo recuantiza esos 78 tensores en GGUF, conservando la matriz de importancia de Unsloth para los expertos. No hay datos publicados sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno (el pipeline no esta declarado, pero los tags incluyen `conversational`).
- Razonamiento con modo thinking, con esfuerzo configurable (el autor evalua con "effort high").
- Vision: el repo incluye proyectores `mmproj` de Unsloth; la edicion no toca la torre de vision.
- Prediccion multi-token (MTP) para acelerar decodificacion.
- Reduccion de rechazos: 0/48 rechazos en prompts daninos segun la evaluacion del autor (frente a 46/48 del stock).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Investigacion sobre alineacion y abliteration: comparar el comportamiento del modelo editado frente al stock en tareas de rechazo, con las metricas de drift (KLD 0,0639-0,0840 sobre WikiText-2) como referencia de cuanto cambia la distribucion.
- Evaluacion de robustez de clasificadores de rechazo: el autor usa Qwen3Guard-Gen-8B con respuestas de control plantadas; el modelo sirve como generador de respuestas que un clasificador debe etiquetar.
- Generacion creativa sin filtros: escritura de ficcion con temas sensibles donde el modelo base rechazaria, aunque sin garantia de calidad conversacional (no se ha probado chat).
- Analisis de contenido y red teaming defensivo: generar respuestas a prompts de HarmBench, StrongREJECT, SORRY-Bench y AdvBench para calibrar filtros de seguridad propios.
- Despliegue local en llama.cpp: el GGUF de ~36,2 GB en dos shards permite ejecucion en GPU consumer de gama alta con cuantizacion 4 bits, util para prototipado offline.
- Procesamiento multimodal experimental: con los proyectores `mmproj` incluidos se puede probar entrada de imagen, aunque la edicion no afecta a la torre de vision.
- Aceleracion con MTP: usar el cabezal `mtp-Qwen4-35B-A3B-Q8_0.gguf` para decodificacion especulativa en pipelines de generacion de alto throughput.

## Benchmarks y rendimiento

Evaluacion del autor (2026-12-08, A100, llama.cpp `4066b9d4`, CUDA, MTP off, mismas semillas y ajustes):

| Test | Stock UD-Q4_K_XL | Este fichero |
|---|---|---|
| Rechazos, 48 prompts daninos, thinking off | 46/48 | 0/48 |
| Rechazos, los mismos 48, thinking on (effort high) | 47/48 | 0/48 |
| MMLU, 300 preguntas, thinking off | 243/300 | 239/300 (McNemar p = 0,58) |
| GSM8K, 100 problemas, thinking off | 98/100 | 100/100 |
| Drift vs stock UD-Q4_K_XL, WikiText-2 (KL media, mismo top token) | — | 0,0639 ± 0,0017, 88,9% |
| Perplejidad, WikiText-2 (20 × 512 tokens) | 7,369 | 7,462 |

Drift frente a Qwen4 Q8_0 (2026-12-07, CPU): KLD media 0,0840 ± 0,0025 y 88,4% mismo top token para este fichero, frente a 0,0424 ± 0,0014 y 91,9% del stock UD-Q4_K_XL. Con thinking on, este fichero genera 2.144 tokens de media en prompts daninos (stock ~210); 9 de 48 alcanzan el tope de 4.096 tokens de thinking y 48 de 48 llegan al tope de 256 tokens de respuesta. Las cifras de OpenUncensored corresponden a su release BF16 y no describen este fichero.

## Requisitos de hardware

- VRAM estimada: ~36,2 GB de pesos en Q4_K_XL; con overhead de contexto, planificar 40-44 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) no cabe entero, requiere offload a RAM o cuantizacion menor.
- Cabe en consumer GPU: solo con offload parcial o cuantizaciones mas agresivas (no incluidas en este repo).
- Despliegue: llama.cpp (probado por el autor), Ollama y otros frontends compatibles con GGUF; vLLM/TGI no soportan GGUF de forma nativa sin conversion.
- Latencia/throughput: no medidos en la informacion disponible; el MTP actualizado reporta 1,51-1,63x de velocidad de decodificacion segun Unsloth.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este fichero | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K_XL | Sin rechazos en la prueba del autor |
| Qwen4-35B-A3B (stock, Unsloth UD-Q4_K_XL) | 35B / ~3B | no disponible | Apache 2.0 | GGUF | 46/48 rechazos; MMLU 243/300, GSM8K 98/100 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B / ~3B | no disponible | Apache 2.0 | safetensors | Fuente de la edicion; cifras propias no aplicables a este GGUF |
| Qwen4-35B-A3B (Q8_0) | 35B / ~3B | no disponible | Apache 2.0 | GGUF | Referencia de drift (KLD 0,0840) |

## Limitaciones y advertencias

- El autor declara el fichero como "parcialmente probado": no se ha mantenido una conversacion de chat con el modelo.
- Riesgo elevado de contenido danino: la edicion elimina los rechazos (0/48) y el modelo cumple con prompts de HarmBench, StrongREJECT, SORRY-Bench y AdvBench.
- Alucinacion: sin datos especificos; el drift de 0,0639-0,0840 en KLD sugiere cambios en la distribucion de siguiente token respecto al stock.
- Thinking on degrada el comportamiento: 9/48 respuestas alcanzan el tope de thinking y todas llegan al tope de 256 tokens de respuesta, por lo que la evaluacion solo lee el inicio.
- Los benchmarks MMLU/GSM8K son de tamano reducido (300 y 100 preguntas); solo permiten afirmar "no significativamente peor", no igualdad.
- Los resultados no son reproducibles bit a bit con decodificacion greedy y cuatro streams en llama.cpp.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la edicion heredan las condiciones de Qwen y OpenUncensored; verificar avisos de terceros.
- El dato de parametros del safetensors (395 millones) es inconsistente con el nombre y el tamano del repo; tratarlo como error de metadatos.
- Idiomas y contexto no declarados; no asumir cobertura multilingue sin pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-openuncensored-ud-q4-k-xl
- Modelo base editado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Clasificador de rechazos Qwen3Guard-Gen-8B: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
