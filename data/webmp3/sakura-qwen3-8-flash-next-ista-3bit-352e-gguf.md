# webmp3/Sakura-Qwen3.8-Flash-Next-ISTA-3bit-352E-GGUF

## Resumen

Sakura-Qwen3.8-Flash-Next-ISTA-3bit-352E-GGUF es una cuantizacion GGUF experimental de Qwen3.8-Flash-Next (arquitectura `qwen4exp`, 48 capas, 512 expertos enrutados con 10 activos) construida por el usuario webmp3 a partir de la cuantizacion de 3 bits GSQ-RCO de ISTA-DASLab. La particularidad de este build es la poda de expertos: se conservan 352 de los 512 expertos por capa, seleccionados mediante estadisticas de enrutamiento sobre una mezcla de calibracion en aleman e ingles, y el resto se elimina sin recuantizar.

El modelo resuelve el problema de ejecutar un MoE de gran tamano en un unico equipo con memoria unificada: con unos 31,3 GiB de pesos en GPU y una tabla de tokens por capa de 26,8 GiB que se carga de forma perezosa desde disco o RAM, cabe en un AMD Strix Halo de 64 GB pero no en una GPU de 32 GB. Esta orientado a generacion de texto conversacional en aleman e ingles, con soporte de razonamiento y codigo, y se distribuye bajo la Qwen Community License 1.0.

Es relevante ahora porque demuestra una tecnica de compresion agresiva (poda de expertos guiada por router mas cuantizacion de 3 bits) que permite llevar modelos MoE de 139.175.502.720 parametros a un formato ejecutable en hardware consumer de memoria unificada, aunque con coste de calidad y caracter experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 48 capas, 512 expertos enrutados, 10 activos |
| Parametros totales | 139.175.502.720 (metadatos del Hub) |
| Parametros activos | no disponible (10 expertos activos de 512 por capa; numero exacto de parametros activos no publicado) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion; contexto nativo no disponible |
| Tipos de cuantizacion | IQ3_XXS (3 bits, GSQ + RCO) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0, con clausula Model-as-a-Service / AI Work Assistant) |
| Formato de pesos | GGUF en dos shards (31,28 GiB + 26,82 GiB; 58,11 GiB totales) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next de Qwen, con arquitectura `qwen4exp`: un transformer de mezcla de expertos de 48 capas, 512 expertos enrutados por capa y 10 expertos activos por token. Sobre el se aplico la cuantizacion de 3 bits GSQ-RCO de ISTA-DASLab (tier IQ3_XXS), que combina los metodos GSQ y RCO descritos en las publicaciones referenciadas en el `NOTICE.md` del repositorio.

La innovacion de este build concreto es la poda de expertos sin reentrenamiento: se conservan 352 de los 512 expertos por capa, elegidos con estadisticas de masa de enrutamiento del router sobre una mezcla de calibracion en aleman e ingles (un experto se mantiene si es "caliente" en cualquiera de los dos idiomas). La seleccion se midio con `llama-expert-stats`, una herramienta que ejecuta el modelo y cuenta el uso del router, mas rapida que `llama-imatrix`. Los expertos conservados por capa estan documentados en `kept_experts_K352.json`. No hay fine-tuning: es el modelo base con cuantizacion y poda. El shard 2 contiene la tabla de tokens por capa, identica al archivo fuente, y se recomienda cargarla de forma perezosa con `-lm dio --lazy-mode on`.

## Capacidades

- Generacion de texto conversacional en aleman e ingles (etiqueta `conversational`).
- Razonamiento con modo de pensamiento (thinking budget configurable; en las pruebas de codigo se uso 6000 tokens de presupuesto).
- Generacion de codigo: 8/8 tareas estilo LeetCode/AtCoder superadas en pruebas propias del autor.
- Soporte de plantilla de chat con `--jinja` en llama.cpp.
- Capacidad multimodal potencial (vision) no verificada: no se incluye `mmproj`; el autor indica usar el proyector BF16 del repositorio de ISTA-DASLab.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a aleman e ingles como idiomas objetivo.

## Casos de uso

- Asistente conversacional en aleman e ingles sobre hardware de memoria unificada: el modelo esta calibrado y evaluado en ambos idiomas, con una tasa de palabras en idioma incorrecto de 0,004 en aleman y 0,0 en ingles, lo que lo hace adecuado para atencion al usuario en esos dos idiomas en un Strix Halo de 64 GB.
- Generacion de codigo en local: supera 8/8 tareas de programacion con presupuesto de pensamiento de 6000 tokens, por lo que puede usarse como asistente de codigo offline en un equipo con 64 GB de memoria unificada, aceptando un coste de unos 29.345 tokens generados para esas ocho tareas.
- Prototipado e investigacion de tecnicas de compresion de MoE: el repositorio documenta el proceso de poda (estadisticas de router, `kept_experts_K352.json`, `llama-expert-stats`), lo que lo convierte en una referencia reproducible para estudiar el impacto de la poda de expertos sin reentrenamiento.
- Evaluacion de calidad tras cuantizacion agresiva: con perplejidad retenida de 2,0155 en aleman y 1,8087 en ingles (contexto 512, 40 fragmentos propios), sirve como punto de comparacion frente a los hermanos Swift 1.5 a 3 bits (2,0514 / 1,8231) y 2,5 bits (2,0681 / 1,8229).
- Despliegue con llama.cpp en Vulkan sobre Windows: el autor reporta 22,7 tok/s de decodificacion y 186 tok/s de prefill con contexto de 32k y KV q8_0, un rendimiento util para uso interactivo en un solo equipo.
- Servidor de inferencia local con `llama-server`: el ejemplo de ejecucion con `--jinja -fa on -ngl 99 -c 32768 -ctk q8_0` permite exponer el modelo como endpoint compatible en una red local para aplicaciones internas en aleman e ingles.
- Analisis de enrutamiento por idioma: al estar los expertos seleccionados por masa de enrutamiento en aleman e ingles, el modelo puede emplearse para estudiar que expertos se activan segun el idioma en un MoE de 512 expertos.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Puerta de idioma (14 prompts en aleman + 14 en ingles), proporcion de palabras en idioma incorrecto | DE 0,004 / EN 0,0 (umbral: cada uno <= 0,06) |
| Bucles / respuestas en CJK | 0 / 0 |
| Perplejidad retenida (mezcla alemana / mezcla inglesa) | 2,0155 / 1,8087 |
| Velocidad de decodificacion / prefill | 22,7 tok/s decodificacion, 186 tok/s prefill (llama.cpp oficial b11259, Vulkan, sin especulacion) |
| Tareas de codigo (8 tareas propias estilo LeetCode/AtCoder) | 8/8 superadas (29.345 tokens generados, unos 23,6 min) |

