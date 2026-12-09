# ryugyosoft/Qwen3.6-35B-A3B-onwx

## Resumen

Qwen3.6-35B-A3B-onwx es una conversión del modelo Qwen3.6-35B-A3B de Alibaba Cloud, empaquetada por ryugyosoft para ejecutarse íntegramente en la NPU XDNA2 de los procesadores AMD Ryzen AI (familia Strix Halo y Strix Point) mediante la aplicación onwx. El modelo original es un Mixture of Experts con 256 expertos, 35 000 millones de parámetros totales y aproximadamente 3000 millones de parámetros activos por token. Esta conversión conserva las capacidades del modelo base —texto, razonamiento, código, visión y modo de pensamiento— pero reorienta todo el cómputo de inferencia a la NPU, con pesos cuantizados a int4.

La relevancia de esta ficha reside en que demuestra la viabilidad de ejecutar un MoE de 35 000 millones de parámetros en hardware de consumo con NPU integrada, sin GPU discreta, alcanzando unos 20 tokens por segundo en generación y un TTFT de 3,1 segundos para 1000 tokens de prompt en un Ryzen AI Max+ 395. El repositorio incluye los pesos, los programas NPU ya compilados (xclbin) y los planes de instrucciones, de modo que no se requiere compilación en el equipo del usuario.

La arquitectura subyacente combina capas Gated DeltaNet (30 capas) con capas de atención clásica (10 capas), un router MoE y una cabeza de lenguaje, además de un módulo MTP (multi-token prediction) para decodificación especulativa y un codificador visual ViT de 27 capas. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con capas Gated DeltaNet (30) y atencion (10), router MoE de 256 expertos, modulo MTP |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun nombre A3B) |
| Longitud de contexto | 262144 tokens (limite del modelo base) |
| Tipos de cuantizacion | int4 con escalas y minimos bf16 por grupos de 128 entradas; cache KV en int8; router en int4 en NPU y fp32 en CPU |
| Idiomas soportados | Japones (ja) e ingles (en) declarados; el modelo base Qwen3.6 probablemente soporta mas, pero no se detalla |
| Licencia | Apache-2.0 |
| Formato de pesos | Propietario de onwx: `blobs/L*.wgt` (int4), `embed.bf16`, `vision.npz` (bf16), `plans/` con xclbin e instrucciones; no es safetensors ni GGUF |
| Tamano del repositorio | 20,8 GB |
| Hardware objetivo | NPU XDNA2 de AMD Ryzen AI (Strix Halo, Strix Point); requiere AVX-512 en CPU |
| Sistema operativo | Windows 11 (verificado); Ubuntu experimental (driver amdxdna y XRT) |
| Aplicacion requerida | onwx 0.8.0 o superior |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura híbrida en la que 30 de las 40 capas usan Gated DeltaNet (una variante de atención lineal con estado recurrente) y 10 capas usan atención clásica. El componente MoE consta de 256 expertos más un experto compartido, con un router que selecciona los 8 expertos más probables por token. Incluye además un módulo MTP (multi-token prediction) que actúa como cabeza especulativa. El codificador visual es un ViT de 27 capas y anchura 1152, con parches 2×2 mapeados a tokens del modelo de lenguaje mediante MRoPE.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión a onwx no reentrena pesos: transforma el formato y la disposición de los mismos para que la NPU los consuma de forma eficiente. Las innovaciones técnicas destacables de esta conversión incluyen la rotación Hadamard de las matrices antes de la cuantización int4 (con rotación equivalente en la NPU), la reescritura en tiempo de ejecución de las instrucciones NPU para redirigir la lectura de pesos a los expertos seleccionados (sin recompilación), el cálculo exacto en fp32 del top-8 sobre los 16 candidatos preseleccionados por el router en NPU, y la decodificación especulativa MTP con verificación de dos tokens en un programa NPU separado. La divergencia respecto a una referencia fp32 en CPU se mide con KL de 0,004, manteniendo el token más probable.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262144 tokens.
- Razonamiento y modo de pensamiento (thinking mode), con etiquetas think gestionadas por la plantilla de chat.
- Generación de código, con mejora de throughput del orden del 15 % al usar MTP en este dominio.
- Matemáticas y tareas analíticas derivadas del modelo base.
- Comprensión de imágenes: entrada image-text-to-text, con codificador ViT que procesa hasta 512×512 píxeles equivalentes; no soporta vídeo.
- Soporte de tool calling y function calling, según la model card.
- Razonamiento multi-paso y uso en agentes, heredado del modelo base.
- Capacidades multilingües limitadas a japonés e inglés según los metadatos; el modelo base Qwen3.6 probablemente cubre más idiomas, pero no se confirma en la información disponible.
- API compatible con OpenAI en `http://127.0.0.1:8100/v1`, incluyendo entrada de imágenes mediante `image_url` con data URL.

