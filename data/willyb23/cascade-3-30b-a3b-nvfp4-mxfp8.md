# willyb23/Cascade-3-30B-A3B-NVFP4-MXFP8

## Resumen

Cascade-3 30B-A3B en NVFP4/MXFP8 es una cuantización mixta publicada por el usuario willyb23 del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, un modelo de mezcla de expertos (MoE) orientado a programación agéntica, uso de herramientas y razonamiento. La propuesta principal es reducir el peso original de 63 GB a 19,3 GB mediante cuantización selectiva: los expertos enrutados (el 93 % de los pesos) pasan a NVFP4 de 4 bits y las proyecciones Mamba, los expertos compartidos y la capa de salida a MXFP8 de 8 bits, mientras la atención, el router, los embeddings y las normas permanecen en BF16 sin cambios.

El resultado permite ejecutar un modelo MoE de 30B con arquitectura híbrida Mamba2 atención en una sola GPU de consumo como la RTX 5090 (32 GB), algo imposible con el modelo original. El autor reporta ganancias de velocidad de entre 2 y 2,7 veces frente al modelo de NVIDIA en hardware Blackwell, manteniendo prácticamente las mismas puntuaciones en GSM8K (95,2 %) y MMLU-Pro (71,3 % frente a 71,7 %), y mejorando las tareas de agente de programación resueltas (92 de 104 frente a 88).

Es relevante ahora porque demuestra que la cuantización de precisión mixta de bajo nivel (FP4 para expertos, FP8 para capas densas) es viable sin datos de calibración y permite servir modelos de razonamiento con contexto de 262 144 tokens en estaciones de trabajo pequeñas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida tipo nemotron_h (Mamba2 + atención), con expertos enrutados |
| Parametros totales | 30B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos por token, según el nombre) |
| Longitud de contexto | 262 144 tokens (configuración recomendada en vLLM) |
| Tipos de cuantizacion | NVFP4 (4 bits, expertos enrutados), MXFP8 (8 bits, proyecciones Mamba, expertos compartidos y capa de salida), BF16 sin cambios en atención, router, embeddings y normas |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (repo de 19,3 GB) |

## Arquitectura y entrenamiento

El modelo base es Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, una mezcla de expertos con arquitectura híbrida Mamba2 y atención (tipo nemotron_h). Según la model card, cada capa tiene 128 expertos enrutados de los que solo 6 trabajan por token, lo que explica la diferencia entre los 30B de parámetros totales y los aproximadamente 3B activos. Esta cuantización no altera el entrenamiento original: parte de los pesos BF16 de NVIDIA y aplica cuantización post-entrenamiento selectiva.

La innovación técnica está en el criterio de cuantización. En lugar de cuantizar solo los expertos, el autor también pasa a 8 bits las capas que se ejecutan en cada token (proyecciones Mamba, expertos compartidos y capa de salida), reduciendo la lectura por token de 6,4 GB a 2,8 GB. El proceso no usó datos de calibración: las escalas de 4 bits se eligen por bloque de 16 pesos minimizando el error cuadrático, y las capas de 8 bits escalan sus entradas en tiempo de ejecución. El autor verificó tensor a tensor contra el original: 5 888 matrices en 4 bits, 93 en 8 bits y 262 tensores idénticos.

## Capacidades

- Generación de texto conversacional en inglés como idioma principal del modelo base (idiomas adicionales no disponibles).
- Programación agéntica: resolución de tareas de código en repositorios, lectura de módulos, aplicación de parches y ejecución de pruebas.
- Razonamiento en modo "thinking" con etiquetas think, soportado mediante el parser `nemotron_v3` de vLLM.
- Uso de herramientas y function calling, con el parser `qwen3_coder` habilitado mediante `--enable-auto-tool-choice`.
- Razonamiento matemático y de opción múltiple (evaluado en GSM8K y MMLU-Pro).
- Recuperación exacta en contextos muy largos: evaluado con búsquedas exactas en prompts de 31K y 104K tokens.
- Atención de contexto largo de hasta 262 144 tokens.
- Soporte de decodificación sin modelo borrador (no requiere draft model).

