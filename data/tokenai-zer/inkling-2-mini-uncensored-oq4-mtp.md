# TokenAI-zer/Inkling-2-Mini-Uncensored-oQ4-mtp

## Resumen

Inkling-2-Mini-Uncensored-oQ4-mtp es una cuantización no oficial en formato oMLX oQ4 del modelo Inkling 2 Mini Uncensored, publicado por el usuario TokenAI-zer. El modelo base es una versión "abliterated" (sin rechazos) de Inkling 2 Mini, desarrollado originalmente por Thinking Machines. Esta variante está diseñada específicamente para ejecutarse en Apple Silicon mediante la librería oMLX, e incluye el codificador de visión y el borrador DSpark para decodificación especulativa.

Se trata de un modelo de mezcla de expertos (MoE) multimodal con 26.400 millones de parámetros totales y aproximadamente 3.400 millones activos por token. La arquitectura Inkling2LoopForConditionalGeneration incorpora 24 capas, con las capas 6 a 17 ejecutándose tres veces por token (arquitectura "looped"), un tamaño oculto de 2304 y 128 expertos enrutados con top-8. El contexto declarado en la configuración alcanza 1.048.576 tokens, aunque el contexto usable depende de la memoria disponible.

La relevancia de esta ficha radica en que combina tres características poco habituales: cuantización agresiva (4,915 bits efectivos por peso) para hardware de consumo Apple, capacidades multimodales (texto e imagen) y decodificación especulativa integrada mediante el borrador DSpark. El modelo está liberado bajo licencia Apache 2.0, aunque el autor no tiene afiliación con Thinking Machines ni con OpenUncensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (MoE con bucle, multimodal texto-imagen) |
| Parametros totales | 26.388.646.400 (26,39B) |
| Parametros activos | Aproximadamente 3,4B por token |
| Longitud de contexto | 1.048.576 tokens en configuración; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | oQ4: expertos de capas 20-23 en affine 4-bit (grupo 64, recuantizados desde MXFP8); expertos de capas 0-19 en NVFP4 (grupo 16, sin cambios); atención, embedding y cabeza de vocabulario en affine 8-bit (grupo 64); visión y borrador en BF16; router y controladores de bucle en FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 4 archivos de pesos más `mtp.safetensors`; no es GGUF ni PyTorch |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con una innovación estructural denominada "looped": las capas 6 a 17 se ejecutan tres veces por token, lo que aumenta la profundidad efectiva sin incrementar el número de parámetros. El modelo cuenta con 24 capas, tamaño oculto de 2304 y 128 expertos enrutados con activación top-8. Incorpora un codificador de visión (0,318B de parámetros) que permite la entrada de imágenes, y un borrador DSpark de 3 capas y 54 tensores en BF16, copiado byte a byte del modelo fuente, que habilita la decodificación especulativa mediante oMLX Lightning MTP.

El modelo fuente, Inkling 2 Mini, fue entrenado por Thinking Machines y posteriormente modificado por OpenUncensored mediante ablación direccional aplicada únicamente a las 20 proyecciones de salida de atención en BF16 (`attn.wo_ud`, capas 4 a 23). Los expertos, el codificador de visión y el borrador DSpark permanecen idénticos al original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la información proporcionada.

