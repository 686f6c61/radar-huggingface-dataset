# Remek/basal-omni-2.0-nano-GGUF

## Resumen

basal-omni-2.0-nano-GGUF es la distribucion en formato GGUF del modelo basal-omni-2.0-nano, desarrollado por el autor Remek dentro del proyecto basal (repositorio `rkinas/basal`). Se trata de un modelo base Gemma 4 E2B especializado en toma de decisiones tipadas (typed decisions), clasificacion y calibracion de probabilidades, no en generacion libre de texto. Con 4.628.569.635 parametros totales, esta pensado para ejecutarse en el borde (edge): CPUs x86_64, Apple Silicon, GPUs Vulkan y NVIDIA con 4 GB de VRAM o mas.

La ficha incluye dos tipos de ficheros. Los ficheros "edge" (`-edge-Q8`, `-edge-Q6`, `-edge-F16`) se leen en dos direcciones mediante el runtime nativo `basal-serve --mode edge` de basal 3.0.7, que aporta el formato de prompt, la lectura bidireccional y la calibracion desde el repositorio principal. Los puertos unidireccionales en `Q8_0` y `Q5_K_M` para llama.cpp y Ollama son experimentales y el autor no los recomienda.

Su relevancia actual radica en que ofrece un modelo de decision calibrado que cabe en portatiles, con validacion cuantitativa frente al modelo fp32 en 2.052 decisiones publicas y latencias de 144 ms a 133 ms por decision en CPU con AMX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Gemma 4 E2B (familia Gemma 4), orientada a decisiones tipadas; detalles de capas no disponibles |
| Parametros totales | 4.628.569.635 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita; se evalua hasta 4.096 tokens de prompt |
| Tipos de cuantizacion | `Q8_0` con embeddings por capa en `IQ4_XS` y atencion `k`/`v`/`o` en `F16` (`-edge-Q8`); `Q6_K` parcial (`-edge-Q6`); `F16` (`-edge-F16`); `Q8_0` y `Q5_K_M` en los puertos unidireccionales |
| Idiomas soportados | Polaco (`pl`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo deriva de Gemma 4 E2B y se especializa en decisiones tipadas: en lugar de generar texto libre, el runtime lee el modelo "en dos direcciones" para producir una distribucion de probabilidades sobre opciones predefinidas. Los ficheros GGUF contienen unicamente el texto: los codificadores de imagen y audio no estan incluidos en los GGUF. El peso total es de 4.628.569.635 parametros.

El proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no esta disponible en la informacion proporcionada. La innovacion tecnica destacable es el modo de lectura bidireccional del runtime `basal-serve --mode edge` (basal 3.0.7), que ejecuta un unico forward pass por decision y aplica calibracion externa cargada desde el repositorio principal (`Remek/basal-omni-2.0-nano`). Los ficheros edge fueron validados con una puerta de calidad frente al modelo fp32 en cada backend objetivo: en 1.890 de 1.890 respuestas con opcion lider con margen de 0,20 o superior se mantiene la misma respuesta, con un cambio medio de probabilidades de 1,59-1,78 veces el del modelo bf16 en `-edge-Q8` y 1,79-1,95 veces en `-edge-Q6`. El fichero `-edge-F16` es exacto: reproduce la misma respuesta principal que fp32 en 2.050-2.052 de 2.052 decisiones segun backend.

## Capacidades

- Toma de decisiones tipadas y clasificacion con salida de probabilidades calibradas por opcion.
- Generacion de texto conversacional (pipeline `text-generation`).
- Calibracion de confianza: el runtime aplica calibracion externa sobre las distribuciones de salida.
- Ejecucion en un unico forward pass por decision, sin generacion autoregresiva libre.
- Soporte multilingue limitado a polaco e ingles.
- Compatible con endpoints (`endpoints_compatible`) en el Hub.
- Capacidades de vision y audio no disponibles en los ficheros GGUF (los codificadores no se incluyen).
- No hay informacion sobre soporte de tool calling, function calling, agentes o etiquetas think.

## Casos de uso

- Enrutado de decisiones en el borde: clasificar solicitudes o eventos en categorias predefinidas con probabilidades calibradas, ejecutando en CPU x86_64 con unos 3 GB de memoria (`-edge-Q8`) y latencias de 144-569 ms por decision segun prompt.
- Clasificacion de documentos en portatiles: procesar prompts de hasta 4.096 tokens en 4,1 s en un Xeon con AMX, adecuado para lotes pequenos en equipos sin GPU.
- Sistemas de triaje con umbral de confianza: aprovechar la calibracion de probabilidades para derivar a revision humana las decisiones cuya opcion lider no alcance un margen definido.
- Servicios de decision en GPU de gama media: en NVIDIA con 4 GB o mas o Vulkan, desplegar `-edge-Q6` (3,5 GB, el fichero mas pequeno) para decisiones de baja latencia en Apple Silicon o GPU.
- Automatizacion en servidores Intel con AMX: usar `-edge-F16` (9,3 GB) para obtener resultados exactos respecto a fp32 en 2.050 de 2.052 decisiones.
- Evaluacion de politicas y simulacion de decisiones: emplear el modelo como oraculo de probabilidades sobre conjuntos de opciones en experimentos de investigacion, replicando el protocolo del dataset `LocalLLaMA/typed-decisions`.
- Integracion en pipelines con API HTTP: `basal-serve` expone el modelo en el puerto 8000, permitiendo su uso como microservicio de clasificacion dentro de arquitecturas existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se documentan metricas de calidad y velocidad propias del proyecto:

| Metrica | Resultado |
|---|---|
| Respuestas con opcion lider >= 0,20 mantenidas (`-edge-Q8`, 1.890 casos) | 1.890 de 1.890 |
| Respuestas con opcion lider >= 0,20 mantenidas (`-edge-Q6`, 1.890 casos) | 1.890 de 1.890 |
| Cambio medio de probabilidades vs bf16 (`-edge-Q8`) | 1,59-1,78x |
| Cambio medio de probabilidades vs bf16 (`-edge-Q6`) | 1,79-1,95x |
| Coincidencia con fp32 (`-edge-F16`) | 2.048-2.052 de 2.052 segun backend (bf16: 2.046) |
| Precision en 2.045 decisiones con respuesta dorada | Sin cambio significativo (intervalo de confianza del 95% emparejado incluye 0) |

Latencia mediana por decision (un prompt a la vez) y memoria pico:

| Maquina | Fichero | 256 tokens | 1.024 tokens | 4.096 tokens | Memoria pico |
|---|---|---:|---:|---:|---:|
| Intel Xeon Platinum 8460Y+, 8 nucleos limitados a AVX2 | `-edge-Q8` | 569 ms | 2,9 s | 14,1 s | 2.957 MiB RAM |
| Mismo CPU, 8 nucleos con AMX | `-edge-Q8` | 144 ms | 749 ms | 4,1 s | No disponible |
| Mismo CPU, 8 nucleos con AMX | `-edge-F16` | 133 ms | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM/RAM estimada: `-edge-Q8` unos 3 GB de memoria (2.957 MiB RAM medidos en CPU); `-edge-Q6` 3,5 GB en disco, el fichero mas pequeno; `-edge-F16` 9,3 GB en disco.
- GPUs recomendadas: NVIDIA con 4 GB o mas (validado en H100, RTX 5080, RTX 3090), GPUs Vulkan (validado en H100 y Radeon 8060S), Apple Silicon con Metal (validado en M4 Pro).
- Cabe en GPU de consumo: si, en tarjetas NVIDIA de 4 GB o mas; el autor indica que los ficheros edge consumen aproximadamente la mitad de memoria GPU que el modelo servido con PyTorch.
- CPUs: x86_64 con AVX2 (el `-edge-Q8` es el recomendado para portatiles); con Intel AMX o AMD Zen 4/5 AVX-512 BF16 las latencias bajan de 569 ms a 144 ms en prompts de 256 tokens. El `-edge-Q6` no es adecuado para CPU.
- Plataformas: Linux x86_64 y aarch64 (glibc 2.28 o superior), macOS 14 o superior en Apple Silicon (Metal probado en macOS 15), Windows x64.
- Opciones de despliegue: runtime nativo `basal-serve --mode edge` (basal 3.0.7) con `--edge-device auto|cuda`; puertos unidireccionales para llama.cpp y Ollama (experimentales, no recomendados); tambien existe el modo `fast-nocompile --table-offload auto` con PyTorch desde el repositorio principal, que en una H100 limitada a 6 GiB fue mas rapido que el fichero edge.
- Throughput y latencia: ver tabla de la seccion de benchmarks; no se dispone de throughput agregado en tokens por segundo.

## Comparativa con modelos similares

No hay datos de modelos comparables en la informacion proporcionada. Como referencia interna del propio proyecto, el modelo base `Remek/basal-omni-2.0-nano` en bf16 sirve de linea base de calidad: los ficheros edge mantienen las respuestas con margen >= 0,20 y su cambio medio de probabilidades es como maximo el doble del bf16.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| basal-omni-2.0-nano-GGUF (`-edge-Q8`) | 4.628.569.635 | No disponible | Apache 2.0 | GGUF | Requiere runtime basal 3.0.7 |
| basal-omni-2.0-nano (bf16) | 4.628.569.635 | No disponible | Apache 2.0 | Safetensors | Modelo base; lectura exacta con PyTorch |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los ficheros GGUF no incluyen los codificadores de imagen ni de audio: no hay capacidades multimodales en esta distribucion.
- Los puertos unidireccionales `Q8_0` y `Q5_K_M` para llama.cpp y Ollama son experimentales y el autor no los recomienda; el `basal.json` de esta carpeta describe el puerto unidireccional y no debe pasarse como `--model` al runtime edge.
- El fichero `-edge-Q6` no es adecuado para CPU; solo para NVIDIA, Vulkan y Apple Silicon.
- Idiomas soportados limitados a polaco e ingles; no se documenta rendimiento en castellano.
- El modelo esta disenado para decisiones tipadas; su uso como generador de texto libre no esta validado por las metricas publicadas.
- Riesgo de alucinacion y sesgos: no se ha publicado informacion al respecto en la documentacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de cambios habituales de la licencia.
- Dependencia fuerte del runtime propietario del proyecto (`basal-engine[edge]`, basal 3.0.7) para el modo bidireccional y la calibracion; sin el, los ficheros edge no se leen como el modelo publicado.
- El modelo base es Gemma 4 E2B, por lo que pueden aplicarse las restricciones y condiciones de uso de la familia Gemma ademas de la licencia del repositorio; no se detalla en la informacion disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Remek/basal-omni-2.0-nano-GGUF
- Modelo base: https://huggingface.co/Remek/basal-omni-2.0-nano
- Repositorio GitHub del motor de inferencia: https://github.com/rkinas/basal
- Guia de modo edge: https://github.com/rkinas/basal/blob/main/docs/EDGE.md
- Web del proyecto: https://basal.si5.pl/
- Dataset de evaluacion: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Rueda CUDA para edge (v3.0.7): https://github.com/rkinas/basal/releases/download/v3.0.7/basal_edge_cuda-0.1.0-py3-none-manylinux_2_28_x86_64.whl