## Casos de uso

- Agente de programación en estación de trabajo local: con 19,3 GB cabe en una RTX 5090 y el autor reporta 288 tok/s por agente y 587 tok/s con seis agentes sobre un mismo repositorio de 38 000 tokens, suficiente para iterar sobre código con razonamiento activado sin depender de la nube.
- Servicio multi-cliente en una GPU profesional: en una RTX PRO 6000 el modelo logra 380 tok/s con una petición y 2 286 tok/s con 32 peticiones, por lo que es adecuado para APIs internas de desarrollo con decenas de usuarios concurrentes.
- Asistente de código integrado en CI/CD: el soporte de tool calling y de parser tipo Qwen3 coder permite encadenar lectura de archivos, edición y ejecución de pruebas como pasos de un pipeline automatizado.
- Análisis de repositorios grandes: la ventana de 262 144 tokens permite cargar módulos completos o varios archivos de un proyecto; el autor midió la lectura de un prompt de 242 000 tokens en 23 segundos en una RTX 5090.
- Despliegue en clústeres de bajo consumo: en un DGX Spark el modelo rinde 72 tok/s por petición frente a 29 del original, y con cuatro DGX Spark alcanza 195 tok/s, una opción viable para entornos privados con limitaciones de energía y espacio.
- Búsqueda y recuperación sobre documentación extensa: las pruebas de lookups exactos en prompts de 31K y 104K tokens (78,4 %) lo hacen utilizable para preguntas puntuales sobre manuales largos, aunque con margen de error.
- Evaluación de cuantizaciones en investigación: como caso secundario, el repositorio sirve de referencia reproducible para estudiar el impacto de NVFP4/MXFP8 en modelos MoE híbridos.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización. Las comparaciones son frente al Nemotron-Labs-Cascade-3-30B-A3B original de NVIDIA.

| Benchmark | Original | Esta cuantización |
|---|---|---|
| GSM8K (1 319 preguntas) | 95,2 % | 95,2 % (1 256 aciertos en ambos) |
| MMLU-Pro (3 000 preguntas) | 71,7 % | 71,3 % (diferencia dentro del azar, p = 0,61) |
| Tareas de agente de código resueltas (104 por configuración, ocho agentes simultáneos) | 88 (85 %) | 92 (88 %) |
| Búsquedas exactas en prompts de 31K y 104K tokens (1 300 preguntas) | 81,4 % | 78,4 % |

Rendimiento en inferencia (tokens por segundo, sin modelo borrador, prompts de ~2 000 tokens, 512 tokens generados, temperature 1,0, top_p 0,95):

| Hardware | 1 petición | 8 peticiones (total) | 32 peticiones (total) | Original (1 / 8 / 32) |
|---|---|---|---|---|
| RTX 5090 | 387 | 1 261 | 2 239 | no cabe |
| 1 RTX PRO 6000 | 380 | 1 268 | 2 286 | 190 / 526 / 997 |
| 2 RTX PRO 6000 | 447 | 1 796 | 3 271 | no medido |
| 1 DGX Spark | 72 | 224 | 400 | 29 / 82 / 155 |
| 4 DGX Spark | 195 | 644 | 1 085 | 76 / 238 / 463 |

Rendimiento como agente de programación (38 000 tokens de repositorio por agente, pensamiento activado):

| Hardware | 1 agente | 6 agentes (total) |
|---|---|---|
| 2 RTX PRO 6000 | 265 tok/s | 730 tok/s |
| RTX 5090 | 288 tok/s | 587 tok/s |
| 1 RTX PRO 6000 | 228 tok/s | 553 tok/s |
| 4 DGX Spark | 157 tok/s | 323 tok/s |
| 1 DGX Spark | 62 tok/s | 91 tok/s (4 agentes) |

## Requisitos de hardware

