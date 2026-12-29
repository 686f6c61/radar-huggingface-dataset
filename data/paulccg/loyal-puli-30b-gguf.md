# paulccg/Loyal-Puli-30B-GGUF

## Resumen

Loyal-Puli-30B-GGUF es una conversión independiente a cuantización GGUF del modelo Loyal Puli 30B, publicado por el usuario paulccg (proyecto "Which GGUF?") a partir del checkpoint original de LoyalAI. El objetivo de esta release es doble: ofrecer un archivo Q4_K_M de 19,25 GB consumible directamente por llama.cpp en un equipo estándar y hacer ejecutable un modelo de 27.854.794.240 parámetros sin depender de una GPU de datacenter.

El modelo subyacente, Loyal Puli 30B, fue construido por Loyal (loyal.ai) sobre Muse Glimmer 30B y es un transformer de 52 capas orientado a generación de texto conversacional con modo de razonamiento controlable (el parámetro `reasoning_strength` acepta valores como `low`). La conversión requirió restaurar la base de entrada de cada proyección empaquetada antes de recuantizar a Q4_K_M mixto, de modo que el modelo corre en una build sin modificar de llama.cpp (b13638 en las pruebas del autor).

La relevancia práctica está en el consumo de memoria: con prompts cortos y contexto de 2K, el proceso pico medido es de 18,16 GiB en CPU, lo que sitúa el despliegue en máquinas de 24 GiB de RAM. Existen alternativas más ligeras del mismo autor para equipos de 16 GiB (un layout AVX2 de 8,51 GB y el checkpoint original empaquetado de 7 GB ejecutado con un runner propio), detalladas en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 52 capas (declarado en la model card del autor de la conversión) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens en las pruebas publicadas (el archivo admite pruebas a 32K según el propio autor) |
| Tipos de cuantizacion | Q4_K_M mixto; cache KV en F16 o Q4_0 según configuración |
| Idiomas soportados | No disponible |
| Licencia | no-anthropic-license-v1.0 (licencia "other", archivo LICENSE-NAL.txt) |
| Formato de pesos | GGUF (library_name: gguf), compatible con llama.cpp |
| Modelo base | LoyalAI/Loyal-Puli-30B |
| Tamano del repositorio | 19,2 GB |
| Version de llama.cpp probada | b13638 |
| Entorno de prueba declarado | Linux x86-64, 4 hilos de CPU |

## Arquitectura y entrenamiento

La model card de esta conversión indica que el modelo es un transformer de 52 capas ("52-layer text model") y que las proyecciones están empaquetadas (packed projections). El proceso de conversión consistió en restaurar la base de entrada de cada proyección empaquetada y recuantizar los pesos a un esquema Q4_K_M mixto, de modo que un binario estándar de llama.cpp, sin parches, pueda ejecutarlo. No se indica en la información disponible si las proyecciones empaquetadas corresponden a un esquema MoE; los metadatos del Hub solo confirman el total de 27.854.794.240 parámetros.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o instrucción supervisada en el modelo base. La model card sí menciona un control de razonamiento expuesto a través de los kwargs de plantilla de chat (`reasoning_strength`, con valor `low` en los ejemplos), lo que sugiere entrenamiento con modo de razonamiento configurable, pero no detalla cómo se implementó. Loyal explica en su propio README la diferencia entre Puli 1.0 (Muse Glimmer 30B) y Puli 1.5 (Muse Glimmer 1.5 30B); esta release corresponde a Puli 1.0.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat incrustada en el GGUF.
- Modo de razonamiento controlable mediante `reasoning_strength` en los kwargs de la plantilla (los ejemplos usan `low`).
- Respuestas en streaming y sin streaming a través de una API local de Chat Completions basada en llama-server (verificadas en la versión 0.1.0 del servidor con tres comprobaciones: respuesta directa, respuesta en streaming y pregunta de seguimiento con historial).
- Ejecución completamente en CPU (probada en Linux x86-64 con cuatro hilos).
- Posibilidad de dividir el modelo entre GPU y RAM ajustando el número de capas descargadas a GPU (`-ngl`).
- Capacidades de código, matemáticas, tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Multilingüismo: no disponible (no se declaran idiomas en los metadatos ni en la model card).

## Casos de uso

