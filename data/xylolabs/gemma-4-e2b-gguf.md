# Xylolabs/gemma-4-E2B-GGUF

## Resumen
Gemma 4 E2B es un modelo de lenguaje multimodal de la familia Gemma 4 desarrollada por Google DeepMind, publicado en variantes de pesos abiertos y ajustadas por instrucciones. El modelo procesa texto, imágenes, vídeo y audio, y genera texto; la propia model card indica soporte de audio nativo en las variantes E2B, E4B y 12B. Esta ficha se centra en el rastreador comunitario `Xylolabs/gemma-4-E2B-GGUF`, que cuantiza el modelo base `google/gemma-4-E2B` en formato GGUF para su ejecución con `llama.cpp`, incluyendo proyectores multimodales cuantizados (`Q8_0`) y en BF16.

El problema que resuelve esta cuantización es la ejecución local del modelo en hardware de consumo: el repositorio incluye 18 variantes (de `Q8_0` a `IQ1_S`) con tamaños desde 4,958 GB hasta 2,348 GB, con matrices de importancia (`imatrix`) para compresión más agresiva. La model card original de Gemma 4 señala una ventana de contexto de 128K para los modelos pequeños y de 256K para los medianos, además de razonamiento configurable, capacidades de codificación y *function calling* nativo.

Su relevancia práctica reside en que habilita inferencia local con contexto largo (32K en 8 GB de VRAM con `Q8_0`, según el autor del repo) y multimodalidad audio-texto-imagen en un tamaño de 4,65 mil millones de parámetros totales. La licencia Apache 2.0 aparece tanto en la ficha del repositorio como en la card del upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el upstream cita Dense y MoE para la familia; no se especifica para E2B) |
| Parámetros totales | 4.647.450.147 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 128K (modelos pequeños de Gemma 4); el autor la evalúa en 32K sobre 8 GB de VRAM en `Q8_0` |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko (en la ficha del cuantizado); la familia upstream declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores multimodales Q8_0 y BF16 |
| Familia | Gemma 4 de Google DeepMind (E2B, E4B, 12B, 26B A4B, 31B) |
| Repositorio | 57,4 GB totales |
| Descargas / likes | 58.446 descargas; 3 likes |

## Arquitectura y entrenamiento
No se dispone de detalles de arquitectura específicos de E2B en la información proporcionada: el upstream indica que la familia Gemma 4 incluye arquitecturas tanto Dense como Mixture-of-Experts (MoE) y que los modelos pequeños están optimizados para ejecución en dispositivo. También señala que todos los modelos de la familia son "razonadores" con modos de pensamiento configurables, y que los pequeños tienen 128K de ventana de contexto.

Respecto al entrenamiento, no se proporcionan datos sobre número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La card cita un informe técnico (arXiv:2607.02770) sin incluir cifras en el contenido disponible. Lo que sí se detalla es el proceso de cuantización de Xylolabs: uso de `imatrix` (`gemma-4-E2B.imatrix`) y evaluación de divergencia KL frente a BF16 en WikiText-2, en texto coreano y de código *held-out*, y en continuaciones generadas por BF16. La model card permite ver cómo la KL crece al bajar de cuantización: 0,0017 en WikiText-2 para `Q8_0`, 0,0036 para `Q4_K_M` y 0,0406 para `IQ1_S`. El changelog del 2026-12-25 advierte de que todos los ficheros salvo `Q8_0` se reemplazaron; `IQ4_NL` y los IQ3/IQ2/IQ1 contenían antes los pesos de `gemma-4-E2B-it`.

## Capacidades
- Generación de texto con razonamiento configurable (modos de pensamiento) según la card upstream.
- Procesamiento de imagen con soporte de relación de aspecto y resolución variables; soporte de vídeo y audio (audio nativo en E2B, E4B y 12B).
- Capacidades de codificación mejoradas y *function calling* nativo orientado a agentes autónomos.
- Ejecución multimodal a través de `llama-mtmd-cli`, usando los proyectores multimodales incluidos en el repo.
- Despliegue con `llama-completion` y `llama-mtmd-cli` en `llama.cpp` (versión `b8730` o superior).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Ventana de contexto de hasta 128K en los modelos pequeños de la familia.
- Multilingüismo: la familia declara más de 140 idiomas; los metadatos del repo recogen `en` y `ko`, y la cuantización usa "texto coreano held-out" como parte de su evaluación.

