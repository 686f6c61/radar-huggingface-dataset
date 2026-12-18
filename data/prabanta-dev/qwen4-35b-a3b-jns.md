# prabanta-dev/Qwen4-35B-A3B-JNS

## Resumen

Qwen4-35B-A3B-JNS es una conversion al formato JNS del modelo Qwen4-35B-A3B de Alibaba Cloud, realizada por el desarrollador prabanta-dev para su motor de inferencia Janas-LLM. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para ejecucion local en CPU y GPU (Vulkan) en equipos de consumo. El formato JNS permite que los expertos que no caben en memoria se lean desde disco, lo que facilita la inferencia en portatiles.

El modelo base incorpora un bloque de prediccion multi-token (MTP) que acelera la decodificacion especulativa, y atencion dispersa (sparse attention) que reduce el coste computacional en contextos largos. Segun las mediciones del autor en una CPU Intel Core Ultra 9 185H, alcanza 92,7 tokens/s de prefill y 23,3 tokens/s de generacion con un prompt de 512 tokens, con una coincidencia del 97,4% en el token mas probable respecto a llama.cpp sobre 4.096 posiciones de prosa en ingles.

La relevancia de esta ficha radica en que documenta una via alternativa de despliegue para modelos MoE de gran tamano en hardware modesto, con verificacion criptografica de pesos y soporte de razonamiento configurable y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 256 expertos, con bloque de prediccion multi-token (MTP) y atencion dispersa |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible (se mencionan pruebas con 4.096 tokens) |
| Tipos de cuantizacion | Q4_K_M (con y sin importance matrix, etiquetados como gq4km y q4km); bloque MTP en Q8_0 |
| Idiomas soportados | no disponible (se mencionan pruebas en ingles, italiano y C) |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato propietario de Janas-LLM); convertible desde GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 256 expertos y aproximadamente 3.000 millones de parametros activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a contener 35.000 millones de parametros totales. Incluye un bloque de prediccion multi-token (MTP) para decodificacion especulativa y mecanismos de atencion dispersa que reducen el coste en secuencias largas (el autor reporta que la atencion dispersa lee posiciones mas alla de 2.048 tokens).

La conversion a JNS reorganiza cada tensor del GGUF original en regiones propias del formato, separando los tensores fusionados del convertidor de llama.cpp (matrices down e inject de los streams, queries con gate de la atencion, beta y alpha de las capas recurrentes) tal como aparecen en el checkpoint original. El bloque MTP se copia desde el GGUF de ggml-org excluyendo su embedding de tokens y su cabeza de salida, ya que se usan los del modelo principal. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en formato conversacional con el formato de chat propio del modelo.
- Razonamiento configurable mediante niveles de esfuerzo (`low`, `high`, `xhigh` o desactivado).
- Soporte de tool calling y function calling.
- Ejecucion de agentes y razonamiento multi-paso.
- Decodificacion especulativa mediante el bloque MTP (hasta tres borradores encadenados por pasada).
- Atencion dispersa para contextos largos (mas alla de 2.048 tokens).
- Capacidades multilingues: el autor reporta pruebas en ingles, italiano y codigo C, aunque no se detalla la lista completa de idiomas.
- Capacidades de vision: no soportadas en Janas-LLM segun la model card ("its pictures not yet").

## Casos de uso

- Inferencia local en portatil sin GPU: el modelo puede ejecutarse en CPU (probado en Core Ultra 9 185H con 92,7 tokens/s de prefill y 23,3 tokens/s de generacion) gracias a que los expertos no residentes en memoria se leen desde disco, lo que permite usar un MoE de 35B en equipos de consumo.
- Asistente de programacion en editor local: con soporte de tool calling y niveles de razonamiento configurables, puede integrarse en flujos de autocompletado y refactorizacion sin depender de la nube.
- Generacion de codigo en pipelines de CI/CD: el modelo puede invocarse desde scripts para generar pruebas, parches o documentacion, con la ventaja de que los pesos estan verificados por SHA-256 y el despliegue es reproducible.
- Razonamiento multi-paso en agentes: los niveles `low`, `high` y `xhigh` permiten ajustar el coste de razonamiento segun la tarea, util en agentes que encadenan llamadas a herramientas.
- Analisis de textos largos en ingles o italiano: la atencion dispersa mantiene coherencia mas alla de 2.048 tokens (97,7% de coincidencia con llama.cpp en posiciones posteriores a 2.048 sobre 4.096 tokens), adecuado para resumen y extraccion sobre documentos extensos.
- Despliegue en entornos con GPU Vulkan: Janas-LLM soporta ejecucion en GPU via Vulkan, lo que permite acelerar la inferencia en equipos con graficas de consumo sin necesidad de CUDA.
- Evaluacion comparativa de motores de inferencia: el repositorio incluye mediciones frente a llama.cpp (coincidencia del token mas probable y diferencia media de logits), util para investigadores que comparan implementaciones.

