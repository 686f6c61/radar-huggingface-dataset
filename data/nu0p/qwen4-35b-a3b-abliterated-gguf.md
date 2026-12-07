# Nu0p/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es la distribucion en formato GGUF del modelo Nu0p/Qwen4-35B-A3B-Abliterated, una version "abliterated" (con los mecanismos de rechazo eliminados mediante edicion de pesos) del Qwen4-35B-A3B original de Alibaba Qwen. El autor de la cuantizacion y del ajuste es Nu0p. El modelo responde a peticiones que el original rechaza, manteniendo a la vez la capacidad de admitir desconocimiento, segun indica el autor.

Se trata de un modelo de arquitectura MoE (mixture of experts) con 56.376.690.560 parametros totales (unos 56,4 mil millones) y aproximadamente 3 mil millones de parametros activos por token, segun la nomenclatura A3B. El repositorio incluye cuantizaciones mixtas etiquetadas como HYB, un proyector de vision (mmproj) para entrada image-text-to-text y una cabeza de prediccion multi-token (MTP) utilizable para decodificacion especulativa.

Es relevante para desarrolladores que necesitan ejecutar localmente un modelo grande con vision y modo de razonamiento sobre hardware de consumo o estaciones de trabajo, y que requieren un comportamiento sin rechazos por defecto. La licencia es Apache 2.0, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con cabeza MTP y proyector de vision |
| Parametros totales | 56.376.690.560 (unos 56,4 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (denominacion A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso emplea `-c 32768` |
| Tipos de cuantizacion | HYB-IQ3_XXS, HYB-IQ3_S, HYB-Q3_K_XL, HYB-IQ4_XS, HYB-IQ4_NL, HYB-Q4_K_S, HYB-Q4_K_M, HYB-Q4_K_XL, HYB-Q5_K_S, HYB-Q5_K_M, HYB-Q5_K_XL, HYB-Q6_K_XL, Q8_0 (ademas de Q4_K_M, Q5_K_M y Q6_K en preparacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos base en bf16; BF16 GGUF intermedio |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: de los aproximadamente 56,4 mil millones de parametros totales solo se activan unos 3 mil millones por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Incluye un proyector de vision (mmproj en BF16 o F16, 0,9 GB) que habilita la entrada de imagenes, y una cabeza de prediccion multi-token (MTP, 2,0 GB en Q8_0) que los runtimes pueden usar para decodificacion especulativa.

El proceso de "abliteration" y la evaluacion (tasa de rechazos, honestidad, divergencia KL) se describen en la model card del modelo principal, no en la de esta cuantizacion. La cuantizacion se realizo con llama.cpp (build 56354d9, 2026-12-06): conversion de pesos bf16 a GGUF BF16, generacion de una importance matrix con `llama-imatrix` sobre 64 fragmentos de 512 tokens (aproximadamente 85% instrucciones ordinarias y 15% prompts que el original rechaza), y cuantizacion con `llama-quantize --tensor-type-file`. Las cuantizaciones HYB son de precision mixta: en HYB-Q4_K_XL la atencion y los expertos compartidos quedan en Q8_0, la capa de salida en Q6_K y los expertos enrutados en Q4_K/Q5_K. El esquema por tensor se toma de las cuantizaciones dinamicas de Unsloth del modelo original. Los tensores `ple_conv1d` de anchura 4 se mantienen en F16 y se excluyen de la importance matrix. Los archivos de mas de 45 GB se dividen con `llama-gguf-split`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" activado por defecto (esfuerzo de razonamiento "high"), desactivable por peticion y configurable en `low`, `high` o `xhigh`.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj.
- Capacidad de admitir desconocimiento ("I don't know"), preservada segun el autor tras la abliteration.
- Respuesta a peticiones que el modelo original rechaza (comportamiento "uncensored").
- Decodificacion especulativa mediante la cabeza MTP en los runtimes que la soportan.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un asistente conversacional grande: con cuantizaciones HYB-Q4_K_XL (36,2 GB) o inferiores, el modelo cabe en estaciones de trabajo de 48-64 GB de memoria y ofrece conversacion multi-turno con un MoE de 56,4 mil millones de parametros.
- Analisis de imagenes en local: el proyector mmproj permite pasar imagenes junto al texto, util para tareas de descripcion, extraccion de informacion o preguntas sobre capturas y documentos escaneados sin enviar datos a la nube.
- Investigacion sobre alineacion y rechazos: al ser una version abliterated con evaluacion de rechazos, honestidad y KL documentada en la model card principal, sirve para estudiar el efecto de la edicion de pesos sobre el comportamiento del modelo.
- Razonamiento con esfuerzo configurable: el ajuste `reasoning_effort` permite usar el modelo en tareas que requieren cadenas de razonamiento largas (analisis, planificacion) o en tareas simples con menor coste.
- Generacion de codigo y texto tecnico en entornos con requisitos de privacidad: al ejecutarse con llama.cpp de forma local, los datos no salen del equipo, lo que encaja en pipelines internos de documentacion o asistencia a programadores.
- Evaluacion de cuantizaciones: el repositorio incluye la importance matrix (0,4 GB) para que otros generen sus propias cuantizaciones, util en laboratorios que comparan precision mixta frente a recetas estandar de llama.cpp.
- Prototipado de decodificacion especulativa: la cabeza MTP de 2,0 GB permite experimentar con aceleracion de inferencia en runtimes que la soportan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cuantizaciones no se evaluaron por separado y que las cifras de rechazos, honestidad y KL del modelo principal se midieron sobre los pesos bf16; las cuantizaciones de menor precision se alejaran mas de esas cifras.

## Requisitos de hardware

- VRAM/memoria estimada: el autor recomienda dejar un 25% adicional sobre el tamano del archivo para contexto y sistema. Una maquina de 48 GB admite HYB-Q3_K_XL a HYB-IQ4_XS (30,9-32,0 GB de archivo); 64 GB admite hasta HYB-Q5_K_XL (43,2 GB); 96 GB o mas admite Q8_0 (60,0 GB).
- Cuantizacion minima: HYB-IQ3_XXS, 28,7 GB.
- Cuantizacion por defecto recomendada: HYB-Q4_K_XL, 36,2 GB.
- GPU: no se especifican modelos concretos en la informacion proporcionada. Por tamano, requiere GPUs de 48 GB o mas (por ejemplo A6000, L40S, A100 de 80 GB) o combinaciones multi-GPU; no cabe en GPUs de consumo de 24 GB en las cuantizaciones publicadas.
- Despliegue: llama.cpp / llama-server (se requiere una version reciente con soporte Qwen4, `qwen4exp`). Otros runtimes (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF (este) | 56,4 mil millones totales, ~3 mil millones activos | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 56,4 mil millones totales, ~3 mil millones activos | No disponible | Apache 2.0 | Pesos originales; cuantizaciones GGUF de Unsloth |
| Nu0p/Qwen4-35B-A3B-Abliterated (bf16) | 56,4 mil millones totales, ~3 mil millones activos | No disponible | Apache 2.0 | Pesos bf16 |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza; el usuario es responsable del uso y del cumplimiento legal.
- Las cuantizaciones no se evaluaron por separado: las cifras de rechazos, honestidad y KL se midieron en bf16 y las de menor precision se desviaran mas.
- Con el modo thinking desactivado, 3 de 32 prompts de prueba seguian siendo rechazados, segun la model card principal.
- Divergencia KL de 0,38 respecto al modelo original, segun la model card principal.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados y sesgos conocidos: no disponibles.
- Requiere una version reciente de llama.cpp con soporte `qwen4exp`; runtimes mas antiguos no cargaran el modelo.
- Los archivos de mas de 45 GB estan divididos; hay que apuntar el runtime al archivo `-00001-of-0000N`.
- Se distribuye tal cual, sin garantia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nu0p/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base abliterated (bf16): https://huggingface.co/Nu0p/Qwen4-35B-A3B-Abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones dinamicas de referencia (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
