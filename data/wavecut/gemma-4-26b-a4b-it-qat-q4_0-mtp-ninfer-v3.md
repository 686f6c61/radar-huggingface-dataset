# WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-v3

## Resumen

WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-v3 es un artefacto de inferencia preparado por el usuario WaveCut (rama `master` de `iamwavecut/ninfer-all`) para ejecutar el modelo Gemma 4 26B-A4B de Google procedente de un entrenamiento con cuantización consciente (QAT) en formato Q4_0, junto con su asistente de predicción multi-token (MTP) y su torre de visión. El modelo es un transformer híbrido con arquitectura MoE: 30 bloques (25 de atención con ventana deslizante y 5 de atención completa) y 128 expertos enrutados por bloque, con 26 000 millones de parámetros totales y aproximadamente 4 000 millones activos por token.

El problema que resuelve este artefacto concreto es ejecutar el modelo multimodal (texto, imagen y vídeo) con decodificación especulativa y soporte de visión sobre GPUs de consumo y profesionales sin recuantizar las matrices originales: cada bloque ggml se conserva byte a byte respecto a la release de Google, y el motor `ninfer-all` los multiplica en su sitio. Es relevante ahora porque permite correr el modelo completo (texto + visión + asistente MTP) en tarjetas como la RTX 3090 a 216,6 tok/s en decodificación sin borradores, o en RTX 4090 a 264,0 tok/s, con soporte para 1 a 64 peticiones concurrentes y reutilización de prefijos de prompt.

Hay que tener en cuenta que el archivo solo funciona con NInfer-all (un fork de NInfer), no con NInfer upstream, y que este soporte para la familia Gemma 4 y los formatos `gguf_*` existe únicamente en esa línea del fork.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención por ventana deslizante y completa; 30 bloques (25 de ventana deslizante, 5 de atención completa) |
| Parámetros totales | 26B (26 000 millones) |
| Parámetros activos | A4B: aproximadamente 4 000 millones por token; 128 expertos enrutados por bloque |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_0 (bloques de pesos, expertos y asistente); Q6_K (tabla de tokens y capa de salida con pesos atados); FP32 (normas, router, escalas de router y expertos, escalares de capa); BF16/FP32 (torre de visión: matrices BF16, normas FP32) |
| Idiomas soportados | No disponible en la model card (etiqueta de idiomas del repo: no disponibles) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF, empaquetado en un artefacto v3 específico de `ninfer` (componentes: matriz principal, `mtp` y `vision`) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) compuesto por 30 bloques: 25 emplean atención con ventana deslizante y 5 atención completa. Cada bloque contiene 128 expertos enrutados cuantizados en Q4_0 con disposición expert-major (concatenación `[gate; up]` de 2×704 filas y `down` de 2 816 filas). Las proyecciones Q, K y V de un bloque, así como las filas `gate` y `up` del MLP denso, comparten un mismo padre de cuantización. La tabla de tokens y la cabeza atada están en Q6_K, mientras que las normas, el router, las escalas del router y de los expertos y los escalares de capa se mantienen en FP32.

Sobre esta base el artefacto integra dos componentes adicionales. Por un lado, un asistente MTP (multi-token prediction) procedente del asistente QAT sin cuantizar de Google, almacenado en Q4_0 (el formato objetivo de su entrenamiento) y compuesto por cuatro bloques de ancho 1024 que leen la caché KV del propio modelo y usan su tabla de tokens Q4_0 como cabeza; se activa con la bandera `--spec mtp` para decodificación especulativa. Por otro, la torre de visión de la release (`gemma-4-26B-it-mmproj.gguf`, projector `gemma4v`), con 27 bloques de ancho 1152, matrices BF16, normas FP32, proyección de parches y tabla de posiciones en BF16 y vectores de estandarización junto a la proyección; se activa con `--vision` y soporta imágenes y vídeo. Ninguna matriz se recuantiza: los bloques ggml del release de Google se conservan byte a byte.

