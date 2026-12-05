# TokenAI-zer/Inkling-2-Mini-Uncensored-oQ6-mtp

## Resumen

Inkling-2-Mini-Uncensored-oQ6-mtp es una cuantización no oficial en formato oMLX del modelo Inkling 2 Mini Uncensored de OpenUncensored, que a su vez es una versión abliterada del Inkling 2 Mini de Thinking Machines. Está empaquetada específicamente para Apple Silicon mediante la librería MLX, e incluye el codificador de visión y el borrador DSpark (`mtp.safetensors`) que oMLX Lightning MTP utiliza para decodificación especulativa. No se distribuye en GGUF ni en PyTorch: es un repositorio safetensors MLX.

El modelo subyacente es un MoE multimodal con arquitectura de bucles (Inkling2LoopForConditionalGeneration): 24 capas, de las cuales las capas 6 a 17 se ejecutan tres veces por token, tamaño oculto de 2304 y 128 expertos enrutados con top-8. Cuenta con 26.389 millones de parámetros totales y unos 3.400 millones de parámetros activos, admite entrada de texto e imagen y declara un límite de contexto de 1.048.576 tokens en su configuración.

La relevancia de esta ficha radica en que combina tres factores poco habituales: cuantización agresiva (5,224 bits efectivos por peso) manteniendo intactos los expertos NVFP4 originales, decodificación especulativa integrada mediante el borrador DSpark y un proceso de abliteración que elimina los rechazos del modelo base. Todo ello en un directorio de 16,66 GiB apto para equipos Apple Silicon con memoria unificada amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (MoE con bucles, transformer multimodal) |
| Parametros totales | 26.389 millones (26,389B) |
| Parametros activos | 3.400 millones (3,4B) |
| Longitud de contexto | 1.048.576 tokens en config; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | oQ6: expertos NVFP4 grupo 16 (capas 0-19, sin cambios), expertos affine 6-bit grupo 64 (capas 20-23, recuantizados desde MXFP8), atención/embedding/cabeza de vocabulario affine 8-bit grupo 64; visión y borrador en BF16; router y controladores de bucle en FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (4 shards de pesos + `mtp.safetensors`), librería mlx |

## Arquitectura y entrenamiento

La arquitectura es un mezcla de expertos multimodal con mecanismo de bucle: 24 capas totales, con las capas 6 a 17 repetidas tres veces por token generado, tamaño oculto de 2304 y 128 expertos enrutados con activación top-8. El modelo procesa texto e imagen (pipeline image-text-to-text) e incorpora un codificador de visión de 0,318B de parámetros. El checkpoint original de Thinking Machines ya venía con los expertos enrutados cuantizados de fábrica: NVFP4 en las capas 0 a 19 y MXFP8 en las capas 20 a 23.

La abliteración aplicada por OpenUncensored consistió en una ablación direccional sobre las 20 proyecciones de salida de atención en BF16 (`attn.wo_ud`, capas 4 a 23). Los expertos, el codificador de visión y el borrador DSpark permanecen byte a byte idénticos al original. Sobre esa base, esta variante oQ6 recuantiza únicamente los expertos MXFP8 de las capas 20 a 23 a affine 6-bit, deja los NVFP4 intactos (sin añadir error de cuantización) y mantiene atención, embedding y cabeza de vocabulario en affine 8-bit. El borrador DSpark (3 capas, 54 tensores, BF16) se copia sin modificar y habilita la decodificación especulativa de oMLX Lightning MTP. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generación de texto conversacional y razonamiento, con soporte de modo thinking y `reasoning_effort` configurable.
- Comprensión de imágenes (image-text-to-text) mediante el codificador de visión incluido.
- Razonamiento multi-paso y capacidades de agente, potenciadas por el contexto declarado de hasta 1M tokens.
- Decodificación especulativa nativa a través del borrador DSpark integrado, con tasas de aceptación reportadas de en torno al 71% en una prueba corta.
- Ejecución local en Apple Silicon mediante MLX y oMLX 0.8.1 o superior (la build se generó con 0.8.2).
- Modelo abliterado: no presenta rechazos ante prompts dañinos según la model card del base (0 de 32 rechazos en modo chat y thinking).
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens declarados) ejecutándose íntegramente en memoria unificada de Apple Silicon, sin depender de la nube.
- Análisis de documentos extensos con imágenes: al aceptar entrada image-text-to-text y contexto de un millón de tokens, resulta adecuado para procesar informes, contratos o papers con figuras y tablas en una sola pasada.
- Generación de código asistida en local: con 3,4B de parámetros activos y decodificación especulativa, ofrece velocidades de 60-65 tok/s en un M5 Max, suficiente para autocompletado y refactorización interactiva en el editor.
- Investigación sobre alineación y seguridad: al ser una versión abliterada con métricas reportadas de rechazo cero, sirve para estudiar el comportamiento de modelos sin capas de rechazo en entornos controlados.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking y el contexto largo permiten cadenas de razonamiento extensas con tool calling en flujos de automatización locales.
- Evaluación de cuantizaciones: las tres variantes oQ4/oQ6/oQ8 permiten comparar el impacto de la recuantización de los expertos MXFP8 sobre calidad y velocidad en el mismo hardware.
- Despliegue de demonstraciones offline: al caber en 16,66 GiB, se puede distribuir como aplicación de escritorio para Mac con inferencia totalmente local y sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad post-cuantización en la información disponible. La model card indica explícitamente que estas variantes no tienen benchmarks publicados tras la cuantización. Los únicos datos del modelo base abliterado son MMLU 78,95% → 79,47% y 0 de 32 rechazos en prompts dañinos, medidos sobre el checkpoint fuente.

