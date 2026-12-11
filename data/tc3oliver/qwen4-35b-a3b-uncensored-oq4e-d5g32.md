# tc3oliver/Qwen4-35B-A3B-Uncensored-oQ4e-d5g32

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-d5g32 es una cuantización de 4-5 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del Qwen/Qwen4-35B-A3B de Alibaba Qwen. El autor de esta build es tc3oliver, que la publica como un artefacto listo para el runtime oMLX (Apple MLX) con el objetivo de reducir el coste de memoria en Macs de 64 GB sin degradar la calidad respecto a una build oQ4e previa. El modelo conserva la arquitectura MoE del original (35B parámetros totales, aproximadamente 3B activos por token, de ahí el sufijo A3B) y añade la cabeza MTP (multi-token prediction) oficial de Qwen para decodificación especulativa.

La relevancia de esta ficha es doble. Por un lado, documenta una receta de cuantización mixta por tensor que mejora la divergencia KL frente al BF16 en un 19% respecto a oQ4e, con mejoras en todas las categorías medidas (texto, código, razonamiento, tool calling y multilingüe). Por otro, es un ejemplo práctico de despliegue local en Apple Silicon: 37,6 GB en disco, 159 tok/s en un M4 Max de 64 GB con MTP depth 2, y una API compatible con OpenAI servida por oMLX.

El modelo es multimodal (image-text-to-text), soporta tool calling y dispone de modo thinking. La licencia es Apache-2.0, heredada del modelo fuente. El número de parámetros reportado en safetensors (56.823.261.843) no coincide con el nominal del nombre (35B), lo que conviene tener en cuenta al planificar memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP para decodificación especulativa |
| Parametros totales | 56.823.261.843 según safetensors; nominal en el nombre: 35B |
| Parametros activos | aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | hasta ~77K tokens en Mac de 64 GB con ajustes por defecto; ~138K con `--memory-guard aggressive` |
| Tipos de cuantizacion | mixta: expert down_proj 5-bit grupo 64; expert gate/up_proj 4-bit grupo 32 (capas 0-19 y 30-39) y grupo 64 (capas 20-29); lm_head 6-bit grupo 64; cabeza MTP en bytes idénticos a la oficial |
| Idiomas soportados | no disponible (la model card solo reporta evaluaciones en inglés, chino simplificado, chino tradicional, francés, japonés y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), cuantizado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Qwen, con 35B parámetros totales y aproximadamente 3B activos por token. Esta build no reentrena el modelo: parte de OpenUncensored/Qwen4-35B-A3B-Uncensored y aplica una cuantización post-entrenamiento con receta mixta por tensor. La diferencia clave frente a la build oQ4e es el formato de los expertos enrutados: el down_proj sube a 5 bits en las 40 capas, mientras que gate/up_proj alterna grupo 32 y grupo 64 según la capa. El lm_head se mantiene en 6 bits y la cabeza MTP (76 tensores) se copia byte a byte desde la revisión oficial `c93e56b88723` de Qwen/Qwen4-35B-A3B.

La innovación técnica principal es el uso de MTP (multi-token prediction) como decodificación especulativa: con depth 2 se obtiene un 1,33x de velocidad frente a MTP desactivado en los mismos prompts. La receta se documenta con mediciones por tensor y scripts en un repositorio de investigación del autor. No hay información sobre el dataset de entrenamiento original del modelo base, el número de tokens, ni si hubo RLHF/DPO; esos datos corresponden a Qwen y no se reproducen en esta model card.

## Capacidades

