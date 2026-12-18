# ridloabelian/nusafin-qwen3-8b-mlx-4bit

## Resumen
NusaFin-8B v1.0 en formato MLX 4-bit es una cuantización para Apple Silicon del modelo NusaFin-8B v1.0, un LLM especializado en contabilidad para pymes indonesias (normativa SAK EMKM), fiscalidad (PP 55/2022) y generación de SQL a partir de texto (Text-to-SQL). Lo desarrolla el usuario ridloabelian y se obtiene fusionando el modelo base Qwen/Qwen3-8B con el adaptador LoRA ridloabelian/nusafin-qwen3-8b-lora mediante `merge_and_unload`, y convirtiendo el resultado con `mlx_lm.convert`.

El modelo resuelve la necesidad de un asistente local para cálculo fiscal y consultas contables en indonesio, orientado a pequeñas y medianas empresas. Su relevancia radica en que ofrece un despliegue totalmente local en equipos Mac con memoria unificada, sin depender de APIs externas, con cuantización de 4 bits y grupo de 64. La ficha se centra en la variante MLX 4-bit, aunque el ecosistema incluye también un adaptador LoRA PEFT y una versión GGUF para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit affine (`q-bits=4`, `q-group-size=64`) |
| Idiomas soportados | Indonesio (`id`) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX 4-bit affine) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-8B, un transformer de 8B parámetros con licencia Apache-2.0. Sobre él se aplicó un adaptador PEFT LoRA (ridloabelian/nusafin-qwen3-8b-lora) orientado a dominios contables y fiscales indonesios, que posteriormente se fusionó con el modelo base (`merge_and_unload`) y se cuantizó a 4 bits con `mlx_lm.convert` usando grupo de cuantización de 64.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El repositorio referencia el dataset ridloabelian/nusafin-bench, pero no detalla su contenido ni el procedimiento de ajuste. Como innovación técnica destacable, la cuantización MLX 4-bit affine está optimizada para el framework MLX de Apple, permitiendo ejecución en memoria unificada de Apple Silicon con un mínimo aproximado de 6 GB.

## Capacidades
- Generación de texto conversacional en indonesio e inglés.
- Razonamiento y respuesta a consultas sobre fiscalidad indonesia (PP 55/2022) y contabilidad para pymes (SAK EMKM).
- Generación de SQL a partir de lenguaje natural (Text-to-SQL).
- Soporte de conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Ejecución local en Apple Silicon mediante `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso
- Asistencia fiscal para pymes indonesias: el modelo responde preguntas sobre el cálculo del PPh Final UMKM del 0,5 % según PP 55/2022, incluyendo ejemplos con umbrales de facturación como el caso de omzet inferior a 500 millones de rupias.
- Generación de consultas SQL: a partir de una pregunta en lenguaje natural sobre datos contables, el modelo produce la consulta SQL correspondiente, útil para integrar en herramientas de análisis de datos internas.
- Chatbot contable local: despliegue con `mlx_lm.chat` en un Mac para consultas de contabilidad SAK EMKM sin conexión a internet ni envío de datos a terceros.
- Automatización de informes financieros: generación de explicaciones y resúmenes de cálculos fiscales para documentación interna de gestorías.
- Formación y soporte a desarrolladores: uso como base para prototipos de asistentes financieros en indonesio sobre hardware Apple.
- Evaluación comparativa: empleo junto al dataset nusafin-bench para medir el rendimiento en tareas fiscales y de Text-to-SQL frente a otros modelos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Memoria mínima estimada: aproximadamente 6 GB de memoria unificada según la model card.
- Recomendación del autor: Mac con 16 GB o más para contextos largos.
- Tamaño del repositorio: 4,6 GB.
- Compatibilidad: exclusivamente Apple Silicon mediante MLX (`mlx-lm`); no está pensado para GPU NVIDIA.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.chat`; existe una variante GGUF Q4_K_M para Ollama en ridloabelian/nusafin-qwen3-8b-gguf.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaFin-8B MLX 4-bit | No disponible (base Qwen3-8B) | No disponible | MLX 4-bit safetensors | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | No disponible en la información | Safetensors | Apache-2.0 | Hugging Face |
| NusaFin-8B GGUF Q4_K_M | No disponible (base Qwen3-8B) | No disponible | GGUF | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante GGUF del mismo proyecto, ya que no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias
- El alcance temático está muy especializado (fiscalidad y contabilidad indonesia); fuera de ese dominio el rendimiento puede degradarse respecto al modelo base.
- Riesgo de alucinación en cálculos fiscales y normativos: las respuestas deben validarse contra la normativa vigente antes de usarse en producción.
- Idiomas limitados a indonesio e inglés; no se garantiza calidad en castellano.
- La cuantización a 4 bits puede introducir pérdida de precisión frente al modelo fusionado en precisión completa.
- Exclusivo para Apple Silicon con MLX; no es directamente ejecutable en GPU NVIDIA sin conversión a otro formato.
- No se documentan sesgos específicos ni restricciones adicionales más allá de la licencia Apache-2.0.
- Los parámetros totales y la longitud de contexto no están verificados en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA PEFT: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-lora
- Variante GGUF para Ollama: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusafin-bench
- Space de demostración: https://huggingface.co/spaces/ridloabelian/nusafin-playground
- Colección NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Colección Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
