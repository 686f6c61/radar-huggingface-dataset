# WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-all

## Resumen
Este repositorio contiene un artefacto NInfer v3 del modelo Gemma 4 26B-A4B en su variante instruct (it), entrenado con cuantización consciente (QAT) en formato Q4_0, empaquetado junto a su asistente de predicción de múltiples tokens (MTP) y su torre de visión. Lo publica el usuario WaveCut y deriva de los repositorios oficiales de Google `google/gemma-4-26B-A4B-it-qat-q4_0-gguf` y `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant`.

El modelo es un transformer de mezcla de expertos (MoE) multimodal de 26.000 millones de parámetros totales y 4.000 millones activos, capaz de procesar texto, imágenes y vídeo. La particularidad de este artefacto es que integra el asistente MTP para decodificación especulativa y la torre de visión en un único paquete optimizado para el motor NInfer-all, con el objetivo de ejecutar el modelo completo con baja latencia en GPU de consumo como la RTX 3090.

Su relevancia ahora radica en que permite desplegar un modelo multimodal MoE de 26B en una sola GPU de 24 GB con velocidades de decodificación superiores a 300 tok/s en tareas de código, gracias a la decodificación especulativa MTP y a que los bloques Q4_0 se mantienen byte a byte sin recuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto, imagen y vídeo) con asistente MTP y torre de visión |
| Parametros totales | 26B |
| Parametros activos | 4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (matrices de bloques y expertos), Q6_K (token table y tied head), FP32 (normas, router, escalas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (artefacto NInfer v3) |
| Tamaño del repositorio | 15,8 GB |
| Libreria | ninfer |
| Pipeline | image-text-to-text |
| Modelos base | google/gemma-4-26B-A4B-it-qat-q4_0-gguf, google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant |

## Arquitectura y entrenamiento
El modelo es un transformer de mezcla de expertos con 30 bloques (25 de atención de ventana deslizante y 5 de atención completa) y 128 expertos enrutados por bloque. El artefacto conserva los bloques Q4_0 del checkpoint oficial `gemma-4-26B_q4_0-it.gguf`: las matrices Q, K y V de cada bloque y las filas gate y up del MLP denso comparten un mismo "parent" conductual de bloque, y los expertos se almacenan con esquema expert-major (gate y up con 2 × 704 filas, down con 2.816 filas). La token table y la cabeza atada se almacenan en Q6_K, mientras que las normas, el router, la escala del router, las escalas de expertos y los escalares de capa permanecen en FP32.

El entrenamiento subyacente es el QAT (quantization-aware training) publicado por Google, cuyo formato objetivo es precisamente Q4_0. El asistente MTP proviene de `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant` en cuantización Q4_0: se compone de cuatro bloques de anchura 1024 que leen la propia caché KV del modelo y utilizan su token table Q4_0 como cabeza. La torre de visión es el `gemma-4-26B-it-mmproj.gguf` del release (clip de llama.cpp, proyector `gemma4v`) con 27 bloques de anchura 1152, matrices BF16, normas FP32 y proyección de parches y tabla de posiciones en BF16. La versión del 27 de noviembre de 2026 incorpora la remediación de tokens problemáticos de Google en el tokenizer, sin cambiar los pesos.

## Capacidades
- Generación de texto y razonamiento en modo thinking (razonamiento separado en su propio canal cuando se activa en la petición).
- Entrada multimodal: imágenes y vídeo junto a texto en la misma petición.
- Generación de código y matemáticas.
- Tool calling / function calling: las llamadas en el marcado propietario de Gemma se devuelven como tool calls con formato OpenAI.
- Soporte de agentes y razonamiento multi-paso.
- Structured output (salida estructurada).
- Prompt-prefix reuse, incluyendo prefijos con imágenes, para 1 a 64 peticiones concurrentes.
- Idiomas: no disponibles en la información proporcionada.
- Decodificación especulativa mediante asistente MTP (`--spec mtp`).
- Codificación de imagen y vídeo mediante torre de visión (`--vision`).

## Casos de uso
- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes de producto o capturas aportadas por el usuario, manteniendo coherencia y reutilizando el prefijo del prompt para reducir latencia entre peticiones.
- Generación de código en producción asistida por especulación: con MTP alcanza 723 tok/s en RTX PRO 6000 y 478 tok/s en RTX 4090, lo que lo hace viable para autocompletado de código en IDE o pipelines de CI/CD.
- Automatización de agentes con tool calling: el modelo expone sus llamadas en el marcado de Gemma convertidas a tool calls OpenAI, permitiendo integrarlo en frameworks de agentes y flujos multi-paso.
- Análisis de imagen técnica (capturas, diagramas,URES) para documentación: la torre de visión permite describir y anotar imágenes en el mismo contexto que el texto.
- Procesamiento de vídeo para resumen y anotación: la torre de visión codifica vídeo junto con texto, útil paraservicios de resumen de clips o extracción de eventos.
- Inferencia on-premise en GPU de consumo: cabe en RTX 3090 con 351 tok/s y en RTX 4090 con 478 tok/s, lo que permite desplegar un MoE multimodal de 26B sin infraestructura de centro de datos.
- Structured output para extracción de datos: la salida estructurada permite generar JSON u otros esquemas para pipelines de ETL o formularios en aplicaciones internas.
- Concurrencia moderada en servidor: soporte de 1 a 64 peticiones concurrentes con reuso de prefijo lo hace adecuado para servicios de chat interno con carga media.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son velocidades de decodificación con drafts MTP publicadas en la model card:

| Hardware | Velocidad de decodificación (tok/s) | Notas |
|---|---|---|
| RTX PRO 6000 | 723 | Con drafts MTP |
| RTX 5090 | 692 | Con drafts MTP |
| RTX 4090 | 478 | Con drafts MTP |
| RTX 5080 | 439 | Con drafts MTP y expertos en RAM |
| RTX 3090 | 351 | Con drafts MTP |
| A100 / L40S | no disponible | Filas sin drafts en tabla externa |

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 15,8 GB en disco; en RTX 3090 (24 GB) el modelo entra con MTP activado y alcanza 351 tok/s, lo que sitúa el requisito práctico en el entorno de los 24 GB de VRAM con cuantización Q4_0.
- GPU recomendadas: RTX PRO 6000 (723 tok/s), RTX 5090 (692 tok/s), RTX 4090 (478 tok/s), RTX 5080 con expertos en RAM (439 tok/s), RTX 3090 (351 tok/s). A100 y L40S aparecen en una tabla externa sin drafts.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 5080 y RTX 5090 entre otras.
- Opciones de despliegue: motor NInfer-all (fork `iamwavecut/ninfer-all`, rama `master`), imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta). El NInfer upstream no soporta el archivo; llama.cpp estándar tampoco.
- Latencia y throughput: throughput de decodificación entre 351 y 723 tok/s según GPU con drafts MTP; latencias individuales no disponibles.
- Compatibilidad: la torre de visión requiere contribuciones posteriores al commit `877fe16e` de ninfer-all.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-all | 26B / 4B | no disponible | Q4_0 / Q6_K / FP32, GGUF NInfer v3 | Apache 2.0 | HF, requiere NInfer-all |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf | 26B / 4B | no disponible | Q4_0, GGUF | licencia Gemma 4 | HF oficial |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant | asistente MTP | no aplica | Q4_0 objetivo | licencia Gemma 4 | HF oficial |
| unsloth/gemma-4-26B-A4B-it-qat-GGUF | 26B / 4B | no disponible | GGUF QAT | licencia Gemma 4 | HF |

