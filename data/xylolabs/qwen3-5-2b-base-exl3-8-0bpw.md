# Xylolabs/Qwen3.5-2B-Base-EXL3-8.0bpw

## Resumen

Qwen3.5-2B-Base-EXL3-8.0bpw es una cuantización en formato EXL3 (ExLlamaV3) a 8,0 bits por peso del modelo base Qwen/Qwen3.5-2B-Base, publicada por Xylolabs. El checkpoint está pensado para inferencia de alto rendimiento en GPUs NVIDIA mediante TabbyAPI y la librería exllamav3, y conserva los pesos en safetensors con un total de 1.606.226.752 parámetros en el modelo original.

El problema que resuelve es doble: reduce el tamaño del checkpoint a 3,21 GB (frente a los aproximadamente 3,2-4 GB de un modelo de 2B en BF16, según los propios metadatos del repo) y permite ejecutar el modelo con pérdida mínima de fidelidad respecto a BF16. Según el autor, la divergencia KL media medida frente a BF16 es de 0,000426 y la tasa de coincidencia top-1 es del 98,75 %, lo que lo hace atractivo para despliegues locales con VRAM limitada.

La relevancia actual radica en que es una de las primeras cuantizaciones públicas de la familia Qwen3.5 en formato EXL3, con capas de visión cuantizadas a 6 bpw cuando son elegibles, lo que abre la puerta a flujos multimodales en GPUs de consumo. La licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B-Base; cuantización EXL3) |
| Parametros totales | 1.606.226.752 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 8,0 bpw (capas de visión elegibles a 6 bpw) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (exllamav3 / EXL3) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización, no a un entrenamiento desde cero. El modelo base es Qwen/Qwen3.5-2B-Base (revisión `b1485b2fa6`), del que no se dispone en la información proporcionada detalles sobre arquitectura interna (transformer, MoE, híbrido, etc.), composición del dataset ni si hubo RLHF o DPO. Lo único confirmado es que el checkpoint es una conversión a EXL3 realizada por Xylolabs mediante su pipeline (referenciado en el repo como `tensix-bfp-gptq`) y que conserva 1.606.226.752 parámetros.

La innovación técnica destacable es la propia cuantización EXL3: pesos cuantizados a 8,0 bits por peso en el grueso del modelo y 6 bpw en capas de visión elegibles, con decodificación optimizada para ExLlamaV3. La evaluación de fidelidad frente a BF16 se realizó con ExLlamaV3 1.7.5 sobre NVIDIA H200, usando 80 ventanas de WikiText-2, 40 de chat y 40 held-out. Los resultados de divergencia KL y coincidencia top-1 se detallan en la sección de benchmarks.

## Capacidades

- Generación de texto en modo chat y completado, según los tags `text-generation` y `conversational`.
- Capacidades multimodales parciales: la model card menciona capas de visión cuantizadas a 6 bpw, lo que indica que el modelo base soporta entrada de imágenes.
- Razonamiento y matemáticas: no se documentan en la información disponible.
- Generación de código: no se documenta explícitamente en la información disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidad especial destacable: cuantización EXL3 optimizada para ExLlamaV3 con pérdida mínima frente a BF16 (98,75 % de coincidencia top-1).

## Casos de uso

