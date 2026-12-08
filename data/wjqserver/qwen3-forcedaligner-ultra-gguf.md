# wjqserver/Qwen3-ForcedAligner-Ultra-GGUF

## Resumen

Qwen3-ForcedAligner-Ultra-GGUF es una conversión al formato GGUF del modelo Qwen3-ForcedAligner-Ultra, un modelo especializado en alineación forzada (forced alignment) de audio y texto construido sobre la arquitectura Qwen3. El repositorio lo publica el usuario wjqserver y deriva del trabajo original de 17slever17, con una conversión intermedia a GGUF realizada por cstr. El modelo cuenta con 917.755.024 parámetros (aproximadamente 918 millones), lo que lo sitúa en la gama de modelos pequeños optimizados para una tarea concreta.

La relevancia de esta ficha radica en que empaqueta el modelo base junto con tres cuantizaciones (F16, Q8_0 y Q4_K) y una cabeza local opcional de refinamiento de fronteras en F32. Está pensado para integrarse en el ecosistema CrispASR mediante la función `crispasr_align_words_ultra_abi`, lo que lo hace útil para pipelines de transcripción y subtitulado que necesitan marcas temporales precisas a nivel de palabra.

Al tratarse de un modelo de tarea específica y no de un modelo conversacional general, sus capacidades se limitan a la alineación audio-texto. La licencia Apache-2.0 facilita su uso comercial, aunque la información pública disponible sobre entrenamiento, idiomas y benchmarks es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (transformer); tarea de forced alignment |
| Parametros totales | 917.755.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K; cabeza local en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Qwen3, un transformer decoder-only, pero está especializado en la tarea de alineación forzada: dado un audio y su transcripción, produce las marcas temporales de cada palabra. El repositorio no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que estos datos no están disponibles.

La innovación técnica destacable de esta conversión es la inclusión de una cabeza local opcional de refinamiento de fronteras (`head/ultra-local-head-f32.gguf`), que debe mantenerse obligatoriamente en F32 porque el cargador de CrispASR exige todos sus tensores en `GGML_TYPE_F32`. Esta cabeza ocupa solo unos 1,6 MB y se usa junto con el alineador base a través de la ABI `crispasr_align_words_ultra_abi`. Las cuantizaciones se generaron con CrispASR `v0.8.56` mediante `crispasr-quantize`, y la receta Q4_K de CrispASR mantiene los tensores sensibles en un tipo superior para preservar precisión.

## Capacidades

- Alineación forzada de audio y texto: genera marcas temporales a nivel de palabra para una transcripción dada.
- Refinamiento de fronteras mediante la cabeza local opcional en F32.
- Integración con el ecosistema CrispASR a través de una ABI específica.
- Ejecución en formato GGUF con cuantizaciones que van de F16 (sin pérdida) a Q4_K (reducido).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documentan capacidades multilingües ni modos especiales de pensamiento.

## Casos de uso

- Subtitulado automático con marcas temporales por palabra: el modelo recibe el audio y la transcripción y devuelve los tiempos de cada palabra, lo que permite generar subtítulos sincronizados de forma precisa.
- Sincronización de guiones en producción audiovisual: útil para alinear un guion con una locución y detectar desviaciones o pausas.
- Análisis fonético y lingüístico: la alineación a nivel de palabra sirve como base para estudiar duraciones, pausas y ritmo en corpus de habla.
- Indexación y búsqueda en archivos de audio: con marcas temporales fiables se puede buscar una palabra concreta y saltar al instante exacto del audio.
- Evaluación de sistemas ASR: comparar la salida de un sistema de reconocimiento con una transcripción de referencia mediante alineación forzada.
- Pipelines de transcripción en local: al estar en GGUF y con cuantización Q4_K, puede desplegarse en entornos con recursos limitados usando CrispASR, sin depender de servicios en la nube.
- Generación de datasets de entrenamiento para ASR: la alineación precisa permite crear pares audio-texto con etiquetas temporales de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona un archivo `COMPARISON.md` que mide cada cuantización frente al F16, pero no se proporcionan cifras en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 918 millones de parámetros, el F16 requiere aproximadamente 1,8 GB solo en pesos; Q8_0 alrededor de 1 GB y Q4_K en torno a 0,6 GB, más overhead de contexto y de la cabeza F32 (1,6 MB).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para F16; las cuantizaciones Q8_0 y Q4_K permiten ejecución en GPUs de gama baja.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida para las cuantizaciones más agresivas.
- Opciones de despliegue: el repositorio está orientado a CrispASR; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el modelo base Qwen3-ForcedAligner-Ultra (17slever17) y la conversión intermedia de cstr son los antecesores directos, con la misma licencia Apache-2.0. No se conocen alternativas de alineación forzada comparables en la información disponible.

## Limitaciones y advertencias

- Modelo de tarea específica: no es un modelo conversacional ni de propósito general; solo realiza alineación forzada.
- Información de entrenamiento, idiomas y contexto no documentada, lo que dificulta evaluar su robustez fuera del dominio previsto.
- Riesgo de alucinación en las marcas temporales si el audio y la transcripción no coinciden o si hay ruido.
- La cabeza local debe permanecer en F32; convertirla a otro tipo rompe la carga en CrispASR.
- Dependencia del ecosistema CrispASR: la integración está pensada para su ABI y no se documentan otros runners.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la procedencia del modelo base y sus condiciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/wjqserver/Qwen3-ForcedAligner-Ultra-GGUF
- Modelo base: https://huggingface.co/17slever17/Qwen3-ForcedAligner-Ultra
- Conversión intermedia GGUF: https://huggingface.co/cstr/qwen3-forced-aligner-ultra-GGUF
