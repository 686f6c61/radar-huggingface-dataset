# tomngdev/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen de Alibaba. La versión aquí descrita es una cuantización en formato GGUF publicada por el usuario tomngdev, pensada para ejecución local con llama.cpp. El modelo original declara 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que lo sitúa en la gama de modelos MoE eficientes en inferencia. La model card del repositorio cuantizado indica que se trata de un modelo multimodal (pipeline image-text-to-text), con licencia Apache 2.0.

Esta ficha se refiere específicamente al artefacto GGUF publicado por tomngdev, que incluye dos cuantizaciones (Q4_K_XL y Q6_K_XL) generadas con el flag `--target-bpw` de llama-quantize y con una matriz de importancia (imatrix) tomada del repositorio de unsloth. El repositorio incorpora además los pesos MTP (multi-token prediction) cuantizados a Q8_0, lo que habilita decodificación especulativa en llama.cpp mediante `--spec-type draft-mtp`.

Es relevante para desarrolladores que necesitan desplegar un MoE multimodal de gran tamaño en hardware propio sin depender de infraestructura en la nube. No obstante, conviene señalar que los datos disponibles son escasos: la model card no documenta idiomas, benchmarks ni composición del dataset de entrenamiento, y el número de parámetros reportado en safetensors (20.480.458.752) no coincide con la denominación comercial del modelo (35B), lo que sugiere una discrepancia que el usuario debe verificar antes de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; tag `qwen4_moe` |
| Parámetros totales | 35B según denominación; 20.480.458.752 según safetensors del repo |
| Parámetros activos | 3B (según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_XL (target BPW 5,5366), Q6_K_XL (target BPW 7,6860); MTP en Q8_0; engram en Q8_0 o IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales presumiblemente safetensors |
| Modalidad | image-text-to-text (multimodal) |
| Tamaño del repo | 206,3 GB |
| Decodificación especulativa | Sí, mediante MTP (`--spec-type draft-mtp`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), identificado en los tags del repositorio como `qwen4_moe`. La model card no detalla el número de capas, la dimensión oculta, el número de expertos por capa ni la estrategia de enrutamiento. Tampoco se especifica el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La única información técnica concreta es la presencia de pesos MTP (multi-token prediction), que permiten decodificación especulativa en llama.cpp: el modelo predice varios tokens por paso y un modelo verificador valida las propuestas, reduciendo la latencia en generación autoregresiva.

El proceso de cuantización sí está documentado: se empleó la herramienta `llama-quantize` con el flag `--target-bpw`, que fija un objetivo de bits por peso en lugar de aplicar una receta fija. Se usó una imatrix generada por unsloth para calibrar la importancia de los pesos. Algunos tensores se mantienen idénticos en todas las cuantizaciones, según el archivo `recipe.txt`, y los pesos MTP se cuantizan a Q8_0. La ejecución recomendada en llama.cpp incluye un archivo auxiliar "engram" (en Q8_0 o IQ4_NL) que se carga con `--shard`, junto con parámetros de decodificación especulativa: `--spec-draft-n-max 3` y `--spec-draft-p-min 0.75`.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), lo que sugiere capacidad de visión.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible, pero esperable en un modelo Qwen de esta generación.
- Decodificación especulativa mediante MTP, con ganancia de throughput en llama.cpp.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en una máquina con GPU de consumo, gracias a su naturaleza MoE con solo 3B parámetros activos por token, que reduce el coste computacional frente a un modelo denso de 35B.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios combinados con texto, integrándose en pipelines de digitalización.
- Inferencia en estación de trabajo con llama.cpp: la cuantización Q4_K_XL (5,5366 BPW) permite cargar el modelo en GPUs con menos VRAM, mientras que Q6_K_XL (7,6860 BPW) ofrece mayor fidelidad para entornos con más memoria.
- Generación asistida por decodificación especulativa: el uso de MTP con `--spec-draft-n-max 3` es adecuado para aplicaciones de baja latencia, como autocompletado o chat interactivo, donde cada milisegundo cuenta.
- Prototipado de agentes multimodales: al combinar visión y texto en un solo modelo, sirve para construir asistentes que interpretan pantallazos y responden en lenguaje natural, sin orquestar dos modelos separados.
- Despliegue en servidor con llama-server: el comando documentado (`llama-server -hf ...`) permite exponer el modelo como API compatible con endpoints, útil para integrarlo en aplicaciones web internas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece dos recetas (Q4_K_XL y Q6_K_XL) con BPW objetivo distinto, lo que facilita medir el compromiso entre calidad y memoria en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el BPW declarado, Q4_K_XL a 5,5366 BPW sobre 35B parámetros rondaría los 24 GB de pesos, y Q6_K_XL a 7,6860 BPW rondaría los 33 GB, a lo que hay que sumar el archivo engram y el contexto KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamaño, Q4_K_XL podría caber en una RTX 4090 (24 GB) de forma ajustada; Q6_K_XL requeriría GPUs de 40-48 GB (A100 40GB, A6000, L40S) o configuraciones multi-GPU.
- GPU de consumo: Q4_K_XL es la opción más viable en consumer; Q6_K_XL probablemente no quepa en una sola GPU de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), con soporte de sharding para el archivo engram y decodificación especulativa MTP. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. La inclusión de MTP sugiere que el autor prioriza reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este GGUF) | 35B (denominación) | 3B | no disponible | Apache 2.0 | GGUF |
| Modelo base Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | Apache 2.0 | safetensors |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | 3B | no disponible | Apache 2.0 | GGUF (imatrix propia) |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos MoE de la familia Mixtral o DeepSeek) no está disponible en la información proporcionada. La diferencia principal entre este repositorio y el de unsloth es la receta de cuantización: tomngdev usa `--target-bpw` con la imatrix de unsloth, mientras que unsloth publica sus propias cuantizaciones.

## Limitaciones y advertencias

- Discrepancia de parámetros: el campo safetensors del repo reporta 20.480.458.752 parámetros, mientras que la denominación del modelo indica 35B. Es imprescindible verificar el tamaño real antes de dimensionar hardware.
- Idiomas no declarados: no se puede garantizar calidad en castellano ni en otros idiomas distintos del inglés sin evaluación previa.
- Sin benchmarks: no hay métricas publicadas de calidad, lo que impide estimar la degradación introducida por la cuantización Q4_K_XL frente a Q6_K_XL o frente al modelo original.
- Riesgo de alucinación: no cuantificado; como en cualquier LLM, debe validarse la salida en aplicaciones críticas.
- Sesgos: no documentados por el autor.
- Contexto desconocido: la longitud de ventana no se especifica, lo que limita el diseño de aplicaciones que dependan de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe conservar los avisos de licencia y verificar que el modelo base cumple las mismas condiciones.
- Dependencia de llama.cpp: el flujo documentado usa flags específicos (`--spec-type draft-mtp`, `--shard`) que requieren una versión reciente de llama.cpp; versiones antiguas pueden no soportarlos.
- Repositorio con 0 descargas y 1 like: no hay evidencia de validación comunitaria de la calidad de estas cuantizaciones concretas.
- Fecha de creación futura (2026-12-04): el timestamp del repositorio es posterior a la fecha actual, lo que puede indicar un error de metadatos o una programación; conviene verificar la integridad del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tomngdev/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de unsloth con imatrix: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Imatrix de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/imatrix_unsloth.gguf_file
- Receta de cuantización: https://huggingface.co/tomngdev/Qwen4-35B-A3B-GGUF/blob/main/recipe.txt
