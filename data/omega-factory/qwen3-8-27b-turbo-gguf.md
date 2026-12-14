# Omega-Factory/Qwen3.8-27B-Turbo-GGUF

## Resumen

Qwen3.8-27B-Turbo-GGUF es una compilación cuantizada y estructuralmente podada del modelo denso multimodal Qwen/Qwen3.8-27B, publicada por Omega-Factory. El modelo base es un transformer denso de 64 capas con capacidades de texto y visión (pipeline image-text-to-text), y esta build reduce el peso en disco de 54,66 GB a 18,68 GB en su variante recomendada Q4_K_M, lo que supone una compresión del 65,8 %. El repositorio incluye tres cuantizaciones (Q8_0, Q4_K_M y Q3_K_M) junto con un proyector multimodal auxiliar en BF16.

La relevancia de esta ficha radica en que no se trata de una mera conversión a GGUF: el autor declara haber podado estructuralmente las capas feed-forward del modelo denso antes de cuantizar, y publica una matriz de precisión con benchmarks emparejados (ARC-MC, GSM8K, MATH-500) y análisis de flips de McNemar a nivel de ítem para justificar que la compresión no degrada las capacidades de forma estadísticamente significativa. Esa trazabilidad es poco habitual en el ecosistema de cuantizaciones comunitarias.

El modelo está pensado para despliegue local con llama.cpp, llama-server y Ollama, con soporte de Flash Attention y offload completo a GPU. La longitud de contexto declarada es de 262.144 tokens, y la licencia es Apache 2.0, lo que facilita su uso comercial. El idioma declarado en los metadatos es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE), 64 capas |
| Parametros totales | 24.379.416.064 (~24,4 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q3_K_M (con imatrix) |
| Idiomas soportados | Inglés (declarado en metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más proyector multimodal mmproj en BF16) |
| Anchura FFN | 17.408 → 14.848 (tras poda) |
| Modalidades | Texto + visión (image-text-to-text) |
| Tamaño del repositorio | 119,8 GB |
| Descargas | 2.513 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 64 capas con una anchura de feed-forward de 17.408 que, tras el proceso de poda estructural aplicado por Omega-Factory, queda reducida a 14.848. No se trata de un modelo MoE, por lo que todos los parámetros se activan en cada paso de inferencia. La build incorpora un proyector multimodal independiente (`Qwen3.8-27B-Turbo-mmproj-BF16.gguf`) que habilita la entrada de imágenes junto con texto.

El proceso de derivación declarado por el autor consiste en podar estructuralmente las capas feed-forward del modelo denso base y, a continuación, cuantizar el resultado con imatrix. El autor advierte que el campo `base_model_relation` del Hub solo admite los valores adapter, finetune, merge y quantized, ninguno de los cuales describe una poda, por lo que se ha etiquetado como `quantized` como valor más cercano. La revisión del modelo base utilizada es `37561816e66b5b9153b1b64c10968c18c1e6f4a0`. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento de propósito general en inglés.
- Comprensión de imágenes combinada con texto (image-text-to-text) mediante el proyector mmproj incluido.
- Razonamiento matemático y aritmético, evaluado en GSM8K y MATH-500.
- Razonamiento de sentido común y conocimiento general, evaluado en ARC-Challenge.
- Despliegue compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp/Ollama.
- Conversación multi-turno (tag `conversational`).
- No se declara soporte explícito de tool calling, function calling ni modos de agente multi-paso en la información disponible.
- No se declara soporte de audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede mantener conversaciones multi-turno con una ventana de 262.144 tokens, adecuada para sesiones largas o documentos extensos introducidos como contexto.
- Análisis de documentos con imágenes: gracias al proyector multimodal, se pueden procesar capturas, diagramas o páginas escaneadas junto con preguntas en texto, usando `llama-mtmd-cli` con `--mmproj`.
- Despliegue en estaciones de trabajo con una sola GPU: la variante Q4_K_M de 18,68 GB permite ejecutar el modelo con offload completo (`-ngl 99 -fa on`) en GPUs de 24 GB o más, sin necesidad de clústeres.
- Servicio HTTP interno: `llama-server` expone una API compatible con endpoints, lo que facilita integrar el modelo en aplicaciones internas o prototipos de producto.
- Evaluación y experimentación con cuantizaciones: la matriz de precisión y los flips de McNemar permiten comparar el comportamiento de Q8_0, Q4_K_M y Q3_K_M frente a BF16 antes de elegir una variante para producción.
- Razonamiento matemático asistido: con resultados de GSM8K en torno al 89 % en Q4_K_M, es apto para resolver problemas aritméticos de varios pasos en entornos educativos o de validación.
- Prototipado con Ollama: la etiqueta `ollama run hf.co/...` permite probar el modelo en local con un solo comando, útil para demos y pruebas de concepto.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluación emparejada sobre 200 ítems por tarea, decodificación greedy con temperatura 0,0 y semilla 42):