- Asistente conversacional local en estación de trabajo: con 18,16 GiB de proceso pico medido y un contexto de 2K, el modelo puede atender sesiones de chat de un solo turno o de seguimiento mediante llama-server y una API compatible con Chat Completions, sin salida a red si se usa `--offline`.
- Despliegue en servidores sin GPU: el autor reporta funcionamiento completo en CPU (Linux x86-64, 4 hilos) con llama.cpp b13638, lo que permite montar el modelo en máquinas de 24 GiB de RAM o en nodos con GPU escasa.
- Reparto híbrido GPU/CPU en equipos con VRAM limitada: con `-ngl 36` y caché F16 a 32K, el autor midió 11 GiB de VRAM utilizable y 13 GiB de RAM utilizable en una prueba con Vulkan; útil para portátiles o estaciones con 12-16 GB de VRAM.
- Integración en aplicaciones Python mediante API local: el proyecto publica un servidor y cliente Linux sobre llama-server con contexto de 2K y verificación de respuestas directas, streaming e historial, adecuado para prototipos que necesitan un endpoint local sin servicios gestionados.
- Evaluación comparativa de cuantizaciones: el repositorio incluye mediciones (`inference.json`) y una página de comparación de layouts (Q4_K_M, contexto, RAM disponible, reserva de memoria y tipo de caché KV), lo que permite decidir el archivo a descargar antes de consumir disco.
- Investigación sobre modelos con razonamiento configurable en CPU: la combinación de `reasoning_strength` y ejecución local facilita experimentar con modos de razonamiento en entornos con recursos restringidos.
- Auditoría de requisitos de memoria: las mediciones publicadas (7,90 GiB con los archivos originales, 7,73 GiB con pesos mapeados en memoria, 18,16 GiB en llama.cpp) permiten dimensionar máquinas y decidir entre este GGUF y el layout AVX2 de 8,51 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni tablas comparativas de evaluación en la model card ni en los metadatos).

Sí se incluyen mediciones de inferencia, que se recogen a continuación porque son datos verificables del autor:

| Medicion | Valor |
|---|---|
| Memoria pico de proceso en llama.cpp (8 prompts cortos, contexto 2K, CPU) | 18,16 GiB |
| Memoria pico con archivos originales (mismo conjunto de pruebas) | 7,90 GiB |
| Memoria pico con pesos mapeados en memoria | 7,73 GiB |
| Estimacion para 16 GiB de RAM con caché Q4 a 2K | 18,06 GiB (insuficiente) |
| Prueba de chat de un turno (suma simple, razonamiento bajo) | ~100 s incluyendo arranque, en la CPU de pruebas |
| Reparto GPU/RAM con `-ngl 36`, contexto 32K, caché F16 | 11 GiB de VRAM utilizable + 13 GiB de RAM utilizable |
| Ajuste alternativo inmediatamente superior | 23 MiB por encima del presupuesto del dispositivo |

## Requisitos de hardware

- VRAM: no hay cifra única; la medición más cercana es el reparto con `-ngl 36` y contexto 32K con caché F16, que consumió 11 GiB de VRAM utilizable junto a 13 GiB de RAM.
- CPU: 18,16 GiB de memoria pico de proceso con ocho prompts cortos a 2K; el autor recomienda una máquina de 24 GiB como punto de partida, con margen extra para el sistema operativo y el runtime.
- 16 GiB de RAM: insuficiente para este GGUF incluso con caché Q4 a 2K (estimación de 18,06 GiB). Alternativas del mismo autor: layout AVX2 de 8,51 GB o checkpoint original de 7 GB con el runner de CPU del proyecto.
- GPU recomendadas: no se publican recomendaciones de modelo concreto (A100, H100, RTX 4090, etc.) en la información disponible; la model card describe pruebas con Vulkan y con CPU y enlaces a una herramienta para comprobar la GPU del usuario antes de descargar.
- Escritorio de consumo: no confirmado para esta release; las pruebas documentadas son en CPU y en un reparto Vulkan con 11 GiB de VRAM utilizable.
- Opciones de despliegue: llama.cpp b13638 (llama-cli, llama-server), API local de Chat Completions del proyecto Which GGUF, runner de CPU propio para el checkpoint original empaquetado. No hay indicios de soporte en la información disponible para vLLM, Ollama o TGI.
- Ajustes documentados: `-ngl 0` para CPU pura, `-c 2048`, `-fa on`, `-t 4`, `-tb 4`, `-b 512`, `-ub 128`, `--temp 0`, `--seed 44`, `--offline --no-repack --fit off`.
- Almacenamiento: al menos 20 GiB de disco libre para la descarga y verificación del archivo de 19,25 GB.
- Requisito legal: los ejemplos de la model card exigen imprimir en cada ejecución una línea de crédito ("Based on Loyal Puli 30B by Loyal (https://loyal.ai). Converted to mixed Q4_K_M GGUF by Which GGUF?").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal-Puli-30B-GGUF (esta release) | 27.854.794.240 (metadatos Hub) | 2K probado; pruebas a 32K documentadas | Q4_K_M mixto, GGUF, 19,25 GB | no-anthropic-license-v1.0 | Hugging Face, llama.cpp |
| Loyal Puli 1.0 original (LoyalAI/Loyal-Puli-30B) | No disponible en la informacion | No disponible | Checkpoint empaquetado, 7,00 GB | no disponible | Hugging Face; runner de CPU propio |
| Loyal Puli 1.5 30B (LoyalAI/Loyal-Puli-1.5-30B) | No disponible en la informacion | No disponible | No disponible; la conversion comparable de Which GGUF pesa 19,25 GB (la de Loyal, 16,94 GB) | no disponible | Hugging Face |
| paulccg/Loyal-Puli-30B-AVX2 | No disponible en la informacion | No disponible | Layout mapeado en memoria, 8,51 GB | no especificada | Hugging Face |

