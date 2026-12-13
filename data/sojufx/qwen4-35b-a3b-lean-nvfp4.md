# sojufx/Qwen4-35B-A3B-Lean-NVFP4

## Resumen

Qwen4-35B-A3B-Lean-NVFP4 es un checkpoint derivado del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario sojufx. Se trata de un merge experimental de tres modelos Apache-2.0 (el base Qwen, la cuantización NVFP4 de RadixArk y el fine-tune Swift de UkisAI) recuantizado específicamente para una única NVIDIA DGX Spark con GPU GB10. El objetivo declarado es reducir la longitud del razonamiento del modelo en aproximadamente un 35% manteniendo la precisión en tareas de agentes, código y matemáticas.

La receta técnica consiste en sustituir únicamente las 130 tensores de atención (90 de linear-attention y 40 de full-attention) del fine-tune Swift, convertidos a MXFP8, sobre una base NVFP4 de los expertos enrutados y MXFP8 de las capas densas y la cabeza de salida. Los pesos de los expertos se mantienen en NVFP4 de RadixArk, byte-idénticos, para preservar el rendimiento del formato de 4 bits en hardware Blackwell.

Es relevante ahora porque propone una estrategia de "poda de pensamiento" vía merge selectivo de capas de atención, sin reentrenar, y porque está optimizado para un nodo de escritorio con memoria unificada (DGX Spark), un escenario de despliegue local de modelos MoE grandes que gana interés con el hardware GB10. El modelo tiene 56.823 millones de parámetros totales y pipeline image-text-to-text, por lo que conserva capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (linear-attention + full-attention); familia qwen4_moe |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 mil millones activos, dato no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP8 (tensores de atención, capas densas y cabeza de salida); repo etiquetado como 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería sglang) |
| Tamano del repo | 45,1 GB |
| Hardware objetivo | NVIDIA DGX Spark (GB10), memoria unificada |
| Decodificacion especulativa | compatible con drafter RadixArk/Qwen4-35B-A3B-Dflash2 |
| Servidor recomendado | SGLang con parches de la receta del autor |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atención híbrida que combina capas de linear-attention y capas de full-attention. Este checkpoint no entrena desde cero: parte de la cuantización NVFP4 de RadixArk (expertos enrutados en FP4, byte-idénticos al original) y de las capas densas y cabeza de salida en MXFP8. Sobre esa base, el autor sustituye 130 tensores de atención provenientes del fine-tune Swift-Qwen4-35B-A3B de UkisAI, previamente convertidos de BF16 a MXFP8 con su propio conversor.

La innovación no está en el entrenamiento sino en la construcción por merge selectivo: el autor comparó tensor a tensor el fine-tune Swift contra el base para localizar dónde reside la reducción de razonamiento y concluyó que los cambios relevantes para agentes están en las capas de atención. Al conservar los expertos originales en NVFP4 y sustituir solo la atención, mantiene el formato rápido de 4 bits en la mayor parte de los pesos. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking mode), con un modo "efficient-thinking" que reduce la longitud del razonamiento.
- Generación de código: evaluado con funciones Python ejecutadas contra tests (48/48 en la eval del autor).
- Razonamiento aritmético y matemático, con y sin thinking.
- Tool calling / function calling: 60/60 en la eval del autor.
- Capacidades multimodales image-text-to-text (pipeline declarado), con soporte de prompts largos (~16K tokens en la eval).
- Uso en agentes multi-paso, con la advertencia de reenviar el `reasoning_content` previo en cada turno para que el modelo no deje de razonar.
- Decodificación especulativa compatible con el drafter Dflash2 para acelerar la inferencia.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes autónomos en local sobre DGX Spark: el modelo está pensado para ejecutarse en un único nodo GB10 con SGLang y decodificación especulativa, lo que permite desplegar un agente con tool calling (60/60 en la eval) sin depender de la nube.
- Automatización de código en pipelines: dado su rendimiento en funciones Python verificadas contra tests, puede integrarse en flujos de generación y validación de código donde la latencia importa.
- Asistentes con contexto largo: la eval incluye prompts de ~16K tokens con código oculto, lo que lo hace adecuado para tareas de búsqueda y extracción sobre documentos extensos.
- Razonamiento con coste controlado: el modo efficient-thinking reduce el número medio de tokens de razonamiento de 294 a 192, lo que abarata tareas de razonamiento aritmético en producción.
- Procesamiento de imágenes y texto: al ser image-text-to-text, sirve para tareas de descripción, extracción o respuesta sobre capturas y documentos escaneados.
- Prototipado e investigación de técnicas de merge: el checkpoint y su receta sirven como referencia reproducible para estudiar cómo afecta la sustitución selectiva de capas de atención al comportamiento de razonamiento.
- Despliegue con múltiples usuarios concurrentes: el autor reporta throughput con 1, 2 y 4 usuarios simultáneos y `--max-running-requests 4`, útil para pequeños equipos internos.

