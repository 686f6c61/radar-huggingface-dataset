# tarekfurthy/OLMoE-1B-7B-0125-Instruct-ternary-tq1_0

## Resumen

Esta ficha describe una cuantización ternaria del modelo OLMoE-1B-7B-0125-Instruct, publicada por el usuario tarekfurthy (con el método denominado "trnr"). No es un modelo nuevo: es un artefacto de compresión que ternariza únicamente los pesos de los expertos del OLMoE original (desarrollado por AllenAI), dejando atención, embeddings, cabeza de salida y router en F16. El resultado se empaqueta en el tipo TQ1_0 de llama.cpp, con un peso medio de 1,6875 bits por peso en los expertos y un fichero completo de 2,327 GB.

OLMoE es un transformer con mezcla de expertos (MoE) de 6.923.356.160 parámetros totales y aproximadamente 1.300 millones activos por token (7B totales, 1B activos, de ahí el nombre). Esta versión ternaria reduce drásticamente el espacio en disco respecto a fp16, pero a costa de un aumento de perplejidad de 3,08 veces (de 9,1512 a 28,2286 en wikitext-2-raw con 8 fragmentos de 512 tokens). Es relevante para quienes necesitan ejecutar un MoE en hardware muy limitado (CPU, sin GPU) y aceptan una degradación de calidad significativa a cambio de tamaño y velocidad.

La advertencia principal es que el artefacto **no funciona en llama.cpp estándar**: requiere un fork específico (trnr.cpp) o la aplicación de un parche de 4 KB, porque almacena un tensor de rotación (`trnr.rot`) que el upstream desconoce. En llama.cpp sin parchear el modelo carga pero genera texto sin sentido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basado en allenai/OLMoE-1B-7B-0125-Instruct; pesos de expertos ternarizados ({-1, 0, +1}) empaquetados en TQ1_0 |
| Parametros totales | 6.923.356.160 |
| Parametros activos | Aproximadamente 1.300 millones por token (modelo 1B-7B del nombre); dato exacto no disponible en la informacion |
| Longitud de contexto | No disponible en la informacion proporcionada (corresponde al modelo base OLMoE-1B-7B-0125-Instruct) |
| Tipos de cuantizacion | Ternaria TQ1_0 en pesos de expertos (1,6875 bits/peso, escala fp16 por bloque de 256 columnas de entrada); resto en F16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp), con tensor adicional `trnr.rot` |

## Arquitectura y entrenamiento

El modelo base OLMoE-1B-7B-0125-Instruct es un transformer con mezcla de expertos de 16 capas, con 6.923.356.160 parámetros totales y en torno a 1.300 millones activos por token. Esta versión no reentrena ni ajusta el modelo: aplica una ternarización post-entrenamiento sobre los pesos de los expertos. El proceso descrito en la model card consta de cuatro pasos: (1) una rotación ortogonal aleatoria densa R, compartida por las 16 capas, aplicada solo a la entrada de gate_up, con el router plegado por la misma R para no alterar el enrutamiento; (2) una escala ternaria por bloque de 256 elementos ajustada mediante un objetivo de mínimos cuadrados ponderado por la Hessiana; (3) feedback de error canónico de GPTQ entre bloques, con una Hessiana por experto para down_proj; y (4) empaquetado de bytes en el layout de TQ1_0, verificado byte a byte contra el codificador propio de llama.cpp.

La innovación técnica clave es el uso de una escala aprendida por bloque en lugar de la escala absmax del cuantizador TQ1_0 estándar de llama.cpp. Según el autor, el cuantizador TQ1_0 de serie es inutilizable para este modelo: su escala absmax envía aproximadamente el 92% de los pesos a cero y produce una perplejidad de 5178. No se usó fine-tuning. El autor sostiene que el pipeline está en el óptimo para el alfabeto ternario: el óptimo escalar de tres niveles para pesos gaussianos es un NMSE de 0,1903 y este pipeline mide 0,1954, por lo que la brecha restante se atribuye al propio alfabeto ternario y no al ajuste.

## Capacidades

