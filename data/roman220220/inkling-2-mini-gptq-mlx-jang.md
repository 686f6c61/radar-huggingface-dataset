# roman220220/Inkling-2-Mini-gptq-mlx-jang

## Resumen

Inkling 2 Mini GPTQ JANG 8/3 (MLX) es una cuantización del modelo `thinkingmachines/Inkling-2-Mini`, un transformer de mezcla de expertos (MoE) de 26.400 millones de parámetros con 3.400 millones activos por token, desarrollado por Thinking Machines Lab. Esta versión, publicada por el usuario `roman220220`, aplica GPTQ con una receta de bits por componente sobre el formato MLX de Apple, reduciendo el peso de 19,5 GB (release NVFP4) a 13,1 GB con un coste de +3,4 % de perplejidad en texto y +2,4 % en código.

El modelo base incorpora un bloque central "looped" (las capas 6 a 17 se ejecutan tres veces con pesos compartidos) y una torre de visión, lo que lo convierte en un modelo multimodal image-text-to-text. La cuantización conserva la torre de visión en bf16 y mantiene el draft DSpark para decodificación especulativa, de modo que el modelo puede generar texto e interpretar imágenes en hardware Apple Silicon con aproximadamente 14 GB de memoria GPU.

La relevancia de esta ficha es práctica: permite ejecutar un MoE multimodal de 26 B en un Mac con memoria unificada moderada, con licencia Apache 2.0 y una pérdida de calidad medida y acotada. No obstante, las cifras de velocidad y memoria en Mac no están publicadas, y los benchmarks del modelo base no se han reejecutado sobre esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloque central looped (capas 6-17 repetidas 3 veces con pesos compartidos) y torre de visión |
| Parametros totales | 26.706.454.912 (26,7 B) |
| Parametros activos | 3,4 B por token (8 de 128 expertos enrutados por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ con receta por componente: atención 8 bits, expertos enrutados 3 bits (grupo 64), router y gates en bf16/fp32, embeddings y cabeza de salida 8 bits, torre de visión bf16, draft DSpark 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), incluye `model-mtp.safetensors` para decodificación especulativa |

## Arquitectura y entrenamiento

El modelo base es un MoE con 128 expertos enrutados por capa, de los cuales 8 se activan por token. Su rasgo distintivo es el bloque central looped: las capas 6 a 17 comparten un único conjunto de pesos y se ejecutan tres veces, lo que reduce el número de parámetros únicos manteniendo profundidad efectiva. La torre de visión procesa imágenes y las proyecta al espacio del modelo para tareas image-text-to-text. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada.

Esta cuantización se genera con GPTQ calibrado por componente sobre la rejilla afín de MLX, con compensación de error de Hessian. Cada experto enrutado se calibra con los tokens que el router le asigna. La calibración usa 128 fragmentos de 512 tokens, mitad wikitext-2 train y mitad código fuente Python, capa por capa, en una A100 durante 12 minutos. Las capas looped se calibran sobre las entradas de la primera pasada y las pasadas 2 y 3 se ejecutan sobre las capas ya cuantizadas. Los archivos MLX conservan los códigos, escalas y sesgos propios de GPTQ en lugar de recuantizar. Además, se incluye el draft DSpark (`model-mtp.safetensors`, 342 MB, 8 bits) para decodificación especulativa: tres capas densas pequeñas que proponen siete tokens en una pasada a partir de los estados ocultos del modelo.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Comprensión de imágenes y descripción de escenas (pipeline image-text-to-text).
- Generación de código, incluida la escritura de funciones Python.
- Decodificación especulativa con DSpark: propone hasta siete tokens por paso y conserva el prefijo correcto más largo; cada token sigue siendo una muestra propia del modelo a cualquier temperatura.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en macOS: el modelo genera funciones Python (por ejemplo, parsers de fechas ISO-8601) y puede ejecutarse con `mlx_lm.generate` en un Mac con Apple Silicon, sin enviar código a la nube.
- Descripción y análisis de imágenes en local: la torre de visión en bf16 permite describir escenas o extraer información de capturas y diagramas, con una coincidencia de características de coseno 0,9988 frente a HF transformers en la prueba publicada.
- Chat conversacional con API compatible con OpenAI: mediante `mlx_lm.server` se expone un endpoint local que aplicaciones existentes pueden consumir sin cambios de código.
- Prototipado de agentes con razonamiento multi-paso: la ventana de contexto y el soporte de tool calling no están confirmados, por lo que se usaría solo tras verificar esas capacidades en el modelo base.
- Generación de código en pipelines de CI/CD: el modelo puede integrarse en scripts de revisión o generación de tests siempre que se valide la salida; la perplejidad en código es 2,526 frente a 2,466 del release, un degradado medido del +2,4 %.
- Despliegue en estaciones de trabajo Apple con memoria unificada de 16 GB o más: requiere aproximadamente 14 GB de GPU más la caché de prompt, lo que lo hace viable en Macs de gama alta sin GPU dedicada.
- Investigación sobre cuantización extrema: la receta por componente (3 bits en expertos, 8 bits en atención) sirve como referencia reproducible para estudiar el equilibrio entre tamaño y perplejidad en MoE.