## Benchmarks y rendimiento

Resultados reportados por el autor en una única DGX Spark, mismo servidor y solo cambiando el checkpoint. No son benchmarks estándar publicados de forma independiente.

| Prueba | Base (RadixArk NVFP4 + MXFP8) | Este modelo |
|---|---|---|
| Velocidad código (tokens/s, 1/2/4 usuarios) | 249,5 / 426,4 / 658,0 | 256,9 / 444,2 / 659,6 |
| Velocidad prosa (tokens/s, 1/2/4 usuarios) | 115,0 / 168,0 / 234,7 | 114,9 / 169,0 / 253,6 |
| Tokens de razonamiento medios (10 problemas) | 294 | 192 (−35%) |
| Aritmética sin thinking | 128/300 | 128/300 |
| Aritmética con thinking | 57/60 | 59/60 |
| Funciones Python contra tests | 48/48 | 48/48 |
| Tool calls | 60/60 | 60/60 |
| Código oculto en prompts ~16K | 20/20 | 19/20 |
| Total eval (488 prompts) | 313 | 314 |

El único fallo adicional (19/20) se atribuye a que el código correcto venía envuelto en negrita y el evaluador lo rechazó. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 45,1 GB; está diseñado para la memoria unificada de una DGX Spark (GB10), no para GPU discretas convencionales.
- GPU recomendadas: NVIDIA DGX Spark (GB10) como objetivo principal. Para otras GPU Blackwell con soporte NVFP4 podría adaptarse, pero no está documentado.
- GPU de consumo: no se indica compatibilidad con RTX 4090 u otras consumer; el formato NVFP4 y la librería SGLang con parches limitan el despliegue.
- Opciones de despliegue: SGLang con los parches de la receta del autor, más el drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificación especulativa. No se mencionan llama.cpp, Ollama ni TGI.
- Throughput: hasta ~659,6 tokens/s en código con 4 usuarios concurrentes y ~253,6 tokens/s en prosa con 4 usuarios, según el autor.
- Configuración: `--max-running-requests 4` en SGLang.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Lean-NVFP4 (este) | ~56,8 mil M | no disponible | NVFP4 + MXFP8 | Apache-2.0 | Merge de atención, orientado a DGX Spark |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 | Apache-2.0 | Modelo original de Qwen |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | NVFP4 | Apache-2.0 | Cuantización de referencia usada como base |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | BF16 | Apache-2.0 | Fine-tune con razonamiento más corto; origen de los tensores de atención |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado y experimental: es un merge de tres checkpoints, no un modelo entrenado de forma independiente; los resultados provienen de la eval propia del autor (488 prompts) y no de una evaluación externa.
- Requiere infraestructura específica: SGLang con parches propios y el drafter Dflash2; no es un checkpoint plug-and-play en otros servidores.
- Dependencia del formato NVFP4/MXFP8: fuera de hardware Blackwell (GB10) el soporte puede ser limitado o inexistente.
- Comportamiento en agentes: si el cliente no reenvía el `reasoning_content` previo en cada turno, el modelo deja de razonar tras unos pasos; es un requisito de integración crítico.
- Riesgo de alucinación: no se documenta ninguna mitigación específica; como todo modelo generativo, puede producir contenido incorrecto, especialmente en prompts largos.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingüe.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero el autor remite a `LICENSE` y `NOTICE` del repo; conviene revisar los términos de los modelos base y del fine-tune Swift.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparación objetiva con otras familias.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/sojufx/Qwen4-35B-A3B-Lean-NVFP4
- Receta de despliegue del autor: https://github.com/sojufx/Qwen4-35B-A3B-NVFP4-DGX-Spark-Recipe
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Fine-tune Swift de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Drafter de decodificación especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
