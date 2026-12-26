# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit es una compilación cuantizada a 4 bits del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, distribuida por netprojects con el formato y la librería MLX de Apple. El modelo original es un transformer de mezcla de expertos (MoE) de 30.000 millones de parámetros totales, de los cuales aproximadamente 3.000 millones se activan por token, y está diseñado por NVIDIA para tareas de programación agéntica, uso de herramientas y razonamiento. Su ventana de contexto alcanza 1.000.000 de tokens.

La compilación ocupa 18,9 GB e incorpora la receta LayerFit v3 del autor, que ajusta las distintas capas del modelo a precisiones mixtas (expertos en 4 bits; atención, Mamba, expertos compartidos, embeddings y capa de salida en 8 bits; routers y normalizaciones en BF16). El objetivo es que, con el mismo tamaño que una cuantización 4 bits convencional, el modelo se mantenga más cerca de los pesos originales en texto real. Está pensada para ejecutarse en Macs con Apple Silicon de 32 GB mediante la librería mlx-lm estándar y mantiene operativas las llamadas a herramientas.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de 30B con contexto de 1M puede desplegarse en hardware de consumo con memoria unificada limitada, sacrificando parte de la fidelidad numérica. La disponibilidad de la receta de cuantización y de métricas de degradación (KL, coincidencia por token, GSM8K) permite evaluar el compromiso entre tamaño y calidad antes de integrarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + Mamba (etiqueta `nemotron_h`), mezcla de expertos |
| Parámetros totales | 30.000 millones (según model card del modelo base; recuento no verificado) |
| Parámetros activos | ~3.000 millones por token |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantización | MLX 4 bits en este repositorio; el autor ofrece builds de 8, 6, 4, 3, 2.5, TCQ 2.5, 2 y TCQ 1.75 bits; existe además versión GGUF para llama.cpp |
| Idiomas soportados | No disponible (el conjunto de calibración incluye varios idiomas, pero la model card no enumera los idiomas oficiales) |
| Licencia | openmdw-1.1 (`license: other`) |
| Formato de pesos | safetensors (MLX) |
| Tamaño del repositorio | 18,9 GB |
| Librería | mlx (mlx-lm) |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |

Precisión por componentes en este build: expertos a 4 bits; capas de atención, Mamba y de expertos compartidos a 8 bits; embeddings y capa de salida a 8 bits; routers y normalizaciones en BF16. La receta completa está en `layerfit-recipe.json`.

## Arquitectura y entrenamiento

El modelo original es un MoE híbrido: combina capas de atención con capas estilo Mamba en un esquema de tipo `nemotron_h`, con 23 capas de expertos y 128 expertos por capa. De los 30.000 millones de parámetros, unos 3.000 millones se activan en cada token. NVIDIA lo orientó a programación agéntica, uso de herramientas y razonamiento, con una ventana de contexto de 1M de tokens.

Sobre esta base, netprojects aplica LayerFit v3, que ajusta el rango de redondeo de cada grupo de pesos ponderando la importancia de cada entrada sobre texto de calibración. Al ser el modelo un MoE con 128 expertos por capa, cada experto se redondea con el texto que realmente se enruta hacia él, y se elige el redondeo que mejor se aproxima al original en texto reservado. El conjunto de calibración mezcla respuestas del propio modelo, texto general, código y varios idiomas, incluido el conjunto de calibración de oMLX (Apache-2.0). La model card no documenta detalles de datos de preentrenamiento ni de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento de propósito general.
- Programación y asistencia en tareas de desarrollo, con foco en uso agéntico.
- Llamada a herramientas (tool calling / function calling) según la model card, sin requerir `trust-remote-code` en este build.
- Uso en flujos agénticos multi-paso y de razonamiento (etiqueta `reasoning`).
- Conversación multiturno con ventana de contexto de hasta 1M de tokens.
- Capacidad multilingüe en el entrenamiento y en la calibración; el listado oficial de idiomas no está disponible.
- Ejecución en Apple Silicon mediante mlx-lm, con opción de cuantizaciones alternativas en la familia LayerFit del mismo autor.

## Casos de uso

- Atención al cliente y chat multiturno con históricos extensos: la ventana de 1M tokens permite cargar conversaciones, manuales y registros previos sin truncado agresivo, algo útil en entornos con Mac de 32 GB que no pueden alojar el modelo en 8 bits.
- Asistente de programación local en Mac para desarrollo individual: la combinación de soporte de tool calling y razonamiento habilita peticiones como leer ficheros del proyecto, ejecutar búsquedas y devolver parches, ejecutándose íntegramente en local sin enviar código a terceros.
- Automatización de agentes de desarrollo en pipelines CI/CD: el modelo puede invocarse localmente para revisar diffs, sugerir tests o resumir cambios con llamadas a herramientas internas, reduciendo coste de API.
- Análisis de documentos muy largos: contratos, informes técnicos o expedientes de varios cientos de miles de tokens caben en el contexto; la compilación 4 bits permite hacerlo en un Mac de 32 GB sacrificando algo de fidelidad.
- Prototipado de investigación en IA: adecuado para experimentar con modelos MoE híbridos, recetas de cuantización y agentes locales antes de mover cargas a GPUs más grandes.
- Asistencia de código y refactorización en entornos con restricciones de confidencialidad: al ejecutarse en hardware propio con mlx-lm, el código no sale de la máquina; la receta de cuantización y los ficheros de configuración son reproducibles en local.
- Evaluación de compromisos de cuantización: útil como caso práctico de cómo un modelo MoE de 30B se degrada al bajar a 4 bits y por qué merece la pena usar una receta como LayerFit frente a un redondeo plano.

