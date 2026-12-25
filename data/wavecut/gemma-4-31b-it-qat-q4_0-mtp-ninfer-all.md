# WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-all

## Resumen

WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-all es un artefacto empaquetado para el motor de inferencia NInfer-all (fork de NInfer mantenido por iamwavecut) que reúne en un único archivo tres componentes de Google: el modelo denso Gemma 4 31B instruction-tuned con QAT en Q4_0, su asistente multi-token-prediction (MTP) para decodificación especulativa y el torre de visión multimodal. No es un modelo nuevo ni un reentrenamiento: las matrices conservan byte a byte los bloques ggml del release oficial `google/gemma-4-31B-it-qat-q4_0-gguf`, y el motor los multiplica in situ sin recuantizar.

Su relevancia práctica radica en que concentra en 19,1 GB todo lo necesario para ejecutar Gemma 4 31B con visión, vídeo, razonamiento, tool calling y decodificación especulativa en una sola GPU, con rendimiento medido de 81,9 tok/s en una RTX 5090 y 42,5 tok/s en una RTX 3090. La contrapartida es una dependencia estricta del fork NInfer-all: el NInfer upstream rechaza el archivo porque ni la familia Gemma 4 ni los formatos `gguf_*` existen en esa línea, y el soporte para las anchuras del 31B llegó a partir del commit `acdad409`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 60 bloques (50 de ventana deslizante, 10 de atención completa) de anchura 5376 y MLP GeGLU denso de anchura 21.504; sin expertos enrutados |
| Parametros totales | 31.000 millones (aproximadamente, según nomenclatura del modelo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 en las matrices del modelo y en el asistente MTP; Q6_K en la tabla de tokens y la cabeza atada; FP32 en normas y escalares de capa; BF16 en las matrices del torre de visión (27 bloques de anchura 1152) y FP32 en sus normas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4 de Google: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF (artefacto NInfer v3 con componentes modelo, `mtp` y `vision`); sin safetensors |

## Arquitectura y entrenamiento

El componente principal es Gemma 4 31B instruction-tuned, un transformer denso de 60 bloques y anchura 5376, con 50 bloques de atención de ventana deslizante y 10 de atención completa, y un MLP GeGLU de anchura 21.504. No hay mezcla de expertos, por lo que las opciones `--expert-residency host|disk` y `--tensor-parallel` del motor son rechazadas para este modelo. Google aplicó entrenamiento con conciencia de cuantización (QAT) apuntando a Q4_0, de modo que los bloques Q4_0 del release oficial son los pesos objetivo del entrenamiento y el artefacto no los recuantiza.

Sobre ese modelo se añaden dos componentes. El asistente MTP es el `gemma-4-31B-it-qat-q4_0-unquantized-assistant` de Google en Q4_0 (bloques tomados tal cual del GGUF de Unsloth): cuatro bloques de anchura 1024 que leen la caché KV del propio modelo y estados de anchura 5376, con su tabla de tokens Q4_0 como cabeza; el motor lo usa para borrador especulativo con `--spec mtp`. El torre de visión es el `gemma-4-31B-it-mmproj.gguf` del release (clip de llama.cpp, proyector `gemma4v`), con 27 bloques de anchura 1152, proyección de parches y tabla de posiciones en BF16, y vectores de estandarización más proyección a la anchura del modelo de texto. El 27 de noviembre de 2026 el tokenizador incorporó la remediación de "glitch tokens" de Google: con los mismos pesos byte a byte, de 30 cadenas problemáticas el archivo repite 24 exactamente, frente a 16 de la versión anterior.

## Capacidades

- Generación de texto y razonamiento, con canal de razonamiento propio cuando la petición activa el modo thinking.
- Comprensión y generación de código, matemáticas y tareas instruccionales generales propias de un modelo instruction-tuned de 31B.
- Multimodalidad: entrada de imagen y vídeo con texto gracias al torre de visión incluido (`--vision`).
- Tool calling / function calling: el marcado de herramientas de Gemma se devuelve como tool calls en formato OpenAI.
- Salida estructurada (structured output).
- Agentes y razonamiento multi-paso mediante conversaciones multi-turno con reutilización de prefijo de prompt (incluidas las imágenes).
- Concurrencia de 1 a 64 peticiones simultáneas en una sola GPU.
- Decodificación especulativa con el asistente MTP (`--spec mtp`).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo gestiona conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto) en una sola GPU, con reutilización de prefijo para abaratar los turnos siguientes y hasta 64 peticiones concurrentes.
- Análisis de vídeo y documentos visuales: el torre de visión procesa vídeo e imagen junto a texto, útil para revisión de material grabado o extracción de información de documentos escaneados.
- Generación de código en producción: el soporte de tool calling en formato OpenAI permite integrarlo en pipelines de CI/CD y agentes de edición de código sin adaptadores propios.
- Agentes autónomos multi-paso: la combinación de modo thinking, tool calls y reutilización de prefijo hace viable bucles de razonamiento con llamadas a herramientas sobre un único acelerador.
- Asistentes de razonamiento con salida estructurada: el motor devuelve JSON estructurado, adecuado para extracción de datos, clasificación y rellenado de formularios en backoffice.
- Despliegue on-premise en hardware de consumo o de gama profesional: con 42,5 tok/s en una RTX 3090 y 49,1 tok/s en una RTX 4090, es viable servir el 31B en una estación de trabajo sin infraestructura de centro de datos.
- Investigación en decodificación especulativa: el emparejamiento modelo MTP en un solo archivo permite medir el efecto del borrador especulativo sobre throughput sin montar dos modelos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay mediciones de throughput del motor sin borrador especulativo:

