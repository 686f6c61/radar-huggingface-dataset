# Xylolabs/Spark-X2.6-4B-MLX-8bit

## Resumen

Spark-X2.6-4B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs para su ejecución en hardware Apple Silicon (familia de chips M de Apple) mediante la librería MLX. El modelo resuelve el problema de desplegar un modelo de lenguajes de aproximadamente 4.000 millones de parámetros en un Mac con memoria unificada limitada, manteniendo una fidelidad numérica muy alta respecto a la referencia en BF16: una divergencia KL media de 0,008919 y un acuerdo top-1 del 96,30 % sobre WikiText-2.

La cuantización emplea cuantización afín de 8 bits con grupo g=64 y normas, escalas y sesgos en BF16, lo que produce un peso de 4,37 GB en el repositorio (4,4 GB). El modelo está orientado a generación de texto y conversación, con ventana de contexto de 32.000 tokens según la tabla de hardware del autor, y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que permite inferencia local en portátiles y equipos de sobremesa de Apple con 16 GB o más de memoria unificada sin depender de GPUs dedicadas ni de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Spark-X2.6-4B; detalles internos no disponibles) |
| Parámetros totales | ~4B según el nombre del modelo (recuento no verificado por el autor) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32.000 tokens (según la tabla de hardware del autor) |
| Tipos de cuantización | 8 bits afín, grupo g=64, normas/escalas/sesgos en BF16; existe variante de 4 bits (OBS) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería `mlx`); pesos pre-cuantizados |
| Modelo base | XHToken/Spark-X2.6-4B (commit 3460bfa8) |
| Tamaño del repo | 4,4 GB (pesos: 4,37 GB) |
| Librería | mlx (`mlx-lm`) |
| Tags | `mlx`, `safetensors`, `spark2_5`, `quantized`, `text-generation`, `conversational`, `custom_code` |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización, no a un entrenamiento desde cero. El modelo original XHToken/Spark-X2.6-4B se ha convertido a pesos de 8 bits mediante cuantización afín con tamaño de grupo 64, manteniendo las normas, escalas y sesgos en BF16 para reducir la degradación numérica. El resultado pesa 4,37 GB y conserva un acuerdo top-1 del 96,30 % con la referencia BF16 en WikiText-2, con una divergencia KL de 0,008919; en texto de prosa reservado (held-out) la divergencia KL baja a 0,002754 y el acuerdo top-1 sube al 97,61 %.

El modelo base pertenece a la familia Spark2.5 y declara la tag `custom_code`, por lo que su ejecución requiere código personalizado incluido en el repositorio. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Existe una versión hermana de 4 bits con cuantización OBS publicada por el mismo autor, que reduce el peso a 2,4 GB a costa de una fidelidad menor (KL de 0,1256 en WikiText-2 y acuerdo top-1 del 84,17 %).

## Capacidades