La diferencia principal de este artefacto frente a los GGUF oficiales y de Unsloth es que empaqueta en un solo archivo el modelo, el asistente MTP y la torre de visión, y que la decodificación especulativa y el soporte multimodial dependen del motor NInfer-all y no de llama.cpp o vLLM.

## Limitaciones y advertencias
- El artefacto solo funciona en NInfer-all (fork de WaveCut); NInfer upstream y llama.cpp rechazan este archivo, por lo que no es portable a otros motores de inferencia sin conversión.
- El layout GGUF (`gguf_*`) y la familia Gemma 4 en NInfer-all solo existen desde commits recientes; versiones anteriores del motor fallarán.
- La licencia del repositorio figura como Apache 2.0, pero el modelo base Gemma 4 de Google remite a la licencia propia de Gemma 4; es necesario revisar las condiciones de uso comercial de esa licencia.
- No se publican idiomas soportados ni longitud de contexto en la información disponible; las estimaciones de contexto vendrían de la model card oficial de Gemma 4.
- No hay resultados de benchmarks publicados para este artefacto, por lo que no es posible comparar su calidad con los checkpoints oficiales.
- El modelo conserva la cuantización QAT Q4_0 y no recuantiza; el rendimiento en tareas sensibles a precisión puede verse afectado por la cuantización de las matrices.
- La torre de visión y el asistente MTP son partes integradas que deben activarse explícitamente (`--vision`, `--spec mtp`); sin ellas el modelo se comporta como solo texto y sin especulación.
- La versión del 27 de noviembre de 2026 cambia el tokenizer (remediación de glitch tokens): 25 de 30 cadenas problemáticas se repiten correctamente frente a 17 en la versión anterior; los pesos no cambian.
- El modelo puede alucinar, como cualquier LLM, y la salida estructurada y tool calls requieren validación en producción.
- El mantenedor indica que el proyecto depende de patrocinio para el alquiler de GPUs; la infraestructura de pruebas y las actualizaciones futuras no están garantizadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-all
- Modelo base GGUF oficial: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Asistente MTP oficial: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant
- GGUF de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de la torre de visión: https://github.com/iamwavecut/ninfer-all/commit/877fe16eff19734d19e86083d2e227048608af8c
- NInfer upstream: https://github.com/Neroued/ninfer
- Tabla de rendimiento GGUF (A100 y L40S): https://iamwavecut.github.io/ninfer-all/docs/performance/gguf-cards-2026-11.html
- Contacto del mantenedor: https://selit.ski/#contact
