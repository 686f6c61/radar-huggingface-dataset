# WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3

## Resumen

Artefacto GGUF de terceros que empaqueta el modelo denso Gemma 4 31B instruct de Google, entrenado con cuantización consciente (QAT) en formato Q4_0, junto con su asistente de predicción multi-token (MTP) y su torre de visión, todo en un único fichero para el motor NInfer v3 (rama `master` del fork `iamwavecut/ninfer-all`). El modelo resuelve inferencia multimodal (texto, imagen y vídeo) de un modelo de 31B de parámetros en una sola GPU de consumo, con decodificación especulativa integrada mediante el asistente MTP y reutilización de prefijos de prompt.

La relevancia inmediata es de despliegue: el artefacto conserva byte a byte los bloques ggml de la release oficial QAT de Google, sin recuantizar, y añade soporte de llamadas a herramientas devueltas como tool calls de OpenAI, salida estructurada, hasta ocho peticiones concurrentes y un canal de razonamiento separado cuando se activa el modo thinking. Está medido en una RTX 3090; el resto de builds lo compilan pero no han sido medidos. El repositorio ocupa 38,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida: 60 bloques (50 de ventana deslizante y 10 de atención completa), ancho 5376, MLP GeGLU denso de ancho 21 504 |
| Parámetros totales | 31B (según denominación del modelo base; desglose exacto no disponible) |
| Parámetros activos | No aplica: modelo denso, sin expertos enrutados |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_0 en las matrices de los bloques y del asistente MTP; Q6_K en la tabla de tokens y la cabeza atada; FP32 en normas y escalares de capa; BF16 en las matrices de la torre de visión y de la proyección de parches y tabla de posiciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia específica de Gemma 4 de Google) |
| Formato de pesos | GGUF en contenedor NInfer v3 (componentes `gguf_*`, `mtp` y `vision` en un mismo artefacto) |

Componentes internos del artefacto:

| Componente | Representación |
|---|---|
| Bloques del modelo (60) | Bloques Q4_0 de `gemma-4-31B_q4_0-it.gguf`; Q, K, V de cada bloque y las filas gate/up del MLP comparten un mismo padre |
| Tabla de tokens y cabeza atada | Q6_K |
| Asistente MTP | Asistente QAT de Google en Q4_0 (formato objetivo de su entrenamiento): 4 bloques de ancho 1024 que leen la caché KV del modelo y estados de ancho 5376, con tabla de tokens Q4_0 como cabeza |
| Torre de visión | `gemma-4-31B-it-mmproj.gguf` (proyector `gemma4v` de llama.cpp): 27 bloques de ancho 1152, matrices BF16 (Q/K/V un padre, gate/up otro), normas FP32, proyección de parches y tabla de posiciones en BF16, vectores de estandarización y proyección al ancho del modelo de texto |
| Tokenizador, plantilla de chat, configuración de generación y procesador de imagen y vídeo | `google/gemma-4-31B-it` en la revisión `842da379`, con plantilla de chat canónica y `processor_config.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 31B de parámetros con atención híbrida: de los 60 bloques, 50 usan ventana deslizante y 10 usan atención completa, con ancho de modelo 5376 y un MLP GeGLU denso de ancho 21 504. No hay mezcla de expertos, por lo que las opciones de residencia de expertos (`--expert-residency host|disk`) y de paralelismo tensorial (`--tensor-parallel`) del motor rechazan este artefacto. Sobre el modelo se añade un asistente de predicción multi-token (MTP) de cuatro bloques de ancho 1024 que lee la caché KV del propio modelo y sus estados de ancho 5376, entrenado con QAT en Q4_0, y una torre de visión de 27 bloques de ancho 1152 con proyector `gemma4v`.

El entrenamiento original corresponde a Google (Gemma 4 31B instruct con QAT Q4_0); el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. La innovación técnica destacable de este artefacto es el empaquetado de tres componentes (modelo, asistente MTP y torre de visión) en un único GGUF NInfer v3 sin recuantizar ningún bloque, habilitando decodificación especulativa con `--spec mtp` y codificación de imagen y vídeo con `--vision` en la misma GPU. La revisión del 27 de noviembre de 2026 incorpora la remediación de tokens defectuosos de Google en el tokenizador: al pedir la repetición exacta de 30 cadenas afectadas (greedy, thinking desactivado), esta versión repite 24 frente a 16 de la anterior, con los pesos idénticos byte a byte.

## Capacidades

- Generación de texto y razonamiento, con canal de razonamiento propio cuando la petición activa el modo thinking (etiquetas think).
- Comprensión de imagen y vídeo: entrada image-text-to-text mediante la torre de visión integrada y el procesador de imagen y vídeo de la release.
- Llamadas a herramientas: las tool calls en el marcado de Gemma se devuelven como tool calls en formato OpenAI.
- Salida estructurada.
- Concurrencia de una a ocho peticiones simultáneas con reutilización de prefijos de prompt, incluidas las imágenes.
- Decodificación especulativa mediante el asistente MTP (`--spec mtp`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución íntegra del modelo en una sola GPU.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con una RTX 3090 se puede servir un modelo de 31B que atiende texto, imagen y vídeo en la misma GPU, útil para prototipado y evaluación sin depender de API externas.
- Análisis de documentos con imágenes: extracción y razonamiento sobre capturas, diagramas o páginas escaneadas combinando la torre de visión con la ventana de contexto del modelo; la reutilización de prefijos de prompt con imágenes reduce el coste de repetir el mismo documento en varias preguntas.
- Agentes con herramientas: el retorno de tool calls en formato OpenAI permite integrar el modelo en frameworks de agentes existentes sin adaptadores de parseo propios, con razonamiento multi-paso en el canal think.
- Atención al cliente automatizada: hasta ocho peticiones concurrentes con reutilización de prefijos de prompt permiten servir conversaciones multi-turno con un prompt de sistema largo compartido.
- Procesamiento de vídeo por lotes: la codificación de vídeo con `--vision` y la decodificación especulativa MTP aceleran tareas de resumen o etiquetado de clips en un único servidor.
- Generación de código asistida en local: el modelo instruct con salida estructurada y tool calling puede alimentar pipelines de revisión o generación de parches en entornos con requisitos de privacidad, siempre que el motor NInfer-all esté desplegado.
- Evaluación comparativa de cuantización QAT: al conservar los bloques Q4_0 originales sin recuantizar, sirve para medir el impacto real de la decodificación especulativa MTP frente a inferencia sin asistente en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única medida reportada es cualitativa y de tokenizador: 24 de 30 cadenas de tokens defectuosos repetidas exactamente en modo greedy con thinking desactivado, frente a 16 en la revisión anterior. El artefacto fue medido en una RTX 3090; no se publican cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 38,2 GB y el modelo está cuantizado en Q4_0 con tabla de tokens Q6_K, asistente MTP en Q4_0 y torre de visión en BF16.
- GPU de referencia: RTX 3090, el único hardware en el que el autor indica haber medido el artefacto.
- Otras GPU: el autor afirma que otros builds lo compilan pero no lo han medido; no se indican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, según la medición en RTX 3090; no hay datos para otras consumer GPU.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` del fork `iamwavecut/ninfer-all`), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el fichero: la familia Gemma 4 y los formatos `gguf_*` solo existen en esa línea, y los anchos del 31B requieren el commit `acdad409` o posterior. Build compatible indicada: `2026-12-17.4`.
- Opciones no disponibles: vLLM, llama.cpp, Ollama y TGI no están soportados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor de despliegue |
|---|---|---|---|---|---|
| Este artefacto (WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3) | 31B densos | No disponible | Q4_0 (QAT), Q6_K en tabla de tokens, BF16 en visión | Apache 2.0 | Solo NInfer-all |
| google/gemma-4-31B-it-qat-q4_0-gguf | 31B densos | No disponible | Q4_0 (QAT) | Apache 2.0 | Ecosistema GGUF estándar |
| google/gemma-4-31B-it-qat-q4_0-unquantized-assistant | Asistente MTP (4 bloques de ancho 1024) | No aplica | Sin cuantizar (origen del componente MTP) | Apache 2.0 | Uso como componente |
| unsloth/gemma-4-31B-it-qat-GGUF | 31B densos | No disponible | Q4_0 (QAT) | Apache 2.0 | Ecosistema GGUF estándar |

