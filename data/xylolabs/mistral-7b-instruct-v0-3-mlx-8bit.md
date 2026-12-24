# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-8bit es una cuantización de 8 bits del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs y preparada específicamente para el framework MLX de Apple (`mlx-lm`). Resuelve un problema muy concreto: ejecutar en hardware Apple (chips M1/M2/M3/M4) una versión del modelo instruct de Mistral que conserve casi por completo la fidelidad del original en precisión BF16, con un tamaño de repositorio de 7,7 GB y una divergencia KL de 0,000540 frente a la referencia GGUF BF16 del mismo modelo base.

La arquitectura subyacente es la del Mistral-7B-Instruct-v0.3 original: un transformer decoder-only denso de 7 mil millones de parámetros con ventana de contexto ampliada respecto a versiones previas y soporte de tokens especiales para herramientas. La cuantización es afín de 8 bits con grupo de 64 y escalas, biases y normas en `bfloat16`, manteniendo el tokenizador y la plantilla de chat originales de Mistral.

Su relevancia ahora es doble: por un lado, MLX se ha consolidado como la vía nativa de inferencia en Apple Silicon, y disponer de un 8-bit verificado con métricas explícitas de divergencia KL y acordamiento top-1 (98,60 % en WikiText-2) es más riguroso que los cuantizados sin validación; por otro, la licencia Apache 2.0 permite uso comercial sin las restricciones añadidas de otras licencias de modelos instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3 original) |
| Parametros totales | ~7 000 millones (modelo base); recuento no verificado en el repo |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en esta ficha; depende del modelo base Mistral-7B-Instruct-v0.3 |
| Tipos de cuantizacion | 8-bit afín, group size 64, escalas/bias/normas en bfloat16 |
| Idiomas soportados | No disponibles (no declarados en el repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una conversión de `mistralai/Mistral-7B-Instruct-v0.3` (commit `c170c708`) a MLX, realizada por Xylolabs sin reentrenamiento ni fine-tuning adicional: se conservan tokenizador y plantilla de chat originales. La cuantización aplicada es afín de 8 bits con tamaño de grupo 64, con escalas, biases y normas mantenidas en `bfloat16`; el resultado ocupa 7,70 GB en el repositorio. No hay datos de entrenamiento nuevos por parte de Xylolabs; el entrenamiento (instrucción, token, longitudes) y cualquier proceso de alineamiento (RLHF, DPO) corresponden al modelo base de Mistral AI y no se detallan en esta información.

La innovación destacable de esta publicación es la verificación cuantitativa de la cuantización: el autor publica métricas de divergencia KL y acuerdo top-1 frente a la referencia GGUF BF16 del mismo modelo base sobre WikiText-2 (80 chunks de 512, BOS por chunk) y un conjunto held-out (40 chunks de 512), junto a un CSV completo (`accuracy-by-size.csv`) y comparativas con sus variantes de 3, 4 y 6 bits. También mantiene la plantilla de chat original, lo que facilita el uso conversacional con `mlx-lm`.

## Capacidades

- Generación de texto y conversación multi-turno mediante la plantilla de chat original de Mistral Instruct.
- Razonamiento y resolución de tareas de instrucción general (heredado del modelo base).
- Generación de código y matemáticas: capacidad estándar del modelo base; no se aportan métricas específicas en esta información.
- Soporte de tool calling / function calling: heredado de Mistral-7B-Instruct-v0.3 (soporte de tokens especiales para herramientas); no se documenta explícitamente en el repo.
- Capacidades multilingües: no disponibles; no declaradas.
- Ejecución nativa en Apple Silicon mediante `mlx-lm`, con la misma interfaz de chat y tokenizador del original.
- Capacidades especiales: no se declaran modos de thinking, visión ni audio.

## Casos de uso

- Inferencia local en portátiles Apple Silicon: usar `mlx_lm.generate` o la API de chat con la plantilla original para ejecutar un modelo instruct de 7B en un Mac con memoria unificada, sin GPU dedicada.
- Asistentes de escritorio privados: integrar el modelo en aplicaciones macOS que requieren procesamiento local sin envío de datos a la nube, aprovechando el formato MLX y la licencia Apache 2.0.
- Prototipado rápido con fidelidad casi BF16: al mantener un KL de 0,000540 y top-1 del 98,60 % en WikiText-2 frente a BF16, es adecuado para validar prompts y evaluar flujos conversacionales antes de desplegar en GPU.
- Generación de código en local: para tareas de autocompletado, refactorización o explicación en editores sobre Apple Silicon, con un peso de 7,7 GB que cabe en 16 GB de memoria unificada.
- Educación e investigación con hardware asequible: reproducir experimentos de prompting y evaluación instruct en ordenadores personales sin NVIDIA, comparando resultados con la versión BF16.
- Evaluación de cuantizaciones: servir como referencia 8-bit de alta fidelidad frente a las variantes 3, 4 y 6 bits del mismo autor para estudiar el compromiso tamaño/calidad en MLX.
- Pipelines offline de resumen o clasificación de textos: ejecución batch en Mac para procesar documentos sin dependencia de servicios externos, aprovechando la licencia permisiva.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia GGUF BF16 del mismo modelo base (`mistralai/Mistral-7B-Instruct-v0.3@c170c708`). No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,70 GB | 0,000540 | 98,60 % | 0,000732 | 98,65 % |
| Xylolabs MLX 6-bit | 5,957 GB | 0,001894 | 97,90 % | 0,002579 | 97,77 % |
| Xylolabs MLX 4-bit | 4,203310 GB | 0,021049 | 93,495 % | 0,025143 | 93,569 % |
| Xylolabs MLX 3-bit | 3,390 GB | 0,102687 | 86,45 % | 0,133357 | 84,07 % |

## Requisitos de hardware

- Tamaño en disco del repositorio: 7,7 GB; la carga en memoria debe prever pesos en bfloat16 para escalas, biases y normas más el búfer de KV y activaciones.
- Hardware objetivo: Apple Silicon con MLX (`mlx-lm==0.32.2`). No se documenta soporte para CUDA.
- Memoria: aunque el repositorio indica 7,7 GB de pesos, debe sumarse overhead de runtime y KV cache; no se proporcionan cifras exactas de VRAM/memoria unificada mínima.
- Cabe en Mac con memoria unificada de 16 GB en adelante; en configuraciones de 8 GB el margen es muy estrecho y no está recomendado.
- Despliegue: `mlx-lm` (librería `mlx`), tal y como indica la model card. No se indica soporte para vLLM, TGI, llama.cpp ni Ollama (existen variantes GGUF separadas del mismo autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Tamaño | Notas |
|---|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 8-bit | 7B denso (base) | No disponible | MLX safetensors | Apache 2.0 | 7,70 GB | KL 0,000540 vs BF16; objetivo Apple Silicon |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 6-bit | 7B denso (base) | No disponible | MLX safetensors | Apache 2.0 | 5,957 GB | KL 0,001894; menor tamaño, algo más de pérdida |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 4-bit | 7B denso (base) | No disponible | MLX safetensors | Apache 2.0 | 4,203310 GB | KL 0,021049; top-1 93,495 % en WikiText-2 |
| Mistral-7B-Instruct-v0.3 (original BF16) | 7B denso | Depende del base | safetensors | Apache 2.0 | ~14,5 GB (no disponible aquí) | Referencia de calidad y entrenamiento de Mistral AI |

## Limitaciones y advertencias

- Es una cuantización de otro modelo, no un modelo entrenado por Xylolabs: cualquier sesgo, limitación o comportamiento del base Mistral-7B-Instruct-v0.3 se hereda íntegramente.
- No se declaran idiomas soportados en el repositorio; no asumir cobertura multilingüe sin validar.
- Aunque el KL es muy bajo, la cuantización introduce pequeñas desviaciones (top-1 98,60 % en WikiText-2): en tareas muy sensibles a tokens exactos (código, estructuras JSON) conviene validar frente a BF16.
- No hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; el rendimiento en capacidades concretas del modelo base no está verificado aquí.
- Existe riesgo de alucinación como en cualquier LLM de 7B; no hay mitigaciones documentadas.
- Dependencia de `mlx-lm==0.32.2` según la model card: versiones distintas de la librería pueden requerir ajustes.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero `NOTICE` adjunto por obligaciones de atribución derivadas de la conversión.
- No se documenta soporte para CUDA ni para frameworks distintos de MLX; para otros entornos debe recurrirse a la variante GGUF del mismo autor o al modelo base.

## Enlaces

- [Hugging Face: Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit](https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit)
- [Modelo base: mistralai/Mistral-7B-Instruct-v0.3](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3)
- [Variante 4-bit: Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit](https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit)
- [Variante GGUF: Xylolabs/Mistral-7B-Instruct-v0.3-GGUF](https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-8bit/)
- [Repositorio ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Repositorio MLX](https://github.com/ml-explore/mlx)
- [Repositorio Xylolabs tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