| GPU | Throughput de decodificación (tok/s) | Notas |
|---|---|---|
| RTX 5090 | 81,9 | Sin drafts (`--spec mtp` desactivado) |
| A100 80 GB | 59,3 | Sin drafts |
| A100 40 GB | 56,3 | Sin drafts |
| RTX 4090 | 49,1 | Sin drafts |
| RTX 3090 | 42,5 | Sin drafts |
| L40S | 37,4 | Sin drafts |

Fuente: tabla de rendimiento de NInfer-all (https://iamwavecut.github.io/ninfer-all/docs/performance/gguf-cards-2026-11.html).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,1 GB y el modelo corre completo en una sola GPU; los datos de rendimiento se obtuvieron en tarjetas con 24 GB o más (RTX 3090, RTX 4090) hasta 80 GB (A100).
- GPU recomendadas según mediciones del autor: RTX 5090, A100 80 GB, A100 40 GB, RTX 4090, RTX 3090 y L40S.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) y RTX 4090 (24 GB) con los rendimientos indicados arriba.
- Opciones de despliegue: exclusivamente NInfer-all, el fork `iamwavecut/ninfer-all` (rama `master`), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (`cuda12.9` para Pascal y Volta). El NInfer upstream no soporta este archivo.
- Latencia y throughput: 42,5 tok/s en RTX 3090 y 81,9 tok/s en RTX 5090 sin borrador especulativo; no se han publicado cifras concretas con `--spec mtp` activado.
- Restricciones del motor: el modelo no admite `--expert-residency host|disk` ni `--tensor-parallel` por ser denso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-all | 31B densos (Q4_0) | No disponible | 42,5 tok/s en RTX 3090; 81,9 tok/s en RTX 5090 | Apache 2.0 | Solo con NInfer-all |
| google/gemma-4-31B-it-qat-q4_0-gguf | 31B densos (Q4_0) | No disponible | No disponible | Apache 2.0 (licencia Gemma 4) | GGUF estándar, compatible con motores que soporten Gemma 4 |
| google/gemma-4-31B-it-qat-q4_0-unquantized-assistant | Asistente MTP (4 bloques de 1024) | No aplica | No disponible | Apache 2.0 (licencia Gemma 4) | Componente separado en Hugging Face |
| unsloth/gemma-4-31B-it-qat-GGUF | 31B densos (Q4_0) | No disponible | No disponible | Apache 2.0 (licencia Gemma 4) | GGUF con componente `mtp-gemma-4-31B-it.gguf` |

La diferencia clave frente a los releases de Google y Unsloth es el empaquetado: el artefacto de WaveCut fusiona modelo, asistente y torre de visión en un único GGUF con bloques idénticos al original, pero solo es consumible por NInfer-all.

## Limitaciones y advertencias

- Dependencia estricta del fork: el archivo solo funciona con NInfer-all; el NInfer upstream lo rechaza y los formatos `gguf_*` de la familia Gemma 4 no existen fuera de esa rama. El soporte para las anchuras del 31B requiere el commit `acdad409` o posterior.
- Licencia: la model card declara Apache 2.0, pero enlaza a la licencia de Gemma 4 de Google como `license_link`; conviene verificar los términos aplicables antes de uso comercial.
- Cuantización Q4_0: aunque es el formato objetivo del QAT, la pérdida de precisión frente al modelo sin cuantizar debe evaluarse en la tarea concreta; no se publican benchmarks de calidad.
- Riesgo de alucinación: inherente a un modelo generativo de 31B; no hay datos en la información disponible sobre tasas medidas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: la ficha de Hugging Face no los lista, por lo que no puede confirmarse cobertura multilingüe más allá de lo que ofrezca Gemma 4.
- Longitud de contexto: no disponible; esto impide dimensionar casos de uso con ventanas muy largas.
- Tokenizador: aunque la remediación de glitch tokens de Google mejora la fidelidad, en la prueba citada aún reproduce 24 de 30 cadenas problemáticas; puede haber entradas raras con codificación inestable.
- Proyecto mantenido por un único autor que solicita patrocinio para costear las GPU de desarrollo; el riesgo de continuidad del fork debe considerarse en producción.
- No admite paralelismo tensorial ni residencia de expertos en host/disco por ser un modelo denso.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-all
- Modelo base GGUF: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Asistente MTP base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- GGUF de Unsloth con componente MTP: https://huggingface.co/unsloth/gemma-4-31B-it-qat-GGUF
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de soporte de anchuras del 31B: https://github.com/iamwavecut/ninfer-all/commit/acdad409f6c32d5634d714767e05f7e1af96d536
- NInfer upstream: https://github.com/Neroued/ninfer
- Tabla de rendimiento: https://iamwavecut.github.io/ninfer-all/docs/performance/gguf-cards-2026-11.html
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Contacto de patrocinio: https://selit.ski/#contact