- Despliegue local de un asistente conversacional en una GPU de consumo: el checkpoint ocupa 3,21 GB, por lo que cabe en GPUs de 8 GB o superiores y puede servirse con TabbyAPI, permitiendo un chatbot privado sin depender de la nube.
- Inferencia dentro de un pipeline de CI/CD o de pruebas automatizadas: al reducir el tamaño a 8 bits por peso y conservar una coincidencia top-1 del 98,75 % frente a BF16, se puede usar como modelo sustituto en tests de regresión de prompts.
- Evaluación rápida de la familia Qwen3.5 antes de adoptar una versión mayor: el checkpoint reproduce fielmente el comportamiento del modelo base Qwen/Qwen3.5-2B-Base, por lo que sirve para comparativas de prompts y de agentes sin cargar los pesos completos.
- Aplicaciones con entrada de imagen en entornos con VRAM limitada: las capas de visión cuantizadas a 6 bpw permiten ejecutar tareas de descripción de imagen o VQA básica en una sola GPU.
- Servidores de chat multi-cliente de baja concurrencia: el formato EXL3 está soportado por exllamav3 y por TabbyAPI, lo que facilita el batching en una única GPU.
- Prototipado de productos sobre hardware modesto (por ejemplo, workstations con RTX 4060/4070): el tamaño reducido permite iterar sobre prompts y flujos de conversación sin escalar a H100 o A100.

## Benchmarks y rendimiento

El autor ha publicado métricas de fidelidad frente a BF16 medidas con ExLlamaV3 1.7.5 sobre un NVIDIA H200. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Valor |
|---|---:|
| Tamano del checkpoint | 3,212660 GB |
| KL WikiText-2 | 0,000339815 |
| KL chat | 0,000473709 |
| KL held-out | 0,000464609 |
| KL media | 0,000426044 |
| Coincidencia top-1 media | 98,7484 % |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,5-4 GB en EXL3 8,0 bpw, más overhead de contexto KV-cache (no cuantificado en la información disponible).
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones de accuracy); compatible con cualquier GPU NVIDIA con soporte de exllamav3 (Ampere, Ada, Hopper, Blackwell).
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090, etc.), siempre que la KV-cache y el contexto elegido no superen la VRAM disponible.
- Opciones de despliegue: TabbyAPI (recomendado por el autor), exllamav3 como librería. No hay confirmación de soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Base-EXL3-8.0bpw | 1.606.226.752 | no disponible | EXL3 8,0 bpw | Apache-2.0 | Hugging Face (repo exllamav3) |
| Qwen/Qwen3.5-2B-Base | 1.606.226.752 | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Alternativas GGUF de Qwen3.5-2B | no disponible | no disponible | 4-8 bits (GGUF) | Apache-2.0 (heredada) | no disponible |
| Alternativas EXL2 de Qwen3.5-2B | no disponible | no disponible | EXL2 4-8 bpw | Apache-2.0 (heredada) | no disponible |

No se dispone en la información proporcionada de benchmarks que comparen esta cuantización con otras alternativas de la familia Qwen3.5-2B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una cuantización de Qwen3.5-2B-Base, los sesgos del modelo base se heredan.
- Riesgo de alucinación: no se han publicado métricas específicas. El autor documenta una pérdida de fidelidad mínima frente a BF16 (KL media 0,000426, top-1 98,75 %), pero no una evaluación de alucinación.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de atribución y el archivo NOTICE incluido en el repo.
- Caveat importante para producción: la cuantización EXL3 solo se ha medido oficialmente con ExLlamaV3 1.7.5; el resto de backends (vLLM, llama.cpp, Ollama, TGI) no están confirmados en la información disponible. Las capas de visión se cuantizan a 6 bpw, inferior al 8,0 bpw nominal del resto del modelo, lo que puede introducir una pérdida adicional en tareas multimodales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de la comunidad más allá de los datos reportados por el autor.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3.5-2B-Base-EXL3-8.0bpw](https://huggingface.co/Xylolabs/Qwen3.5-2B-Base-EXL3-8.0bpw)
- [Modelo base: Qwen/Qwen3.5-2B-Base (revisión b1485b2fa6)](https://huggingface.co/Qwen/Qwen3.5-2B-Base/tree/b1485b2fa6dfa1287294f269f5fb618e03d52d7c)
- [TabbyAPI](https://github.com/theroyallab/tabbyAPI)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- Archivos de referencia dentro del repo: `BENCHMARKS.md`, `accuracy-by-size.csv`, `LICENSE` y `NOTICE`