Todas las alternativas comparten la misma familia (Puli) y base Muse Glimmer; no se dispone de resultados comparativos de calidad entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia `no-anthropic-license-v1.0` remite a un archivo `LICENSE-NAL.txt` y a una `USAGE_POLICY.md` que la model card insta a leer antes de usar el modelo; no hay confirmación disponible de que permita uso comercial.
- Aviso de ejecución: la model card exige imprimir la línea de crédito a Loyal y a Which GGUF en cada ejecución; si se omite, debe mantenerse al menos esa atribución.
- Contexto limitado en configuración de referencia: el servidor local del proyecto usa 2K de contexto; las pruebas a 32K se hicieron con un reparto de capas específico y un tipo de caché concreto.
- Memoria: no cabe en máquinas de 16 GiB de RAM con este GGUF; la propia model card lo indica de forma explícita.
- Compatibilidad de versiones: las pruebas se hicieron con llama.cpp b13638; el comportamiento con otras builds no está validado en la información disponible.
- Razonamiento y habilidades no verificadas: no se documentan resultados de benchmarks ni evaluación de calidad; no hay datos sobre código, matemáticas, tool calling, agentes, visión o audio.
- Idiomas: no declarados; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación y sesgos: no hay datos publicados en la model card sobre sesgos, tasas de alucinación ni filtros de seguridad.
- Entorno de prueba acotado: las mediciones son de Linux x86-64 con 4 hilos de CPU y de una prueba de Vulkan; los drivers pueden colocar los pesos de forma distinta y alterar los presupuestos de memoria.
- Confusión de versiones: la model card advierte de que este archivo corresponde a Puli 1.0 y que existe un modelo 1.5 con archivos de nombre idéntico pero tamaños distintos (16,94 GB frente a 19,25 GB); conviene comprobar el tamaño y el `SHA256SUMS` antes de descargar.
- Verificación de integridad: la descarga se acompaña de `SHA256SUMS`, que debe validarse antes de ejecutar.

## Enlaces

- Repositorio Hugging Face (esta release): https://huggingface.co/paulccg/Loyal-Puli-30B-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Licencia: https://huggingface.co/paulccg/Loyal-Puli-30B-GGUF/blob/main/LICENSE-NAL.txt
- Puli 1.5: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- Alternativa AVX2: https://huggingface.co/paulccg/Loyal-Puli-30B-AVX2
- Conversión de Puli 1.5: https://huggingface.co/paulccg/Loyal-Puli-1.5-30B-GGUF
- Comparador de GGUF Q4_K_M: https://paul-cch.github.io/which-gguf/loyal-puli-1-5/
- Comparador de reparto GPU/RAM: https://paul-cch.github.io/which-gguf/loyal-puli-1-5/split/
- Configurador de memoria: https://paul-cch.github.io/which-gguf/loyal-puli-30b/
- Guía rápida de memoria a 16 GiB: https://paul-cch.github.io/which-gguf/quick/
- Mediciones de inferencia: https://huggingface.co/paulccg/Loyal-Puli-30B-GGUF/blob/main/inference.json
- Verificaciones de la API local: https://huggingface.co/paulccg/Loyal-Puli-30B-GGUF/blob/main/puli-api.json
- Repositorio del proyecto en GitHub: https://github.com/paul-cch/which-gguf
- Fuente de la conversión: https://github.com/paul-cch/which-gguf/tree/puli-cpu-v0.3.1/tools/puli
- Runner de CPU: https://github.com/paul-cch/which-gguf/tree/puli-cpu-v0.3.1/puli-cpu
- Servidor y cliente de la API: https://github.com/paul-cch/which-gguf/tree/puli-api-v0.2.0/tools/puli/server
- Datos de la API v0.2.0: https://github.com/paul-cch/which-gguf/blob/puli-api-v0.2.0/data/puli-api-v0.2.0.json
- Build de llama.cpp usada: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Colección de Puli 30B en CPU: https://huggingface.co/collections/paulccg/loyal-puli-30b-on-a-cpu-6b2b78a10ef3b914a535b43a