## Casos de uso

- Asistente conversacional local en portátiles o mini-PC con Ryzen AI: el modelo se ejecuta íntegramente en NPU con unos 20 GB de memoria, permitiendo conversaciones multi-turno con contexto largo sin GPU discreta ni conexión a la nube.
- Análisis de documentos e imágenes en el dispositivo: la canalización image-text-to-text permite adjuntar capturas, diagramas o fotogramas (hasta 512×512 píxeles equivalentes) y formular preguntas sobre ellos, con un coste de codificación de 2,4 a 4,9 segundos por imagen.
- Generación de código en entornos con restricciones de privacidad: al ejecutarse localmente y soportar tool calling, puede integrarse en asistentes de IDE o pipelines internos donde no se permite enviar código a servicios externos, con un throughput de unos 23 tokens por segundo en modo determinista.
- Automatización de agentes y razonamiento multi-paso: el soporte de tool calling y el modo de pensamiento permiten construir flujos de agentes que planifican, invocan funciones y sintetizan resultados, todo en local.
- Procesamiento por lotes en estaciones de trabajo con NPU: gracias al TTFT de 3,1 segundos para 1000 tokens y 9,3 segundos para 4000, es viable procesar colas de resúmenes o clasificaciones sobre documentos de longitud media con latencia predecible.
- Despliegue en equipos con memoria limitada: la opción de cargar solo 4 GB de expertos en memoria y leer el resto desde SSD permite ejecutar el modelo con unos 7 GB de RAM total a cambio de bajar a unos 15 tokens por segundo, habilitando su uso en portátiles de 16 GB.
- Sustitución de backends en la nube en aplicaciones OpenAI-compatible: cualquier cliente que apunte a la API local puede usar el modelo sin cambios de código, útil para prototipado y para entornos sin conectividad.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de inferencia realizadas por el autor en un Ryzen AI Max+ 395 con 128 GB de memoria, Windows, modo de energía performance y onwx 0.9.0. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | FLM 1.0.8 | onwx 0.8.0 |
|---|---|---|
| TTFT 1K tokens | 10,2 s | 3,1 s |
| TTFT 2K tokens | 13,5 s | 4,6 s |
| TTFT 4K tokens | 18,4 s | 9,3 s |
| TTFT 8K tokens | 27,7 s | 19,2 s |
| TTFT 16K tokens | 49,0 s | 40,8 s |
| TTFT 32K tokens | 97,9 s | 92,7 s |
| Generacion (contexto corto) | 15,6 tok/s | 20,7 tok/s (sin MTP) |

| Metrica adicional | Valor |
|---|---|
| Generacion con MTP (temperatura 0) | ~23 tok/s |
| Codificacion de imagen 384×288 | 2,4-4,9 s (CPU) |
| Carga del modelo (2.ª vez) | ~6 s |
| Memoria con todos los expertos | ~20,2 GB + 24 MB por 1K tokens de contexto (+1,8 GB con vision) |
| Memoria con 4 GB de expertos | ~7 GB totales, ~15 tok/s |
| Divergencia KL respecto a referencia fp32 | 0,004 |

## Requisitos de hardware