## Casos de uso
- Asistente local de productividad con contexto largo: usar `Q5_K_M` o `Q4_K_M` en un portátil con GPU de 8 GB para resumir documentos extensos con un contexto operativo de 32K sin depender de la nube.
- Traducción y generación de texto entre inglés y coreano: el proceso de cuantización valida la fidelidad del modelo en texto coreano, y la familia Gemma 4 declara soporte para más de 140 idiomas.
- Asistente con entrada de imágenes: mediante `llama-mtmd-cli` y los proyectores multimodales (`Q8_0`/BF16), se puede pasar una captura de pantalla o una foto y pedir la transcripción o descripción en local.
- Agentes de código en entornos sin conexión: la card menciona soporte nativo de *function calling* y "enhanced coding", por lo que el modelo puede usarse como bucle de agente ligero en un pipeline de CI/CD local.
- Prototipado de aplicaciones con razonamiento configurable: activar el modo de pensamiento para resolución paso a paso de problemas, y desactivarlo para respuestas rápidas en producción.
- Inferencia en Raspberry Pi o `edge` con VRAM/SRAM limitados: las variantes `IQ2_M` e `IQ1_M` (2,58 GB y 2,39 GB) permiten demostraciones sin GPU dedicada, aceptando mayor pérdida de fidelidad (KL de WikiText-2 de 0,0184 y 0,0357 respectivamente).
- Procesamiento de audio en dispositivo: la card upstream indica soporte nativo de audio en E2B, lo que permite transcripción o análisis de voz local si la librería cliente soporta la entrada multimodal.
- Evaluación de cuantizaciones por parte de investigadores: las tablas de KL en WikiText-2, en texto *held-out* y en continuaciones de BF16 permiten comparar tradeoff tamaño-fidelidad antes de elegir cuantización.

## Benchmarks y rendimiento
La información proporcionada no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para Gemma 4 E2B. La única tabla disponible mide divergencia KL respecto a BF16 para las cuantizaciones de este repo:

| Cuantización | Tamaño | KL WikiText-2 | KL en held-out | KL en continuaciones |
|---|---:|---:|---:|---:|
| Q8_0 | 4,958 GB | 0,0017 | 0,0020 | 0,0012 |
| Q6_K | 3,840 GB | 0,0032 | 0,0035 | 0,0025 |
| Q5_K_M | 3,627 GB | 0,0033 | 0,0042 | 0,0027 |
| Q4_K_M | 3,426 GB | 0,0036 | 0,0046 | 0,0029 |
| IQ4_NL | 3,369 GB | 0,0039 | 0,0047 | 0,0031 |
| Q4_K_S | 3,365 GB | 0,0040 | 0,0047 | 0,0031 |
| IQ4_XS | 3,303 GB | 0,0043 | 0,0051 | 0,0033 |
| Q3_K_M | 3,200 GB | 0,0054 | 0,0058 | 0,0041 |
| IQ3_M | 3,143 GB | 0,0059 | 0,0063 | 0,0045 |
| IQ3_S | 3,103 GB | 0,0061 | 0,0065 | 0,0046 |
| Q2_K | 2,987 GB | 0,0078 | 0,0100 | 0,0073 |
| IQ3_XXS | 2,677 GB | 0,0150 | 0,0169 | 0,0153 |
| IQ2_M | 2,583 GB | 0,0184 | 0,0204 | 0,0158 |
| IQ2_S | 2,531 GB | 0,0215 | 0,0232 | 0,0186 |
| IQ2_XS | 2,509 GB | 0,0232 | 0,0244 | 0,0201 |
| IQ2_XXS | 2,452 GB | 0,0278 | 0,0281 | 0,0233 |
| IQ1_M | 2,387 GB | 0,0357 | 0,0363 | 0,0293 |
| IQ1_S | 2,348 GB | 0,0406 | 0,0411 | 0,0346 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las gráficas referenciadas (`accuracy-mean-kl-dark.png` y `accuracy-top1.png`) reportan agregados de la misma familia de métricas (KL media y acuerdo top-1 frente a BF16).

