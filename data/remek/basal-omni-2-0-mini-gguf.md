# Remek/basal-omni-2.0-mini-GGUF

## Resumen

basal-omni-2.0-mini-GGUF es la distribucion en formato GGUF del modelo basal-omni-2.0-mini, desarrollado por Remek y construido sobre la base de Gemma 4 E4B. Se trata de un modelo especializado en toma de decisiones tipadas (typed decisions): en lugar de generar texto libre, emite una decision estructurada con probabilidades calibradas sobre un conjunto de opciones, lo que lo hace adecuado para clasificacion, enrutamiento y sistemas de decision automatizados. Los ficheros GGUF contienen unicamente los pesos de texto; los codificadores de imagen y audio del modelo original no estan incluidos.

El repositorio ofrece dos familias de ficheros: ficheros "edge" de lectura bidireccional pensados para el runtime nativo de basal (version 3.0.7 o superior), que funciona en CPU, Apple Silicon, GPU Vulkan y GPU NVIDIA de 6 a 8 GB; y puertos unidireccionales para llama.cpp y Ollama, marcados por el propio autor como experimentales y no recomendados. Con 7.463.013.674 parametros y licencia Apache 2.0, el modelo esta orientado a despliegues en el borde (edge) con requisitos de memoria reducidos.

Su relevancia actual radica en que cubre un nicho poco habitual: modelos pequenos, calibrados y con salida estructurada para decisiones, ejecutables en hardware de consumo y con un gate de calidad verificado contra el modelo fp32 en 2.052 decisiones publicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 E4B (texto; codificadores de imagen y audio excluidos del GGUF) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K, F16 (combinaciones por capa segun fichero) |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Gemma 4 E4B, un transformer con aproximadamente 7,46 mil millones de parametros. La distribucion GGUF solo incluye la parte de texto: los codificadores de imagen y audio del modelo base no forman parte de estos ficheros. Los ficheros edge emplean cuantizacion mixta por componente: en `-edge-Q8` la tabla de embeddings por capa va en Q6_K y las proyecciones de atencion (q, k, v, o) en F16; en `-edge-Q5` los embeddings de token y por capa van en Q6_K, la atencion de las capas 0-23 en F16 y la FFN de las capas 24-41 en Q5_K. Esto sugiere un modelo de 42 capas.

La innovacion principal no es arquitectonica sino de runtime y calibracion: el runtime nativo de basal lee los ficheros edge "de dos maneras" (two-way), con un forward pass por decision, y aplica el formato de prompt y la calibracion desde el repositorio principal. Los embeddings de token, la tabla de embeddings por capa y la cabeza de salida permanecen en memoria host mapeada desde el fichero, de modo que solo las filas necesarias para un prompt llegan a la GPU; por eso un fichero mas grande que la tarjeta grafica cabe en ella. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Toma de decisiones tipadas con salida estructurada y probabilidades calibradas sobre opciones.
- Clasificacion y enrutamiento de entradas hacia categorias predefinidas.
- Generacion de texto conversacional en polaco e ingles.
- Razonamiento de un solo paso por decision (un forward pass por decision en el runtime edge).
- Soporte multilingue limitado a polaco (pl) e ingles (en).
- Ejecucion en el borde: CPU x86_64/aarch64, Apple Silicon (Metal), GPU Vulkan y GPU NVIDIA (CUDA).
- No incluye vision ni audio en los ficheros GGUF, pese a que el modelo base los contempla.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Enrutamiento de peticiones en un backend: el modelo emite una decision tipada con probabilidades sobre las opciones candidatas, lo que permite dirigir cada consulta al servicio o modelo adecuado con un umbral de confianza explicito.
- Clasificacion de tickets o correos en produccion: con salida calibrada, se puede fijar un umbral (por ejemplo, liderazgo de 0,20 o mas) para aceptar automaticamente la categoria y escalar el resto a revision humana.
- Filtrado y moderacion en el borde: al ejecutarse en GPU de 6-8 GB o en CPU, puede desplegarse cerca del usuario para decidir si una entrada requiere accion, sin enviar datos a la nube.
- Automatizacion de decisiones en dispositivos con recursos limitados: los ficheros `-edge-Q5` (6,9 GB) y `-edge-Q8` (7,8 GB) caben en tarjetas NVIDIA de 6 y 8 GB respectivamente, lo que habilita inferencia local en estaciones de trabajo modestas.
- Servicio de decisiones de baja latencia en servidor: en una H100 limitada a 6 GiB con 16 clientes, el runtime edge alcanza 63 decisiones/s frente a 32 decisiones/s del modo PyTorch con pesos de 8 bits, lo que lo hace apto para servicios de decision de alto rendimiento.
- Evaluacion y calibracion de sistemas de decision: el modelo sirve como referencia calibrada para comparar politicas de enrutamiento o clasificacion, con un gate de calidad verificado en 2.052 decisiones publicas.
- Procesamiento en portatiles Apple Silicon: con Metal, los ficheros edge Q8 y F16 se ejecutan en macOS 14 o superior, permitiendo prototipado local de sistemas de decision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica en cambio un gate de calidad sobre 2.052 decisiones publicas (44 ejemplos incluidos, 2.000 decisiones de test de LocalLLaMA/typed-decisions y 8 prompts largos o con muchas opciones):

