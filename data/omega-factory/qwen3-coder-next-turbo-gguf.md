# Omega-Factory/Qwen3-Coder-Next-Turbo-GGUF

## Resumen

Qwen3-Coder-Next-Turbo-GGUF es una compilación comprimida y cuantizada del modelo Qwen/Qwen3-Coder-Next, publicada por Omega-Factory. Se trata de un modelo de arquitectura MoE (mixture of experts) orientado a generación de texto y código, con 67.586.931.456 parámetros totales y una ventana de contexto declarada de 262.144 tokens. El autor reduce la huella original de 159,46 GB (BF16) hasta 41,80 GB en la variante Q4_K_M, un 73,8 % menos, manteniendo los pesos en formato GGUF para su uso con llama.cpp y Ollama.

La relevancia de esta ficha es doble. Por un lado, el proceso de compresión combina poda de expertos (de 512 a 432 expertos enrutados, top-10) y posterior cuantización, algo poco habitual en publicaciones GGUF. Por otro, el autor documenta una evaluación pareada contra el modelo base BF16 con intervalos de confianza al 95 % y análisis de flips a nivel de ítem mediante prueba de McNemar, lo que permite juzgar si la compresión degrada capacidades de razonamiento y matemáticas.

El modelo se distribuye con licencia Apache 2.0 heredada del modelo base de Qwen y está etiquetado únicamente para inglés. Está pensado para despliegues locales y servidores compatibles con la API de OpenAI mediante llama-server, y el autor lo valida en un host con 2 GPU NVIDIA H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 48 capas, 512 expertos enrutados podados a 432, top-10 |
| Parametros totales | 67.586.931.456 (67,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q2_K |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos: 48 capas y 512 expertos enrutados que, tras la poda aplicada por Omega-Factory, quedan en 432 con enrutamiento top-10. El modelo base es Qwen/Qwen3-Coder-Next en la revisión `a7fbcb5c0e12d62a448eaa0e260346bf5dcc0feb`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original, ya que la model card de esta compilación no los detalla.

La innovación técnica de esta publicación no está en el entrenamiento, sino en la derivación: primero se podan expertos del modelo base y después se cuantiza el resultado. El autor incluye tres niveles GGUF (Q8_0, Q4_K_M y Q2_K) y enlaza cada fichero con su hash SHA-256. La model card advierte explícitamente de que la compresión reduce el espacio en disco y memoria, pero no añade capacidades más allá de los pesos BF16 originales.

## Capacidades

- Generación de texto y código, con foco declarado en tareas de programación (etiqueta `coding`).
- Razonamiento matemático y resolución de problemas, respaldado por las evaluaciones en GSM8K y MATH-500.
- Razonamiento de sentido común y pregunta-respuesta de opción múltiple (ARC-Challenge).
- Conversación multiturno (etiqueta `conversational`).
- Compatibilidad con endpoints de la API de OpenAI a través de `llama-server`.
- Ejecución local con llama.cpp y Ollama.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y completar código en un entorno sin conexión usando llama.cpp u Ollama, con la variante Q4_K_M como equilibrio entre calidad y huella de 41,80 GB.
- Servidor de inferencia compatible con OpenAI: `llama-server` expone una API compatible que permite sustituir un endpoint remoto por uno local en herramientas que ya hablan el protocolo de OpenAI, útil para prototipado y pruebas de integración.
- Razonamiento matemático y resolución de problemas: los resultados en GSM8K (94,50 % en Q4_K_M) y MATH-500 (49,00 %) lo hacen adecuado para tutoría automática o verificación de cálculos en pipelines internos.
- Procesamiento de repositorios y documentos largos: con 262.144 tokens de contexto puede ingerir ficheros extensos, documentación técnica o varios módulos de código en una sola pasada, por ejemplo para resumir o responder preguntas sobre un codebase.
- Evaluación y experimentación con cuantización: los tres niveles GGUF y los datos de McNemar permiten a investigadores medir el impacto real de la compresión en sus propias tareas antes de adoptar una variante.
- Despliegue en hardware con memoria limitada: la variante Q2_K (25,79 GB) está pensada como opción "constrained edge" para entornos donde Q4_K_M no cabe, aceptando una ligera pérdida en GSM8K (-1,00 pp).
- Generación de tests y documentación de código: integrable en scripts de CI que invoquen el endpoint local para producir docstrings o casos de prueba a partir de fragmentos de código.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación pareada de 200 ítems por tarea, comparando contra el base BF16):

