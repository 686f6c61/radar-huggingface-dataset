# TernaryNet/T-Inkling2-Mini-GGUF

## Resumen

T-Inkling2-Mini-GGUF es una cuantización ternaria del modelo Inkling 2 Mini de Thinking Machines Lab, publicada por TernaryNet para su uso con llama.cpp. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 26.072.434.176 parámetros totales y una longitud de contexto nativa de 1.048.576 tokens. Esta build reduce el checkpoint original NVFP4 (aproximadamente 20 GB) a un único archivo GGUF de 7,78 GB, almacenando los expertos enrutados en formatos empaquetados de pesos ternarios y de cinco niveles.

La relevancia de esta ficha radica en que demuestra una vía práctica para ejecutar un modelo MoE de gran contexto en hardware de gama alta pero no exclusivamente de centro de datos, manteniendo capacidades de razonamiento, código y tool calling. El autor incluye además un cabezal draft (DSpark) para decodificación especulativa y una técnica opcional de contraste de bucles (LoopCD) que reduce la longitud del razonamiento.

Es importante señalar que el archivo requiere un fork específico de llama.cpp (rama `inkling`, release `inkling-v1-036fa84`), ya que los tipos de peso T3_1 y P5_1 no forman parte de upstream. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según modelo base |
| Parametros totales | 26.072.434.176 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativa); el servidor dimensiona la caché según `-c` |
| Tipos de cuantizacion | Ternario T3_1 (1,75 bits/peso) y P5_1 de cinco niveles (2,50 bits/peso) en expertos enrutados; Q5_0 (5,5 bits/peso) en atención, cabeza de salida y embeddings; normas, router y pesos de posición relativa sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `T-Inkling2-Mini.gguf`, 7,78 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura Mixture-of-Experts, como indican las etiquetas y la estructura del archivo: los expertos enrutados se almacenan en dos formatos distintos (T3_1 ternario y P5_1 de cinco niveles), mientras que atención, cabeza de salida y embeddings se mantienen en Q5_0. El autor menciona pesos de "loop" y de posición relativa, lo que sugiere un mecanismo de procesamiento recurrente o por pasadas (loop) que se conserva sin cuantizar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la documentación proporcionada.

La innovación técnica principal de esta build es la cuantización ternaria de los expertos con escalas fp16 cada 128 pesos, que reduce el tamaño a menos de la mitad del checkpoint NVFP4 original. Se incluyen dos optimizaciones opcionales: LoopCD, que contrasta la última pasada del bucle con la primera para acortar el razonamiento entre un 10 y un 25 % a costa de un 9-14 % más de latencia de decodificación y un 12,5 % más de caché de atención; y un cabezal draft DSpark (`inkling2mini_dspark_q8_0.gguf`, 452.934.304 bytes) para decodificación especulativa con 3 o 4 tokens por paso.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de pensamiento configurable mediante el campo `reasoning_effort` (valores: `none`, `minimal`, `low`, `medium`, `high` por defecto, `xhigh`, `max`).
- Razonamiento matemático y de competición (resultados en AIME 2024/2025 y OlympiadBench).
- Generación y razonamiento sobre código (LiveCodeBench v6).
- Tool calling / function calling: el servidor responde peticiones estilo OpenAI en `/v1/chat/completions` incluyendo llamadas a herramientas, sin necesidad de flag de plantilla de chat.
- Razonamiento abstracto y resolución de tareas ARC-AGI-1.
- Capacidad de seguir instrucciones (IFBench) y conocimiento general (MMLU-Pro, MMLU-Redux).
- Soporte de decodificación especulativa mediante cabezal draft DSpark.
- Modo de reducción de razonamiento LoopCD opcional.
- Solo texto: esta release no incluye proyector de imágenes.

## Casos de uso

- Razonamiento matemático asistido: el modelo obtiene 94,8 en AIME 2024 y 90,4 en AIME 2025, por lo que resulta adecuado para tutoría o verificación de problemas de competición, permitiendo configurar el esfuerzo de pensamiento según la dificultad.
- Generación de código en producción: con 66,3 en LiveCodeBench v6 (76,0 con LoopCD) y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión, parcheo y generación de tests.
- Atención al cliente automatizada: su ventana nativa de 1.048.576 tokens permite gestionar conversaciones multi-turno con historiales extensos y documentación adjunta, aunque el servidor debe dimensionarse con `-c` según la memoria disponible.
- Agentes autónomos multi-paso: el soporte de function calling y el modo de razonamiento configurable permiten orquestar flujos con varias herramientas y pasos intermedios.
- Análisis de documentación técnica extensa: con 98.304 tokens de contexto configurados en el ejemplo de arranque y la posibilidad de ampliar hasta el millón, es viable resumir o consultar repositorios y manuales largos.
- Evaluación de razonamiento abstracto: sus resultados en ARC-AGI-1 (67,2 de media de tarea, 74,0 pass@2) lo hacen útil en investigación sobre generalización.
- Despliegue en estaciones de trabajo con GPU profesional: con 234 tokens/s de decodificación en RTX PRO 6000 y 219 en H100, es apto para prototipado interactivo en local.

