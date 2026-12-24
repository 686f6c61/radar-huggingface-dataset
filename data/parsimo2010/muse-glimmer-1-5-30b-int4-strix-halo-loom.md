# parsimo2010/Muse-Glimmer-1.5-30B-INT4-Strix-Halo-loom

## Resumen

Muse Glimmer 1.5 30B INT4 Strix Halo loom es un paquete de despliegue (recipe) para ejecutar el modelo multimodal de razonamiento Muse Glimmer 1.5 30B de Meta en equipos con GPU integrada AMD Strix Halo (arquitectura gfx1151), bajo Windows 11, mediante el runtime Loom y un servidor local compatible con la API de OpenAI. Lo publica el usuario `parsimo2010` y se apoya en los pesos oficiales INT4 QAT de Meta, sin cuantización adicional ni escalado de RoPE.

El paquete integra visión (proyector Glimmer 1.5), cuatro niveles de razonamiento, uso de herramientas y decodificación especulativa con drafter DFlash-2 (profundidad de borrador 7). Incluye una presa (`preset`) de 128K de contexto y otra de 1M (`full`), esta última con una ventana nativa de 1.048.576 tokens que el autor validó recuperando información en una prueba de siete turnos hasta 1.047.788 tokens.

La relevancia es práctica: permite ejecutar un modelo de 30B con contexto extremo y visión en un único equipo consumer con memoria unificada, sin servidor de imágenes aparte ni conversión manual, con un rendimiento medido de 49,3 tokens/s en decodificación mixta y 650 tokens/s de lectura de documentos de 8K. La licencia declarada en el repositorio es MIT y el modelo base es `meta-models/Muse-Glimmer-1.5-30B-GGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + visión) con atención local en capas seleccionadas; el tipo exacto de capas globales no está detallado; incluye drafter DFlash-2 para decodificación especulativa |
| Parametros totales | 30B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens en el preset `full`; 128K en el preset `full-128k` (limite nativo ampliado respecto a los 262.144 del port original) |
| Tipos de cuantizacion | INT4 QAT oficial de Meta (checkpoint único; no se añade cuantización adicional) |
| Idiomas soportados | no disponible |
| Licencia | MIT (según el repositorio y la model card) |
| Formato de pesos | GGUF (pesos INT4 QAT) + asset lock con SHA-256 de revisiones exactas |

## Arquitectura y entrenamiento

Se trata de un transformer multimodal con capas de atención local que mantienen una caché rodante en FP16; según la model card, eso reduce el almacenamiento estimado de KV del objetivo para un millón de tokens de 52 GiB a unos 13,15 GiB, antes del drafter y de otras asignaciones. El modelo combina un proyector de visión que procesa 4.096 tokens por imagen, permite múltiples imágenes por petición y expone cuatro niveles de razonamiento configurables.

La decodificación especulativa usa un drafter DFlash-2 con profundidad de borrador 7 (el port de referencia usaba 3); el autor añadió kernels GPU para acelerar el preprocesamiento del prompt y la verificación de borradores contra historiales largos. Todos los presets emplean un batch de prefill de 1.024 tokens. No se proporcionan detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base: no disponibles. El paquete no modifica los pesos oficiales INT4 QAT de Meta ni aplica RoPE scaling; las revisiones y digests SHA-256 están fijados en `model.json.lock`.

## Capacidades

- Generación de texto en prosa, matemáticas, Python y JSON (evaluados en el benchmark mixto del autor).
- Razonamiento explícito con cuatro niveles de profundidad (control de razonamiento).
- Visión: comparación de capturas de pantalla, búsqueda de detalles en documentos con imágenes y preguntas sobre imágenes, con 4.096 tokens por imagen y soporte multimagen.
- Uso de herramientas (`tool calling`) para integrarse en aplicaciones.
- Recuperación de información en contextos muy largos (probado hasta 1.047.788 tokens con siete turnos y drafting activo).
- Servidor local compatible con la API de OpenAI en `http://127.0.0.1:18085/v1` con el ID `meta-models/Muse-Glimmer-1.5-30B`.
- Ejecución íntegramente local de prompts e imágenes (la model card indica que los datos pueden quedarse en la máquina).
- Decodificación especulativa integrada (DFlash-2) activable o desactivable.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia sobre documentación técnica extensa: cargar informes de decenas o cientos de miles de tokens usando el preset `full` (1.048.576 tokens) y formular preguntas con recuperación verificada en ventanas largas; el modelo demostró recuperación de texto en siete turnos hasta 1.047.788 tokens.
- Análisis de capturas de pantalla y soporte de escritorio: el proyector de visión permite comparar imágenes (por ejemplo, antes y después de un cambio de interfaz) directamente en local, sin enviar datos a servicios externos.
- Desarrollo de código y generación de JSON: el rendimiento medido en Python (66,85 tokens/s en `full-128k`) y la salida JSON estructurada lo hacen apto para pipelines de transformación de datos, siempre que se valide el esquema de salida.
- Integración como API compatible con OpenAI: desplegar el servidor local y sustituir la URL base en aplicaciones existentes que ya usan el cliente de OpenAI, con uso de herramientas para consultar APIs internas.
- Procesamiento de documentación con imágenes en entornos regulados: lectura de informes con gráficos o diagramas en una máquina local con Ryzen AI Max+ 395, evitando el envío de información sensible a terceros.
- Evaluación y desarrollo de prototipos multimodales sin GPU dedicada: usar el paquete como banco de pruebas con herramientas de razonamiento configurable (cuatro niveles) para medir calidad frente a latencia antes de decidir un despliegue mayor.
- Recuperación de información en repositorios o bases documentales: con 620-650 tokens/s de prefill para ventanas de 2K-8K, es viable alimentar documentos completos y hacer preguntas encadenadas en aplicaciones de búsqueda asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son mediciones de rendimiento de inferencia en Windows nativo sobre un Ryzen AI Max+ 395 (modo rendimiento, mismo checkpoint oficial INT4 de Meta):

