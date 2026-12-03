# nnopt-dev/Bonsai-27B-llama.cpp

## Resumen

Bonsai-27B-llama.cpp es un port optimizado del modelo Bonsai-27B de Prism ML para ejecucion local en Apple Silicon mediante un fork de llama.cpp con backend Metal. El trabajo de portabilidad, optimizacion y verificacion lo ha realizado nnopt-dev (nnopt.dev), una plataforma en la que agentes de IA adaptan modelos a hardware concreto, en este caso un Mac mini con chip M2 Pro. El modelo base es prism-ml/Bonsai-27B-gguf, un transformer de 27.000 millones de parametros del que esta ficha no dispone de detalles adicionales sobre arquitectura interna o datos de entrenamiento.

La relevancia de este repositorio reside en la cuantizacion extrema: los pesos se distribuyen en formato Q1_0 (1,125 bits por peso), lo que permite ejecutar un modelo de 27B en un equipo de consumo con unos 4,5 GB de memoria pico. El port incluye parches propios de nnopt sobre el fork de llama.cpp de PrismML (commit 5ae2e169), con un kernel GEMV Q1_0 basado en lookup tables y un layout de tiles repaquetado que duplica la velocidad de decodificacion respecto a la version sin optimizar.

El resultado verificado es de 29,4 tokens/s en decodificacion (frente a 15,9 tokens/s de partida), 86,0 tokens/s en prefill y 1,82 s hasta el primer token, con una coincidencia del 100,0% en el siguiente token respecto al codigo de referencia del modelo. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles); inferencia via fork llama.cpp de PrismML con backend Metal |
| Parametros totales | 27B (segun denominacion del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q1_0 (1,125 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (runner enlaza llama.cpp, licencia MIT) |
| Formato de pesos | GGUF (Bonsai-27B-Q1_0.gguf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de atencion, capas, mecanismos de normalizacion) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO). La model card del port se centra exclusivamente en el trabajo de adaptacion a hardware: el fork de llama.cpp de PrismML (5ae2e169) con backend Metal, sobre el que nnopt aplica un parche que incluye dos iteraciones de optimizacion (jobs NN-A8E243 y NN-53D464).

La innovacion tecnica documentada es la sustitucion del kernel GEMV para Q1_0 por una version basada en lookup tables, junto con un layout de tiles repaquetado, indices empaquetados y una fusion del paso de decodificacion del estado convolucional (conv-state). El parche se distribuye tanto como directorio `src/patches/` como en formato git diff (`nnopt-prismml-5ae2e169.patch`). Los pesos descargados mediante `fetch.sh` son los originales del modelo base, sin modificacion.

## Capacidades

- Generacion de texto a partir de texto (modalidad text -> text segun la model card).
- Inferencia local en Apple Silicon con aceleracion Metal en todas las capas.
- Ejecucion en memoria reducida gracias a la cuantizacion Q1_0 (pico de 4.532 MB).
- Interfaz de linea de comandos mediante `run.sh` con opciones de prompt, numero maximo de tokens, salida JSON y metricas.
- Verificacion de fidelidad: coincidencia del 100,0% en el siguiente token frente al codigo de referencia sobre entradas ocultas.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo thinking ni multilingueismo en la informacion disponible.

## Casos de uso

- Prototipado de LLM en local sobre Mac mini M2 Pro: el modelo permite disponer de un 27B en un equipo de sobremesa de consumo con ~4,6 GB de memoria libre, adecuado para experimentar con generacion de texto sin depender de servicios en la nube.
- Evaluacion de tecnicas de cuantizacion extrema: util para investigadores que quieran medir el impacto de Q1_0 (1,125 bits) en la calidad de salida frente a cuantizaciones de 4 u 8 bits sobre el mismo modelo base.
- Benchmarking de kernels Metal: el repositorio incluye metricas reproducibles (REPRO.md, report.html) y sirve como referencia para comparar implementaciones GEMV y optimizaciones de decodificacion en Apple Silicon.
- Generacion de texto offline en entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, los prompts no salen del equipo, lo que encaja en escenarios de procesamiento de texto sensible sin conectividad.
- Automatizacion por lotes de resumenes o clasificacion de texto en un Mac de sobremesa: con 29,4 tokens/s de decodificacion y 86,0 tokens/s de prefill, es viable procesar volumenes moderados de documentos en pipelines locales.
- Base para portar otros modelos a hardware especifico: el flujo de nnopt (fetch, build, deploy, run) y el sistema de parches documentan un metodo replicable para adaptar modelos GGUF a un dispositivo concreto.

## Benchmarks y rendimiento

Resultados verificados por nnopt sobre Mac mini M2 Pro (GPU Metal, Q1_0):

| Metrica | Antes | Despues | Objetivo |
|---|---|---|---|
| Coincidencia siguiente token | no disponible | 100,0% | >= 98,0% |
| Decodificacion (tokens/s) | 15,9 | 29,4 | >= 19,0 |
| Prefill (tokens/s) | 87,3 | 86,0 | no disponible |
| Tiempo hasta primer token (s) | 1,80 | 1,82 | no disponible |
| Tiempo de carga (s) | 0,564 | 1,04 | no disponible |
| Memoria pico (MB) | 4.208 | 4.532 | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: pico medido de 4.532 MB; se recomienda disponer de ~4,6 GB libres.
- GPU: verificada en Apple M2 Pro (Metal) con todas las capas en GPU. Otras GPU Apple Silicon no estan verificadas en la informacion disponible.
- Cabe en GPU de consumo: si, al menos en Mac mini M2 Pro; no hay datos para GPU NVIDIA o AMD.
- Sistema operativo: macOS sobre Apple Silicon, con Xcode command line tools.
- Dependencias de build: CMake >= 3.14, rsync, patch, git, curl.
- Despliegue: fork de llama.cpp de PrismML con parche de nnopt; runner `nnopt_runner` y script `run.sh`. No se documenta soporte para vLLM, Ollama ni TGI.
- Rendimiento medido: 29,4 tokens/s de decodificacion, 86,0 tokens/s de prefill, 1,82 s hasta el primer token, 1,04 s de carga.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos comparables en la misma categoria (27B cuantizado a 1 bit para Apple Silicon) que permitan una comparacion con cifras verificables.

## Limitaciones y advertencias

- La cuantizacion Q1_0 (1,125 bits) es extremadamente agresiva; no se aportan datos de calidad (perplejidad, benchmarks) que permitan estimar la degradacion frente al modelo en mayor precision.
- El port esta verificado unicamente en Mac mini M2 Pro con macOS y Metal; no hay garantias de funcionamiento en otros chips, GPU o sistemas operativos.
- El tiempo de carga empeora (de 564 ms a 1,04 s) y la memoria pico aumenta un 8% respecto a la version sin parche.
- El prefill se mantiene practicamente igual (86,0 frente a 87,3 tokens/s) y el tiempo hasta el primer token no mejora (1,82 frente a 1,80 s).
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe asumirse el habitual en modelos de lenguaje, agravado potencialmente por la cuantizacion extrema.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base pertenece a Prism ML y el runner enlaza llama.cpp (MIT); conviene revisar LICENSE y NOTICE del repositorio.
- El repositorio tiene un volumen bajo de adopcion (128 descargas, 0 likes) y fue creado en diciembre de 2026; no hay historial de mantenimiento a largo plazo.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking; no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/Bonsai-27B-llama.cpp
- Modelo base: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- Carpeta del port verificado: https://huggingface.co/nnopt-dev/Bonsai-27B-llama.cpp/tree/main/m2pro-gpu-q1_0
- Plataforma nnopt: https://nnopt.dev