El modelo subyacente proviene de un entrenamiento con cuantización consciente (QAT), lo que reduce la pérdida de precisión frente a la cuantización posterior. La model card no detalla el conjunto de datos de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO. Sí se documenta una corrección del tokenizador aplicada el 2026-11-27 que incorpora la remediación de *glitch tokens* de Google: los pesos son idénticos byte a byte y, al pedirle repetir 30 cadenas afectadas (greedy, razonamiento desactivado), esta versión reproduce 25 frente a 17 de la anterior.

## Capacidades

- Generación de texto e interacción conversacional multimodal (pipeline `image-text-to-text`).
- Procesamiento de imágenes y vídeo mediante la torre de visión (`--vision`), con soporte para reutilización de prefijos de prompt que incluye las propias imágenes.
- Decodificación especulativa con el asistente MTP (`--spec mtp`) para acelerar la generación.
- Modo de razonamiento en un canal propio cuando la petición activa el pensamiento del modelo.
- Llamadas a herramientas (*tool calls*) en el marcado propio de Gemma, devueltas como *tool calls* del formato OpenAI.
- Salida estructurada.
- Concurrencia de 1 a 64 peticiones simultáneas con reutilización de prefijos.
- Repetición fiel de cadenas de tokens problemáticos gracias a la corrección del tokenizador (25 de 30 cadenas exactas en modo greedy).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno y puede atender hasta 64 peticiones concurrentes, reutilizando el prefijo del prompt (incluidas imágenes adjuntas) para reducir el coste de prefill en hilos largos. El modo de razonamiento por canal permite activar o desactivar el pensamiento según la complejidad de la consulta.
- Asistente multimodal de soporte técnico: con `--vision` puede recibir capturas de pantalla, fotos de productos o fotogramas de vídeo y responder sobre ellos, integrándose en un chat de soporte con salida estructurada.
- Generación de código con llamadas a funciones: las *tool calls* en el marcado de Gemma se devuelven como *tool calls* OpenAI, por lo que el modelo puede integrarse en pipelines de agentes o CI/CD que invoquen herramientas externas (ejecutores de tests, compiladores, APIs de repositorios).
- Despliegue en estación de trabajo con GPU de consumo: con 216,6 tok/s en RTX 3090 y 264,0 tok/s en RTX 4090 (decodificación sin borradores), es viable como asistente local interactivo para desarrolladores, con la decodificación especulativa MTP empujando aún más el throughput.
- Servidor de inferencia para visión por vídeo en el borde: la arquitectura MoE A4B mantiene activos unos 4 000 millones de parámetros por token pese a los 26 000 millones totales, lo que permite servir contenido multimodal con latencias razonables en servidores con L40S (218,2 tok/s) o A100 40 GB (221,7 tok/s).
- Extracción estructurada de información de documentos con imágenes: combinando visión y salida estructurada se pueden procesar facturas, formularios o etiquetas y devolver JSON validado.
- Investigación sobre cuantización QAT y decodificación especulativa: el artefacto conserva los bloques originales byte a byte y separa claramente matriz, asistente MTP y torre de visión, lo que lo hace útil para medir el impacto de la decodificación especulativa y del QAT en distintas GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

Sí hay mediciones de rendimiento de decodificación (tok/s, sin borradores) publicadas por el autor en ocho tarjetas:

| GPU | Decodificación sin borradores (tok/s) |
|---|---|
| RTX 5090 | 398,8 |
| RTX PRO 6000 Server Edition | 344,5 |
| RTX 4090 | 264,0 |
| A100 80 GB | 232,2 |
| A100 40 GB | 221,7 |
| L40S | 218,2 |
| RTX 3090 | 216,6 |
| RTX 5060 Ti (expertos en host) | 181,2 |

## Requisitos de hardware