- Generación de texto en inglés, chino simplificado, chino tradicional, francés, japonés y coreano, con calidad medida por KL frente a BF16.
- Generación de código: HumanEval+ con 0,896 de score en la evaluación reportada.
- Razonamiento matemático: MATH-500 niveles 3-5 con thinking activado, 0,800 de score.
- Tool calling y function calling: 0,990 de score sin contexto largo, 0,979 a 8K y 0,938 a 32K.
- Entrada de imagen (pipeline image-text-to-text), con MMMU de 0,523.
- Modo thinking activable o desactivable mediante `enable_thinking` en el chat template.
- Decodificación especulativa vía MTP con profundidad configurable (depth 1 o 2).
- Recuperación en contexto largo: needle in a haystack 1,000 a 8K y 32K.
- Salida con gramática restringida mediante xgrammar (opcional).
- Capacidad "uncensored": el modelo base está derivado de una variante sin los filtros de rechazo del Qwen original; no se detalla el método de eliminación de alineamiento.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: con HumanEval+ de 0,896 y 159 tok/s en M4 Max, es viable como copiloto en el editor sin enviar código a la nube. La licencia Apache-2.0 permite uso comercial.
- Automatización de tool calling en agentes: el score de 0,990 en tool calling y 0,938 a 32K de contexto lo hace adecuado para orquestar APIs, consultas a bases de datos y pipelines multi-paso donde el JSON de las herramientas debe ser fiable.
- Análisis de documentos largos con imagen: la ventana de hasta ~77K tokens (o ~138K con memory guard agresivo) permite procesar contratos, informes o capturas junto con texto en una sola pasada.
- Razonamiento matemático asistido: con thinking activado y MATH-500 de 0,800 en niveles 3-5, sirve para tutoría, verificación de cálculos y generación de problemas resueltos.
- Atención al cliente multilingüe en local: las KL bajas en francés, japonés, coreano y chino (mejoras del 16-23% frente a oQ4e) permiten desplegar un chatbot en varios idiomas sin depender de proveedores externos.
- Investigación sobre cuantización y decodificación especulativa: el repositorio de investigación con scripts y mediciones por tensor sirve como referencia para reproducir recetas mixtas en otros MoE.
- Procesamiento por lotes en estación de trabajo Mac: con MTP desactivado y 8 peticiones simultáneas se alcanzan 185 tok/s agregados, útil para tareas offline de extracción o clasificación.

## Benchmarks y rendimiento

Calidad: divergencia KL frente a BF16 sobre 750 secuencias retenidas (menor es mejor).

| Categoría | oQ4e | Esta build | Cambio |
|---|---|---|---|
| Todas | 0,0388 | 0,0316 | -19% |
| Código | 0,0147 | 0,0123 | -16% |
| Inglés | 0,0386 | 0,0315 | -18% |
| Razonamiento | 0,0271 | 0,0239 | -12% |
| Tool calling | 0,0190 | 0,0162 | -15% |
| Chino tradicional | 0,0944 | 0,0739 | -22% |

Conjunto multilingüe (300 secuencias):

| Idioma | oQ4e | Esta build | Cambio |
|---|---|---|---|
| Francés | 0,0536 | 0,0416 | -22% |
| Japonés | 0,0678 | 0,0519 | -23% |
| Coreano | 0,0724 | 0,0575 | -21% |
| Chino simplificado | 0,0747 | 0,0624 | -16% |
| Chino tradicional (texto web) | 0,0698 | 0,0545 | -22% |
| Todos | 0,0677 | 0,0536 | -21% |

Acuerdo top-1 con BF16: 93,9% (frente a 93,2% de oQ4e).

Tareas (decodificación greedy, oMLX 0.8.5, MTP depth 2, intervalos de confianza al 95%):

| Tarea | n | Score |
|---|---|---|
| HumanEval+ | 164 | 0,896 [0,840; 0,934] |
| Tool calling | 200 | 0,990 [0,964; 0,997] |
| Tool calling, contexto 8K | 48 | 0,979 [0,891; 0,996] |
| Tool calling, contexto 32K | 48 | 0,938 [0,832; 0,979] |
| Needle in a haystack, 8K | 30 | 1,000 [0,886; 1,000] |
| Needle in a haystack, 32K | 12 | 1,000 [0,757; 1,000] |
| MATH-500, niveles 3-5, thinking on | 60 | 0,800 [0,682; 0,882] |
| TMMLU+ | 300 | 0,850 [0,805; 0,886] |
| MMMU | 300 | 0,523 [0,467; 0,579] |

