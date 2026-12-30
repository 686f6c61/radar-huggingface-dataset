# Xylolabs/Spark-X2.6-4B-MLX-8bit

## Resumen

Spark-X2.6-4B-MLX-8bit es una cuantización a 8 bits en formato MLX del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs para ejecución en Apple Silicon mediante la librería mlx-lm. Se trata de un modelo de generación de texto con orientación conversacional, distribuido con pesos en safetensors y configuración de código personalizado, y pensado para su uso en equipos Mac con memoria unificada.

La relevancia de esta versión radica en su compromiso entre tamaño y fidelidad: ocupa 4,37 GB y mantiene una divergencia KL media de 0,00892 y una concordancia top-1 del 96,30 % frente a la referencia en BF16 sobre WikiText-2, muy por encima de la variante de 4 bits del mismo autor (KL de 0,12565 y top-1 del 84,17 %). El modelo se publica bajo licencia Apache 2.0 y está disponible junto a una variante de 4 bits para quienes priorizan huella de memoria.

No se dispone de información pública sobre arquitectura interna, número exacto de parámetros distintos del sufijo nominal "4B", longitud de contexto oficial ni idiomas soportados más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta de librería: spark2_5; código personalizado) |
| Parámetros totales | No disponible (el nombre del repositorio indica 4B; recuento sin verificar) |
| Parámetros activos | No disponible |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantización | 8-bit affine con group size 64, normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4,37 GB en disco |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base XHToken/Spark-X2.6-4B. La etiqueta de arquitectura es "spark2_5" y el repositorio declara "custom_code", lo que implica que la carga requiere la definición de modelo incluida en el propio repositorio o en mlx-lm. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO.

La innovación destacable de esta publicación es el procedimiento de cuantización: cuantización affine de 8 bits con group size 64, manteniendo normas, escalas y sesgos en BF16. El autor reporta métricas de fidelidad frente a la referencia BF16 tanto sobre WikiText-2 como sobre prosa reservada, lo que permite evaluar la pérdida de precisión introducida por la cuantización.

## Capacidades

- Generación de texto en modo conversacional (pipeline_tag: text-generation, etiqueta conversational).
- Ejecución en Apple Silicon mediante mlx-lm.
- Compatibilidad con el flujo de trabajo de agentes de código sugerido en la model card (prompt de inicio rápido para agentes).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno con hasta 32K tokens de contexto, ejecutándose íntegramente en memoria unificada de un Apple Silicon con 16 GB o más, sin depender de servicios en la nube.
- Generación de texto en aplicaciones de escritorio macOS: al integrarse mediante mlx-lm, puede incorporarse a herramientas nativas para autocompletado, redacción y resúmenes con baja latencia local.
- Prototipado rápido de aplicaciones de IA generativa en desarrollo: la cuantización de 8 bits con alta fidelidad (96,30 % de concordancia top-1) permite validar prompts y flujos antes de pasar a modelos de mayor tamaño.
- Procesamiento por lotes en equipo de escritorio: su tamaño de 4,37 GB deja margen en Macs de 24 a 64 GB para ejecutar tareas de generación en segundo plano junto a otras aplicaciones.
- Evaluación de la pérdida de cuantización en pipelines de investigación: las métricas KL y top-1 publicadas permiten usar el modelo como caso de estudio controlado frente a la referencia BF16.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en MLX, los datos no salen del dispositivo, lo que lo hace adecuado para prototipos con datos sensibles.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente a la referencia BF16, no benchmarks de tareas estándar:

| Modelo | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (esta versión) | 4,37 GB | 0,00892 | 96,30 % | 0,00275 | 97,61 % |
| Xylolabs MLX 4-bit (OBS) | 2,4 GB | 0,12565 | 84,17 % | 0,06127 | 87,44 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 16 GB en MacBook Air o Mac mini para ejecutar la versión de 8 bits con contexto de 32K.
- Equipos recomendados: MacBook Pro o Mac mini con 24, 36 o 48 GB; MacBook Pro o Mac Studio con 64 GB; Mac Studio con 128 o 256 GB (todos listados en la model card con contexto de 32K).
- Compatibilidad con GPU de consumo: orientado exclusivamente a Apple Silicon (MLX); no se documenta soporte en GPUs NVIDIA o AMD.
- Opciones de despliegue: mlx-lm (`pip install -U mlx-lm`, `mlx_lm.generate --model Xylolabs/Spark-X2.6-4B-MLX-8bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | WikiText-2 KL | Rule-2 top-1 | Licencia |
|---|---|---:|---:|---:|---|
| Xylolabs Spark-X2.6-4B-MLX-8bit | 8-bit affine g=64 | 4,37 GB | 0,00892 | 96,30 % | Apache 2.0 |
| Xylolabs Spark-X2.6-4B-MLX-4bit (OBS) | 4-bit | 2,4 GB | 0,12565 | 84,17 % | Apache 2.0 |
| XHToken/Spark-X2.6-4B (base BF16) | Sin cuantizar | No disponible | Referencia | Referencia | No disponible |

No se dispone de datos para comparar con modelos de otros autores de la misma categoría (mismo tamaño o misma tarea).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; los modelos de generación de texto de 4B suelen presentar alucinaciones no despreciables, pero no hay evidencia específica para este modelo.
- Restricciones de idioma: los idiomas soportados no están documentados, por lo que no debe asumirse un buen rendimiento multilingüe.
- Longitud de contexto máxima de 32K según la model card; superarla puede degradar la calidad.
- Dependencia de Apple Silicon: el formato MLX no es portable a GPUs NVIDIA/AMD sin conversión previa.
- Requiere "custom_code": la carga exige código personalizado del repositorio o mlx-lm; verificar la confianza en el código de terceros antes de ejecutarlo.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base XHToken/Spark-X2.6-4B tiene licencia no documentada en la información disponible.
- Recuento de parámetros sin verificar: no inferir VRAM o tamaño de pesos a partir del nombre "4B".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante 4 bits: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-4bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-mlx-8bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