- NPU XDNA2 de AMD: Ryzen AI Max (Strix Halo, p. ej. Ryzen AI Max+ 395) y Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370).
- CPU con AVX-512 obligatorio para el procesamiento entre lecturas de prompt (Ryzen AI 300 y Max lo cumplen).
- Memoria: aproximadamente 20 GB para cargar todos los expertos; configurable a unos 7 GB si se leen expertos desde SSD. Un equipo de 16 GB podría funcionar según el autor, pero no está verificado.
- Sistema operativo: Windows 11 con driver NPU de AMD 32.0.203 o superior; Ubuntu experimental con driver amdxdna y XRT.
- Almacenamiento: 20,8 GB para el repositorio; se recomienda NVMe, ya que un SSD lento degrada la generación cuando se usa la carga parcial de expertos.
- No requiere GPU discreta; no se documenta soporte para CUDA, ROCm ni Metal.
- Despliegue: aplicación onwx (instalación vía script PowerShell o bash) que expone API compatible con OpenAI; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput medidos: TTFT de 3,1 s a 1K tokens, 93 s a 32K; generación de 20 a 23 tok/s según MTP; codificación de imagen de 2,4 a 4,9 s.
- Advertencia del autor: si las funciones de IA de Copilot+ en Windows están usando la NPU, el rendimiento se degrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-onwx | 35B totales, 3B activos | 262144 | Apache-2.0 | NPU AMD XDNA2 | Conversion int4 para onwx; vision integrada; ~20 tok/s en Ryzen AI Max+ 395 |
| Qwen3.6-35B-A3B (base) | 35B totales, 3B activos | 262144 | Apache-2.0 | GPU (formato original) | Modelo de referencia; sin conversión NPU; rendimiento en GPU no disponible en esta informacion |
| FastFlowLM qwen3.6-moe:35b-a3b | 35B totales, 3B activos | no disponible | no disponible | NPU AMD XDNA2 | Alternativa en NPU; TTFT de 10,2 s a 1K y 15,6 tok/s en generacion segun el autor |
| Modelos MoE de ~30-40B en GPU | variable | variable | variable | GPU discreta | No se dispone de comparativas verificadas en la informacion proporcionada |

La comparación directa más fiable es con FastFlowLM, medida por el propio autor en el mismo equipo: onwx reduce el TTFT entre 3 y 5 veces en contextos cortos y mejora la generación de 15,6 a 20,7 tok/s. Frente al modelo base, la conversión introduce una pérdida mínima (KL 0,004) pero ata el despliegue al ecosistema onwx y a la NPU XDNA2.

## Limitaciones y advertencias

- Dependencia total de la aplicación onwx y del hardware NPU XDNA2 de AMD; no es ejecutable en GPU NVIDIA, AMD ROCm, Apple Silicon ni CPU convencional.
- El formato de pesos es propietario (`blobs/*.wgt`, xclbin); no es compatible con safetensors, GGUF ni con herramientas estándar como llama.cpp, vLLM u Ollama.
- Idiomas declarados limitados a japonés e inglés; el rendimiento en castellano no está verificado y podría ser deficiente.
- No soporta entrada de vídeo.
- La decodificación especulativa MTP solo se activa a temperatura 0 y con contexto inferior a 8K tokens; en respuestas poco predecibles se desactiva automáticamente.
- La lectura de expertos desde SSD degrada el throughput (de ~20 a ~15 tok/s) y depende de la velocidad del disco.
- El rendimiento se ve afectado negativamente si las funciones de IA de Copilot+ ocupan la NPU.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible; no se han publicado evaluaciones de sesgo.
- Soporte de Ubuntu calificado como experimental; requiere driver amdxdna y XRT.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre la estabilidad de la aplicación onwx.
- El repositorio tiene 47 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se han publicado resultados de benchmarks académicos del modelo base en esta conversión, por lo que las capacidades de razonamiento y código no están cuantificadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-onwx
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
- FastFlowLM (alternativa NPU): https://github.com/FastFlowLM/FastFlowLM
