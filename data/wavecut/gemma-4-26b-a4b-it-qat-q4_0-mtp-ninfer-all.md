# WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-all

## Resumen

Gemma 4 26B-A4B-it QAT Q4_0 MTP NInfer-all es un artefacto de inferencia empaquetado por WaveCut para su motor NInfer-all (fork de NInfer), que reúne en un único fichero GGUF el modelo Google Gemma 4 26B-A4B-it entrenado con quantisation-aware training (QAT) en Q4_0, su asistente de multi-token prediction (MTP) para decodificación especulativa y su torre de visión. El modelo base es un transformer de mezcla de expertos (MoE) de Google con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token (de ahí la nomenclatura A4B), en su variante instruct.

El problema que resuelve este artefacto es práctico: permite ejecutar el modelo completo —texto, imagen y vídeo— en una GPU de consumo como la RTX 3090, combinando pesos QAT ya cuantizados sin recuantizar, decodificación especulativa con el asistente MTP y soporte de visión en un mismo motor. Es relevante porque demuestra que un MoE multimodal de 26B puede servirse localmente con concurrencia (de una a ocho peticiones simultáneas), reutilización de prefijo de prompt y salida estructurada, sin depender de infraestructura cloud.

La ficha describe el artefacto tal como lo publica su autor; los datos de arquitectura del modelo base (contexto, idiomas, benchmarks) no están detallados en la información disponible y se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 30 bloques (25 de ventana deslizante, 5 de atención completa) y 128 expertos enrutados por bloque; componentes adicionales de asistente MTP y torre de visión |
| Parámetros totales | 26B (nomenclatura del modelo base: 26B-A4B) |
| Parámetros activos | Aproximadamente 4B por token (según nomenclatura A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_0 (bloques de matriz, expertos y asistente), Q6_K (tabla de tokens y cabeza atada), FP32 (norms, router, escalas, escalares de capa), BF16 (matrices de la torre de visión), FP32 (norms de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF, empaquetado para el motor NInfer v3 (librería `ninfer`) |
| Tamaño del repositorio | 46,4 GB |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | google/gemma-4-26B-A4B-it-qat-q4_0-gguf y google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant |
| Motor requerido | NInfer-all (fork iamwavecut/ninfer-all), build 2026-12-17.4 o superior; NInfer upstream rechaza el fichero |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Google con 30 bloques, de los cuales 25 usan atención de ventana deslizante y 5 atención completa. Cada bloque contiene 128 expertos enrutados; las matrices Q, K y V de un bloque y las filas gate y up del MLP denso comparten un mismo padre de cuantización. La tabla de tokens y la cabeza atada se almacenan en Q6_K, mientras que normas, router, escalas de router, escalas de experto y escalares de capa permanecen en FP32. El artefacto conserva los bloques ggml Q4_0 del release QAT de Google byte a byte, sin recuantización: el motor multiplica los bloques in situ.

Sobre ese modelo se añaden dos componentes. El asistente MTP es el asistente QAT de Google en Q4_0 (cuatro bloques de ancho 1024 que leen la caché KV del propio modelo y usan su tabla de tokens Q4_0 como cabeza), empleado para decodificación especulativa con la opción `--spec mtp`. La torre de visión es el `gemma-4-26B-it-mmproj.gguf` del release (proyector `gemma4v` de llama.cpp): 27 bloques de ancho 1152 con matrices BF16, normas FP32, proyección de parches y tabla de posiciones en BF16, y vectores de estandarización más proyección al ancho del modelo de texto. El tokenizer, la plantilla de chat, la configuración de generación y el procesador de imagen y vídeo provienen de google/gemma-4-26B-A4B-it en la revisión `4d7ae498`. En la revisión del 27 de noviembre de 2026 el tokenizer incorpora la remediación de glitch tokens de Google: de 30 cadenas problemáticas repetidas en modo greedy con thinking desactivado, esta versión reproduce 25 frente a 17 de la anterior, con pesos idénticos.

## Capacidades

- Generación de texto y razonamiento en modo instruct, con canal de razonamiento separado cuando la petición activa thinking.
- Procesamiento multimodal de imagen y vídeo junto a texto mediante la torre de visión integrada (`--vision`).
- Decodificación especulativa con el asistente MTP (`--spec mtp`) para acelerar la generación.
- Soporte de tool calling: las llamadas en el marcado de Gemma se devuelven como tool calls en formato OpenAI.
- Salida estructurada (structured output) para respuestas con esquema fijo.
- Concurrencia de una a ocho peticiones simultáneas con reutilización de prefijo de prompt, incluidas las imágenes.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal local en estación de trabajo: un desarrollador con una RTX 3090 puede ejecutar el modelo completo (texto, imagen y vídeo) mediante NInfer-all, usando la torre de visión para describir capturas o diagramas y el canal de razonamiento para tareas de análisis, sin enviar datos a servicios externos.
- Atención al cliente automatizada con imágenes: el modelo gestiona conversaciones multi-turno con reutilización de prefijo de prompt y hasta ocho peticiones concurrentes, de modo que varios usuarios pueden adjuntar capturas de producto o errores y recibir respuestas contextualizadas en una sola instancia.
- Generación de código con tool calling: al devolver las llamadas en formato OpenAI, el modelo se integra en pipelines de CI/CD o agentes que invocan herramientas (compiladores, linters, APIs internas) y encadenan varios pasos de razonamiento.
- Extracción estructurada de documentos: con salida estructurada y visión, el modelo convierte facturas, formularios o tickets escaneados en JSON con esquema fijo, útil en procesos de digitalización de back office.
- Análisis de vídeo para monitorización: la torre de visión procesa fotogramas de vídeo junto a instrucciones de texto, permitiendo resúmenes o alertas sobre contenido visual en entornos donde no se puede usar cloud por privacidad.
- Aceleración de inferencia con decodificación especulativa: en aplicaciones de baja latencia (autocompletado, chat en tiempo real) el asistente MTP reduce el coste por token generado respecto a la decodificación autoregresiva estándar.
- Prototipado de agentes multi-paso: la combinación de thinking, tool calling y contexto multimodal permite construir agentes que razonan, consultan herramientas y analizan imágenes en un único bucle local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 46,4 GB, por lo que el peso completo (modelo Q4_0, asistente MTP y torre de visión) exige una GPU con al menos ~48 GB si se carga todo; el autor indica que la familia se desarrolló y midió en una RTX 3090 (24 GB), lo que implica que la ejecución completa en esa GPU requiere gestión de memoria fuera de lo que el tamaño del repo sugiere a simple vista (no se detalla el mecanismo en la información disponible).
- GPU recomendadas: RTX 3090 (medida por el autor); builds para RTX 40 y RTX 50 compilan pero no están medidas.
- Cabe en GPU de consumo: sí, según el autor en RTX 3090; otras consumer no verificadas.
- Opciones de despliegue: exclusivamente NInfer-all (fork iamwavecut/ninfer-all), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream y otros motores (llama.cpp, vLLM, Ollama, TGI) no soportan este artefacto según la model card.
- Latencia y throughput: no disponibles; la decodificación especulativa con el asistente MTP está pensada para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B-it QAT Q4_0 MTP NInfer-all (este) | 26B totales, ~4B activos | No disponible | Apache 2.0 | GGUF para NInfer-all | Incluye asistente MTP y torre de visión; requiere motor específico |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf | 26B totales, ~4B activos | No disponible | Apache 2.0 | GGUF oficial de Google | Modelo base QAT sin asistente MTP ni empaquetado multimodal de NInfer |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos | No disponible | Apache 2.0 | Pesos originales en Hugging Face | Versión no cuantizada; mayor huella de memoria |
| unsloth/gemma-4-26B-A4B-it-qat-GGUF | 26B totales, ~4B activos | No disponible | Apache 2.0 | GGUF para llama.cpp | Incluye `mtp-gemma-4-26B-A4B-it.gguf`; orientado a llama.cpp, no a NInfer-all |

## Limitaciones y advertencias

- Dependencia estricta del motor: el artefacto solo funciona en NInfer-all (fork de iamwavecut); NInfer upstream rechaza el fichero porque la familia Gemma 4 y los formatos `gguf_*` solo existen en esa línea, y la torre de visión requiere el commit `877fe16e` o posterior. No es portable a llama.cpp, vLLM, Ollama ni TGI.
- Licencia: el campo declara Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene verificar los términos de uso comercial de Gemma 4 antes de desplegar en producción.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible; como modelo generativo de gran tamaño, persiste el riesgo habitual de alucinación, especialmente en tareas de razonamiento o visión.
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar cobertura multilingüe o ventanas largas sin verificación previa.
- Estabilidad del ecosistema: el proyecto depende de un fork mantenido por un único autor que solicita patrocinio para costear alquiler de GPU; el soporte a largo plazo y la continuidad de builds no están garantizados.
- Cobertura de hardware: solo la RTX 3090 está medida; los builds para RTX 40 y RTX 50 compilan pero no han sido evaluados, y no hay datos de latencia o throughput publicados.
- Tokenizer: la model card documenta glitch tokens históricos en el tokenizer de Google; la revisión actual corrige parte del problema (25 de 30 cadenas reproducidas frente a 17), pero no lo elimina por completo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-all
- Modelo base QAT GGUF: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Asistente QAT sin cuantizar: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant
- Modelo base Gemma 4 26B-A4B-it: https://huggingface.co/google/gemma-4-26B-A4B-it
- GGUF QAT de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit con soporte de torre de visión: https://github.com/iamwavecut/ninfer-all/commit/877fe16eff19734d19e86083d2e227048608af8c
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