- Generación de texto y conversación multi-turno, orientada a casos de uso `text-generation` y `conversational`.
- Contexto de hasta 32.000 tokens, adecuado para documentos largos y conversaciones extendidas.
- Ejecución local en Apple Silicon mediante MLX (`mlx_lm.generate`, `mlx-lm`).
- Cuantización de 8 bits con fidelidad elevada frente a BF16 (96,30 % de acuerdo top-1 en WikiText-2).
- Capacidades de razonamiento, código, matemáticas o visión: no disponible en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo de pensamiento (thinking) o etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx_lm.generate` sobre memoria unificada de 16 GB o más, lo que permite un chatbot privado sin conexión a la nube en un MacBook Air o Mac mini.
- Redacción y resumen de documentos largos: la ventana de 32.000 tokens permite procesar informes, artículos o transcripciones extensas en una sola pasada, con la fidelidad de cuantización de 8 bits.
- Asistente de desarrollo integrado en herramientas CLI: al ejecutarse mediante `mlx-lm`, puede invocarse desde scripts y editores para autocompletado o generación de fragmentos sin enviar código a servidores externos.
- Procesamiento por lotes en un Mac Studio: la tabla de hardware del autor cubre configuraciones de 64, 128 y 256 GB de memoria unificada, lo que permite cargar el modelo junto con otros procesos y ejecutar tareas de generación por lotes.
- Evaluación y prototipado de investigación: investigadores que necesitan comparar el comportamiento de un modelo de ~4B frente a su referencia BF16 pueden usar esta cuantización como aproximación de bajo coste con KL de 0,0089.
- Despliegue en entornos con requisitos de privacidad: al ser un modelo Apache 2.0 ejecutable localmente, encaja en escenarios donde los datos no pueden salir del equipo, como análisis de contratos o notas clínicas internas.
- Comparación frente a la variante de 4 bits: el par 8-bit/4-bit publicado por Xylolabs permite a desarrolladores elegir entre 4,37 GB con 96,30 % de acuerdo top-1 o 2,4 GB con 84,17 % según la memoria disponible.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Variante | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afín, g=64, BF16 en normas/escalas/sesgos) | 4,37 GB | 0,008919 | 96,30 % | 0,002754 | 97,61 % |
| Xylolabs MLX 4-bit (OBS) | 2,4 GB | 0,125648 | 84,17 % | 0,061266 | 87,44 % |

## Requisitos de hardware

- Memoria unificada mínima: 16 GB (MacBook Air / Mac mini), según la tabla del autor; el modelo ocupa 4,37 GB en disco y el resto queda para el contexto y el sistema.
- Configuraciones validadas por el autor: 16 GB, 24 GB, 36 GB, 48 GB, 64 GB, 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra), todas con contexto de 32.000 tokens.
- GPU dedicadas (A100, H100, RTX 4090): no compatibles de forma nativa, ya que los pesos están en formato MLX para Apple Silicon.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Spark-X2.6-4B-MLX-8bit --prompt "Hello"`), según la guía del Model Zoo de Xylolabs. vLLM, llama.cpp, Ollama y TGI no se mencionan para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Spark-X2.6-4B-MLX-8bit | ~4B (no verificado) | 32K | 8 bits MLX (4,37 GB) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Spark-X2.6-4B-MLX-4bit | ~4B (no verificado) | 32K (presumible) | 4 bits OBS MLX (2,4 GB) | Apache 2.0 | Hugging Face, MLX |
| XHToken/Spark-X2.6-4B (referencia) | ~4B | no disponible | BF16 sin cuantizar | no disponible | Hugging Face |

El resto de modelos comparables de la misma categoría (~4B para Apple Silicon) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización: introduce una pérdida medible frente a BF16 (KL de 0,008919 y 3,70 % de tokens top-1 distintos en WikiText-2), que puede acumularse en generaciones largas o tareas sensibles.
- El recuento de parámetros (~4B) procede del nombre del modelo y el autor indica que no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- Requiere el código personalizado asociado a la tag `custom_code` del modelo base; la compatibilidad con versiones futuras de `mlx-lm` no está garantizada.
- Exclusivo para Apple Silicon: los pesos MLX no se ejecutan en GPUs NVIDIA o AMD sin una conversión adicional no documentada.
- Idiomas soportados no declarados: no se puede asumir calidad multilingüe, en particular fuera del inglés.
- No hay benchmarks de tareas publicados (MMLU, HumanEval, GSM8K), por lo que el rendimiento en razonamiento, código o matemáticas es desconocido.
- Riesgo de alucinación estándar en modelos generativos de ~4B; no se ha documentado ninguna mitigación específica.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los términos de la licencia del modelo base XHToken/Spark-X2.6-4B, que no se detalla en la información disponible.
- La ventana de 32.000 tokens está declarada en la tabla de hardware del autor, pero no se especifica el método de extensión de contexto ni su degradación en posiciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante de 4 bits: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-4bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