La cuantización oQ4 preserva los expertos NVFP4 originales de las capas 0 a 19 sin recodificarlos, evitando así error de cuantización adicional en ellos. Solo los expertos MXFP8 de las capas 20 a 23 se recuantizan a affine 4-bit. La distribución de bits efectivos por peso es de 4,915 para el modelo de lenguaje y visión, y 5,047 incluyendo el borrador DSpark.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Procesamiento de imágenes como entrada (pipeline image-text-to-text) mediante el codificador de visión integrado.
- Razonamiento multi-paso con modo de pensamiento (thinking mode), con parámetro `reasoning_effort` configurable (por ejemplo, `low`).
- Generación de código, según el ejemplo de prompt de codificación incluido en la model card.
- Decodificación especulativa mediante el borrador DSpark (MTP), que acelera la generación en oMLX Lightning MTP.
- Capacidades multimodales combinadas de texto e imagen.
- Modelo "uncensored"/abliterated: sin rechazos en prompts dañinos según la model card del modelo base (0 de 32 rechazos en modo chat y thinking).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens en configuración) ejecutándose íntegramente en un Mac con chip M-series y memoria unificada suficiente, sin necesidad de GPU dedicada.
- Análisis de documentos e imágenes: gracias al codificador de visión y a la ventana de contexto extendida, permite procesar capturas, diagramas o páginas escaneadas junto con texto largo en una sola pasada.
- Generación de código en local: el modelo acepta prompts de codificación y puede integrarse en flujos de trabajo de desarrollo en máquinas Apple, con decodificación especulativa que mejora el throughput en tareas de generación corta y media.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin rechazos, comparando respuestas con la versión original no modificada (mlx-community/Inkling-2-Mini-oQ4e-mtp) en experimentos controlados.
- Prototipado rápido de aplicaciones multimodales: al ser un repositorio MLX safetensors con licencia Apache 2.0, facilita la experimentación en entornos de investigación sin depender de infraestructura cloud.
- Evaluación de cuantización: las tres variantes (oQ4, oQ6, oQ8) permiten comparar el impacto de distintos niveles de cuantización sobre la calidad y la velocidad en el mismo hardware, útil para estudiar compromisos precisión-rendimiento.
- Despliegue en entornos con memoria unificada limitada: con 15,71 GiB de directorio completo, cabe en equipos Apple con 32 GB o más de memoria unificada, ampliando el acceso a modelos MoE de 26B a hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta variante cuantizada en la información disponible. La model card indica explícitamente que estas variantes no tienen resultados de benchmarks posteriores a la cuantización.

El modelo base (OpenUncensored/Inkling-2-Mini-Uncensored) reporta en su propia model card MMLU de 78,95% a 79,47% y 0 de 32 rechazos en prompts dañinos, tanto en modo chat como en modo thinking.

En cuanto a rendimiento de decodificación, la model card proporciona una única medición de prueba de humo:

| Variante | Velocidad de decodificación (tok/s) | Condiciones |
|---|---|---|
| oQ4-mtp | 65,8 | Apple M5 Max (128 GB), oMLX 0.8.2, Lightning MTP activado, prompt de codificación de 41 tokens, 300-570 tokens generados, `reasoning_effort: low`, ~71% de tokens borrador aceptados |
| oQ6-mtp | 62,8 | Mismas condiciones |
| oQ8-mtp | 61,7 | Mismas condiciones |