## Benchmarks y rendimiento

Resultados preliminares medidos sobre este archivo con llama-server (16 slots paralelos, sin cabezal draft) en RTX PRO 6000 y H100, hasta 64k tokens de salida:

| Benchmark | Muestras | LoopCD off | LoopCD on |
|---|---|---|---|
| GPQA-Diamond | 4 | 79,6 | 83,1 |
| LiveCodeBench v6 | 1 | 66,3 | 76,0 |
| ARC-AGI-1 (media tarea / pass@2) | 2 | 67,2 / 74,0 | 72,2 / 79,5 |
| AIME 2024 | 16 | 94,8 | por añadir |
| AIME 2025 | 16 | 90,4 | por añadir |
| OlympiadBench (matemáticas en inglés) | 2 | 85,8 | 87,9 |
| MMLU-Pro (subconjunto de 1.203 preguntas) | 1 | 81,3 | 82,3 |
| MMLU-Redux | 1 | 90,1 | 90,5 |
| IFBench | 2 | 69,8 | 70,3 |

Rendimiento de velocidad (llama-bench, prompt de 512 tokens y 128 generados; columna draft con llama-server, greedy, media de 12 prompts de 128 tokens):

| Dispositivo | Prompt | Decode | Decode con LoopCD | Decode con cabezal draft |
|---|---|---|---|---|
| NVIDIA RTX PRO 6000 | 8.609 | 234 | 202 | 344 |
| NVIDIA H100 | 6.044 | 219 | 192 | 280 |
| NVIDIA L40S | 6.438 | 147 | 126 | 210 |
| Apple M2 Pro (Metal) | 296 | 32,5 | 29,7 | 36,3 |

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 7,78 GB; un solo slot de 262.144 tokens consume 23,2 GB en RTX PRO 6000 incluyendo pesos.
- GPU recomendadas: NVIDIA RTX PRO 6000, H100, L40S. El autor no documenta cifras para RTX 4090 u otras consumer, por lo que no disponible.
- Cabe en consumer GPU: no confirmado en la información disponible; el tamaño de pesos lo permitiría, pero el contexto y el soporte de kernels del fork condicionan el despliegue.
- Opciones de despliegue: exclusivamente el fork de TernaryNet de llama.cpp (rama `inkling`, release `inkling-v1-036fa84`, solo código fuente, sin binarios precompilados). llama.cpp upstream no puede cargar el archivo. Compilación con `-DGGML_CUDA=ON` o `-DGGML_METAL=ON`.
- Latencia y throughput: ver tabla de velocidad; la decodificación con cabezal draft alcanza 344 tokens/s en RTX PRO 6000 y 36,3 en M2 Pro.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna, la comparación más directa es con el checkpoint original del que deriva:

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia |
|---|---|---|---|---|---|
| T-Inkling2-Mini-GGUF (esta ficha) | 26.072.434.176 | 1.048.576 | GGUF ternario | 7,78 GB | Apache 2.0 |
| Inkling-2-Mini (original NVFP4) | no disponible | 1.048.576 | NVFP4 | ~20 GB | Apache 2.0 |

## Limitaciones y advertencias

- Requiere un fork no upstream de llama.cpp; sin él el archivo no carga. No hay binarios precompilados en la release indicada.
- El rendimiento en GPU consumer no está documentado; el contexto largo exige memoria considerable (23,2 GB para 262.144 tokens en RTX PRO 6000).
- Las respuestas en tareas de razonamiento difícil son largas: el autor recomienda permitir al menos 64k tokens de salida.
- El modo `reasoning_effort: none` acorta el pensamiento pero no lo elimina.
- LoopCD reduce el razonamiento un 10-25 % pero incrementa la latencia de decodificación un 9-14 % y la caché de atención un 12,5 %.
- La salida con cabezal draft no es siempre idéntica token a token a la salida sin él, debido al cambio de forma del batch en la verificación.
- Solo texto: no hay proyector de imágenes en esta release.
- Los benchmarks son preliminares, con pocas muestras en varios casos (1-4) y medidos con una build pre-release del fork.
- No se dispone de información sobre sesgos, riesgo de alucinación ni cobertura de idiomas; los idiomas figuran como no disponibles.
- Licencia Apache 2.0, que permite uso comercial, pero la dependencia del fork conviene verificarla para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork de llama.cpp: https://github.com/TernaryNet/llama.cpp (rama `inkling`)
- Release del fork: https://github.com/TernaryNet/llama.cpp/releases/tag/inkling-v1-036fa84
- Documentación del fork: https://github.com/TernaryNet/llama.cpp/blob/inkling/docs/inkling2.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