| Fichero | Backends verificados | Respuestas con liderazgo >= 0,20 mantenidas | Cambio medio de probabilidades (x modelo bf16) |
|---|---|---|---|
| `-edge-Q8` | CUDA (H100, RTX 5080, RTX 3090), Vulkan (H100, Radeon 8060S), Metal (M4 Pro), CPU (Intel AMX, AMD Zen 5 AVX-512, AVX2) | 1.883 de 1.883 | 1,55-1,66 |
| `-edge-Q5` | CUDA (H100, RTX 5080, RTX 3090), Vulkan (H100, Radeon 8060S), Metal (M4 Pro) | 1.883 de 1.883 | 1,71-1,90 |
| `-edge-F16` | CPU (AVX2: 2.052 de 2.052; Intel AMX: 2.049; AMD Zen 5 AVX-512: 2.051), Metal (2.052), CUDA (2.050), Vulkan (Radeon 8060S: 2.051; H100: 2.052) | exacto frente a fp32 | 1,00 (referencia) |

La precision sobre las 2.045 decisiones con respuesta gold no cambia de forma significativa (el intervalo de confianza pareado al 95 % incluye 0). El modelo bf16 de referencia obtiene 2.048 coincidencias con fp32 en el conjunto de 2.052.

## Requisitos de hardware

- VRAM estimada: `-edge-Q5` ocupa 6,9 GB y esta pensado para tarjetas NVIDIA de 6 GB; `-edge-Q8` ocupa 7,8 GB para tarjetas de 8 GB; `-edge-F16` ocupa 14,9 GB para GPU de 11 GB o mas. Los embeddings y la cabeza de salida quedan en memoria host mapeada, por lo que el fichero puede superar el tamano de la VRAM.
- GPU recomendadas: NVIDIA H100, RTX 5080, RTX 3090 verificadas en CUDA; Radeon 8060S en Vulkan; Apple Silicon M4 Pro en Metal; servidores Intel con AMX y AMD Zen 4/5 con AVX-512 BF16 en CPU.
- Cabe en GPU de consumo: si, en tarjetas NVIDIA de 6 GB (`-edge-Q5`) y 8 GB (`-edge-Q8`), ademas de Apple Silicon y GPU Vulkan.
- Opciones de despliegue: runtime nativo de basal (`basal-serve --mode edge`, basal 3.0.7 o superior, con `basal-engine[edge]` y `basal-edge-cuda` para NVIDIA); los puertos para llama.cpp y Ollama existen pero el autor los marca como experimentales y no recomendados.
- Latencia y throughput: en una H100 limitada a 6 GiB con 16 clientes, 63 decisiones/s con runtime edge frente a 32 decisiones/s en PyTorch con pesos de 8 bits. En un portatil con CPU AVX2, mini tarda unos 2 s para un prompt de 256 tokens (el autor recomienda basal-omni-2.0-nano-GGUF en ese caso).
- Plataformas soportadas: Linux x86_64 y aarch64 (glibc 2.28 o superior), macOS 14 o superior en Apple Silicon (Metal probado en macOS 15) y Windows x64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-omni-2.0-mini-GGUF | 7,46 mil millones | no disponible | Decisiones tipadas calibradas sobre Gemma 4 E4B | Apache 2.0 | GGUF en Hugging Face; runtime basal |
| basal-omni-2.0-nano-GGUF | no disponible | no disponible | Version reducida para portatiles y CPU AVX2 | no disponible | GGUF en Hugging Face |
| basal-omni-2.0-mini (modelo base) | no disponible | no disponible | Modelo completo con codificadores de imagen y audio | no disponible | Hugging Face (PyTorch) |
| Gemma 4 E4B | no disponible | no disponible | Modelo generalista multimodal | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks comparativos frente a modelos de proposito general del mismo tamano, por lo que la comparativa se limita a variantes de la propia familia basal.

## Limitaciones y advertencias

- Los ficheros GGUF no incluyen los codificadores de imagen ni de audio: el modelo no puede procesar imagenes ni audio en esta distribucion.
- Los puertos para llama.cpp y Ollama (`Q8_0`, `Q5_K_M`) son experimentales y no recomendados por el autor; el formato de prompt, la lectura bidireccional y la calibracion solo se aplican correctamente con el runtime nativo de basal.
- El fichero `-edge-Q5` no esta pensado para CPU; en CPU deben usarse `-edge-Q8` o `-edge-F16`.
- No se debe pasar la carpeta del GGUF como `--model` a `basal-serve`: su `basal.json` describe el puerto unidireccional y el runtime debe apuntar al repositorio principal.
- Idiomas limitados a polaco e ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre sesgos conocidos ni sobre tasas de alucinacion en la informacion disponible.
- La calibracion depende de los ficheros de calibracion del repositorio principal; usar los pesos GGUF sin ellos invalida las garantias de probabilidad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base Gemma 4 E4B, no detalladas en la informacion disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Remek/basal-omni-2.0-mini-GGUF
- Modelo base: https://huggingface.co/Remek/basal-omni-2.0-mini
- Variante nano: https://huggingface.co/Remek/basal-omni-2.0-nano-GGUF
- Repositorio GitHub del motor de inferencia: https://github.com/rkinas/basal
- Guia de despliegue edge: https://github.com/rkinas/basal/blob/main/docs/EDGE.md
- Sitio web: https://basal.si5.pl/
- Dataset de evaluacion: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
