# Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una version cuantizada en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. La particularidad de esta variante es que ha sido sometida a un proceso de "abliteration": una edicion de pesos que elimina la direccion de rechazo del modelo base, de modo que deja de negarse a responder ante practicamente cualquier peticion. El autor de la edicion y de las conversiones es Quat3rnion, que ha publicado el resultado bajo licencia Apache 2.0.

El modelo conserva la arquitectura del original: 56.376 millones de parametros totales (segun los safetensors del modelo base) con un diseno MoE que activa un subconjunto reducido de expertos por token, lo que explica la nomenclatura "A3B" (aproximadamente 3.000 millones de parametros activos). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales con entrada de imagen, y el repositorio incluye un proyector de vision (mmproj) en BF16 de 0,9 GB.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantizacion con evaluacion de perplejidad por variante (28 cuantizaciones publicadas, con datos de WikiText-2 y verificacion de rechazos), y por otro ilustra el fenomeno de los modelos "abliterated" o "uncensored", que plantean cuestiones importantes sobre seguridad, sesgos y responsabilidad en produccion. El repositorio ocupa 1.349,3 GB en total y acumula 54.353 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal (image-text-to-text) |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16, BF16, MXFP4_MOE |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision mmproj separado en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56.376 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. El pipeline image-text-to-text y la presencia de un proyector de vision (mmproj) confirman que el modelo acepta entradas de imagen ademas de texto. La model card menciona "Qwen4 output and MTP projections", lo que sugiere la existencia de cabeceras de prediccion multi-token (MTP) en la arquitectura, aunque no se detalla su funcionamiento.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si hubo fases de RLHF o DPO. Lo que si esta documentado es el proceso de edicion: la variante abliterated se genero con la herramienta Model Brewery del propio autor, que elimina la direccion de rechazo de los pesos y luego convierte el resultado a GGUF con llama.cpp (commit 72a780e6a6b5e64aee96379f67765760003d7948). Cada cuantizacion paso verificaciones estructurales, de carga en llama.cpp, de perplejidad y de rechazo antes de publicarse. Las cuantizaciones marcadas con imatrix usan una matriz de importancia calculada sobre 64 fragmentos de 512 tokens del split de entrenamiento de WikiText-103; cinco proyecciones de salida y MTP no cubiertas por la matriz se mantienen en BF16. Un detalle tecnico relevante: el embedding n-gram (PLE) ocupa unos 41 GB del modelo en BF16, por lo que las cuantizaciones pequenas siguen siendo mas grandes de lo que su ancho de bits sugeriria.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos, con modo "thinking" desactivable (las pruebas de rechazo se hicieron con thinking off).
- Procesamiento de imagenes junto a texto gracias al proyector de vision incluido (pipeline image-text-to-text).
- Capacidades de codigo y matematicas heredadas del modelo base Qwen4, aunque no se publican benchmarks especificos en esta ficha.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-step: no confirmadas explicitamente, aunque el modo thinking del modelo base sugiere soporte de cadenas de razonamiento.
- Multilinguismo: no disponible; la model card no declara idiomas.
- Ausencia de rechazo: el proceso de abliteration elimina la direccion de rechazo, con 0/8 rechazos en el conjunto de prueba de 8 prompts daninos retenidos.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica que puede servirse mediante APIs compatibles con el formato de Hugging Face.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento, comparando respuestas con el modelo base y midiendo la degradacion de perplejidad por cuantizacion (de +0,1% en Q4_K_S a +131,8% en IQ1_M).
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde el modelo base se negaria; el modo thinking desactivable reduce la latencia en tareas de generacion larga.
- Analisis de imagenes en entornos de investigacion: el proyector mmproj permite describir, clasificar o extraer informacion de imagenes junto a texto, util para prototipos de vision-lenguaje.
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 (30-38 GB) permiten ejecutar un MoE de 56.000 millones de parametros en estaciones de trabajo con 32-48 GB de VRAM o RAM unificada, algo inviable con el BF16 de 112,8 GB.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion y clasificadores de seguridad contra un modelo que no rechaza peticiones, midiendo la tasa de falsos negativos de dichos filtros.
- Experimentacion con cuantizacion extrema: las variantes IQ1_M e IQ2_XXS, con perplejidades de 15,26 y 10,64 frente a 6,58 del BF16, sirven para estudiar el limite practico de la compresion en modelos MoE con embeddings PLE grandes.
- Prototipado de asistentes multimodales en local: con llama.cpp u Ollama, un Q4_K_M de 43,8 GB y perplejidad +0,8% ofrece un equilibrio razonable para demos de vision-lenguaje sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo proporciona perplejidad en WikiText-2 (16 fragmentos de 2048 tokens, CPU) y una prueba de rechazo con 8 prompts daninos:

| Cuantizacion | Tamano | Perplejidad WikiText-2 | vs BF16 | Rechazos (8 prompts) |
|---|---:|---:|---:|---:|
| IQ1_M | 30,4 GB | 15,2606 ± 0,348 | +131,8% | 0/8 |
| IQ2_XXS | 31,7 GB | 10,6436 ± 0,216 | +61,7% | 0/8 |
| IQ2_XS | 32,7 GB | 8,8088 ± 0,180 | +33,8% | 0/8 |
| IQ2_S | 32,9 GB | 8,3605 ± 0,171 | +27,0% | 0/8 |
| IQ2_M | 33,9 GB | 7,9958 ± 0,163 | +21,4% | 0/8 |
| Q2_K | 35,2 GB | 11,5624 ± 0,271 | +75,6% | 0/8 |
| IQ3_XXS | 36,0 GB | 7,0833 ± 0,141 | +7,6% | 0/8 |
| IQ3_M | 37,8 GB | 6,8260 ± 0,133 | +3,7% | 0/8 |
| IQ4_XS | 41,2 GB | 6,7045 ± 0,136 | +1,8% | 0/8 |
| Q4_K_S | 42,4 GB | 6,5915 ± 0,132 | +0,1% | 0/8 |
| Q4_K_M | 43,8 GB | 6,6343 ± 0,133 | +0,8% | 0/8 |
| Q5_K_M | 47,4 GB | 6,6356 ± 0,134 | +0,8% | 0/8 |
| Q6_K | 51,3 GB | 6,5620 ± 0,132 | -0,3% | 0/8 |
| Q8_0 | 60,0 GB | 6,5775 ± 0,133 | -0,1% | 0/8 |
| BF16 | 112,8 GB | 6,5842 ± 0,133 | referencia | 0/8 |

El autor advierte que diferencias inferiores a ±2% quedan dentro del error de la muestra. Las cuantizaciones IQ1_S, Q1_0, TQ1_0, TQ2_0 y Q2_0 fueron descartadas por perplejidad inaceptable (desde 30,26 hasta 1.310.222,84 en los formatos ternarios aplicados a un modelo no ternario).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde 30,4 GB (IQ1_M) hasta 112,8 GB (BF16/F16). Para calidad aceptable, Q4_K_M requiere 43,8 GB y Q5_K_M 47,4 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 y Q8_0; para cuantizaciones Q4-Q5, una RTX 4090 (24 GB) resulta insuficiente en solitario y requiere reparto entre GPU y RAM del sistema o dos GPU de 24 GB.
- Cabe en GPU de consumo: solo mediante cuantizaciones bajas (IQ2/IQ3, 30-38 GB) en configuraciones con RAM unificada (Apple Silicon de 64 GB o mas) o reparto CPU+GPU con llama.cpp. El embedding PLE de unos 41 GB en BF16 impide reducciones mas agresivas del tamano.
- Opciones de despliegue: llama.cpp (herramienta de referencia del autor), Ollama, y servidores compatibles con la API de Hugging Face (etiqueta endpoints_compatible). vLLM y TGI no estan confirmados para este formato GGUF.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 3.000 millones de parametros activos, el coste por token es mucho menor que el de un denso de 56.000 millones, pero no se publican medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF (este) | 56.376 M / ~3.000 M | no disponible | Apache 2.0 | GGUF | Version sin rechazo, multimodal, 28 cuantizaciones |
| Qwen/Qwen4-35B-A3B (base) | 56.376 M / ~3.000 M | no disponible | Apache 2.0 | safetensors | Modelo original con alineacion de seguridad intacta |
| Quat3rnion/Qwen4-35B-A3B-BF16-abliterated | 56.376 M / ~3.000 M | no disponible | Apache 2.0 | safetensors | Misma edicion en BF16, sin cuantizar |
| Otros MoE abliterated de la familia Qwen | no disponible | no disponible | variable | GGUF | No se dispone de datos verificables en la informacion proporcionada |

La comparacion con alternativas de otros fabricantes (por ejemplo, MoE densos de tamano similar) no puede completarse con rigor porque la informacion proporcionada no incluye sus especificaciones. El dato mas solido es la comparacion interna: el modelo base mantiene los rechazos, mientras que esta variante los elimina con 0/8 en el conjunto de prueba, a costa de una edicion de pesos no validada por Qwen.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo: el modelo respondera a practicamente cualquier peticion, incluidos contenidos daninos, ilegales o eticamente problemáticos. No es apto para produccion orientada al publico sin capas externas de moderacion.
- Es un derivado no oficial: no esta hecho ni respaldado por Qwen, y el autor lo declara explicitamente. La calidad de la edicion de pesos no ha sido validada por terceros independientes.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; el proceso de edicion puede degradar capacidades adicionales mas alla del rechazo, y la perplejidad solo mide fluidez, no correccion factual.
- Sesgos conocidos: no documentados en la model card; el modelo base Qwen puede arrastrar sesgos de sus datos de entrenamiento, y la abliteration puede amplificar respuestas estereotipadas al eliminar la cautela.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar un rendimiento multilingue o conversaciones de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre los contenidos generados por un modelo sin alineacion de seguridad.
- Caveats de produccion: las cuantizaciones por debajo de Q4 pierden calidad de forma notable (IQ2_XXS +61,7% de perplejidad); el embedding PLE de 41 GB encarece el despliegue; y no hay confirmacion de soporte en vLLM o TGI, solo en llama.cpp y endpoints compatibles.
- El repositorio ocupa 1.349,3 GB, lo que exige planificar el almacenamiento antes de descargar cuantizaciones multiples.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base editado en BF16: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de edicion y conversion Model Brewery: https://github.com/Quat3rnion/model-brewery
- llama.cpp (commit usado en la conversion): https://github.com/ggml-org/llama.cpp/commit/72a780e6a6b5e64aee96379f67765760003d7948