| Metrica | oQ4-mtp | oQ6-mtp | oQ8-mtp |
|---|---|---|---|
| Directorio del modelo | 15,71 GiB (16,87 GB) | 16,66 GiB (17,89 GB) | 17,49 GiB (18,78 GB) |
| Bits efectivos/peso (LM + visión) | 4,915 | 5,224 | 5,494 |
| Expertos capas 20-23 | affine 4-bit | affine 6-bit | MXFP8 (fuente) |
| Expertos capas 0-19 | NVFP4 | NVFP4 | NVFP4 |
| Velocidad de decodificación (prueba corta) | 65,8 tok/s | 62,8 tok/s | 61,7 tok/s |

La prueba de velocidad se realizó una sola vez en un Apple M5 Max de 128 GB con oMLX 0.8.2, Lightning MTP activado, un prompt de código de 41 tokens y entre 300 y 570 tokens generados con `reasoning_effort: low`. No es un benchmark formal: la velocidad varía con la longitud de contexto, el prompt y la tasa de aceptación del borrador.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el directorio completo ocupa 16,66 GiB (17,89 GB); se recomienda al menos 24-32 GB de memoria unificada para dejar margen al contexto y al borrador.
- Hardware objetivo: Apple Silicon exclusivamente, al ser un repositorio MLX. Probado en Apple M5 Max de 128 GB.
- No es compatible con GPU NVIDIA ni AMD en su formato actual; para esas plataformas existe el GGUF de Abiray o el checkpoint fuente en safetensors.
- Cabe en equipos consumer Apple Silicon de gama alta (M-series Pro, Max y Ultra) con memoria suficiente; no en configuraciones de 16 GB.
- Despliegue: requiere oMLX 0.8.1 o superior (build generada con 0.8.2). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 62,8 tok/s de decodificación en la prueba corta citada, con aproximadamente 71% de aceptación del borrador y decodificación especulativa activada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-oQ6-mtp (esta ficha) | 26,4B totales / 3,4B activos | 1.048.576 | MLX safetensors | Apache 2.0 | Abliterado, con borrador DSpark, 62,8 tok/s en M5 Max |
| Inkling-2-Mini-Uncensored (OpenUncensored) | 26,4B totales / 3,4B activos | 1.048.576 | safetensors (NVFP4/MXFP8/BF16) | Apache 2.0 | Checkpoint fuente sin recuantizar; MMLU 79,47% reportado |
| Inkling-2-Mini-Uncensored-GGUF (Abiray) | 26,4B totales / 3,4B activos | 1.048.576 | GGUF | Apache 2.0 | Misma abliteración para llama.cpp y Ollama |
| Inkling-2-Mini-oQ4e-mtp (mlx-community) | 26,4B totales / 3,4B activos | 1.048.576 | MLX safetensors | Apache 2.0 | Versión original sin abliterar |

## Limitaciones y advertencias

- Modelo abliterado: la eliminación de rechazos implica que puede generar contenido dañino, ofensivo o inseguro sin filtros; no es apto para despliegues públicos sin moderación externa.
- Solo inglés: la model card declara únicamente el idioma `en`; el rendimiento en castellano no está garantizado ni documentado.
- Sin benchmarks post-cuantización: la cuantización es con pérdida y no se han publicado evaluaciones de calidad tras la recuantización de los expertos MXFP8 de las capas 20 a 23.
- Riesgo de alucinación: no se documentan métricas de fidelidad factual ni de calibración; como todo modelo generativo, puede inventar datos, especialmente en contextos largos.
- Contexto declarado frente a contexto usable: aunque la configuración indica 1.048.576 tokens, la model card advierte que el contexto utilizable depende de la memoria disponible; en la práctica será mucho menor en equipos de consumo.
- Compatibilidad restringida: requiere oMLX 0.8.1+ y Apple Silicon; no funciona en CUDA, ROCm ni en runtimes estándar de PyTorch.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Thinking Machines ni a OpenUncensored; la atribución de la abliteración corresponde a OpenUncensored.
- El borrador DSpark y el codificador de visión permanecen en BF16, por lo que el ahorro de memoria se concentra en el modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/Inkling-2-Mini-Uncensored-oQ6-mtp
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante oQ4: https://huggingface.co/TokenAI-zer/Inkling-2-Mini-Uncensored-oQ4-mtp
- Variante oQ8: https://huggingface.co/TokenAI-zer/Inkling-2-Mini-Uncensored-oQ8-mtp
- GGUF de la misma abliteración: https://huggingface.co/Abiray/Inkling-2-Mini-Uncensored-GGUF
- Original sin abliterar en oMLX: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