| Variante | Tamano en disco | Compresion | ARC-MC | GSM8K | MATH-500 |
|---|---|---:|---:|---:|---:|
| Base-BF16 | 159,46 GB | 1,00x | 95,50 % | 94,00 % | 47,50 % |
| Q4_K_M (recomendada) | 41,80 GB | 3,81x | 96,50 % (+1,00 pp) | 94,50 % (+0,50 pp) | 49,00 % (+1,50 pp) |
| Q2_K | 25,79 GB | 6,18x | 97,50 % (+2,00 pp) | 93,00 % (-1,00 pp) | 47,50 % (+0,00 pp) |

El autor señala que las diferencias positivas en una muestra de 200 preguntas son varianza de evaluación, no una mejora real, y que los intervalos de confianza al 95 % cruzan cero en las tres tareas para Q4_K_M (ARC-MC [-1,40, 3,40]; GSM8K [-1,70, 2,70]; MATH-500 [-2,30, 5,30]). No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- El autor valida el modelo en un host con 2 GPU NVIDIA H200; la model card no especifica VRAM pico medida.
- Tamano en disco orientativo: Q8_0 y Q4_K_M y Q2_K con 159,46 GB de base; Q4_K_M ocupa 41,80 GB y Q2_K 25,79 GB. El tamaño en disco no equivale a VRAM: la memoria en tiempo de ejecución y la caché KV dependen del backend, el batch y la longitud de contexto.
- Con 262.144 tokens de contexto, la caché KV puede ser muy grande; conviene perfilar la memoria pico para la longitud objetivo antes de dimensionar GPU.
- No se confirma que quepa en GPU de consumo (RTX 4090, 24 GB) en ninguna de las variantes publicadas: Q2_K (25,79 GB) supera esa cifra solo en pesos, sin contar caché KV ni overhead.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/Omega-Factory/Qwen3-Coder-Next-Turbo-GGUF`) y descarga manual con `huggingface-cli`.
- Offload recomendado por el autor: `-ngl 99 -fa on`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-Coder-Next-Turbo-GGUF (Q4_K_M) | 67,6 B (MoE, 432 expertos top-10) | 262.144 | Apache 2.0 | GGUF | Compilación podada y cuantizada del base |
| Qwen/Qwen3-Coder-Next (BF16) | 67,6 B | 262.144 | Apache 2.0 | safetensors | Modelo base sin comprimir, 159,46 GB |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre modelos alternativos de otros autores con los que comparar parámetros, rendimiento o disponibilidad.

## Limitaciones y advertencias

- La compresión no añade capacidades: cualquier limitación del modelo base Qwen3-Coder-Next se hereda en esta compilación.
- Riesgo de alucinación inherente a los modelos generativos; el autor no documenta mitigaciones específicas.
- Idiomas: solo se declara inglés, por lo que el rendimiento en castellano no está garantizado ni evaluado.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- La variante Q2_K pierde 1,00 pp en GSM8K respecto al base y muestra 11 flips de correcto a incorrecto en MATH-500 (compensados por 11 en sentido inverso), señal de mayor variabilidad a nivel de ítem.
- El campo `base_model_relation` está marcado como `quantized` por limitación del Hub, pero la derivación real incluye poda de expertos; conviene tenerlo en cuenta al reproducir el proceso.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base de Qwen para confirmar compatibilidad.
- La evaluación publicada usa 200 ítems por tarea, muestra pequeña que limita la significación estadística de las diferencias observadas.
- No se documentan capacidades de tool calling ni de agentes; verificar antes de integrar en pipelines que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Qwen3-Coder-Next-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Licencia del base: https://huggingface.co/Qwen/Qwen3-Coder-Next/blob/main/LICENSE
- Página de release y benchmarks del autor: https://omega-factory.ai/models/qwen3-coder-next-turbo-gguf-v1
