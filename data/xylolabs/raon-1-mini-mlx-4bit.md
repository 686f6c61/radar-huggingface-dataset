# Xylolabs/Raon-1-mini-MLX-4bit

## Resumen

Raon-1-mini-MLX-4bit es una cuantización en 4 bits para el framework MLX del modelo Raon-1-mini, desarrollado originalmente por KRAFTON y convertido por Xylolabs. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) orientado a generación de texto y conversación, con soporte para coreano e inglés, publicado bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que ofrece una versión optimizada para Apple Silicon (MLX) que reduce el tamaño del repositorio a 19,9 GB frente a los 30,6 GB de la variante de 8 bits, manteniendo una fidelidad declarada de top-1 del 91,51 % en WikiText-2 y del 94,24 % en conversación respecto a los pesos MXFP8 de referencia. El modelo incluye un modo de razonamiento activado por defecto (etiquetas think) que puede desactivarse mediante configuración de la plantilla de chat.

Al estar cuantizado específicamente para MLX, su despliegue está pensado para equipos con chips Apple (M1/M2/M3/M4), lo que lo convierte en una opción práctica para inferencia local en estaciones de trabajo macOS sin GPU dedicada NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; implementación MLX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizado 4-bit |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini emplea una arquitectura de mezcla de expertos (MoE), según las etiquetas del repositorio. La versión aquí descrita es una conversión de pesos a MLX en precisión de 4 bits realizada por Xylolabs, que conserva el código del modelo original (`raon_mlx_model.py`, atribuido a KRAFTON en el fichero NOTICE). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Como innovación destacable, la model card menciona un "DFlash2 drafter" para decodificación especulativa, que no está incluido en este repositorio; el runner MLX de KRAFTON sí lo soporta, aunque el autor advierte que no ha sido probado con estas cuantizaciones. El modelo activa por defecto un modo de razonamiento (etiquetas think) que puede desactivarse pasando `{"enable_thinking": false}` en la configuración de la plantilla de chat.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable por configuración.
- Pipeline declarado: text-generation con orientación conversacional.
- Soporte de cuantización 4-bit para ejecución en MLX (Apple Silicon).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Inferencia local en macOS: ejecución de un MoE cuantizado a 4 bits (19,9 GB) mediante `mlx-lm` en equipos Apple Silicon con memoria unificada suficiente, sin necesidad de GPU NVIDIA.
- Asistentes conversacionales en coreano e inglés: el modelo está etiquetado como conversational y soporta multi-turno, adecuado para chatbots bilingües ko/en en entornos de escritorio.
- Prototipado de aplicaciones de razonamiento: el modo think por defecto permite generar cadenas de razonamiento para tareas de análisis, desactivable cuando se prioriza latencia.
- Evaluación de cuantizaciones: útil como referencia para comparar fidelidad 4-bit frente a 8-bit (KL y top-1 publicados) en pipelines de investigación sobre compresión de modelos.
- Despliegue en estaciones de trabajo de desarrollo: integración con `mlx_lm.generate` y `mlx_lm.chat` para pruebas rápidas de prompts y plantillas.
- Investigación sobre decodificación especulativa: punto de partida para probar el drafter DFlash2 de KRAFTON (no incluido aquí) sobre pesos cuantizados.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad (KL divergence y top-1 agreement) frente a los pesos MXFP8 de referencia desquantizados a BF16:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 19,90 GB | 0,044341 | 91,51 % | 0,014744 | 94,24 % | 0,013776 | 93,90 % |
| Xylolabs MLX 8-bit | 30,60 GB | 0,009532 | 95,42 % | 0,004958 | 96,55 % | 0,003637 | 96,47 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 19,9 GB en disco; se requiere memoria unificada suficiente para cargar los pesos 4-bit más overhead de inferencia (orientativamente >24 GB en Apple Silicon).
- GPU recomendadas: chips Apple Silicon (M-series) con memoria unificada amplia; no está diseñado para GPU NVIDIA (formato MLX).
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere hardware Apple con MLX.
- Opciones de despliegue: `mlx-lm` (versiones recomendadas: mlx 0.32.4, mlx-lm 0.32.2, transformers 5.20.1); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Idiomas | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Raon-1-mini-MLX-4bit | 4-bit MLX | 19,9 GB | ko, en | Apache 2.0 | Top-1 WikiText-2 91,51 % |
| Xylolabs/Raon-1-mini-MLX-8bit | 8-bit MLX | 30,6 GB | ko, en | Apache 2.0 | Top-1 WikiText-2 95,42 % |
| KRAFTON/Raon-1-mini | MXFP8 (BF16 ref.) | no disponible | ko, en | Apache 2.0 | Modelo base original |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano e inglés; no hay evidencia de rendimiento en castellano.
- El modo de razonamiento está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explícitamente.
- La cuantización 4-bit introduce degradación medible frente a 8-bit (KL 0,044 frente a 0,0095 en WikiText-2; top-1 91,51 % frente a 95,42 %).
- El drafter DFlash2 para decodificación especulativa no está incluido y no ha sido probado con estas cuantizaciones.
- Dependencia de MLX limita el despliegue a hardware Apple Silicon; no hay pesos GGUF ni compatibilidad con ecosistemas NVIDIA.
- Riesgo de alucinación no cuantificado en la información disponible; no se publican benchmarks de tareas de razonamiento o código.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el fichero NOTICE con atribuciones a KRAFTON.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Variante 8-bit: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Runner MLX de KRAFTON: https://huggingface.co/KRAFTON/Raon-1-mini-mlx
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de conversión de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
