# pranil00/Qwen2-7B-bnb-4bit-BYM

## Resumen

`pranil00/Qwen2-7B-bnb-4bit-BYM` es un modelo derivado de Qwen2-7B publicado por el usuario pranil00 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una variante sometida a un proceso de *abliteration* (eliminación de la dirección de rechazo en el espacio de activaciones) bautizado por su autor como Arbitrary-Rank Ablation (ARA), y generado de forma autónoma mediante la herramienta Break Your Model (BYM). El objetivo declarado es la investigación en seguridad: producir un modelo que no rechace peticiones que el modelo base sí rechazaría.

El modelo parte de los pesos de Qwen2-7B, una arquitectura transformer densa de aproximadamente 7.600 millones de parámetros con atención por grupos (GQA) y ventana de contexto de 32.768 tokens en su versión original. El nombre del repositorio indica además una cuantización de 4 bits mediante bitsandbytes (`bnb-4bit`), lo que reduce el tamaño de los pesos a alrededor de 0,2 GB según los metadatos del repositorio, aunque esa cifra resulta anómala para un modelo de 7B y conviene verificarla al descargar.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación de seguridad con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados, y con una model card mínima. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2-7B) con GQA; modificado mediante abliteration ARA |
| Parametros totales | Aproximadamente 7.600 millones (heredados del modelo base Qwen2-7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen2-7B soporta 32.768 tokens) |
| Tipos de cuantizacion | 4 bits via bitsandbytes (indicado en el nombre del repositorio); no se detallan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tag del repositorio); cuantizacion bnb-4bit |
| Tamano del repositorio | 0,2 GB (segun metadatos de Hugging Face) |
| Fecha de creacion | 2026-11-29 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2-7B: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, embeddings rotatorios (RoPE) y atención con query groups (GQA) para reducir el coste de memoria del KV cache. Sobre esos pesos, el autor aplica Arbitrary-Rank Ablation, una técnica de la familia de la *abliteration* que proyecta fuera del espacio de activaciones la dirección asociada a la negativa a responder, en lugar de reentrenar con ajuste supervisado o RLHF.

Según la model card, el proceso se ejecutó de forma autónoma con la herramienta Break Your Model, con un device map orientado a Apple Silicon mediante el backend Metal (`mps`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; la abliteration típicamente no requiere entrenamiento adicional más allá del cálculo de direcciones y la modificación de pesos. Tampoco se documenta el rango o la rank concreta empleada en la ablación, ni qué capas fueron intervenidas.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen2-7B.
- Generación de código y resolución de problemas matemáticos, en la medida en que el modelo base los soporta.
- Reducción deliberada de la tasa de rechazo: el objetivo del proceso ARA es que el modelo responda a peticiones que el base rechazaría.
- Soporte multilingüe: no documentado en esta variante; el base Qwen2-7B cubre principalmente inglés y chino, con competencia limitada en otras lenguas.
- Tool calling y function calling: no documentado para esta variante.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: estudiar cómo la abliteration afecta a la tasa de rechazo y a la calidad general, comparando respuestas con el Qwen2-7B original en un conjunto de prompts de evaluación.
- Auditoría de mecanismos de alineación: analizar qué direcciones de activación codifican el comportamiento de rechazo y cómo se distribuyen por capas.
- Pruebas de robustez de filtros de contenido: usar el modelo como generador adversario para validar clasificadores de seguridad en un pipeline de moderación.
- Evaluación de técnicas de mitigación: aplicar guardrails externos (clasificadores de entrada/salida) sobre un modelo deliberadamente no alineado para medir su eficacia.
- Docencia e investigación académica: ilustrar en un entorno controlado los efectos de la abliteration sobre un transformer de 7B.
- Pruebas de cuantización: comparar el comportamiento de la versión bnb-4bit frente a los pesos originales en tareas de generación y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantización de 4 bits, un modelo de 7B ocupa aproximadamente 4-5 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 8 GB de VRAM para contextos cortos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 para despliegues con contexto largo o lotes grandes.
- Compatibilidad con GPU de consumo: sí, en tarjetas con 8 GB o más usando 4 bits; el autor reporta ejecución en Apple Silicon vía Metal (`mps`).
- Opciones de despliegue: transformers con bitsandbytes, llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repositorio), vLLM para serving con cuantización compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pranil00/Qwen2-7B-bnb-4bit-BYM | ~7,6B | No disponible | Abliterated (sin rechazo) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2-7B (base) | ~7,6B | 32.768 tokens | Alineado (SFT + RLHF) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-7B | ~7,6B | 131.072 tokens | Alineado | Apache 2.0 | Hugging Face |
| Llama 3.1 8B | ~8B | 131.072 tokens | Alineado | Llama 3.1 Community License | Hugging Face |

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar el comportamiento de rechazo; no es adecuado para aplicaciones orientadas al usuario sin guardrails externos.
- Riesgo elevado de generar contenido dañino, sesgado o inexacto; la abliteration puede degradar también la coherencia y la calidad general.
- No hay datos publicados sobre sesgos, tasas de alucinación ni evaluación de calidad tras la ablación.
- La model card no documenta idiomas, pipeline ni parámetros de inferencia; la integración requiere prueba empírica.
- El tamaño del repositorio (0,2 GB) es inconsistente con un modelo de 7B en 4 bits (esperable en torno a 4 GB); conviene verificar la integridad de los pesos antes de usarlos.
- Licencia Apache 2.0 permite uso comercial, pero el uso comercial de un modelo sin alineación conlleva riesgos legales y reputacionales según la jurisdicción.
- Cero descargas y cero likes: no hay evidencia de la comunidad sobre su funcionamiento.
- Uso previsto: investigación en seguridad en entornos aislados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/Qwen2-7B-bnb-4bit-BYM
- Herramienta Break Your Model: https://github.com/PranilShah-08/break-your-model
- Modelo base Qwen2-7B: https://huggingface.co/Qwen/Qwen2-7B
