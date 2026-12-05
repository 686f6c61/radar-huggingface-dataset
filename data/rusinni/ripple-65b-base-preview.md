# rusinni/Ripple-65B-Base-Preview

## Resumen

Ripple-65B Base Preview es un modelo de lenguaje de tipo Transformer denso con 64.782.689.360 parámetros, desarrollado por Ricursive Intelligence (publicado en Hugging Face bajo el identificador de usuario `rusinni`). Se trata de un checkpoint exclusivamente de preentrenamiento, sin midtraining, sin datos sintéticos de QA y sin ajuste por instrucciones; el modelo afinado para instrucciones se distribuye en repos separados. Resuelve el problema de disponer de un modelo base de gran tamaño y contexto muy largo sobre el que construir pipelines propios de ajuste fino.

La relevancia del modelo reside en su relación entre tamaño y capacidad: con 65B parámetros densos afirma igualar o superar modelos abiertos estadounidenses de más de 10 veces su tamaño en tareas de código agéntico, y su ventana de contexto alcanza 1M tokens. Emplea una arquitectura inspirada en Gemma 3N con proporción "thin-and-deep" (d_model de 5120 y 80 capas), atención con ventana deslizante combinada con capas globales, gated attention, NoPE global, value residuals y clipping de activaciones en la FFN.

