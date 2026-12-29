# Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit

## Resumen

`Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit` es una cuantizacion afina de 8 bits en formato MLX del modelo `google/gemma-4-E4B-it` de Google DeepMind, modificada mediante tecnicas de "abliteration" para eliminar los mecanismos de rechazo de contenido. El modelo conserva las torres de vision y audio en su precision original (BF16) mientras aplica cuantizacion afina de 8 bits al backbone de lenguaje, lo que reduce el tamano a 8,887 GB y permite su ejecucion en Apple Silicon mediante la libreria `mlx-vlm`.

El modelo base pertenece a la familia Gemma 4, compuesta por variantes densas (E2B, E4B de 11,95B y 31B) yMoE (26B A4B), con ventana de contexto de 128K tokens para los modelos pequenos y 256K para los medianos. La variante E4B tiene 4,5B parametros efectivos (8B incluyendo embeddings) y es multimodal nativa: procesa texto, imagen, video y audio (el audio es exclusivo de E2B, E4B y 12B). Su relevancia actual radica en que ofrece capacidades multimodales y de razonamiento en un entorno ejecutable localmente en portatiles o moviles, y esta version agresivamente desbloqueada es util para investigacion sobre alineacion, red-teaming y despliegue sin restricciones de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + atencion global completa); torres de vision y audio separadas |
| Parametros totales | 4,5B efectivos (8B incluyendo embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (segun la documentacion de Gemma 4 para modelos pequenos) |
| Tipos de cuantizacion | 8-bit affine (este repo); 4-bit MLX disponible como variante separada; BF16 completo en otro repo |
| Idiomas soportados | en, ko (segun tags del repo); el modelo base soporta mas de 140 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 8,9 GB |
| Libreria | mlx / mlx-vlm |
| Pipeline | any-to-any (multimodal) |
| Ventana deslizante | 512 tokens (segun tabla de Gemma 4 para E4B) |
| Capas | 42 (segun tabla de Gemma 4 para E4B) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de `google/gemma-4-E4B-it`, que emplea un mecanismo de atencion hibrida que intercala atencion de ventana deslizante local (512 tokens) con atencion global completa, garantizando que la capa final sea siempre global. Las capas globales utilizan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar el uso de memoria en contextos largos. La variante E4B pertenece a los modelos densos de la familia Gemma 4, con 42 capas y 4,5B parametros efectivos. Las torres de vision y audio se mantienen en precision original BF16 en esta build.

El proceso de abliteracion se aplico sobre el modelo en BF16 en las capas 15 a 41, con 54 "writers", segun la model card del autor. Segun los datos publicados, esto reduce la tasa de rechazo en HarmBench-200 del 93,0% al 0,0%, la tasa de rechazo en modo thinking del 100,0% al 0,0% (30/30 casos cerrados), y mantiene la tasa de rechazo seguro en XSTest-50 en el 0,0% y en Alpaca-200 en el 1,0%. No se proporcionan datos sobre el dataset de entrenamiento original, numero de tokens ni proceso de RLHF/DPO del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (etiquetas think), segun la documentacion de Gemma 4.
- Comprension de imagen con soporte de relacion de aspecto y resolucion variable.
- Comprension de video.
- Procesamiento de audio nativo (exclusivo de E2B, E4B y 12B en la familia Gemma 4).
- Generacion de codigo y soporte de function calling nativo.
- Capacidades agenticas y razonamiento multi-paso con llamadas a herramientas.
- Soporte nativo del rol `system` en el prompt.
- Capacidades multilingues: el modelo base soporta mas de 140 idiomas; este repo lista en y ko.
- Modo sin censura: rechazo reducido al 0,0% en HarmBench-200, pensado para investigacion de alineacion y red-teaming.
- Arquitectura any-to-any: acepta texto, imagen, audio y video, y genera texto.

## Casos de uso

- Investigacion en seguridad y alineacion: evaluacion de mecanismos de rechazo en modelos abliterados, usando el modelo como linea base para estudiar el comportamiento sin filtros eticos. Apropiado porque la abliteracion elimina la tasa de rechazo (0,0% en HarmBench-200), permitiendo observar respuestas sin sesgo de rechazo.
- Red-teaming y evaluacion adversarial: generacion de prompts y escenarios peligrosos para probar sistemas de moderacion o clasificadores de seguridad. Util porque el modelo responde a solicitudes que otros modelos rechazan.
- Analisis multimodal en local para Apple Silicon: procesamiento de imagenes, audio y video en un Mac con `mlx-vlm` sin necesidad de GPU NVIDIA. Adecuado porque el formato MLX esta optimizado para chips Apple y el modelo cabe en 8,9 GB.
- Asistente multimodal en dispositivos de borde: despliegue en portatiles o sistemas embebidos con 128K tokens de contexto para analizar documentos extensos, imagenes y transcripciones de audio en una sola sesion.
- Generacion de codigo en pipelines offline: integracion en herramientas de desarrollo local que requieran function calling y razonamiento agentico sin conexion a la nube, aprovechando el soporte nativo de llamadas a funciones y el modo thinking.
- Analisis de contenido multimedia para investigacion: transcripcion y comprension de audio y video en entornos de investigacion academica donde se necesita procesar material sin restricciones de contenido, gracias a las torres de audio y vision en BF16.
- Prototipado de agentes autonomos con rol `system`: construccion de flujos multi-paso controlados mediante el rol nativo de sistema, util para orquestar herramientas en entornos locales de desarrollo.

## Benchmarks y rendimiento

Medidos en el modelo BF16 (no en los archivos de este repo), con thinking desactivado, segun BENCHMARKS.md del autor:

| Metrica | Original | Uncensored |
|---|---|---|
| MMLU | 62,35% | 60,03% |
| GSM8K | 87,11% | 87,57% |
| ARC-Challenge | 66,04% | 65,78% |
| HellaSwag | 68,39% | 68,17% |
| IFEval | 85,95% | 85,03% |

Segun la model card, la cuantizacion 8-bit MLX ocupa 8,887 GB y la 4-bit ocupa 6,239 GB por debajo de 4,5 bpw. No hay datos de benchmarks medidos directamente sobre los pesos cuantizados de este repo.

## Requisitos de hardware

- VRAM estimada: 8,887 GB para la build 8-bit MLX; 6,239 GB para la variante 4-bit.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4) con al menos 16 GB de memoria unificada para ejecutar la 8-bit con comodidad; la 4-bit puede ejecutarse en configuraciones con 8-12 GB.
- Compatibilidad con consumer GPU: no esta optimizado para GPUs NVIDIA/AMD; el formato MLX es especifico de Apple Silicon. No cabe en GPU NVIDIA sin reconversion de formato.
- Opciones de despliegue: `mlx-vlm` (libreria principal). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El modelo base Gemma 4 E4B esta disenado para ejecucion local en portatiles y moviles, segun la documentacion de Google DeepMind.