| Configuración | Profundidad de borrador | Decodificación mixta (t/s) | Prosa (t/s) | Python (t/s) | Entrada 2K (t/s) | Entrada 8K (t/s) |
|---|---:|---:|---:|---:|---:|---:|
| Este recipe, full-128k | 7 | 49,34 | 32,61 | 66,85 | 620,3 | 650,0 |
| Este recipe, draft | 7 | 49,39 | 32,64 | 67,03 | 595,5 | 620,7 |
| Este recipe, full (1M) | 7 | 49,30 | 32,51 | 66,92 | 618,0 | 644,2 |
| rubixhacker, chat estándar | 3 | 38,74 | 30,94 | 43,00 | 597,6 | 621,5 |
| rubixhacker, solo override de profundidad | 7 | 46,10 | 30,51 | 62,37 | 571,4 | 598,2 |
| llama.cpp ROCm | 7 | 37,75 | 24,91 | 51,44 | 431,2 | 435,3 |
| llama.cpp Vulkan | 7 | 27,14 | 17,95 | 36,00 | 270,0 | 271,6 |
| Este recipe, texto (sin drafting) | 0 | 14,86 | 14,99 | 14,97 | 586,7 | 620,0 |
| llama.cpp ROCm | 0 | 13,78 | 13,83 | 13,79 | 441,7 | 444,5 |
| llama.cpp Vulkan | 0 | 14,24 | 14,25 | 14,24 | 286,9 | 293,7 |

Resumen comparativo del autor: frente al port original de Windows, `full-128k` genera un 27% más de tokens por segundo en el mix mixto (+5% en prosa, +55% en Python); frente a llama.cpp b13549 con ROCm, es un 31% más rápido en el mix corto y un 49% más rápido en entrada de 8K, aunque ROCm generó la continuación tras el documento de 8K algo más rápido (29,64 frente a 28,24 t/s). Nota de la model card: las columnas de Linux (Rubix, Bazzite) no son directamente comparables por diferencias de driver, potencia, refrigeración y revisión del benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 20 GB para los pesos, más espacio para cachés; el KV estimado del objetivo para un millón de tokens es de aproximadamente 13,15 GiB en FP16 (caché rodante en capas de atención local), antes del drafter y otras asignaciones.
- Hardware validado: Ryzen AI Max+ 395 (AMD Strix Halo, gfx1151, Windows 11 nativo), con el dispositivo especificado como `amdgpu://`.
- GPU recomendadas: Strix Halo (Ryzen AI Max+ 395) es el objetivo principal del paquete; no hay datos publicados de rendimiento en A100, H100 ni RTX 4090. No disponible para otras GPU.
- ¿Cabe en GPU consumer? Sí en memoria unificada de un equipo Strix Halo con al menos ~20 GB disponibles para pesos; no hay datos sobre adaptadores discretos con menos de 24 GB.
- Opciones de despliegue: Loom (`hrx-loom[hf]==0.3.0` con pipx, `loom-fetch` y `loom-serve`), con alternativas comparadas por el autor en llama.cpp (ROCm y Vulkan, build b13549). No hay instrucciones para vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: decodificación mixta de 49,3 t/s; prosa 32,6 t/s; Python 66,9 t/s; preprocesamiento de 2K a 620,3 t/s y de 8K a 650,0 t/s; sin drafting, la decodificación cae a ~14,9 t/s.
- Sistema operativo: Windows 11 nativo (la model card describe tres comandos en PowerShell); hay datos de otras portas en Linux pero no de este paquete.