Velocidad (Apple M4 Max, 64 GB, mediana de 120 prompts, 256 tokens generados):

| Modo | oQ4e | Esta build | Ratio pareado |
|---|---|---|---|
| MTP depth 2 | 167 tok/s | 159 tok/s | 0,95x |
| MTP off | 117 tok/s | 114 tok/s | 0,98x |

Ganancia de MTP depth 2 frente a MTP off: 1,45x en código y razonamiento, 1,39x en tool calling y JSON, 1,07x en prosa inglesa. Para chino tradicional abierto se recomienda depth 1 o MTP off. Con múltiples usuarios simultáneos conviene desactivar MTP: 4 peticiones dan 164 tok/s (off) frente a 126 tok/s (depth 2); 8 peticiones dan 185 frente a 131 tok/s.

## Requisitos de hardware

- Disco: 37,6 GB de pesos en safetensors.
- RAM/VRAM: el autor reporta ejecución en Mac de 64 GB con prompts de hasta ~77K tokens con ajustes por defecto; con `omlx serve --memory-guard aggressive` se alcanzan ~138K tokens con un pico de 44 GB.
- GPU recomendadas: Apple Silicon (M4 Max de 64 GB es la referencia medida). No hay datos de rendimiento en GPU NVIDIA o AMD en la información disponible.
- Cabe en GPU de consumo: no hay datos; el formato es MLX, orientado a Apple Silicon, no a CUDA.
- Opciones de despliegue: oMLX 0.8.5 (runtime objetivo, sin paso de compilación), con API compatible con OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 159 tok/s (MTP depth 2) y 114 tok/s (MTP off) en M4 Max de 64 GB; 185 tok/s agregados con 8 peticiones simultáneas y MTP off.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad reportada | Licencia | Formato |
|---|---|---|---|---|---|
| Esta build (oQ4e-d5g32) | ~35B MoE, ~3B activos | hasta ~77K (Mac 64 GB) | KL 0,0316; HumanEval+ 0,896 | Apache-2.0 | MLX safetensors |
| oQ4e del mismo modelo base | ~35B MoE | igual | KL 0,0388; HumanEval+ no reportado | Apache-2.0 | MLX safetensors |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | ~35B MoE | no disponible | referencia de KL | Apache-2.0 | safetensors |
| Qwen/Qwen4-35B-A3B (original) | ~35B MoE | no disponible | no disponible | Apache-2.0 | safetensors |

No se dispone de datos de benchmarks de otras alternativas en la información proporcionada, por lo que la comparación se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El modelo es una variante "uncensored": se ha eliminado el alineamiento de rechazo del Qwen original, lo que implica mayor riesgo de generar contenido dañino, ilegal o sesgado sin filtros. Requiere moderación externa en producción.
- Riesgo de alucinación no cuantificado en la model card; no hay evaluación de fidelidad factual.
- La evaluación se limita a 750 secuencias de calidad y a conjuntos pequeños en algunas tareas (12 secuencias en needle 32K, 48 en tool calling a 32K), con intervalos de confianza amplios.
- El rendimiento en GPU NVIDIA/AMD no está documentado; el artefacto es específico de MLX y oMLX 0.8.5.
- La ventana de contexto efectiva depende de la RAM: ~77K por defecto en 64 GB, ~138K solo con memory guard agresivo y pico de 44 GB.
- Con múltiples usuarios concurrentes, MTP reduce el throughput agregado; hay que desactivarlo en despliegues de alta concurrencia.
- El número de parámetros en safetensors (56,8B) difiere del nominal del nombre (35B); conviene verificar el consumo real de memoria antes de dimensionar el hardware.
- No hay información sobre sesgos específicos del modelo base ni sobre la composición del dataset de entrenamiento original.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por una variante sin alineamiento recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-Uncensored-oQ4e-d5g32
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio de investigación (recetas, scripts y mediciones): https://github.com/tc3oliver/llm-inference-systems/tree/main/research-threads/qwen4-uncensored