- El repositorio ocupa 15,8 GB, lo que da una cota aproximada del espacio de pesos necesarios para el conjunto principal, pero la VRAM real a reservar en inferencia (caché KV, búferes, asistente y torre de visión) no está cuantificada en la información disponible.
- GPUs recomendadas: el autor proporciona cifras para RTX 5090, RTX PRO 6000 Server Edition, RTX 4090, A100 80 GB, A100 40 GB, L40S, RTX 3090 y RTX 5060 Ti.
- Cabe en GPU de consumo: sí, en RTX 5090, RTX 4090 y RTX 3090; en RTX 5060 Ti funciona con expertos en memoria host (181,2 tok/s).
- Opciones de despliegue: únicamente NInfer-all (fork de `iamwavecut/ninfer-all`, rama `master`), con imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (`cuda12.9` para Pascal y Volta). NInfer upstream rechaza este archivo. No hay soporte mencionado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 181,2 a 398,8 tok/s según GPU, sin borradores; no se aportan mediciones de prefill ni cifras con decodificación especulativa activada. Soporta 1 a 64 peticiones concurrentes con reutilización de prefijos.
- Requisito de versión: el soporte para Gemma 4 y los formatos `gguf_*` solo existe desde el commit `877fe16e` de `iamwavecut/ninfer-all` (para la torre de visión).

## Comparativa con modelos similares

La información se centra en el modelo base y sus alternativas inmediatas de cuantización del mismo Gemma 4 26B-A4B it:

| Modelo / artefacto | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (NInfer v3, Q4_0 + MTP + visión) | 26B totales, ~4B activos | No disponible | 216,6 tok/s en RTX 3090; 264,0 en RTX 4090 (sin borradores) | Apache 2.0 (enlace a licencia Gemma 4) | Solo con NInfer-all |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf | 26B totales, ~4B activos | No disponible | No disponible | Apache 2.0 (licencia Gemma 4) | GGUF estándar; motor no especificado en la información disponible |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant | Asistente MTP (cuatro bloques de ancho 1024) | No disponible | No disponible | Apache 2.0 (licencia Gemma 4) | Componente asistente, no autónomo |
| unsloth/gemma-4-26B-A4B-it-qat-GGUF (MTP) | 26B totales, ~4B activos | No disponible | No disponible | Apache 2.0 (licencia Gemma 4) | Archivo MTP en GGUF estándar |

No hay datos de benchmarks de calidad ni de contexto para comparar el rendimiento intrínseco de estas variantes en la información disponible.

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: el archivo no funciona con NInfer upstream ni, según la model card, con otros motores; el soporte de Gemma 4 y `gguf_*` solo existe en la rama `master` de `iamwavecut/ninfer-all`, y la torre de visión requiere el commit `877fe16e` o posterior.
- Licencia: aunque el repo declara Apache 2.0, el enlace apunta a la licencia de Gemma 4 de Google, que establece términos propios; conviene revisar esa licencia antes de uso comercial.
- Riesgo de alucinación: no hay informes de benchmarks de calidad ni evaluaciones de robustez en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles en la model card; no se puede garantizar el comportamiento multilingüe sin verificación propia.
- Longitud de contexto: no disponible; diseños con ventana deslizante pueden degradar el comportamiento en dependencias de muy largo alcance, aunque no se han publicado mediciones en esta ficha.
- Repetición de cadenas especiales: pese a la corrección del tokenizador, el propio autor mide 25 de 30 cadenas reproducidas exactamente en modo greedy con razonamiento desactivado, lo que indica que un 17 % de estos casos sigue fallando.
- Modelo multimodal: las capacidades de vídeo e imagen dependen de activar `--vision`, y no se documentan restricciones de resolución o duración de vídeo.
- Mantenimiento y coste: la infraestructura de pruebas del autor depende de donaciones de GPU (varios cientos de dólares al mes), lo que puede afectar a la continuidad del soporte del fork.
- Cuantización Q4_0: aunque el modelo es QAT, la ventana de cuantización a 4 bits implica pérdida de precisión respecto a pesos completos; no se publica una comparativa de degradación.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-v3
- Modelo base Q4_0 GGUF: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Asistente QAT sin cuantizar: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant
- GGUF MTP de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit con soporte de torre de visión: https://github.com/iamwavecut/ninfer-all/commit/877fe16eff19734d19e86083d2e227048608af8c
- Tabla de rendimiento por GPU: https://iamwavecut.github.io/ninfer-all/docs/performance/gguf-cards-2026-11.html
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
