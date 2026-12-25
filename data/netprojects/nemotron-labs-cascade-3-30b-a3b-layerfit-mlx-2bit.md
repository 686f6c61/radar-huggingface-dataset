# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit

## Resumen
Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit es una cuantización de 2 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por netprojects para equipos con Apple Silicon (Mac). El modelo es un mixture-of-experts (MoE) de 30.000 millones de parámetros totales con unos 3.000 millones activos por token, orientado por NVIDIA a coding agéntico, uso de herramientas (tool calling) y razonamiento, con una ventana de contexto de 1 millón de tokens. Esta build reduce el peso descargable a 11,5 GB (trozo de modelo de 11,6 GB en el repositorio) para que pueda ejecutarse en Macs de 18 GB de memoria unificada con la librería estándar mlx-lm.

La relevancia de esta ficha está en la técnica de cuantización: LayerFit v3, una receta de NetProjects que ajusta el rango de redondeo de cada grupo de pesos en función de la importancia de las entradas sobre texto de muestra, redondeando cada uno de los 128 expertos de las 23 capas de expertos con el texto que realmente se enruta a él. A igual tamaño, según los datos del autor, reduce la KL de 0,236 a 0,090 en las respuestas propias del modelo y de 0,409 a 0,221 en documentos frente al redondeo independiente por peso.

La build mantiene los expertos en 2 bits, las capas de atención, Mamba y expertos compartidos en 8 bits, y embeddings y capa de salida en 8 bits, con routers y normalizaciones en BF16. La receta exacta está en `layerfit-recipe.json` dentro del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (híbrida Mamba + atención) con mixture-of-experts; 23 capas de expertos con 128 expertos por capa |
| Parametros totales | 30B (etiqueta del modelo base, no verificado por el recuento de parámetros del repo) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1M tokens (según el modelo base) |
| Tipos de cuantizacion | 2 bits (expertos), 8 bits (atención, Mamba, expertos compartidos, embeddings y capa de salida), BF16 (routers y normas); recipe LayerFit v3 |
| Idiomas soportados | no disponible (el texto de calibración incluye varios idiomas) |
| Licencia | openmdw-1.1 (campo `license: other`, `license_name: openmdw-1.1`), heredada del modelo base |
| Formato de pesos | safetensors (MLX), librería `mlx`, requiere código personalizado (`custom_code`) |
| Tamano del repositorio | 11,6 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
Cascade 3 es un modelo transformer híbrido con bloques Mamba y atención combinados con capas MoE: 23 capas de expertos, cada una con 128 expertos, de los que se activan aproximadamente 3.000 millones de parámetros por token sobre un total de 30.000 millones. La arquitectura del modelo base es la Nemotron-H de NVIDIA, según las etiquetas `nemotron_h` y `mamba`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

La innovación destacable de esta build es LayerFit v3, un procedimiento de cuantización post-entrenamiento que busca el rango de redondeo óptimo de cada grupo de pesos usando la importancia de las entradas sobre texto de muestra (respuestas propias del modelo, texto general, código y varios idiomas, incluido el conjunto de calibración de oMLX con licencia Apache-2.0). Como cada experto recibe solo el texto que se enruta a él, el redondeo se optimiza por experto y se elige el que menos se aleja del original en texto retenido. Los routers y normas permanecen en BF16 para no degradar el enrutamiento. La receta se publica en `layerfit-recipe.json` y el código en el repositorio de LayerFit. Según el autor, a igual tamaño (11,5 GB) el modelo mantiene el siguiente token del original en el 91,2 % de las respuestas propias y en el 81,9 % de los documentos, frente al 85,7 % y 74,8 % del redondeo de 2 bits plano; en GSM8K (50 preguntas) obtiene 47/50 frente a 39/50 del 2 bits plano.

## Capacidades
- Generación de texto conversacional y razonamiento de varios pasos.
- Tool calling y function calling, con soporte de agentes; el autor indica explícitamente que "las llamadas a herramientas funcionan" en esta build de 2 bits.
- Programación y coding agéntico, uso previsto principal del modelo base junto con el uso de herramientas.
- Ventana de contexto de hasta 1M tokens en el modelo base, lo que permite conversaciones largas y documentación extensa (con las reservas de memoria en 2 bits).
- Capacidades multilingües: no disponibles como lista explícita, aunque el texto de calibración incluye varios idiomas.
- No se documentan capacidades de visión, audio ni modo de pensamiento (etiquetas think) en la información disponible.

## Casos de uso
- Asistentes agénticos en local sobre Mac: el modelo soporta tool calling y multi-step reasoning y se ejecuta con mlx-lm en equipos de 18 GB, lo que permite desplegar agentes sin conexión a la nube.
- Automatización de edición de código: con 1M tokens de contexto en el modelo base y capacidades de tool calling, puede trabajar sobre repositorios completos y ejecutar llamadas a herramientas de build o tests en flujos locales de desarrollo.
- Análisis de documentos largos: la ventana de 1M tokens permite resumir, buscar y responder preguntas sobre contratos, informes o logs extensos, siempre que la memoria disponible admita el contexto (en 2 bits el margen es reducido).
- Atención al cliente y chat conversacional multirretorno: el pipeline es text-generation/conversational y permite conversaciones de varios turnos con estado gestionado por el servidor mlx-lm.
- Prototipado e investigación en Apple Silicon: útil para evaluar modelos MoE híbridos Mamba-attention de 30B sin GPU dedicada, gracias al formato MLX y la cuantización agresiva.
- Pipelines de razonamiento y matemáticas en local: con 47/50 en GSM8K (50 preguntas) según el autor, es viable para pruebas rápidas de razonamiento aritmético en entornos con poca memoria, aceptando degradación respecto al modelo original.

