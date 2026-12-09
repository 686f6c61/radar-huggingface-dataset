# Xylolabs/Qwen3-4B-GGUF

## Resumen

Xylolabs/Qwen3-4B-GGUF es una colección de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-4B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer denso de 4.022.468.096 parámetros desarrollado por el equipo Qwen (Alibaba), y este repositorio se limita a la conversión y cuantización de los pesos originales en BF16, sin reentrenamiento ni modificación de la arquitectura.

La relevancia de esta ficha radica en que el autor publica métricas de degradación por cuantización (divergencia KL y acuerdo top-1 frente a los pesos de referencia), algo poco habitual en repositorios de cuantización y útil para decidir qué fichero desplegar en producción. El repositorio incluye siete niveles de cuantización, desde Q8_0 (4,280 GB) hasta IQ3_XXS (1,670 GB), además de dos matrices de importancia (imatrix) para la calibración de las cuantizaciones IQ.

El modelo hereda del Qwen3-4B original la licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y está etiquetado para inglés y coreano. El repositorio acumula 10.985 descargas y un tamaño total de 19,3 GB, y requiere una versión concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior) para funcionar correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B); formato de distribución GGUF para llama.cpp |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (según la tabla de recomendación de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_XXS (más dos imatrix: `Qwen3-4B-2m.imatrix` y `Qwen3-4B-imat.imatrix`) |
| Idiomas soportados | Inglés (en), coreano (ko) según los metadatos del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

Este repositorio no entrena ningún modelo: es una conversión a GGUF y una cuantización post-entrenamiento de Qwen/Qwen3-4B, cuyos pesos de referencia estaban en BF16. La arquitectura subyacente es la del Qwen3-4B original (transformer denso de 4.022 millones de parámetros), y para los detalles de entrenamiento, composición del dataset, número de tokens y fases de alineación (RLHF/DPO) el autor remite explícitamente a la model card original de Qwen3-4B y al informe técnico de Qwen3.

La innovación técnica de este repositorio está en el proceso de cuantización. El autor aplica Full-Hessian Block-OBS combinado con Intra-Block GPTQ en los niveles Q5_K_M e IQ4_XS (actualización del 6 de diciembre de 2026), y para IQ3_XXS emplea una implementación propia de GSQ (Gumbel-softmax code search, del IST Austria) con calibración de la escala de salida. Además publica las matrices de importancia usadas en la calibración y versiona los ficheros para mantener una escalera monótona de precisión: cada nivel inferior debe degradar más que el superior, y el autor corrigió Q4_K_S y Q4_K_M el 8 de diciembre de 2026 para cumplir esa propiedad.

## Capacidades

- Generación de texto conversacional y de un solo turno, heredada del Qwen3-4B base; el repositorio se etiqueta como `conversational` y `text-generation`.
- Razonamiento y matemáticas: capacidades propias del Qwen3-4B original (no verificadas de forma independiente en esta ficha).
- Generación de código: capacidad heredada del modelo base; el autor no publica evaluaciones específicas de código para las cuantizaciones.
- Soporte de plantillas de chat vía `--jinja` en llama.cpp, necesario para el formato conversacional de Qwen3.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos del repositorio.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que permite servirlo con `llama-server`.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido para esta conversión.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: con el fichero Q4_K_M (2,493 GB) el modelo cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB, dejando espacio para la caché KV y permitiendo contexto de 32K según la tabla del autor.
- Servicio de chat local con `llama-server`: el repositorio es compatible con endpoints y usa la plantilla Jinja de Qwen3, por lo que se puede exponer como API compatible con el formato de chat de llama.cpp para prototipos internos.
- Inferencia en CPU o Apple Silicon: los ficheros IQ4_XS (2,271 GB) e IQ3_XXS (1,670 GB) permiten ejecutar el modelo en equipos sin GPU dedicada o en Mac con memoria unificada, a costa de una degradación medible (KL de 0,0486 y 0,1986 respectivamente en WikiText-2).
- Evaluación comparativa de cuantizaciones: las tablas de KL y top-1 del autor permiten elegir el nivel de compresión en función del presupuesto de memoria y de la pérdida de fidelidad aceptable, algo útil en equipos que investigan técnicas de cuantización.
- Generación de texto en coreano e inglés: al estar etiquetado para ambos idiomas, sirve para tareas de redacción o resumen en esos dos idiomas, siempre que se valide la calidad real en coreano.
- Despliegue en hardware de datacenter de gran memoria: la tabla del autor contempla H100 (80 GB), B200 (192 GB) y B300 (288 GB) con Q8_0 y contexto de 32K, útil para servir muchas instancias o lotes grandes en una sola GPU.
- Base para ajuste fino ligero o experimentación: el formato GGUF no es el adecuado para entrenamiento, pero el repositorio sirve como referencia de pesos cuantizados para comparar contra el modelo en BF16.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 frente a los pesos BF16 de referencia), no benchmarks de tareas como MMLU o HumanEval:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,280 GB | 0,001566 | 98,407% | 0,001625 | 98,147% |
| Q6_K | 3,306 GB | 0,006034 | 96,887% | 0,006976 | 96,676% |
| Q5_K_M | 2,890 GB | 0,011236 | 95,456% | 0,010252 | 95,980% |
| Q4_K_M | 2,493 GB | 0,028130 | 93,319% | 0,021732 | 93,912% |
| Q4_K_S | 2,383 GB | 0,035409 | 92,495% | 0,028137 | 93,284% |
| IQ4_XS | 2,271 GB | 0,048621 | 91,529% | 0,037710 | 92,441% |
| IQ3_XXS | 1,670 GB | 0,198634 | 82,760% | 0,183483 | 82,931% |