No hay datos de rendimiento comparativo publicados en la información disponible. La diferencia funcional del artefacto de WaveCut frente a las releases GGUF estándar es el empaquetado conjunto de modelo, asistente MTP y torre de visión para un único motor con decodificación especulativa y soporte de imagen y vídeo.

## Limitaciones y advertencias

- Dependencia fuerte del motor: el fichero solo funciona en NInfer-all; las builds estándar de NInfer lo rechazan y no se ha verificado su uso en vLLM, llama.cpp, Ollama ni TGI.
- Medición limitada a una RTX 3090; el resto de builds se compilan sin medir, por lo que el rendimiento en otras GPU es desconocido.
- Sin expertos enrutados: las opciones `--expert-residency host|disk` y `--tensor-parallel` no son aplicables, lo que limita el escalado a configuraciones multi-GPU.
- Licencia: el campo del repositorio declara Apache 2.0, pero enlaza a la licencia específica de Gemma 4 de Google; conviene revisar los términos de uso comercial de Gemma antes de producción.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe sin verificarla.
- Longitud de contexto no disponible: no se puede dimensionar el caso de uso de contexto largo sin consultar la release base.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada más allá de los propios del modelo base Gemma 4.
- El autor solicita patrocinio para costes de alquiler de GPU del proyecto NInfer-all; la continuidad del mantenimiento del motor no está garantizada.
- El artefacto depende de una revisión concreta del fork (`acdad409` o posterior) y de una build compatible concreta (`2026-12-17.4`); actualizaciones del motor pueden romper la compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Asistente QAT: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- Modelo de referencia (tokenizador y plantilla): https://huggingface.co/google/gemma-4-31B-it
- GGUF de Unsloth: https://huggingface.co/unsloth/gemma-4-31B-it-qat-GGUF
- Motor NInfer upstream: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de soporte del 31B: https://github.com/iamwavecut/ninfer-all/commit/acdad409f6c32d5634d714767e05f7e1af96d536
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