## Benchmarks y rendimiento
Los datos publicados por el autor corresponden a métricas de fidelidad de cuantización frente al modelo original y a una prueba de GSM8K de 50 preguntas:

| Build | Tamano | Siguiente token igual (respuestas propias) | Siguiente token igual (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit | 33,6 GB | 97,8 % | 95,1 % | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| LayerFit 6-bit | 26,2 GB | 97,8 % | 94,5 % | 0,006 | 0,019 | 47/50 | 28,2 GB |
| LayerFit 4-bit | 18,9 GB | 96,7 % | 92,2 % | 0,012 | 0,040 | 46/50 | 20,8 GB |
| LayerFit 3-bit | 15,2 GB | 95,2 % | 88,9 % | 0,026 | 0,083 | 47/50 | 17,2 GB |
| LayerFit 2,5-bit | 13,4 GB | 93,7 % | 85,8 % | 0,046 | 0,142 | 47/50 | 15,4 GB |
| LayerFit 2-bit (esta build) | 11,5 GB | 91,2 % | 81,9 % | 0,090 | 0,221 | 47/50 | 13,5 GB |
| Plain 2-bit, mismo tamano | 11,5 GB | 85,7 % | 74,8 % | 0,236 | 0,409 | 39/50 | 13,5 GB |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K completo ni otros benchmarks del modelo base.

## Requisitos de hardware
- Memoria unificada mínima estimada: 18 GB en Apple Silicon, con 13,5 GB de memoria pico medida por el autor en sus pruebas.
- GPU/equipo objetivo: Macs con chip de la serie M (Apple Silicon); el repositorio indica que funciona en mlx-lm estándar. No se documentan GPU NVIDIA para este formato MLX.
- Caben en GPU de consumo solo en el sentido de Apple Silicon; para NVIDIA habría que usar la versión GGUF del proyecto (enlazada en la model card) con llama.cpp.
- Opciones de despliegue: `mlx-lm` (librería declarada), con el paquete Python de MLX. No se documentan vLLM, TGI u Ollama para esta build.
- Throughput y latencia: no disponibles.
- Otras builds del mismo modelo: 8-bit (33,6 GB, 64 GB de RAM o más), 6-bit (26,2 GB, 48 GB), 4-bit (18,9 GB, 32 GB), 3-bit (15,2 GB, 24 GB), 2,5-bit (13,4 GB, 24 GB), TCQ 2,5-bit (11,4 GB, requiere `--trust-remote-code`) y TCQ 1,75-bit (9,1 GB, 16 GB, para prompts cortos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (LayerFit 2-bit MLX) | 30B MoE, ~3B activos | 1M (base) | 2-bit, 11,5 GB | openmdw-1.1 | Hugging Face, mlx-lm |
| LayerFit TCQ 2,5-bit MLX | 30B MoE, ~3B activos | 1M (base) | 2,5-bit TCQ, 11,4 GB | openmdw-1.1 | Hugging Face, mlx-lm con `--trust-remote-code` |
| oQ4e de dsif2012 | 30B MoE, ~3B activos | 1M (base) | 4-bit, 18,9 GB | openmdw-1.1 | Hugging Face |
| GGUF de netprojects | 30B MoE, ~3B activos | 1M (base) | GGUF variable | openmdw-1.1 | Hugging Face, llama.cpp |

Frente a LayerFit TCQ 2,5-bit, esta build de 2-bit ocupa 11,5 GB frente a 11,4 GB, pero no requiere `--trust-remote-code`; su fidelidad es menor (91,2 % frente a 94,1 % en respuestas propias, 81,9 % frente a 86,8 % en documentos). Frente a oQ4e de dsif2012 (18,9 GB), esta build ocupa 7,4 GB menos con pérdida significativa de fidelidad. No hay datos de benchmarks de tareas del modelo base para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias
- Riesgo de alucinación: la cuantización de 2 bits degrada la fidelidad; el autor mide una tasa de coincidencia del siguiente token del 91,2 % en respuestas propias y del 81,9 % en documentos, lo que implica desviaciones notables respecto al original en textos largos o técnicos.
- El modelo base está orientado a coding, tool calling y razonamiento; sus capacitaciones multilingües no están listadas y podrían degradarse más con la cuantización.
- La ventana de 1M tokens del modelo base es nominal; en 18 GB de memoria unificada, el espacio de contexto real queda limitado por los 13,5 GB de pico medidos.
- La licencia openmdw-1.1 (`license: other`) debe revisarse antes de uso comercial; no es una licencia permisiva estándar tipo Apache-2.0 o MIT.
- Requiere código personalizado (`custom_code`) y la librería mlx; no es directamente portable a vLLM, TGI ni llama.cpp (para ello existe la build GGUF del mismo autor).
- Los routers y normas permanecen en BF16, por lo que el modelo no es totalmente de 2 bits y el consumo de memoria no escala linealmente con el tamaño del fichero.
- Las etiquetas de parámetros del repositorio no están verificadas y no se debe inferir el tamaño del modelo a partir de ellas.
- La calibración de LayerFit se apoya en un conjunto de texto de muestra; el rendimiento fuera de esa distribución (dominios muy específicos) puede ser peor que las métricas globales publicadas.

## Enlaces
- Repositorio Hugging Face de esta build: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- LayerFit 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- LayerFit 6-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- LayerFit 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- LayerFit 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- LayerFit 2,5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- LayerFit TCQ 2,5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Código de LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibración oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Build oQ8e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Build oQ6e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Build oQ4e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build oQ3.5e de masaomi346: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