## Benchmarks y rendimiento

El autor publica mediciones de coincidencia con llama.cpp (mismo GGUF, solo CPU) y de velocidad en CPU:

| Prueba | Coincidencia token mas probable | Diferencia media de logits |
|---|---:|---:|
| C, dos textos de 512 tokens | 491 y 496 posiciones | 0,268 y 0,216 |
| Prosa en italiano, dos textos de 512 tokens | 457 y 462 posiciones | 0,248 y 0,278 |
| Prosa en ingles, 4.096 tokens | 3.991 (97,4%) | 0,279 |
| Posiciones posteriores a 2.048 (atencion dispersa) | 2.001 de 2.048 (97,7%) | no disponible |

| Metrica de velocidad (CPU, Core Ultra 9 185H) | Valor |
|---|---:|
| Prefill, prompt de 512 tokens | 92,7 tokens/s |
| Generacion, prompt de 512 tokens | 23,3 tokens/s |
| Generacion, prompt de 4.096 tokens | 20,2 tokens/s |
| Decodificacion especulativa (3 borradores, prosa italiana) | 17,4 tokens/s, 2,10 tokens por pasada |
| Decodificacion especulativa (3 borradores, C) | 23,0 tokens/s, 2,72 tokens por pasada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo principal `qwen4-35b-a3b-gq4km.jns` ocupa 32,90 GB y el bloque MTP 0,93 GB, por lo que en GPU se requiere al menos esa capacidad o el uso de lectura desde disco para los expertos no residentes.
- GPU recomendadas: no se especifican modelos concretos; Janas-LLM soporta GPU via Vulkan, por lo que cabe en GPUs de consumo con Vulkan y suficiente VRAM o con lectura desde disco.
- CPU: probado en Intel Core Ultra 9 185H con resultados de 23,3 tokens/s de generacion.
- Opciones de despliegue: Janas-LLM (Linux, Windows, macOS) mediante `janas-get` y `janas-chat`; conversion desde GGUF con `janas-get --from-gguf`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para el formato JNS (los archivos son leidos solo por Janas-LLM).
- Latencia y throughput: ver tabla de benchmarks (92,7 tokens/s prefill, 23,3 tokens/s generacion en CPU con prompt de 512 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-JNS | 35B totales / 3B activos | no disponible | Apache 2.0 | JNS | Conversion para Janas-LLM, CPU/GPU Vulkan |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (checkpoint) | Modelo base de Alibaba Cloud |
| Qwen4-35B-A3B-GGUF (ggml-org) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q8_0) | Cuantizaciones oficiales para llama.cpp |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos JNS solo pueden leerse con Janas-LLM; no son compatibles con llama.cpp, vLLM, Ollama ni otras herramientas estandar.
- El archivo `qwen4-35b-a3b-q4km.jns` (cuantizado con importance matrix) no puede reconstruirse desde lo publicado, porque ggml-org retiro ese GGUF de su repositorio.
- Janas-LLM requiere la version v2026.12.09 o posterior para verificar los bloques MTP; versiones anteriores de `janas-get` los rechazan.
- Las capacidades de vision del modelo base no estan implementadas en Janas-LLM.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma mas alla de las pruebas mencionadas.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no esta respaldado por Alibaba Cloud ni por ggml-org.
- El rendimiento medido corresponde a una CPU concreta (Core Ultra 9 185H); no se garantizan cifras equivalentes en otro hardware.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/Qwen4-35B-A3B-JNS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio Janas: https://github.com/prabanta-dev/janas
- README de Janas: https://github.com/prabanta-dev/janas#readme
- Documentacion de funcionalidades: https://github.com/prabanta-dev/janas/blob/main/docs/features.md
- Releases de Janas: https://github.com/prabanta-dev/janas/releases/latest
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