- VRAM para inferencia: el repositorio pesa 19,3 GB; con caché KV y sobrecargas de vLLM el autor ejecuta en RTX 5090 de 32 GB limitando `--kv-cache-memory-bytes` a 5 368 709 120 bytes y `--max-num-seqs` a 32.
- GPU recomendadas: NVIDIA Blackwell exclusivamente (NVFP4 requiere esta arquitectura). El autor cita RTX 5090, RTX PRO 6000 y DGX Spark (ARM).
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB. En GPUs de generación anterior o con menos de 32 GB no se indica soporte.
- Opciones de despliegue: vLLM 0.35 o superior sin parche (aproximadamente 295 tok/s en una RTX PRO 6000); vLLM nightly con una imagen Docker propia del autor para los datos de rendimiento de la tabla, con backend MoE `b12x`, backend Mamba `flashinfer`, `--use-replayssm` y `--enable-prefix-caching`.
- Configuración multipetición: `--max-num-seqs 64 --max-num-batched-tokens 16384 --gpu-memory-utilization 0.85` en RTX PRO 6000; `--max-num-seqs 32 --max-num-batched-tokens 8192` en RTX 5090; tensor parallelism de 2 para dos RTX PRO 6000.
- Latencia y throughput: 387 tok/s por petición en RTX 5090, 380 en RTX PRO 6000, 72 en DGX Spark; lectura de un prompt de 242 000 tokens en 23 segundos en RTX 5090.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento observado | Licencia | Hardware |
|---|---|---|---|---|---|
| Cascade-3-30B-A3B NVFP4/MXFP8 (esta versión) | 19,3 GB en disco | 262 144 tokens | 380 tok/s (1 petición, RTX PRO 6000); GSM8K 95,2 % | openmdw-1.1 | Blackwell (RTX 5090, RTX PRO 6000, DGX Spark) |
| Nemotron-Labs-Cascade-3-30B-A3B original (BF16) | 63 GB | 262 144 tokens | 190 tok/s (1 petición, RTX PRO 6000); GSM8K 95,2 % | openmdw-1.1 | Blackwell; no cabe en RTX 5090 |
| Cuantización solo de expertos en 4 bits (referencia del autor) | no disponible | no disponible | 248 tok/s (1 petición, RTX PRO 6000); 38 tok/s en DGX Spark | no disponible | Blackwell |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell: NVFP4 no se ejecuta en arquitecturas anteriores, lo que excluye A100, H100, RTX 4090 y similares.
- La pérdida de precisión se aprecia en recuperación exacta sobre contextos largos: 78,4 % frente a 81,4 % del original en prompts de 31K y 104K tokens; conviene validar esta capacidad antes de usarla en producción.
- El modelo base está orientado a programación agéntica; no hay información sobre idiomas distintos del inglés ni sobre calidad fuera de ese dominio.
- No se han publicado datos de sesgos ni de tasas de alucinación en la información disponible.
- La cuantización se verificó tensor a tensor, pero no se han publicado evaluaciones independientes; los benchmarks y tasas de tokens provienen del propio autor.
- Licencia openmdw-1.1: las condiciones de uso comercial deben consultarse en el archivo LICENSE del repositorio; no se detallan en la información disponible.
- El despliegue de máximo rendimiento usa una imagen Docker y parches de vLLM no incluidos en una versión estable, lo que añade coste de mantenimiento y riesgo de regresiones.
- La model card no se ha completado en la información disponible (el texto de configuración se corta en la sección de DGX Spark); faltan detalles de configuración para ARM.
- La arquitectura híbrida Mamba2 más atención puede requerir backends específicos (`flashinfer`, `b12x`, `--use-replayssm`), lo que limita el soporte en otros motores de inferencia como llama.cpp u Ollama (no se mencionan en la información disponible).

## Enlaces

- [Hugging Face: willyb23/Cascade-3-30B-A3B-NVFP4-MXFP8](https://huggingface.co/willyb23/Cascade-3-30B-A3B-NVFP4-MXFP8)
- [Modelo base: nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- [Receta Docker de vLLM para Blackwell (Mistral 5 Nano 95B)](https://huggingface.co/willyb23/Mistral-5-Nano-95B)
- Repositorio de receta ARM para DGX Spark: referencia en el texto a un "Mistral 5 Flash recipe" de willyb23, URL no disponible en la información proporcionada.
- Papers y blogs adicionales: no disponibles en la información proporcionada.
