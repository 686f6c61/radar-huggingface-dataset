# WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3

## Resumen

Gemma 4 31B it QAT Q4_0 con asistente MTP y visión es un artefacto del motor de inferencia NInfer (versión 3) que empaqueta el modelo denso Gemma 4 31B de Google, entrenado con cuantización consciente (QAT), junto a su asistente de predicción multi-token (MTP) y su torre de visión. Lo publica el usuario WaveCut bajo licencia Apache 2.0 y está pensado para ejecutarse íntegramente en una única GPU, con soporte de texto, imagen y vídeo en el mismo proceso.

El modelo base es `google/gemma-4-31B-it-qat-q4_0-gguf`, un transformer denso de 31B parámetros con 60 bloques de anchura 5376 (50 de atención con ventana deslizante y 10 de atención completa) y MLP GeGLU densa de anchura 21.504. No emplea expertos enrutados (MoE), por lo que el motor rechaza opciones como `--expert-residency` o `--tensor-parallel`. El artefacto conserva los bloques Q4_0 del release byte a byte, sin recuantizar, y añade el asistente MTP para decodificación especulativa y la torre de visión para entrada multimodal.

Su relevancia práctica es que permite servir un modelo multimodal de 31B en formato cuantizado Q4_0, con decodificación especulativa y reutilización de prefijos de prompt (incluidas imágenes), sobre una RTX 3090, con soporte de tool calling en el marcado de Gemma traducido a llamadas de herramienta estilo OpenAI y un canal de razonamiento separado. El fichero único `.ninfer` ocupa 19.083.583.232 bytes (17,77 GiB) y solo es compatible con la línea `ninfer-all` del motor, no con builds estándar de NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión), 60 bloques de anchura 5376 (50 sliding-window, 10 full-attention), MLP GeGLU densa de 21.504; asistente MTP de 4 bloques de anchura 1024; torre de visión de 27 bloques de anchura 1152 |
| Parametros totales | 31B (modelo principal); asistente MTP y torre de visión adicionales, recuento exacto no disponible |
| Parametros activos | No aplica (modelo denso, sin expertos enrutados) |
| Longitud de contexto | 56K tokens citados en el ejemplo de ejecución; límite máximo oficial no disponible |
| Tipos de cuantizacion | Q4_0 (matrices principales y asistente), Q6_K (tabla de tokens y cabeza atada), BF16 (matrices de la torre de visión), FP32 (normas y escalares de capa) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | `.ninfer` (artefacto propietario del motor NInfer v3); derivado de GGUF Q4_0 |
| Tamano del artefacto | 19.083.583.232 bytes (17,77 GiB) |
| SHA-256 | `29586cf510538ac9ad5df3a6fe5159c34d34b0ac523157dbdfb0c8ce1305d101` |
| Libreria | ninfer |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo principal es un transformer denso de 31B parámetros con 60 bloques de anchura 5376. La atención alterna 50 bloques con ventana deslizante y 10 bloques de atención completa, un patrón habitual para reducir coste de atención en contextos largos manteniendo capacidad de recuperación global. La MLP es GeGLU densa de anchura 21.504. El modelo base fue entrenado por Google con cuantización consciente (QAT) apuntando a Q4_0, de modo que los pesos cuantizados conservan la calidad del entrenamiento original sin necesidad de recuantización posterior.

El artefacto añade dos componentes. El asistente MTP (multi-token prediction) consta de cuatro bloques de anchura 1024 que leen la caché KV del propio modelo y estados de anchura 5376, con tabla de tokens Q4_0 como cabeza; se usa para decodificación especulativa (`--spec mtp`), con dos borradores por ronda en el ejemplo de ejecución. La torre de visión es el `gemma-4-31B-it-mmproj.gguf` del release (proyector `gemma4v` en formato clip de llama.cpp): 27 bloques de anchura 1152 con matrices BF16, normas FP32, proyección de parches y tabla de posiciones en BF16, y proyección a la anchura del modelo de texto. El tokenizador, la plantilla de chat, la configuración de generación y el procesador de imagen y vídeo provienen de `google/gemma-4-31B-it` en la revisión `842da379`, con la remediación de tokens glitch que Google aplicó a los tokenizadores de Gemma 4 E2B, E4B y 12B (298 merges podados de 260 tokens con embeddings colapsados, y `𡉺` renombrado a `<glitch_pruned_249788>`).

## Capacidades

