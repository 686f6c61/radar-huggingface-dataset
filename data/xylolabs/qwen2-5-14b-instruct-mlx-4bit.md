# Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen2.5-14B-Instruct, orientada a ejecución en Apple Silicon con la librería mlx-lm. La publica Xylolabs y toma como referencia el checkpoint BF16 `cf98f3b3` de Qwen2.5-14B-Instruct, un transformer decoder-only de 14.000 millones de parámetros con licencia Apache 2.0.

El interés de esta versión radica en la cuantización mixta (4/6/8 bits, con afinidad por grupo de 64 y normas/escalas/sesgos en BF16) que reduce el repositorio a 8,54 GB, permitiendo cargar un modelo de 14B en Mac con 16 GB de memoria unificada con 8K de contexto, o en equipos de 24 GB o más con 32K. Frente al BF16, el autor reporta una divergencia KL media de 0,070 en WikiText-2 con un 90,07 % de acuerdo top-1, lo que convierte a este paquete en una alternativa práctica para inferencia local en macOS sin depender de CUDA.

La ficha está basada únicamente en la información disponible en Hugging Face y la model card pública; muchos datos de entrenamiento y benchmarks estándar del modelo base no están incluidos en el material consultado y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, modelo base Qwen2.5-14B-Instruct); cuantización MLX mixta 4/6/8 bits con afinidad de grupo g=64 |
| Parametros totales | 14B (según el modelo base Qwen2.5-14B-Instruct; recuento no verificado por el autor del repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K en el modelo base según la model card; el paquete MLX reporta 8K en Mac con 16 GB y 32K en equipos con 24 GB o más |
| Tipos de cuantizacion | 4 bits (versión de esta ficha); el autor ofrece también una versión MLX 8-bit (15,69 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio MLX, 8,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct es un transformer decoder-only de 14.000 millones de parámetros entrenado por Alibaba Qwen y publicado con licencia Apache 2.0, con soporte de contexto de hasta 32K tokens. Esta versión de Xylolabs aplica cuantización post-entrenamiento en formato MLX con precisión mixta 4/6/8 bits, tamaño de grupo 64 y normas, escalas y sesgos en BF16. El repositorio está vinculado a la versión MLX 8-bit del mismo autor, lo que permite elegir entre menor huella (8,54 GB) y mayor fidelidad (15,69 GB).

El autor publica métricas de fidelidad frente a la referencia BF16: para la versión 4-bit, KL media de 0,070046 y acuerdo top-1 del 90,07 % en WikiText-2, y KL 0,020581 con 94,17 % top-1 en un conjunto de prosa retenida; la variante 8-bit alcanza KL 0,00175 / 97,45 % en WikiText-2 y 0,00089 / 98,16 % en prosa retenida. No se detallan en la información disponible los datos de entrenamiento del modelo base (tokens, composición del corpus, uso de RLHF o DPO) ni los detalles de proceso de cuantización más allá del esquema descrito (los tags del repositorio mencionan "tensix-bfp-gptq" en las URLs de assets, pero no se aportan más detalles).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento, código y matemáticas propias del modelo base Qwen2.5-14B-Instruct, según corresponde a la familia Qwen2.5. No se documentan resultados concretos en el material disponible.
- Ejecución local en macOS sobre Apple Silicon mediante MLX y `mlx-lm`.
- Compatibilidad con agentes de codificación mediante el prompt de inicio rápido incluido en la model card (invocar el modelo desde `mlx-lm`).
- Capacidad multilingüe: no disponible en la información proporcionada (la ficha del repo no enumera idiomas).
- Soporte de tool calling / function calling: no documentado específicamente para este paquete MLX (el modelo base Qwen2.5-Instruct lo soporta según su documentación oficial, pero no consta en la model card de esta cuantización).
- Modo de razonamiento tipo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en un MacBook Air/mini con 16 GB: cargar el paquete 4-bit desde `mlx-lm` para conversaciones cortas con hasta 8K de contexto, sin GPU dedicada ni conexión a servicios en la nube.
- Prototipado de agentes de código en Apple Silicon: usar el prompt de "Slowstart for humans" para levantar el modelo en `mlx-lm` y probar flujos de generación de código y explicación antes de mover la carga a un entorno CUDA.
- Despliegue en MacBook Pro/mini con 24 GB o más: aprovechar los 32K de contexto para tareas de resumen de documentos largos, análisis de repositorios o extracción de información sobre transcripciones extensas.
- Laboratorio de evaluación de cuantización: comparar este 4-bit con la versión 8-bit del mismo autor usando las métricas KL y top-1 publicadas, para decidir el compromiso memoria/fidelidad en un pipeline propio.
- Aplicaciones de escritorio con privacidad: integrar el modelo ya cuantizado en una app macOS que no envíe datos a servidores, aprovechando el tamaño reducido del repo (8,5 GB).
- Pruebas de regresión de prompts y benchmarks internos en CI sobre hardware Apple: el tamaño reducido y la librería `mlx-lm` permiten ejecuciones reproducibles en máquinas de desarrollo sin depender de GPUs dedicadas.
- Evaluación de alternativas al modelo base: usar este paquete como sustituto del BF16 para generar respuestas de referencia en tareas internas cuando no sea necesario cargar los pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al BF16:

| Version | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 8,54 GB | 0,070046 | 90,07 % | 0,020581 | 94,17 % |
| Xylolabs MLX 8-bit | 15,69 GB | 0,001753 | 97,45 % | 0,000887 | 98,16 % |

## Requisitos de hardware

- VRAM/unified memory estimada: ~8,5 GB de pesos en 4-bit, más overhead de KV-cache y proceso; según la model card, cabe en Mac con 16 GB (contexto 8K) y con 24 GB o más (contexto 32K).
- Unificada Apple Silicon: MacBook Air/Mac mini 16 GB; MacBook Pro/Mac mini 24 GB, 36 GB o 48 GB; MacBook Pro/Mac Studio 64 GB; Mac Studio 128 GB; Mac Studio Ultra 256 GB.
- GPU recomendadas: Apple Silicon (M-series); no compatible de forma nativa con CUDA. Para GPUs NVIDIA u otras plataformas habría que usar el modelo base o cuantizaciones GGUF/AWQ del mismo.
- Cabe en consumer GPU: sí, en Apple Silicon de consumo; en GPUs NVIDIA consumer sería necesario convertir o usar el modelo base.
- Opciones de despliegue: `mlx_lm.generate` y `mlx-lm` (versión de este repo); el modelo base también puede servirse con vLLM, TGI o llama.cpp si se dispone de pesos adecuados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit | 14B | 32K en base (8K con 16 GB en MLX) | 4/6/8 bits MLX | Apache 2.0 | HF, ~8,5 GB; 326 descargas, 0 likes |
| Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit | 14B | 32K en base | 8 bits MLX | Apache 2.0 | HF, ~15,7 GB |
| Qwen/Qwen2.5-14B-Instruct (base BF16) | 14B | 32K | BF16 | Apache 2.0 | HF, pesos completos |
| Otros paquetes 4-bit de Qwen2.5-14B (GGUF/AWQ/GPTQ) | 14B | 32K | 4 bits (según proveedor) | Apache 2.0 | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Los pesos son solo MLX: no se pueden cargar tal cual en CUDA ni en herramientas como llama.cpp o vLLM.
- La cuantización 4-bit introduce una pérdida medible frente al BF16: KL 0,070 en WikiText-2 y 90,07 % de acuerdo top-1. Para tareas sensibles a la fidelidad es preferible la versión 8-bit (KL 0,00175, 97,45 % top-1).
- La model card no detalla idiomas soportados ni composición del dataset de entrenamiento del modelo base; no se puede afirmar cobertura idiomática concreta a partir de esta ficha.
- Riesgo de alucinación: como cualquier LLM de 14B, puede generar contenido incorrecto, especialmente en dominio específico. No se han documentado evaluaciones de sesgo o seguridad en la información proporcionada.
- El recuento de parámetros no está verificado por el autor del repo; el tamaño efectivo procede del modelo base.
- No se documentan en la model card las capacidades de tool calling o agentes de esta cuantización; debe validarse antes de usarla en producción.
- No se reportan latencias, throughput ni pruebas de estrés en Apple Silicon.
- La licencia Apache 2.0 permite uso comercial, siempre que se respete el aviso de atribución y las condiciones de la licencia del modelo base.
- El repositorio tiene 0 likes y 326 descargas a fecha de la consulta; la comunidad y las pruebas independientes son escasas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de referencia citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq (solo aparece en URLs de assets)
- Benchmarks del autor: `BENCHMARKS.md` en el repositorio del modelo
