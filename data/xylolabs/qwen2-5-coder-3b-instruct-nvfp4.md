# Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4 es una versión cuantizada a NVFP4 del modelo Qwen/Qwen2.5-Coder-3B-Instruct, desarrollada por Xylolabs. Se trata de una conversión de pesos que mantiene la arquitectura original de Qwen2.5 (transformer decoder-only de 3B parámetros) pero reduce el peso del repositorio a 2,184 GB mediante cuantización de 4 bits en formato NVFP4 (W4A16), generada con ModelOpt. El problema que resuelve es el de desplegar un modelo de código de 3B en hardware con memoria limitada sin renunciar sustancialmente a la calidad del BF16 original.

La relevancia de esta ficha es doble: por un lado, documenta el primer checkpoint NVFP4 conocido de la familia Qwen2.5-Coder-3B, un formato de cuantización de NVIDIA orientado a GPUs Blackwell y Hopper; por otro, aporta métricas de degradación medibles (KL divergence y top-1 agreement frente a BF16) que permiten evaluar el coste real de la cuantización. El modelo base Qwen2.5-Coder-3B-Instruct es un modelo orientado a generación y razonamiento de código, con contexto nativo de 32k tokens y licencia Apache 2.0 en su versión original.

Es importante señalar que esta ficha describe el artefacto cuantizado, no el modelo original: las capacidades, el entrenamiento y los benchmarks de referencia corresponden al modelo base de Qwen, mientras que los datos de fidelidad numérica corresponden a la conversión de Xylolabs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), pesos cuantizados NVFP4 con ModelOpt W4A16 |
| Parámetros totales | 3B (según el nombre del modelo base; recuento sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32k tokens (heredada del modelo base Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantización | NVFP4 (W4A16); embed_tokens y lm_head atados; layer norms en BF16 |
| Idiomas soportados | No disponible |
| Licencia | other (ver LICENSE y NOTICE del repositorio) |
| Formato de pesos | safetensors (1 shard, 2,184 GB), librería transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-3B-Instruct: un transformer decoder-only con atención por ventanas deslizantes en algunas capas, RoPE, RMSNorm y capas de embedding y lm_head atadas. El modelo base fue entrenado por el equipo Qwen sobre un corpus extenso de código y texto, con fases de preentrenamiento, ajuste supervisado y alineación por preferencias; los detalles exactos de composición del dataset, número de tokens y metodología de RLHF no están disponibles en la información proporcionada.

La innovación de este checkpoint es la cuantización NVFP4 realizada con ModelOpt de NVIDIA: pesos en FP4 con escalas por bloque y activaciones en BF16 (esquema W4A16). Según la model card, las capas de normalización se mantienen en BF16 y los embeddings están atados, lo que reduce el tamaño total a 2,184 GB en un único shard. La conversión se midió en una NVIDIA H200 con PyTorch y transformers 5.27.0, comparando frente al BF16 original en WikiText-2, un conjunto de chat y texto reservado.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen2.5-Coder-3B-Instruct.
- Generación y completado de código en múltiples lenguajes de programación, con especial énfasis en tareas de programación.
- Razonamiento matemático y resolución de problemas paso a paso.
- Soporte de conversación multi-turno en formato chat (pipeline text-generation, etiquetas de plantilla de Qwen).
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no confirmado en la información disponible para este checkpoint.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Autocompletado de código en IDE: el modelo puede integrarse como backend de un asistente de edición (por ejemplo, mediante un servidor compatible con la API de OpenAI) y aprovechar sus 32k tokens de contexto para considerar el fichero abierto y los ficheros relacionados.
- Generación de tests unitarios: dado un fragmento de código y su firma, el modelo produce casos de prueba; el tamaño reducido del checkpoint NVFP4 permite ejecutarlo en la misma máquina de desarrollo sin GPU de gran memoria.
- Revisión de código automatizada en CI/CD: integrado en un pipeline que analiza diffs y genera comentarios de revisión, el modelo cabe en GPUs de gama media con cuantización de 4 bits y puede procesar parches de varios miles de tokens.
- Migración y traducción entre lenguajes: conversión de fragmentos de código entre lenguajes (por ejemplo, Python a TypeScript) usando el contexto largo para mantener la coherencia de tipos y APIs.
- Documentación técnica automática: generación de docstrings y documentación de módulos a partir del código fuente, con la ventaja de que el modelo base está especializado en código y el checkpoint cuantizado reduce el coste de despliegue.
- Asistente de terminal o CLI: ejecución local en estaciones de trabajo con GPU consumer (por ejemplo, RTX 4090) gracias al peso de 2,184 GB, para responder preguntas sobre comandos, scripts y errores de compilación.
- Prototipado de agentes de código: uso como modelo de razonamiento en bucles de agente que editan ficheros y ejecutan tests, siempre que se valide previamente el soporte de tool calling en el entorno de despliegue.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de fidelidad de la cuantización frente al BF16 original, medidas en NVIDIA H200 con transformers 5.27.0 (W4A16):

| Conjunto | KL divergence | Top-1 agreement | Answer check |
|---|---:|---:|---|
| WikiText-2 | 0,017687 | 93,22% | — |
| Chat | 0,015892 | 94,49% | — |
| Texto reservado (held-out) | 0,017772 | 93,25% | 26/33 (BF16: 26/33; 0 regresiones, 1 casi empate) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible para este checkpoint. Los benchmarks del modelo base Qwen2.5-Coder-3B-Instruct no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB solo para pesos en NVFP4; con overhead de activaciones, KV cache y runtime, se recomienda al menos 4-6 GB de VRAM para contextos moderados.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de la model card), H100 y GPUs Blackwell (B200) por soporte nativo de NVFP4; el formato W4A16 requiere kernels compatibles con ModelOpt/NVFP4.
- GPU consumer: el tamaño de pesos permitiría teóricamente ejecutarlo en GPUs consumer con 8 GB o más, pero la disponibilidad de kernels NVFP4 en arquitecturas consumer (Ada Lovelace, RTX 4090) no está confirmada en la información disponible.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según los tags; vLLM, llama.cpp y Ollama no están confirmados para este formato NVFP4.
- Latencia y throughput: no disponibles. La búsqueda web menciona 550 tok/s para un checkpoint distinto (SafeCoder-2ep), dato que no es aplicable a este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4 | 3B | 32k | NVFP4 (W4A16) | other | Hugging Face |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B | 32k | BF16 original | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-3B-Instruct-SafeCoder-2ep (mencionado en búsqueda) | 3,1B | 32k | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparación principal es frente al modelo base BF16, donde el checkpoint NVFP4 conserva un 93-94% de top-1 agreement con una divergencia KL en torno a 0,016-0,018.

## Limitaciones y advertencias

- La licencia es "other", no Apache 2.0: es imprescindible revisar LICENSE y NOTICE del repositorio antes de cualquier uso comercial, ya que puede imponer restricciones adicionales respecto al modelo base.
- La cuantización NVFP4 introduce una degradación medible: top-1 agreement del 93-94% frente a BF16, con KL divergence de hasta 0,0177; en tareas de código sensibles a tokens exactos (identificadores, sintaxis) esto puede traducirse en errores puntuales.
- Riesgo de alucinación inherente al modelo base de 3B, especialmente en razonamiento matemático complejo y en APIs poco documentadas.
- El soporte de kernels NVFP4 está ligado a hardware NVIDIA reciente (Hopper/Blackwell) y a versiones concretas de transformers y ModelOpt; la portabilidad a otros runtimes no está garantizada.
- Idiomas soportados no documentados en esta ficha; el modelo base está orientado principalmente a inglés y lenguajes de programación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas declaradas.
- El recuento de parámetros (3B) procede del nombre del modelo base y no está verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él, sino de los 2,184 GB declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de herramientas Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultado de búsqueda web (Compute & Memory): https://computedesk.dev/