## Benchmarks y rendimiento

Los benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) no se han reejecutado sobre esta cuantización. La model card solo publica medidas de perplejidad comparadas con el release NVFP4 en HF transformers:

| Metrica | Release (HF transformers) | Esta version (MLX) | Variacion | Build 2-bit gate/up |
|---|---|---|---|---|
| Tamano | 19,5 GB | 13,1 GB | -32,8 % | 11,1 GB |
| Perplejidad texto (wikitext-2 test) | 8,985 | 9,292 | +3,4 % | 10,068 (+12,1 %) |
| Perplejidad codigo (stdlib Python) | 2,466 | 2,526 | +2,4 % | 2,696 (+9,3 %) |

Medición: 40 fragmentos de 512 tokens. En decodificación especulativa, los tokens por paso de verificación (greedy, con los siete drafts) son 1,80 en wikitext-2 test y 3,63 en la stdlib de Python. La velocidad y la memoria en Mac no están medidas para este modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14 GB de memoria GPU en Apple Silicon, más la caché de prompt.
- GPU recomendadas: Apple Silicon con memoria unificada de 16 GB o superior; no se documenta soporte para GPU NVIDIA o AMD en esta versión MLX.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente (16 GB o más); no aplica a GPU dedicadas convencionales por el formato MLX.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.server` desde el fork `ipsupport-llc/mlx-lm`; el `mlx-lm` estándar no soporta Inkling 2. La aplicación LLMTray para macOS también puede cargarlo.
- Latencia y throughput: no medidos en la información disponible; solo se conocen los tokens por paso de verificación especulativa (1,80 en texto, 3,63 en código).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|---|
| Inkling 2 Mini GPTQ JANG 8/3 (esta version) | 26,7 B | 3,4 B | no disponible | 13,1 GB | Apache 2.0 | MLX, visión, draft DSpark |
| Inkling 2 Mini release (NVFP4) | 26,7 B | 3,4 B | no disponible | 19,5 GB | Apache 2.0 | HF transformers, referencia de calidad |
| Inkling 2 Mini GPTQ MLX small (2-bit gate/up) | 26,7 B | 3,4 B | no disponible | 11,1 GB | Apache 2.0 | +12,1 % perplejidad en texto |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad en texto aumenta un 3,4 % y en código un 2,4 % respecto al release; en el build de 2 bits el degradado llega al 12,1 % y 9,3 %.
- Los benchmarks del modelo base no se han reejecutado sobre esta cuantización, por lo que el rendimiento en tareas específicas (razonamiento, matemáticas, visión) no está verificado.
- Velocidad y memoria en Mac no medidas: el requisito de 14 GB es una estimación de la model card, no una medición.
- En decodificación especulativa en bf16, un paso de verificación sobre varios tokens redondea de forma ligeramente distinta a los pasos individuales; en empate casi exacto la salida greedy puede diferir del decodificado plano (observado una vez, con logits 29,30 frente a 29,25).
- El fork `ipsupport-llc/mlx-lm` es necesario; el `mlx-lm` estándar no soporta Inkling 2, lo que añade una dependencia de mantenimiento externo.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; se remite a la model card del modelo base.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones de uso previsto del modelo base aplican sin cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roman220220/Inkling-2-Mini-gptq-mlx-jang
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build de 2 bits: https://huggingface.co/roman220220/Inkling-2-Mini-gptq-mlx-jang-small
- Fork mlx-lm: https://github.com/ipsupport-llc/mlx-lm
- Pipeline y scripts de cuantización: https://github.com/rromenskyi/quant-ternary
- LLMTray (app macOS): https://www.ipsupport.us/llmtray/
- Descarga de LLMTray: https://github.com/ipsupport-llc/llmtray/releases/latest/download/LLMTray-Full.dmg
- Repositorio LLMTray en GitHub: https://github.com/ipsupport-llc/llmtray