## Comparativa con modelos similares

| Modelo / paquete | Parámetros | Contexto | Rendimiento (mix mixto, Ryzen AI Max+ 395) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (parsimo2010, Loom) | 30B | 1.048.576 (full) / 128K | 49,34 t/s | MIT | Windows 11 + Loom |
| rubixhacker/muse-glimmer-1.5-30b-loom | 30B | 262.144 | 38,74 t/s (borrador 3) / 46,10 (borrador 7) | no disponible | Loom (Linux validado en Bazzite) |
| AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom | 30B | no disponible | no disponible | no disponible | Loom |
| llama.cpp (ROCm, b13549) con el mismo checkpoint | 30B | no disponible | 37,75 t/s (borrador 7) | MIT (licencia del software) | multiplataforma |

Otras alternativas de la misma categoría (otros modelos de 30B) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Datos de calidad del modelo ausentes en la información disponible: faltan benchmarks académicos (MMLU, HumanEval, GSM8K) y resultados de evaluación de visión; la evidencia de rendimiento es solo de inferencia.
- Riesgo de alucinación: no se documentan tasas de alucinación ni evaluaciones de fidelidad; cualquier uso en producción con documentos sensibles requiere verificación humana o sistemas de citación.
- Idiomas: no se especifican los idiomas soportados; no se garantiza un rendimiento adecuado fuera de los idiomas no documentados.
- Requisitos y plataforma: las instrucciones y mediciones son específicas de Windows 11 con AMD Strix Halo (gfx1151); no hay garantía de funcionamiento en otras GPU u otros sistemas.
- Espacio en disco: se deben reservar unos 20 GB para los pesos más espacio para cachés.
- Contexto extremo: las mediciones de 1M tokens se basan en una prueba de recuperación de siete turnos; no hay evaluación exhaustiva de calidad a esa longitud ni de estabilidad en sesiones largas.
- Licencia: el repositorio declara MIT, compatible con uso comercial, pero las licencias del modelo base y de la imagen/proyector de Meta no se detallan en la información disponible; verificar antes de distribuir o comercializar.
- Reproducibilidad: los resultados dependen de la revisión exacta fijada en `model.json.lock`; cambiar a versiones distintas de `hrx-loom` o de los pesos puede alterar el rendimiento y los resultados.
- Repositorio con 0,0 GB y 0 likes: el paquete no contiene los pesos en el propio repositorio, sino que los descarga con `loom-fetch`; es necesario disponer de red y de las revisiones fijadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/parsimo2010/Muse-Glimmer-1.5-30B-INT4-Strix-Halo-loom
- Modelo base GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Página del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos INT4 QAT oficiales (revisión fijada): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Port de referencia (rubixhacker): https://huggingface.co/rubixhacker/muse-glimmer-1.5-30b-loom
- Port con visión y controles de razonamiento (AdamAlgaert): https://huggingface.co/AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom
- Runtime Loom: https://github.com/ROCm/hrx-system
- pipx: https://pipx.pypa.io/stable/installation/
- llama.cpp b13549: https://github.com/ggml-org/llama.cpp/releases/tag/b13549
- Versión anterior del paquete: https://huggingface.co/parsimo2010/Muse-Glimmer-1.5-30B-INT4-Strix-Halo-loom/tree/424de2a562d5716629323171d405cf1b61e52557
- Tabla publicada por rubixhacker: https://huggingface.co/rubixhacker/muse-glimmer-1.5-30b-loom/blob/e450c60253d55757d4491634718041879caf4670/README.md