| Variante | Tamaño en disco | Compresión | ARC-MC | GSM8K | MATH-500 |
|---|---:|---|---:|---:|---:|
| Base-BF16 | 54,66 GB | 1,00x | 93,50 % | 89,50 % | 28,00 % |
| Q8_0 | 25,92 GB | 2,11x | 97,00 % (+3,50 pp) | 89,50 % (+0,00 pp) | 21,50 % (-6,50 pp) |
| Q4_K_M (recomendada) | 18,68 GB | 2,93x | 97,00 % (+3,50 pp) | 89,00 % (-0,50 pp) | 29,00 % (+1,00 pp) |
| Q3_K_M | 15,95 GB | 3,43x | 98,00 % (+4,50 pp) | 92,00 % (+2,50 pp) | 29,00 % (+1,00 pp) |

Análisis de flips de McNemar para Q4_K_M: ARC-Challenge 194/200 correctos frente a 187/200 del base (1 roto, 8 arreglados, +3,50 pp); GSM8K 178 frente a 179 (8 rotos, 7 arreglados, -0,50 pp); MATH-500 58 frente a 56 (13 rotos, 15 arreglados, +1,00 pp). El autor señala que las mejoras en ARC-MC no se replicaron y que los intervalos de confianza al 95 % cruzan cero en GSM8K y MATH-500, por lo que no pueden separarse estadísticamente del BF16 a ese tamaño de muestra.

## Requisitos de hardware

- VRAM estimada: el tamaño en disco no equivale a VRAM; el autor advierte que la memoria en tiempo de ejecución depende de la arquitectura, el backend, el batch y la longitud de contexto. Como referencia, Q4_K_M ocupa 18,68 GB en disco y Q8_0 25,92 GB.
- GPU recomendadas: el autor menciona que la build se evaluó en una NVIDIA H200. Por tamaño, Q4_K_M encaja en GPUs de 24 GB (RTX 4090, A10G, L4 de 24 GB) con offload completo; Q8_0 requiere 32 GB o más (A100 40 GB, H100, RTX 5090 si dispone de 32 GB).
- GPU de consumo: Q4_K_M y Q3_K_M son viables en RTX 4090 (24 GB) y en GPUs de 16 GB solo con offload parcial o contextos reducidos.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), `llama-mtmd-cli` para multimodal, Ollama (`ollama run hf.co/Omega-Factory/Qwen3.8-27B-Turbo-GGUF`) y descarga directa con `huggingface-cli`.
- Parámetros recomendados: `-ngl 99 -fa on` para offload completo con Flash Attention; temperatura 0,6–0,7 y `min_p = 0,01` para chat interactivo; temperatura 0,0 y semilla 42 para evaluación determinista.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---:|---|---|---|
| Qwen3.8-27B-Turbo-GGUF (Q4_K_M) | ~24,4 B (podado) | 262.144 | Texto + visión | Apache 2.0 | GGUF |
| Qwen/Qwen3.8-27B (BF16) | ~24,8 B | 262.144 | Texto + visión | Apache 2.0 | safetensors |
| Qwen3.8-27B-Turbo-GGUF (Q8_0) | ~24,4 B (podado) | 262.144 | Texto + visión | Apache 2.0 | GGUF |
| Qwen3.8-27B-Turbo-GGUF (Q3_K_M) | ~24,4 B (podado) | 262.144 | Texto + visión | Apache 2.0 | GGUF |

No se dispone de información sobre otros modelos comparables de terceros en la documentación proporcionada. La comparación más directa es con el propio modelo base BF16, cuyos resultados en ARC-MC, GSM8K y MATH-500 se incluyen en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo solo declara inglés como idioma soportado; el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- La poda estructural de capas feed-forward puede alterar comportamientos no capturados por los tres benchmarks publicados; el autor reconoce que los intervalos de confianza al 95 % cruzan cero en varias tareas.
- Las mejoras aparentes en ARC-MC (+3,50 pp en Q4_K_M) no se replicaron en una segunda ejecución, según el propio autor.
- Q8_0 muestra una caída de -6,50 pp en MATH-500 respecto al BF16, con 19 ítems rotos frente a 6 arreglados; no es la variante recomendada para tareas matemáticas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- El tamaño en disco no equivale a VRAM: es necesario perfilar el consumo real de memoria con la longitud de contexto y el batch previstos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B, ya que la build deriva de él.
- El repositorio tiene 0 likes y 2.513 descargas en el momento de la consulta; es una build comunitaria, no oficial de Qwen.
- El campo `base_model_relation` está etiquetado como `quantized` por limitación del Hub, aunque la derivación real incluye poda estructural.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Qwen3.8-27B-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Página de release y benchmarks: https://omega-factory.ai/models/qwen3.8-27b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
