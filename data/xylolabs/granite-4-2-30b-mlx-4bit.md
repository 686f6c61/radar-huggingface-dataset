# Xylolabs/granite-4.2-30b-MLX-4bit

## Resumen

`Xylolabs/granite-4.2-30b-MLX-4bit` es una cuantización a 4 bits en formato MLX del modelo base `ibm-granite/granite-4.2-30b` de IBM, publicada por Xylolabs el 4 de diciembre de 2026 y actualizada el 23 de diciembre de 2026. El propósito de esta versión es permitir la inferencia local de un modelo de 30.000 millones de parámetros en equipos con Apple Silicon, aprovechando el framework MLX de Apple y un esquema de cuantización mixta 4/6/8 bits. La ficha del modelo indica que la cuantización se ha calibrado contra la referencia en BF16 (commit `9e668ce1`) y que forma pareja con la variante de 8 bits `Xylolabs/granite-4.2-30b-MLX-8bit`.

La relevancia de esta publicación reside en que reduce el peso del repositorio a 21,52 GB frente a los 31,11 GB de la versión de 8 bits, lo que hace viable ejecutar el modelo en Mac con 36 GB de memoria unificada y una ventana de contexto de 32K. Se emplea una cuantización mixta afín con grupo `g=64`, que combina bloques de 4, 6 y 8 bits y mantiene normalizaciones, escalas y sesgos en BF16, buscando preservar la fidelidad del modelo original con una penalización medida y moderada en divergencia KL respecto a la referencia BF16.

La licencia declarada es Apache 2.0 y la librería es `mlx`, por lo que el modelo está orientado al ecosistema de inferencia de Apple y no a despliegues estándar con ggml/GGUF, Transformers o vLLM sin conversión previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (se infiere transformer a partir del modelo base, no confirmado en la ficha) |
| Parametros totales | no disponible (la ficha indica "30b" en el nombre y advierte de que el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit, 6-bit y 8-bit mixta afín, grupo `g=64`, con normalizaciones, escalas y sesgos en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados, librería MLX) |
| Tamano del repositorio | 21,52 GB |
| Modelo base | `ibm-granite/granite-4.2-30b` (commit `9e668ce1`, relación: quantized) |
| Biblioteca | mlx |
| Pipeline | text-generation |
| Etiquetas | mlx, safetensors, granite, quantized, text-generation, conversational, 4-bit, region:us |
| Descargas | 261 |
| Likes | 0 |
| Fecha de creación | 2026-12-04T00:30:35.000Z |
| Ultima actualizacion | 2026-12-23T23:44:50.000Z |

## Arquitectura y entrenamiento

No hay información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. La model card de esta variante describe exclusivamente el proceso de cuantización: una cuantización a 4 bits en MLX con un esquema mixto que utiliza bloques de 4, 6 y 8 bits con cuantización afín y tamaño de grupo 64, manteniendo las normalizaciones, escalas y sesgos en precisión BF16. La cuantización se aplicó sobre los pesos del modelo `ibm-granite/granite-4.2-30b` identificado con el hash de commit `9e668ce1`, y se validó comparando la salida de la versión cuantizada contra la referencia en BF16 sobre WikiText-2 y sobre texto de prosa retenido.

No se especifican datos del entrenamiento original (composición del dataset, número de tokens, procesos de RLHF/DPO/respuesta directa, etc.) ni innovaciones técnicas del modelo base, como mecanismos de atención lineal o decodificación especulativa. Tampoco se documenta el proceso de calibración de la cuantización en detalle: no hay mención al dataset usado para calibrar escalas, al método concreto de optimización de errores de pesos (por ejemplo, si se aplicó algo análogo a GPTQ o smoothquant) ni al orden de cuantización.

## Capacidades

- Generación de texto: el modelo está etiquetado como `text-generation` y `conversational`, por lo que se le supone capacidad de mantener conversaciones multi-turno.
- Razonamiento, código y matemáticas: no se han publicado evaluaciones específicas ni descripciones de capacidades en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la lista de idiomas está marcada como "no disponibles".
- Capacidades especiales (modo de pensamiento, visión, audio): no disponibles en la información proporcionada.
- Preservación de precisión tras la cuantización: la model card reporta una concordancia top-1 del 90,90% en WikiText-2 y del 93,08% en prosa retenida frente a la referencia BF16, con una divergencia KL media de 0,0537 en WikiText-2 y 0,0320 en prosa retenida.

## Casos de uso

- Inferencia local en MacBook Pro con Apple Silicon: el modelo ocupa 21,52 GB, por lo que cabe en un Mac con 36 GB de memoria unificada y deja margen para 32K de contexto. Es adecuado para prototipos y desarrollo de aplicaciones on-device sin depender de la nube.
- Asistente conversacional privado con contexto de 32K: el modelo ha sido etiquetado como `conversational` y la model card confirma 32K de contexto; se puede usar para conversaciones largas sobre documentos privados donde no se permite enviar datos a servicios externos.
- Evaluación comparativa de cuantizaciones: la model card publica métricas de KL y top-1 sobre WikiText-2 y prosa retenida, por lo que el modelo sirve como referencia para comparar el impacto de la cuantización 4-bit mixta frente a la variante 8-bit del mismo autor.
- Investigación sobre cuantización de modelos grandes con esquemas mixtos: el esquema 4/6/8-bit con grupo `g=64` y pesos auxiliares en BF16 es reproducible y medible, lo que lo hace útil como caso de estudio de esquemas de cuantización afín.
- Docencia y experimentación con MLX: el flujo de ejecución se reduce a `mlx_lm.generate --model Xylolabs/granite-4.2-30b-MLX-4bit --prompt "Hello"`, lo que permite incorporar el modelo en aulas o talleres sobre inferencia local en Apple Silicon.
- Despliegue en Mac Studio con 128 o 256 GB de memoria unificada: la model card incluye explícitamente esos equipos para ejecutar el modelo a 32K de contexto, lo que permite usar el modelo como servicio local de generación de texto sin GPU dedicada.