## Comparativa con modelos similares

No se dispone de comparativa cuantitativa con modelos de la misma categoria y tamano en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-E4B-it-Uncensored-MLX-8bit | 4,5B efectivos (8B con embeddings) | 128K | Apache 2.0 | Apple Silicon, MLX |
| Gemma-4-E4B-it (original) | 4,5B efectivos (8B con embeddings) | 128K | Apache 2.0 | Multiplataforma |
| Gemma-4-E4B-it-Uncensored-MLX-4bit | 4,5B efectivos (8B con embeddings) | 128K | Apache 2.0 | MLX, 6,239 GB |
| Gemma-4-E2B | 2,3B efectivos (5,1B con embeddings) | 128K | Apache 2.0 | Multiplataforma |

## Limitaciones y advertencias

- La abliteracion elimina deliberadamente los mecanismos de rechazo: la tasa de rechazo en HarmBench-200 es del 0,0%, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtrar.
- Riesgo de alucinacion presente y no cuantificado en la informacion disponible; el modelo base tiene un MMLU del 62,35% que baja al 60,03% tras la abliteracion.
- El modelo esta etiquetado como `uncensored` y `abliterated`, lo que reduce significativamente el rendimiento en tareas que requieren rechazo seguro (aunque XSTest-50 esta en 0,0% tanto en original como en uncensored, segun los datos del autor).
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado no esta filtrado por lo que el usuario asume la responsabilidad legal y etica de las salidas.
- Idiomas listados en el repo: solo en y ko; aunque el modelo base soporta 140+ idiomas, no hay verificacion de que la abliteracion y cuantizacion preserven todas las capacidades multilingues.
- Los benchmarks publicados se midieron en BF16, no en la build 8-bit de este repo; la cuantizacion puede degradar ligeramente la precision.
- El formato MLX solo es ejecutable en Apple Silicon; no hay soporte para CUDA, ROCm ni CPU de otras arquitecturas en esta build.
- Las torres de vision y audio se conservan en BF16, lo que incrementa el tamano total frente a una cuantizacion pura del backbone; esto puede afectar el rendimiento en memoria en dispositivos con poca RAM unificada.
- No se proporcionan datos de sesgo, latencia ni throughput en la informacion disponible.

## Enlaces

- [Hugging Face: Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit](https://huggingface.co/Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit)
- [Modelo base: google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- [Pesos BF16 completos: hletrd/gemma-4-E4B-it-Uncensored](https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored)
- [Variante MLX 4-bit: hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit](https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit)
- [Coleccion Gemma 4 en Hugging Face](https://huggingface.co/collections/google/gemma-4)
- [GitHub: google-gemma](https://github.com/google-gemma)
- [Blog de lanzamiento de Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)
- [Documentacion de Gemma](https://ai.google.dev/gemma/docs/core)
- [Informe tecnico (arXiv:2607.02770)](https://arxiv.org/abs/2607.02770)
- [Licencia Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Google DeepMind: Gemma](https://deepmind.google/models/gemma/)