El preentrenamiento se realizó desde cero sobre 12 billones de tokens de texto predominantemente en inglés y código, con longitud de secuencia de 8K. El modelo se distribuye en formato safetensors BF16 con licencia Apache 2.0 y un tamaño de repositorio de 129,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (estilo Gemma 3N), proporción thin-and-deep, 80 capas, d_model 5120 |
| Parametros totales | 64.782.689.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 1M tokens (entrenado en preentrenamiento a 8K; etapas posteriores a 64K, 128K y 2M) |
| Tipos de cuantizacion | BF16 en este repo; el autor publica además un checkpoint NVFP4 en repos separados |
| Idiomas soportados | predominantemente inglés y código (no se detalla lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un Transformer denso con arquitectura inspirada en Gemma 3N, elegida para mejorar la estabilidad del entrenamiento a escala frente a la arquitectura tipo Llama de Olmo 3, que sirvió de línea base. La proporción es "thin-and-deep": un `d_model` estrecho de 5120 con 80 capas totales. Para mejorar el razonamiento se sobredimensiona el número de cabezas de atención, se incrementa la proporción de capas con atención de ventana deslizante (SWA) frente a las globales y se reduce la ventana SWA para compensar el coste. Incorpora además clipping de activaciones en la FFN, gated attention, NoPE global y value residuals.

El preentrenamiento se hizo desde cero sobre 12 billones de tokens de un corpus mayoritariamente inglés y de código, con secuencias de 8K, 877.500 pasos y batch size escalado de 1408 a 3072, manteniendo un MFU del 40 % con sharding simple, sin kernels personalizados y sin cuantización. Este checkpoint Base Preview es solo de preentrenamiento: no ha pasado por midtraining ni por datos sintéticos de QA. La receta completa del modelo Preview (no de este repo) incluye midtraining de 200B tokens a 64K, una etapa de contexto largo de 6,5B tokens a 2M, SFT de 183B tokens a 128K, SFT de contexto largo de 13,5B tokens a 2M y una etapa de RL de 700 pasos a 128K con batch de 2048. El autor declara una mejora de eficiencia de cómputo en código de 16x frente a la escalera de Olmo 3, que llega a 55x en la ejecución completa.

## Capacidades

- Generación de texto y modelado de lenguaje base: al ser un checkpoint de preentrenamiento, su función principal es la continuación de texto y el ajuste fino posterior.
- Base para razonamiento y código: el autor reporta que la escalera de modelos está optimizada para eficiencia de cómputo en código y razonamiento.
- Contexto largo: soporte declarado de hasta 1M tokens, con etapas de entrenamiento a 2M de longitud de secuencia en la receta completa.
- No incluye tool calling ni function calling de serie: este checkpoint no ha pasado por SFT ni RL, por lo que estas capacidades deben añadirse mediante ajuste fino.
- No incluye modo de razonamiento explícito ni etiquetas think en este repo base.
- Capacidades multilingües limitadas: el corpus es predominantemente inglés y código.
- No dispone de visión ni audio.

## Casos de uso

- Ajuste fino supervisado propio: partir del checkpoint base para construir un modelo de instrucciones adaptado a un dominio concreto, aprovechando que no arrastra sesgos de postentrenamiento ajeno y que la licencia Apache 2.0 permite uso comercial.
- Modelado de lenguaje para código: continuar el preentrenamiento o ajustar con un corpus interno de código para autocompletado y generación en editores, dado el peso del código en el corpus de preentrenamiento.
- Investigación en recetas de entrenamiento: reproducir o extender las etapas de midtraining, SFT y RL descritas por el autor sobre una base densa de 65B, sin la complejidad de enrutamiento de un MoE.
- Experimentos de contexto largo: evaluar el comportamiento del modelo con ventanas de hasta 1M tokens tras las etapas de contexto largo, útil para resumen de documentación extensa o análisis de repositorios completos.
- Destilación y generación de datos sintéticos: usar el modelo base para producir corpus etiquetados que alimenten modelos más pequeños, siempre que se valide la calidad de las salidas.
- Despliegue en hardware de gama alta para inferencia por lotes: con BF16 y 65B parámetros, encaja en nodos con varias GPU de datacenter para tareas de generación masiva sin requisitos de agentes.
- Base para investigación académica en eficiencia: el autor documenta MFU del 40 % con sharding simple y sin kernels personalizados, lo que facilita reproducir el pipeline de entrenamiento en clústeres modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint base. Los datos de TerminalBench 2.1 (80,52), SWE-bench Pro v2.0 Hard y DeepSWE 1.1 que menciona la model card corresponden al modelo Preview con postentrenamiento (instrucciones), no a este repo Base Preview, por lo que no se trasladan a esta ficha. El autor declara además 250 tok/s en 2xB200 con batch 8 antes de cuantización o kernels personalizados, dato referido al modelo Preview.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 130 GB solo para pesos, más overhead de activaciones y KV cache; con contexto de 1M tokens el KV cache crece de forma significativa y exige planificación cuidadosa.
- GPU recomendadas: nodos con múltiples A100 80GB, H100 80GB o B200; el autor cita 2xB200 para alcanzar 250 tok/s en el modelo Preview.
- Hardware de consumo: el autor afirma que el modelo cabe en un NVIDIA DGX Spark, si bien se refiere al checkpoint NVFP4 del modelo Preview; en BF16 no cabe en una GPU de consumo convencional.
- Opciones de despliegue: vLLM o TGI para servido en datacenter; llama.cpp u Ollama requerirían cuantización a GGUF no publicada en este repo.
- Latencia y throughput: no disponible para este checkpoint base; el dato de 250 tok/s corresponde al Preview en 2xB200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ripple-65B Base Preview | 64,8B densos | hasta 1M | Apache 2.0 | Checkpoint solo de preentrenamiento |
| Olmo 3 (línea base citada) | no disponible | no disponible | no disponible | Punto de partida de la receta del autor |
| Nemotron 3 Ultra 550B | 550B | no disponible | no disponible | Citado como referencia en la model card del Preview |
| Reflection Beam 501B | 501B | no disponible | no disponible | Citado como referencia en la model card del Preview |

La comparación de rendimiento con estos modelos solo está disponible para el modelo Preview con postentrenamiento, no para este checkpoint base, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Es un checkpoint solo de preentrenamiento: no sigue instrucciones, no mantiene formato de chat y no soporta tool calling sin ajuste fino adicional.
- Riesgo elevado de alucinación y de continuaciones incoherentes en uso directo, al carecer de SFT y RL.
- Sesgos derivados de un corpus predominantemente inglés y de código: el rendimiento en otros idiomas no está garantizado ni documentado.
- El soporte de 1M de contexto requiere las etapas de contexto largo de la receta completa; en este checkpoint base el preentrenamiento se hizo a 8K, por lo que el comportamiento más allá de esa longitud no está validado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo y la model card no detalla cláusulas adicionales.
- El repositorio incluye `custom_code` y el tag `ricursive`, lo que implica dependencia de código propio del autor para cargar el modelo; conviene auditar ese código antes de usarlo en producción.
- El tamaño de 129,6 GB en BF16 impide el despliegue en GPU de consumo sin cuantización, y no se publica un GGUF en este repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rusinni/Ripple-65B-Base-Preview
- Modelo Preview BF16 (referencia del autor): https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Modelo Preview NVFP4: https://huggingface.co/ricursiveAI/Ripple-65B-Preview-NVFP4
- Modelo Preview DFlash2: https://huggingface.co/ricursiveAI/Ripple-65B-Preview-DFlash2
- Modelo Base Preview (referencia del autor): https://huggingface.co/ricursiveAI/Ripple-65B-Base-Preview
- Blog de lanzamiento: https://www.ricursive.com/ripple