## Requisitos de hardware
- VRAM estimada: la propia card indica que `Q8_0` cabe en una GPU de 8 GB con 32K de contexto; las cuantizaciones de 4 bits ocupan entre 3,1 y 3,4 GB de pesos, lo que permite ejecutar el modelo en GPUs de 6-8 GB con contexto moderado.
- GPU recomendadas: el repo prioriza ejecución local; para las cuantizaciones máximas (`Q8_0`/`Q6_K`) son adecuadas GPUs de 8 GB o más (RTX 3060 8 GB, RTX 4060, RTX 4070 Laptop). Para `Q4_K_M` y similares basta con 4-6 GB de VRAM. El modelo también puede correr solo en CPU con `llama.cpp`, a mayor latencia.
- Configuraciones de hardware de consumo: sí, cualquier GPU de consumo con 6-8 GB cubre el rango `IQ4_XS` a `Q8_0`; las variantes `IQ2`/`IQ1` (2,3-2,6 GB) caben incluso en equipos con 4 GB o en RAM sin GPU.
- Opciones de despliegue: `llama.cpp` (versión `b8730` o superior) mediante `llama-completion` para texto y `llama-mtmd-cli` con `--jinja` para multimodal; la card indica que el modelo base no trae plantilla de chat y ofrece una plantilla mínima que repite el prompt. El repositorio está etiquetado como `endpoints_compatible`, lo que sugiere compatibilidad con servidores de endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de cuantización: el autor indica que `IQ4_NL` y los IQ3/IQ2/IQ1 se reemplazaron el 2026-12-25; conviene redescargar esos ficheros.

## Comparativa con modelos similares
La información proporcionada no incluye datos de otros modelos del ecosistema como para construir una comparativa fiable con métricas. Como referencia de familia, la card de Gemma 4 menciona las variantes E4B, 12B, 26B A4B y 31B, pero sin cifras comparativas de rendimiento.

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 E2B GGUF (Xylolabs) | 4,65 B | 128K (upstream); 32K en 8 GB VRAM según el autor | Apache 2.0 | Hugging Face (repo GGUF) |
| Gemma 4 E4B | no disponible | 128K (modelos pequeños) | Apache 2.0 | Google / Hugging Face |
| Gemma 4 12B | no disponible | 256K (modelos medianos) | Apache 2.0 | Google / Hugging Face |
| Gemma 4 26B A4B | no disponible | 256K | Apache 2.0 | Google / Hugging Face |
| Gemma 4 31B | no disponible | 256K | Apache 2.0 | Google / Hugging Face |

## Limitaciones y advertencias
- Sesgos conocidos: no se detallan sesgos particulares en la información proporcionada; los modelos de lenguage de gran escala pueden reproducir sesgos presentes en los datos de entrenamiento.
- Riesgo de alucinación: no se cuantifica; como con cualquier modelo de generación de texto, se recomienda validación externa en tareas factuales.
- Cuantización agresiva: por debajo de `Q4_K_M` la divergencia KL respecto a BF16 crece de forma apreciable (`IQ2_XXS` tiene KL de 0,0278 en WikiText-2 y `IQ1_S` de 0,0406), por lo que las variantes más pequeñas no son adecuadas para tareas sensibles a la fidelidad.
- Plantilla de chat: el modelo base no incluye plantilla; el autor proporciona una plantilla mínima (`--jinja --chat-template '...'`) que solo repite el prompt. Sin una plantilla adecuada, los modelos ajustados por instrucciones pueden responder peor.
- Idiomas: el repo cuantizado declara `en` y `ko`; aunque la familia declara más de 140 idiomas, esta ficha no documenta evaluación del cuantizado en castellano.
- Licencia: Apache 2.0 permite uso comercial; revisar el fichero `NOTICE` y la licencia de Google (enlace en la card) por si impone condiciones adicionales.
- Changelog de cuantizaciones: el autor reemplazó los ficheros salvo `Q8_0` el 2026-12-25; descargas previas de `IQ4_NL` y de las variantes IQ3/IQ2/IQ1 pueden contener pesos de `gemma-4-E2B-it` en lugar del base.
- Soporte multimodal: para imágenes hay que usar `llama-mtmd-cli` con la plantilla indicada; `llama-completion` por sí solo no maneja la entrada de imagen.
- Advertencia de versión: se requiere `llama.cpp` `b8730` o superior; versiones anteriores pueden no cargar los ficheros correctamente.

## Enlaces
- Repositorio cuantizado: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Modelo base (revisión fijada): https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Logotipo y assets del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