- Generación de texto y razonamiento, con canal de razonamiento separado cuando la petición activa el modo thinking.
- Entrada multimodal de imagen y vídeo junto a texto, mediante la torre de visión integrada (`--vision`).
- Tool calling / function calling: las llamadas en el marcado de Gemma se devuelven como llamadas de herramienta estilo OpenAI.
- Salida estructurada (structured output).
- Decodificación especulativa con asistente MTP (`--spec mtp`), con dos borradores por ronda en el ejemplo publicado.
- Concurrencia de una a ocho peticiones con reutilización de prefijo de prompt, incluidas imágenes.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia multimodal en atención al cliente: el modelo procesa capturas de pantalla o fotos de producto junto al texto del usuario, con reutilización de prefijo de prompt para conversaciones multi-turno y contexto de hasta 56K tokens.
- Análisis de documentos e imágenes técnicas: extracción de información de diagramas, tablas o vídeos cortos usando la torre de visión, con salida estructurada para integrar en pipelines de datos.
- Agentes con herramientas en producción: el tool calling en formato OpenAI permite conectar el modelo a APIs externas y orquestadores de agentes sin capa de traducción adicional.
- Generación y revisión de código asistida: el canal de razonamiento separado y la ventana de contexto larga permiten trabajar sobre repositorios o fragmentos extensos con trazas de razonamiento auditables.
- Despliegue en una sola GPU de gama alta de consumo: con 17,77 GiB de artefacto y decodificación especulativa, es viable servir un modelo de 31B multimodal en una RTX 3090 para entornos de desarrollo, demos o prototipado interno.
- Procesamiento de vídeo para moderación o catalogación: la entrada de vídeo junto a texto permite describir, clasificar o resumir clips dentro de un flujo por lotes con concurrencia de hasta ocho peticiones.
- Evaluación de modelos en investigación: al conservar los bloques Q4_0 byte a byte del release de Google, sirve como referencia reproducible para comparar calidad de cuantización y efecto de la decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una medición cualitativa de la remediación del tokenizador: ante 30 cadenas con tokens glitch, esta revisión repite 24 exactamente frente a 16 de la revisión anterior (`d032b2d8`), con pesos idénticos byte a byte.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 17,77 GiB, por lo que se necesita una GPU con al menos 24 GB para cargar el modelo completo con margen para caché KV y contexto.
- GPU recomendadas: RTX 3090 (medido por el autor); el resto de builds compilan el modelo pero no han sido medidos. El motor requiere drivers de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit para la imagen Docker; la etiqueta `cuda12.9` sirve arquitecturas Volta.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB); en GPUs de 16 GB o menos no cabe el modelo completo.
- Opciones de despliegue: exclusivamente el motor NInfer, rama `master` de `iamwavecut/ninfer-all`, con imagen Docker y configuración de lanzamiento `configs/gemma4-31b.ini`. Los builds estándar de NInfer rechazan el fichero; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documenta la ejecución con dos borradores MTP por ronda y una a ocho peticiones concurrentes.
- Restricciones del motor: al ser un modelo denso, `--expert-residency host|disk` y `--tensor-parallel` son rechazados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Gemma 4 31B it QAT Q4_0 MTP NInfer v3 (este) | 31B denso | 56K citado | Apache 2.0 | `.ninfer` / NInfer-all | Multimodal, MTP, solo NInfer-all |
| google/gemma-4-31B-it-qat-q4_0-gguf | 31B denso | No disponible | Apache 2.0 | GGUF | Modelo base oficial de Google, sin asistente MTP ni artefacto NInfer |
| unsloth/gemma-4-31B-it-qat-GGUF | 31B denso | No disponible | Apache 2.0 | GGUF | Incluye el asistente MTP (`mtp-gemma-4-31B-it.gguf`) usado como fuente |
| google/gemma-4-31B-it | 31B denso | No disponible | Apache 2.0 | safetensors (no confirmado) | Modelo de referencia sin cuantizar; fuente de tokenizador y plantilla |

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero solo funciona con la línea `ninfer-all` del motor desde el commit `acdad409`; los builds estándar de NInfer lo rechazan. No es portable a vLLM, llama.cpp, Ollama ni TGI.
- Licencia: aunque la etiqueta indica Apache 2.0, la model card enlaza a la licencia específica de Gemma 4 de Google; conviene revisar sus términos antes de uso comercial.
- Idiomas soportados: no documentados; no se puede garantizar calidad multilingüe sin evaluación propia.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks; el modelo es de propósito general y puede generar contenido incorrecto, especialmente en tareas de visión o con contexto largo.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Contexto: los 56K tokens citados corresponden a un ejemplo de ejecución, no a un límite máximo verificado; contextos mayores pueden degradar el rendimiento o exceder la VRAM.
- Tokenizador: la remediación de tokens glitch es parcial (24 de 30 cadenas reproducidas exactamente), por lo que ciertas secuencias raras pueden seguir generando salidas anómalas.
- Rendimiento no medido: solo la RTX 3090 ha sido medida por el autor; otras GPUs compilan pero no tienen cifras de latencia ni throughput.
- Sin soporte de tensor parallelism ni residencia de expertos: al ser denso, no se puede repartir entre GPUs con las opciones del motor, lo que limita el escalado horizontal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3
- Modelo base (GGUF QAT Q4_0): https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Asistente MTP sin cuantizar: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- Modelo de referencia: https://huggingface.co/google/gemma-4-31B-it
- GGUF de Unsloth con el asistente MTP: https://huggingface.co/unsloth/gemma-4-31B-it-qat-GGUF
- Motor NInfer (repositorio original): https://github.com/Neroued/ninfer
- Rama ninfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de anchuras del 31B: https://github.com/iamwavecut/ninfer-all/commit/acdad409f6c32d5634d714767e05f7e1af96d536
- Documentación de conversión de Gemma 4: https://github.com/iamwavecut/ninfer-all/blob/master/docs/gemma4.md#converting
- Configuración de lanzamiento: https://github.com/iamwavecut/ninfer-all/blob/master/configs/gemma4-31b.ini
- Instrucciones Docker: https://github.com/iamwavecut/ninfer-all#docker
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