## Benchmarks y rendimiento

La model card publica el siguiente resultado de comparación entre la cuantización MLX 4-bit de Xylolabs y la cuantización MLX 8-bit del mismo autor. Se miden la divergencia KL media y la concordancia de token top-1 frente a la referencia BF16 (`9e668ce1`) sobre WikiText-2 y sobre prosa reservada.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixto afín, `g=64`, norm/escalas/sesgos en BF16) | 21,52 GB | 0,053661 | 90,90% | 0,031955 | 93,08% |
| Xylolabs MLX 8-bit | 31,11 GB | 0,0043147998728712425 | 97,45098039215686% | 0,0027177795827631867 | 97,95098039215686% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada y equipos compatibles según la model card:
  - MacBook Pro, 36 GB: entra el modelo 4-bit con contexto de 32K.
  - MacBook Pro / Mac mini, 48 GB: entra el modelo 4-bit con contexto de 32K.
  - MacBook Pro / Mac Studio, 64 GB: entra el modelo 4-bit con contexto de 32K.
  - Mac Studio, 128 GB: entra el modelo 4-bit con contexto de 32K.
  - Mac Studio Ultra, 256 GB: entra el modelo 4-bit con contexto de 32K.
- Tamaño de pesos: 21,52 GB para el 4-bit y 31,11 GB para el 8-bit del mismo autor. La memoria total necesaria excede ese tamaño por los búferes de KV cache y la sobrecarga del runtime, aunque la model card no reporta una cifra exacta de memoria total.
- GPU recomendadas: Apple Silicon con memoria unificada de 36 GB o superior según la tabla anterior. No se documentan GPU NVIDIA, AMD ni otro hardware en la información disponible.
- Cabe en GPU de consumo: sí, en Apple Silicon (MacBook Pro, Mac mini, Mac Studio), siempre que se disponga de al menos 36 GB de memoria unificada.
- Opciones de despliegue: MLX y `ml-explore/mlx-lm` (la model card indica `mlx_lm.generate` como flujo de ejecución). No se mencionan gguf/llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible. La model card no publica cifras de tokens por segundo ni tiempos de respuesta.

## Comparativa con modelos similares

La única comparación directa disponible en la model card es con la cuantización MLX 8-bit del mismo autor.

| Modelo | Tamano | Cuantizacion | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---:|---|---:|---|---|---|
| `Xylolabs/granite-4.2-30b-MLX-4bit` | 21,52 GB | 4/6/8-bit mixto, `g=64`, BF16 para norm/escalas/sesgos | 32K | Apache 2.0 | Hugging Face, 261 descargas | WikiText-2 KL 0,053661 / top-1 90,90%; Held-out KL 0,031955 / top-1 93,08% |
| `Xylolabs/granite-4.2-30b-MLX-8bit` | 31,11 GB | 8-bit MLX | 32K | Apache 2.0 | Hugging Face | WikiText-2 KL 0,0043148 / top-1 97,45%; Held-out KL 0,0027178 / top-1 97,95% |
| `ibm-granite/granite-4.2-30b` (original, referencia) | no disponible | BF16 | no disponible | no disponible en esta ficha | Hugging Face (referenciado en la model card) | Referencia de la que se mide la divergencia |

No hay comparación con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una pérdida medible de fidelidad: la divergencia KL media frente a la referencia BF16 es de 0,0537 en WikiText-2 y de 0,0320 en prosa retenida, y la concordancia top-1 baja al 90,90% y 93,08% respectivamente. En tareas donde cada token exacto importa, esta pérdida debe tenerse en cuenta.
- No se han publicado datos sobre sesgos del modelo base ni sobre comportamiento diferencial de la versión cuantizada.
- No hay información sobre riesgo de alucinación específico ni sobre idiomas soportados (la ficha indica "no disponibles").
- Las restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución; sin embargo, la model card de esta variante no incluye avisos específicos de uso responsable ni cláusulas adicionales.
- La ventana de contexto se documenta como 32K en la tabla de hardware, pero no se especifica en la tabla de especificaciones de la model card ni se compara con el modelo base.
- El despliegue está orientado a MLX y Apple Silicon. No se proporciona información sobre cuantizaciones GGUF, tokenizador, plantilla de chat (`chat template`) ni otros artefactos necesarios para usar el modelo fuera del flujo de `mlx_lm`.
- El recuento de parámetros no está verificado por la propia ficha: la model card advierte explícitamente de que el recuento de parámetros no se ha comprobado, por lo que el "30b" del nombre no debe tomarse como dato cerrado.
- Las etiquetas de razonamiento no aparecen descritas en la información disponible; si en el futuro se documentan, habrá que nombrarlas como "etiquetas think" en la ficha.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit
- Guía de ejecución de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-30b-mlx-4bit/
- Biblioteca MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de referencia de Xylolabs (activos y benchmarks): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks citado en la model card (ruta relativa "./BENCHMARKS.md"): no disponible como URL directa en la información proporcionada