El autor publica además una tabla parcial de KL sobre datos de chat: Q8_0 con KL 0,001453 y top-1 98,686%; Q6_K con KL 0,006422 y top-1 97,627%. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,670 GB (IQ3_XXS) y 4,280 GB (Q8_0) solo para los pesos; hay que sumar la caché KV para el contexto elegido, que el autor fija en 32K en su tabla de recomendaciones.
- GPU recomendadas por el autor: RTX 4090 y RTX 3090 (24 GB) con Q8_0 y contexto 32K; RTX 5090 (32 GB); RTX 6000 Ada o dos GPU de 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: sí, cualquier fichero desde IQ3_XXS hasta Q8_0 cabe en una GPU de 8 GB o más, aunque para contexto 32K conviene disponer de al menos 12-16 GB.
- Memoria unificada: el autor valida DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 y 512 GB).
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, con soporte CUDA (`-DGGML_CUDA=ON`), Metal o CPU. El repositorio no documenta otros runners como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-GGUF | 4.022 M | 32K | GGUF (7 niveles) | Apache 2.0 | Cuantizaciones con métricas KL publicadas |
| Qwen/Qwen3-4B (original) | 4.022 M | No disponible en esta ficha | Safetensors (BF16) | Apache 2.0 | Modelo de referencia; requiere conversión para llama.cpp |
| Cuantizaciones de MaziyarPanahi y Unsloth | 4.022 M | No disponible | GGUF | Apache 2.0 | El autor las incluye en su comparativa BENCHMARKS.md, pero no se detallan aquí |

La información disponible no permite comparar rendimiento en tareas con otras alternativas de la misma categoría; la única comparación publicada es de fidelidad de cuantización frente a los pesos BF16 y frente a otros publicadores de GGUF, cuyos datos completos están en el BENCHMARKS.md del repositorio.

## Limitaciones y advertencias

- El repositorio solo distribuye pesos cuantizados; no incluye evaluación de sesgos, alucinación ni seguridad. Esas propiedades dependen del Qwen3-4B original y deben consultarse en su model card.
- Las cuantizaciones de 3 y 4 bits pierden fidelidad de forma medible: IQ3_XXS baja al 82,76% de acuerdo top-1 en WikiText-2, lo que puede traducirse en degradación notable en tareas de razonamiento o código.
- El etiquetado de idiomas se limita a inglés y coreano; no se garantiza un buen comportamiento en castellano pese a que el modelo base pueda tener capacidades multilingües más amplias.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre los pesos convertidos; la responsabilidad de validación recae en el usuario.
- Se requiere una versión concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones anteriores pueden no cargar correctamente los ficheros o la plantilla de chat.
- El repositorio tiene 0 likes y 10.985 descargas, y el autor ha corregido ficheros en varias fechas (29 de noviembre, 5, 6 y 8 de diciembre de 2026); conviene fijar una revisión concreta en producción.
- No se documentan en la información disponible resultados de benchmarks de tareas ni latencias, por lo que no es posible avalar afirmaciones de rendimiento más allá de las métricas de cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia en el repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF/blob/main/LICENSE
- llama.cpp (commit referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF/blob/main/BENCHMARKS.md
