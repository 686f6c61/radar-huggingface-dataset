# pranil00/ONIX-bloom-1b7-GGUF

## Resumen

ONIX-bloom-1b7-GGUF es una cuantización en formato GGUF del modelo bigscience/bloom-1b7, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales de BLOOM-1b7 a cuantización Q5_K_M mediante llama.cpp, según declara el autor en la model card. El modelo base, desarrollado por BigScience, es un transformer decoder-only autorregresivo de 1.722.408.960 parámetros con aproximadamente 1.700 millones de parámetros efectivos.

La relevancia de esta publicación es limitada: se trata de una cuantización de un modelo de 2022 con un rendimiento por debajo de los modelos actuales de tamaño similar, y el repositorio no incluye información sobre idiomas soportados, benchmarks ni detalles de entrenamiento más allá de la referencia al modelo base. El interés práctico reside en la posibilidad de ejecutar un modelo BLOOM de 1.7B en hardware de consumo mediante llama.cpp u Ollama con un peso de 1,22 GB.

El contexto de 2048 tokens del modelo base y su licencia Apache 2.0 lo hacen utilizable comercialmente, aunque su calidad de generación y su cobertura multilingüe (entrenado principalmente en inglés y con presencia de otros 45 idiomas naturales y 13 lenguajes de programación) deben evaluarse con cautela para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autorregresivo (BLOOM) |
| Parámetros totales | 1.722.408.960 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (heredado de bigscience/bloom-1b7) |
| Tipos de cuantización | Q5_K_M (única incluida en el repo) |
| Idiomas soportados | no disponible (el modelo base cubre 46 idiomas naturales y 13 lenguajes de programación) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamaño del repo | 1,3 GB |
| Tamaño de pesos cuantizados | 1,22 GB (Q5_K_M) |
| Modelo base | bigscience/bloom-1b7 |
| Librería | gguf |

## Arquitectura y entrenamiento

El modelo subyacente es BLOOM-1b7, un transformer decoder-only con atención causal estándar, 24 capas, dimensión oculta de 2048 y 16 cabezas de atención, entrenado por BigScience con el corpus ROOTS (aproximadamente 1,6 TB de texto en 46 idiomas naturales y 13 lenguajes de programación). El entrenamiento se realizó con objetivos de modelado de lenguaje causal; no se aplicaron etapas de RLHF ni DPO en el modelo base. La cuantización Q5_K_M reduce los pesos a 5 bits por parámetro con una mezcla de cuantización por bloques, preservando los tensores más sensibles en mayor precisión.

La model card de esta publicación no aporta información adicional sobre el proceso de cuantización más allá de indicar que se realizó en Apple Silicon Metal y que fue verificada mediante llama.cpp. No se documentan innovaciones técnicas propias del repositorio: es una conversión directa de los pesos de BLOOM-1b7.

## Capacidades

- Generación de texto autorregresiva en inglés y, con menor calidad, en otros idiomas del corpus ROOTS.
- Razonamiento básico y respuesta a preguntas simples, limitado por el tamaño de 1.7B parámetros.
- Generación de código en los 13 lenguajes de programación incluidos en el entrenamiento del modelo base.
- No dispone de soporte nativo de tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües heredadas del modelo base, sin garantías de calidad fuera del inglés.
- No incluye modo "thinking", visión ni audio.
- No es un modelo de instrucciones: es un modelo base, por lo que no sigue instrucciones de forma fiable sin ajuste adicional.

## Casos de uso

- Experimentación educativa con modelos de lenguaje: sirve para estudiar el comportamiento de un transformer decoder-only de 1.7B en entornos con recursos limitados, ejecutándolo en un portátil mediante llama.cpp u Ollama.
- Generación de texto de relleno y prototipado rápido: útil para validar pipelines de inferencia GGUF antes de migrar a modelos mayores, dado su peso de 1,22 GB.
- Pruebas de integración con Ollama: el comando `ollama run pranil00/ONIX-bloom-1b7-GGUF` permite validar flujos de despliegue local sin infraestructura dedicada.
- Investigación sobre cuantización: comparar la calidad de Q5_K_M frente a los pesos originales en fp16 para estudiar la degradación introducida por la cuantización en un modelo pequeño.
- Generación de texto en inglés para tareas de baja exigencia, como completar plantillas o producir borradores cortos, siempre con revisión humana.
- Docencia y demostraciones de NLP: ilustrar conceptos de tokenización, atención y generación autorregresiva en un modelo de tamaño manejable.
- Base para fine-tuning ligero: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajustes específicos de dominio en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluación, y el repositorio no aporta comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB con Q5_K_M, incluyendo overhead de contexto y caché KV para 2048 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son más que suficientes. También funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI en esta publicación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-bloom-1b7-GGUF (Q5_K_M) | 1.722.408.960 | 2048 | Apache 2.0 | GGUF | Hugging Face (0 descargas) |
| bigscience/bloom-1b7 | 1.722.408.960 | 2048 | Apache 2.0 | safetensors | Hugging Face (modelo original) |
| bigscience/bloom-560m | 559.000.000 | 2048 | Apache 2.0 | safetensors | Hugging Face |
| bigscience/bloom-3b | 3.000.000.000 | 2048 | Apache 2.0 | safetensors | Hugging Face |

La comparación se limita a la familia BLOOM porque la información proporcionada no incluye datos de rendimiento que permitan contrastar con modelos de otros autores. No se dispone de benchmarks para establecer diferencias cualitativas.

## Limitaciones y advertencias

- Sesgos conocidos: BLOOM-1b7 hereda los sesgos de género, raza, religión y origen presentes en el corpus ROOTS; el modelo base documenta estos riesgos en su model card original.
- Riesgo de alucinación: elevado, especialmente en tareas de conocimiento factual, dado el tamaño reducido del modelo y la ausencia de ajuste por RLHF.
- Limitaciones de contexto: 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitaciones de idioma: el modelo base está entrenado en 46 idiomas, pero su rendimiento fuera del inglés es notablemente inferior; esta publicación no especifica idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre la fidelidad de la conversión.
- Caveat para producción: es un modelo base sin ajuste de instrucciones, con 0 descargas y 0 likes en el momento de la consulta, y sin verificación independiente de la calidad de la cuantización más allá de la declaración del autor.
- La fecha de creación del repositorio (2026-12-03) y la ausencia de documentación adicional aconsejan tratar esta publicación como un artefacto de experimentación más que como un componente listo para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-bloom-1b7-GGUF
- Modelo base: https://huggingface.co/bigscience/bloom-1b7
- Paper de BLOOM: https://arxiv.org/abs/2211.05100
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