El autor advierte que se trata de una única ejecución corta, no de un benchmark, y que la velocidad varía con la longitud del contexto, el prompt y la tasa de aceptación del borrador.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 15,71 GiB (16,87 GB) para el directorio completo del modelo; 15,10 GiB (16,21 GB) en 4 archivos safetensors más 0,59 GiB (0,64 GB) del borrador `mtp.safetensors`.
- Hardware objetivo: Apple Silicon exclusivamente (formato MLX). Requiere oMLX 0.8.1 o superior; la build se realizó con oMLX 0.8.2.
- Cabe en GPU de consumo: no aplica a GPU NVIDIA/AMD; está diseñado para memoria unificada de Apple. Con 16,87 GB de modelo, requiere equipos con al menos 32 GB de memoria unificada para dejar margen al contexto y al runtime.
- GPU recomendadas: chips Apple M-series con memoria unificada suficiente (la medición de referencia se realizó en un M5 Max de 128 GB). No compatible con CUDA.
- Opciones de despliegue: oMLX (con Lightning MTP para decodificación especulativa). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato; para GGUF existe la variante Abiray/Inkling-2-Mini-Uncensored-GGUF.
- Latencia y throughput: 65,8 tok/s en oQ4-mtp según la prueba de humo descrita, con ~71% de aceptación del borrador y `reasoning_effort: low`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-oQ4-mtp (este) | 26,39B totales, ~3,4B activos | 1.048.576 tokens (config) | oQ4, 4,915 bits/peso efectivos | Apache 2.0 | MLX safetensors | Incluye borrador DSpark; 65,8 tok/s en M5 Max |
| Inkling-2-Mini-Uncensored-oQ6-mtp | 26,39B totales, ~3,4B activos | 1.048.576 tokens (config) | oQ6, 5,224 bits/peso efectivos | Apache 2.0 | MLX safetensors | Expertos capas 20-23 en affine 6-bit; 62,8 tok/s |
| Inkling-2-Mini-Uncensored-oQ8-mtp | 26,39B totales, ~3,4B activos | 1.048.576 tokens (config) | oQ8, 5,494 bits/peso efectivos | Apache 2.0 | MLX safetensors | Expertos capas 20-23 en MXFP8 sin cambios; 61,7 tok/s |
| OpenUncensored/Inkling-2-Mini-Uncensored (fuente) | 26,39B totales, ~3,4B activos | 1.048.576 tokens (config) | NVFP4/MXFP8/BF16 | Apache 2.0 | Safetensors | Checkpoint fuente sin cuantización oQ; MMLU 79,47% reportado |
| mlx-community/Inkling-2-Mini-oQ4e-mtp | 26,39B totales, ~3,4B activos | 1.048.576 tokens (config) | oQ4e | Apache 2.0 | MLX safetensors | Versión original no abliterated en formato oMLX |

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: ha sido modificado para eliminar rechazos, lo que implica que puede generar contenido dañino, sesgado o inapropiado sin filtros. No es adecuado para aplicaciones de producción orientadas al público sin capas adicionales de moderación.
- La ablación direccional se aplicó solo a las proyecciones de salida de atención (capas 4 a 23); el resto del modelo es idéntico al original, por lo que los sesgos del modelo base persisten.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual para esta variante cuantizada.
- La cuantización es con pérdida (lossy) y no hay resultados de benchmarks posteriores a la cuantización, por lo que se desconoce la degradación exacta de calidad respecto al checkpoint fuente.
- Idiomas soportados: únicamente inglés según el campo `language`; el rendimiento en castellano no está garantizado ni documentado.
- Contexto: aunque la configuración declara 1.048.576 tokens, el contexto usable real depende de la memoria disponible en el dispositivo; no se especifica la degradación de calidad con contextos muy largos.
- Compatibilidad limitada: requiere oMLX 0.8.1 o superior y hardware Apple Silicon; no funciona en CUDA ni en la mayoría de runtimes de inferencia estándar (vLLM, TGI, llama.cpp, Ollama).
- Licencia Apache 2.0 permite uso comercial, pero el autor no está afiliado a Thinking Machines ni a OpenUncensored; la atribución corresponde a esos desarrolladores.
- El rendimiento de decodificación reportado (65,8 tok/s) proviene de una única prueba de humo, no de un benchmark reproducible; la velocidad real puede diferir sustancialmente según contexto, prompt y tasa de aceptación del borrador.
- El borrador DSpark y el codificador de visión permanecen en BF16, por lo que no se benefician de la reducción de memoria de la cuantización.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/TokenAI-zer/Inkling-2-Mini-Uncensored-oQ4-mtp
- Variante oQ6: https://huggingface.co/TokenAI-zer/Inkling-2-Mini-Uncensored-oQ6-mtp
- Variante oQ8: https://huggingface.co/TokenAI-zer/Inkling-2-Mini-Uncensored-oQ8-mtp
- Modelo base (checkpoint fuente): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de la misma abliteración: https://huggingface.co/Abiray/Inkling-2-Mini-Uncensored-GGUF
- Versión original no abliterated en oMLX: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