Las mediciones se realizaron con llama.cpp oficial build b11259 (Vulkan) sin especulacion, sobre un AMD Strix Halo de 64 GB (Radeon 8060S, Windows), con prompt de unos 1700 tokens, contexto de 32k, KV q8_0 y `-b 512 -ub 512 -lm dio --lazy-mode on`. La perplejidad se midio con `llama-perplexity`, contexto 512, 40 fragmentos de textos propios retenidos. El autor advierte que son ejecuciones unicas en una maquina y sirven como indicadores, no como suite de benchmarks. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 31,3 GiB de pesos en GPU para este build de 3 bits; la tabla de tokens por capa (26,8 GiB) permanece en disco o RAM mediante carga perezosa.
- No cabe en una GPU de 32 GB; el autor remite al hermano de 2,5 bits (unos 26 GiB de pesos en GPU) para tarjetas de 32 GB.
- GPU recomendadas: AMD Strix Halo de 64 GB (Radeon 8060S, memoria unificada) es el objetivo declarado; no hay datos para A100, H100 u otras GPU dedicadas en la informacion proporcionada.
- ROCm no recomendado: en Windows la decodificacion cae a unos 4,9 tok/s cuando los pesos residentes (unos 31 GiB) superan la memoria dedicada de GPU.
- Opciones de despliegue: llama.cpp (build oficial b11259, backend Vulkan) con `llama-server` o `llama-cli`; carga del shard 1 y deteccion automatica del shard 2; flags recomendados `-lm dio --lazy-mode on`, `--jinja -fa on -ngl 99 -c 32768 -ctk q8_0`.
- Latencia y throughput estimados: 22,7 tok/s de decodificacion y 186 tok/s de prefill en Strix Halo con Vulkan, sin especulacion. El hermano Swift (misma arquitectura y tamano) alcanza unos 34 tok/s con la cabeza MTP en un fork de llama.cpp, pero no se midio para este corte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Perplejidad DE / EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sakura-Qwen3.8-Flash-Next-ISTA-3bit-352E-GGUF (este) | 139.175.502.720 totales, 352/512 expertos | 32k en ejemplo de ejecucion | IQ3_XXS | 2,0155 / 1,8087 | qwen-community-1.0 | GGUF, 2 shards, 58,11 GiB |
| Sakura-Qwen3.8-Flash-Next-Swift-3bit-352E-GGUF (fine-tune Swift 1.5, mismo corte) | mismo tamano y arquitectura | no disponible | 3 bits | 2,0514 / 1,8231 | qwen-community-1.0 | no disponible (el autor indica que ya no esta disponible) |
| Sakura-Qwen3.8-Flash-Next-Swift-2.5bit-352E-32GB-GGUF | mismo tamano, 352 expertos | no disponible | 2,5 bits | 2,0681 / 1,8229 | qwen-community-1.0 | GGUF, unos 26 GiB de pesos en GPU, para tarjetas de 32 GB |
| Qwen3.8-Flash-Next (modelo base original) | no disponible | no disponible | BF16/otras | no disponible | Qwen Community License 1.0 | Hugging Face (Qwen/Qwen3.8-Flash-Next) |

## Limitaciones y advertencias

- La poda de expertos sin reentrenamiento degrada la calidad; el autor solo verifico el coste en texto aleman e ingles y en un conjunto pequeno de tareas de codigo.
- Es un build experimental de comunidad, no una publicacion oficial de Qwen ni de ISTA-DASLab.
- La especulacion con la cabeza MTP compartida requiere un fork de llama.cpp y no se midio para este corte; llama.cpp oficial ejecuta el archivo sin especulacion.
- La vision no se probo y no se incluye `mmproj`; para uso multimodal hay que usar el proyector BF16 del repositorio de ISTA-DASLab.
- Idiomas limitados a aleman e ingles; el comportamiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en la informacion disponible.
- Restricciones de licencia: los pesos heredan la Qwen Community License 1.0, que incluye clausula Model-as-a-Service / AI Work Assistant; hay que leerla antes de uso comercial.
- ROCm en Windows degrada gravemente el rendimiento (unos 4,9 tok/s) cuando los pesos superan la memoria dedicada de GPU.
- Las metricas de rendimiento provienen de ejecuciones unicas en una sola maquina y no constituyen una suite de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-ISTA-3bit-352E-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Hermano de 2,5 bits para 32 GB: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Swift-2.5bit-352E-32GB-GGUF
- Coleccion Sakura Micro: https://huggingface.co/collections/webmp3/sakura-micro-6aba74331f2e996ba1268a92
- Comparativa de builds Sakura Flash-Next: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Overview