## Benchmarks y rendimiento

La model card proporciona datos de fidelidad de la cuantización frente al modelo original, no resultados de benchmarks generales del modelo base.

| Build | Tamaño | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit | 33,6 GB | 97,8% | 95,1% | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| LayerFit 6-bit | 26,2 GB | 97,8% | 94,5% | 0,006 | 0,019 | 47/50 | 28,2 GB |
| LayerFit 4-bit (este build) | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |
| Plain 4-bit, mismo tamaño | 18,9 GB | 95,6% | 90,8% | 0,020 | 0,054 | 48/50 | 20,8 GB |
| oQ4e (build público de dsif2012) | 18,9 GB | 96,7% | 92,1% | 0,012 | 0,040 | – | – |
| LayerFit 2-bit | 11,5 GB | 91,2% | 81,9% | 0,090 | 0,221 | 47/50 | 13,5 GB |

En el mismo tamaño, LayerFit 4-bit reduce el KL de 0,020 a 0,012 en respuestas propias y de 0,054 a 0,040 en documentos respecto al redondeo plano. El GSM8K cae ligeramente (46/50 frente a 48/50 del build plano), algo que la model card no comenta. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 18,9 GB; los tests del autor miden 20,8 GB de memoria pico en Apple Silicon.
- Macs objetivo: 32 GB de memoria unificada para este build. El propio autor recomienda builds superiores (8 bits para 64 GB, 6 bits para 48 GB) o inferiores (3 bits y 2.5 bits para 24 GB, 2 bits y TCQ 2.5 bits para 18 GB, TCQ 1.75 bits para 16 GB).
- GPUs NVIDIA: no es el objetivo de este repositorio; para A100, H100 o RTX 4090 existen versiones GGUF y el modelo base pueden ejecutarse con vLLM, pero los datos de memoria específicos no están en la información proporcionada.
- Motor de despliegue: mlx-lm estándar (`--trust-remote-code` no es necesario en este build; los builds TCQ sí lo requieren). Alternativa para otras plataformas: los GGUF de netprojects mediante llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del chip Apple Silicon concreto y del tamaño de la ventana de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización analizada | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (LayerFit MLX 4-bit) | 30B totales / ~3B activos | 1M tokens | 4 bits LayerFit v3 | openmdw-1.1 | 18,9 GB, mlx-lm |
| Nemotron-Labs-Cascade-3-30B-A3B (Plain MLX 4-bit) | 30B totales / ~3B activos | 1M tokens | 4 bits plano | openmdw-1.1 | 18,9 GB; KL 0,020 / 0,054; mismo siguiente token 95,6% / 90,8% |
| Nemotron-Labs-Cascade-3-30B-A3B (oQ4e, dsif2012) | 30B totales / ~3B activos | 1M tokens | 4 bits oQ | openmdw-1.1 (heredada) | 18,9 GB; métricas casi idénticas a LayerFit 4-bit |
| Nemotron-Labs-Cascade-3-30B-A3B (GGUF) | 30B totales / ~3B activos | 1M tokens | Varias en GGUF | openmdw-1.1 | Pensado para llama.cpp, no Apple Silicon específico |

La comparativa se limita a variantes de cuantización del mismo modelo base; no se dispone de información sobre otros modelos de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Degradación por cuantización: frente al original en BF16, la fidelidad baja a 96,7% de coincidencia de siguiente token en respuestas propias y 92,2% en documentos; en GSM8K la model card reporta 46/50, dos puntos por debajo del build 4 bits plano (48/50). El autor no explica la causa.
- Riesgo de alucinación inherente al modelo base: no se documentan mitigaciones específicas del proceso de cuantización ni evaluciones de veracidad.
- Idiomas: la model card no enumera los idiomas oficialmente soportados; la calibración cubre varios, pero no es prueba de cobertura.
- Licencia openmdw-1.1: restringe ciertos usos comerciales y de redistribución; conviene revisar el texto completo antes de integrarlo en producto.
- Contexto de 1M: aunque el modelo lo anuncia, la ventana máxima efectiva y la degradación de atención a larga distancia no están documentadas en la información proporcionada.
- Coste de memoria con contexto largo: el modelo consume 20,8 GB en pruebas cortas; ventanas grandes incrementan la memoria de la caché KV y pueden no caber en Macs de 32 GB.
- Los builds TCQ de la familia (2,5 y 1,75 bits) requieren `--trust-remote-code` y ejecutan código personalizado; este build de 4 bits no, pero conviene revisar la configuración del repositorio.
- Recuento de parámetros no verificado según la propia ficha de Hugging Face: no debe usarse para inferir tamaño de pesos ni VRAM.
- La recipe LayerFit v3 y la marca registrada pertenecen a NetProjects; la reproducción de la cuantización exige seguir el repositorio indicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build 8 bits: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- Build 6 bits: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Build 3 bits: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Build 2.5 bits: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build TCQ 2.5 bits: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Build 2 bits: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Build TCQ 1.75 bits: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Versión GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Repositorio de la receta LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibración oMLX: https://github.com/jundot/omlx
- Build oQ4e público: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build oQ6e público: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Build oQ8e público: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Build oQ3.5e público: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Perfil del autor: https://huggingface.co/netprojects