- Generación de texto conversacional, heredada del modelo base OLMoE-1B-7B-0125-Instruct (etiquetado como "conversational").
- Razonamiento y conocimiento general en la medida en que lo conserve el modelo base tras la ternarización; la degradación medida en perplejidad es de 3,08 veces.
- Capacidades de código y matemáticas del modelo base, presumiblemente degradadas por la cuantización; no hay datos específicos en la información disponible.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada para esta versión cuantizada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución en CPU sin GPU ni kernels personalizados (aproximadamente 16 tok/s con 4 hilos de CPU, según el autor).
- No se mencionan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Inferencia en CPU sin GPU: el fichero completo ocupa 2,327 GB y el autor reporta unos 16 tok/s con 4 hilos de CPU sin kernels personalizados, lo que permite ejecutar un MoE en portátiles o servidores sin acelerador. Adecuado para prototipado y entornos con restricciones de hardware.
- Despliegue en dispositivos de borde con poca memoria: los 1,359 GB de pesos de expertos a 1,6875 bits/peso permiten mantener el modelo en memoria en placas con pocos gigabytes disponibles, a cambio de aceptar la pérdida de calidad.
- Experimentación académica con cuantización ternaria: el artefacto y el parche asociado sirven para reproducir y estudiar el método trnr (rotación ortogonal, escalas por bloque, GPTQ) sobre un MoE real.
- Pruebas de pipelines de llama.cpp modificados: útil para validar forks o parches que añadan tensores personalizados como `trnr.rot`, con la comprobación de cordura de perplejidad (~28,23) como test de integración.
- Generación de texto de baja criticidad en local: borradores, resúmenes o respuestas conversacionales donde una perplejidad 3,08 veces mayor sea tolerable y el coste de infraestructura sea prioritario.
- Comparación de estrategias de compresión: sirve como referencia empírica frente a cuantizaciones de 4 u 8 bits del mismo OLMoE para medir el compromiso entre tamaño y calidad en un MoE.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son de perplejidad y velocidad, no de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Perplejidad (wikitext-2-raw, 8 x 512 tokens) | 28,2286 |
| Perplejidad de referencia fp16 (mismo protocolo y build) | 9,1512 |
| Ratio de perplejidad frente a fp16 | 3,08x |
| Velocidad | ~16 tok/s en 4 hilos de CPU, sin GPU ni kernels personalizados |
| Peso de expertos | 1,359 GB a 1,6875 bits/peso, 46% de ceros exactos |
| Tamano total del fichero | 2,327 GB |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero completo son 2,327 GB; en CPU no requiere VRAM. En GPU, el espacio necesario ronda los 2,4 GB más overhead de contexto y buffers de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos unos 3-4 GB de memoria libre podría alojar los pesos; no se especifican modelos concretos en la información. El autor reporta ejecución en CPU sin GPU.
- Cabe en GPU de consumo: sí, por tamaño (por ejemplo, tarjetas con 4 GB o más), aunque el rendimiento en GPU no está documentado.
- Opciones de despliegue: exclusivamente llama.cpp con el fork trnr.cpp (rama `trnr-rot`) o un checkout limpio en el commit 16f090f9 con el parche `trnr_rot.patch` aplicado. También se ofrece un árbol precompilado `trnr.cpp.tar.gz`. No es compatible con vLLM, TGI, Ollama ni llama.cpp estándar sin el parche.
- Latencia y throughput: ~16 tok/s en 4 hilos de CPU, sin GPU ni kernels personalizados (dato del autor). No hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Perplejidad (wikitext-2, mismo protocolo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este artefacto (OLMoE ternario TQ1_0) | 6,92B totales / ~1,3B activos | No disponible | Ternaria TQ1_0 (1,6875 bits/peso en expertos) | 28,2286 (3,08x fp16) | Apache-2.0 | GGUF + fork trnr.cpp |
| allenai/OLMoE-1B-7B-0125-Instruct (fp16) | 6,92B totales / ~1,3B activos | No disponible en la informacion | fp16 | 9,1512 | Apache-2.0 | Hugging Face, llama.cpp estándar |
| Cuantizaciones estándar de OLMoE en llama.cpp (Q4, Q8, etc.) | 6,92B totales / ~1,3B activos | No disponible | 4-8 bits | No disponible | Apache-2.0 | llama.cpp estándar |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Requiere un fork o parche de llama.cpp**: en llama.cpp estándar el modelo carga pero genera texto sin sentido, porque el tensor de rotación `trnr.rot` no se lee. Es imprescindible usar trnr.cpp (rama `trnr-rot`) o aplicar `trnr_rot.patch` sobre el commit 16f090f9.
- Degradación de calidad sustancial: perplejidad 3,08 veces superior a fp16. El propio autor advierte que la perplejidad no es calidad y que las tareas downstream se degradan más de lo que sugiere wikitext.
- La brecha se atribuye al alfabeto ternario: el autor afirma estar en el óptimo para tres niveles (NMSE 0,1954 frente al óptimo 0,1903), por lo que no cabe esperar mejoras por ajuste del pipeline.
- No se usó fine-tuning, por lo que no hay recuperación de calidad posterior a la cuantización.
- El cuantizador TQ1_0 estándar de llama.cpp no sirve para este modelo (escala absmax con ~92% de pesos a cero y perplejidad 5178); solo funciona la escala aprendida por bloque.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta versión; se heredan del modelo base y probablemente se amplifican por la cuantización.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia Apache-2.0, que permite uso comercial, pero el requisito de un fork no oficial de llama.cpp añade riesgo de mantenimiento en producción.
- Popularidad muy baja (179 descargas, 0 likes) y fecha de creación futura en los metadatos; conviene validar el artefacto antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tarekfurthy/OLMoE-1B-7B-0125-Instruct-ternary-tq1_0
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
- Fork trnr.cpp (rama `trnr-rot`): https://github.com/fourthyplayz/trnr.cpp
- llama.cpp upstream (commit de referencia 16f090f9): https://github.com/ggml-org/llama.cpp
- Parche `trnr_rot.patch` y árbol precompilado `trnr.cpp.tar.gz`: incluidos en el repositorio de Hugging Face del modelo
