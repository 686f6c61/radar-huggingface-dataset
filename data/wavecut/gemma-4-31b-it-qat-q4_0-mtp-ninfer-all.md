# WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-all

## Resumen

`WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-all` es un artefacto de inferencia en formato GGUF para el motor NInfer (rama `master` del fork `iamwavecut/ninfer-all`) que empaqueta en un único fichero el modelo denso Gemma 4 31B instruction-tuned de Google, entrenado con cuantización consciente (QAT) en Q4_0, junto con su asistente de predicción multi-token (MTP) y su torre de visión.

No se trata de un modelo nuevo, sino de una redistribución optimizada para ejecución local: los bloques ggml de cada matriz se conservan byte a byte respecto al release oficial `google/gemma-4-31B-it-qat-q4_0-gguf`, sin recuantización, y el motor multiplica los bloques en su sitio. El asistente MTP permite decodificación especulativa (`--spec mtp`) y la torre permite procesar imagen y vídeo (`--vision`), todo en una sola GPU.

Su relevancia es práctica: permite ejecutar un modelo multimodal de 31B parámetros con contexto de imagen y vídeo, tool calling, salida estructurada y modo de razonamiento en una GPU de consumo de gama alta (medido en RTX 3090), con hasta ocho peticiones concurrentes y reutilización de prefijo de prompt. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (sin expertos enrutados), 60 bloques: 50 de atención de ventana deslizante y 10 de atención completa |
| Parametros totales | 31B (nombre del modelo; desglose exacto no disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 en los 60 bloques (matrices Q, K, V y gate/up del MLP); Q6_K en tabla de tokens y cabeza atada; FP32 en normas y escalares de capa; BF16/FP32 en la torre de visión; Q4_0 en el asistente MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a los términos de licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (artefacto NInfer v3, librería `ninfer`) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B instruction-tuned, un transformer denso de 60 bloques con anchura 5376, de los cuales 50 usan atención de ventana deslizante y 10 atención completa, y con un MLP GeGLU denso de anchura 21 504. No hay expertos enrutados, por lo que las opciones de residencia de expertos y tensor parallelism del motor no aplican. Los pesos provienen del release QAT Q4_0 de Google: cada bloque Q4_0 se mantiene idéntico al original, de modo que la cuantización es la que se usó durante el entrenamiento consciente de cuantización, no una cuantización posterior.

El artefacto añade dos componentes. El primero es el asistente MTP de Google (`google/gemma-4-31B-it-qat-q4_0-unquantized-assistant`), en Q4_0, con cuatro bloques de anchura 1024 que leen la caché KV del modelo y estados de anchura 5376, y su propia tabla de tokens Q4_0 como cabeza; se usa para decodificación especulativa. El segundo es la torre de visión del release (`gemma-4-31B-it-mmproj.gguf`, tipo `clip` de llama.cpp con proyector `gemma4v`): 27 bloques de anchura 1152 con matrices BF16, normas FP32, proyección de parches y tabla de posiciones en BF16, y proyección a la anchura del modelo de texto. El tokenizador, la plantilla de chat, la configuración de generación y el procesador de imagen y vídeo provienen de `google/gemma-4-31B-it` en la revisión `842da379`.

Una actualización del 27 de noviembre de 2026 incorpora en el tokenizador la remediación de tokens defectuosos de Google: los pesos son idénticos byte a byte, pero el texto que usaba esos tokens ahora se codifica como subpalabras entrenadas. En una prueba de repetición exacta de 30 cadenas afectadas (greedy, sin razonamiento), esta versión reproduce 24 frente a 16 de la anterior.

## Capacidades

- Generación de texto y razonamiento, con canal de razonamiento separado cuando la petición activa el modo de pensamiento.
- Comprensión de imagen y vídeo mediante la torre de visión integrada (`--vision`), con procesador de imagen y vídeo incluido.
- Tool calling: las llamadas a herramientas en el marcado de Gemma se devuelven como tool calls en formato OpenAI.
- Salida estructurada.
- Decodificación especulativa con el asistente MTP (`--spec mtp`).
- Servicio concurrente de una a ocho peticiones con reutilización de prefijo de prompt, incluidas las imágenes.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con la torre de visión y el procesador de vídeo, el modelo atiende consultas sobre capturas, documentos escaneados o clips cortos sin salir de la máquina, ejecutando todo el pipeline en una sola GPU.
- Automatización de atención al cliente con herramientas: el tool calling en formato OpenAI permite conectar el modelo a APIs internas (consultas de pedidos, estado de tickets) y devolver respuestas estructuradas al orquestador.
- Generación de código asistida en IDE: el modelo denso de 31B con modo de razonamiento y salida estructurada se integra en extensiones que necesitan llamadas a funciones y respuestas en JSON validado.
- Procesamiento por lotes de documentos con imagen: la reutilización de prefijo de prompt (incluidas imágenes) y hasta ocho peticiones concurrentes reducen el coste de procesar lotes de páginas o capturas con un prefijo común.
- Servidor de inferencia para equipos pequeños: el artefacto se despliega con la imagen Docker `ghcr.io/iamwavecut/ninfer-all` o el binario de releases, ofreciendo una API compatible con tool calls de OpenAI sobre una RTX 3090.
- Evaluación de agentes multi-paso: el modo de razonamiento en canal separado y la decodificación especulativa permiten iterar sobre bucles de razonamiento y acción con menor latencia por token generado.
- Análisis de vídeo de vigilancia o demos: el procesador de vídeo incluido permite describir o resumir secuencias cortas en local, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 38,2 GB y el modelo se ejecuta íntegro en una sola GPU, medido en una RTX 3090 (24 GB).
- GPU recomendadas: RTX 3090 (medida por el autor); otras compilaciones lo compilan pero no está medido.
- Cabe en GPU de consumo: sí, al menos en RTX 3090 según la medición del autor; no hay datos de otras tarjetas.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estándar de NInfer rechazan el fichero; la familia Gemma 4 y los formatos `gguf_*` solo existen en esa línea, y las anchuras del 31B desde el commit `acdad409`. No hay soporte indicado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles (solo se indica que la decodificación especulativa con MTP está soportada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-all | 31B denso | No disponible | GGUF para NInfer-all | Apache 2.0 (enlace a términos Gemma 4) | Hugging Face, 4582 descargas |
| google/gemma-4-31B-it-qat-q4_0-gguf | 31B denso | No disponible | GGUF oficial (sin MTP ni visión empaquetados) | Términos Gemma 4 | Hugging Face |
| google/gemma-4-31B-it | 31B denso | No disponible | Pesos originales | Términos Gemma 4 | Hugging Face |
| unsloth/gemma-4-31B-it-qat-GGUF | 31B denso | No disponible | GGUF (incluye `mtp-gemma-4-31B-it.gguf`) | Términos Gemma 4 | Hugging Face |

La diferencia clave del artefacto de WaveCut es la integración de texto, asistente MTP y torre de visión en un solo fichero para un motor concreto, con bloques Q4_0 sin recuantizar.

## Limitaciones y advertencias

- Dependencia fuerte del motor: solo funciona con NInfer-all; las compilaciones estándar de NInfer lo rechazan y no hay soporte para llama.cpp, vLLM u Ollama.
- La licencia declarada es Apache 2.0, pero el enlace de licencia remite a los términos de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial antes de producción.
- Al ser un modelo denso, no admite `--expert-residency` ni `--tensor-parallel`; la ejecución queda limitada a una GPU.
- Solo está medido en RTX 3090; el rendimiento en otras GPU es desconocido.
- La información sobre idiomas soportados y longitud de contexto no está disponible en la ficha.
- Riesgo de alucinación y sesgos: no hay datos específicos publicados en la información disponible; son riesgos habituales de los modelos de lenguaje instruction-tuned.
- El tokenizador fue corregido en la revisión del 27 de noviembre de 2026; versiones anteriores del fichero (revisión `d032b2d8`) reproducen peor las cadenas afectadas por los tokens defectuosos.
- El autor solicita patrocinio para costear las GPU de desarrollo; no afecta técnicamente al artefacto, pero indica que el mantenimiento depende de financiación externa.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-all
- Modelo base GGUF: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Asistente MTP: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- Modelo de texto de referencia: https://huggingface.co/google/gemma-4-31B-it
- GGUF de Unsloth: https://huggingface.co/unsloth/gemma-4-31B-it-qat-GGUF
- Motor NInfer (upstream): https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de anchuras del 31B: https://github.com/iamwavecut/ninfer-all/commit/acdad409f6c32d5634d714767e05f7e1af96d536
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
