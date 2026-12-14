# Xylolabs/clairic-flash-MLX-8bit

## Resumen

Clairic Flash MLX 8-bit es una conversión cuantizada a 8 bits del modelo Cloudflare/clairic-flash, publicada por Xylolabs para su uso con la librería MLX de Apple en hardware con silicio de la compañía. El repositorio contiene únicamente los pesos del modelo de lenguaje: se han eliminado la torre de visión y la cabeza de scoring, de modo que la distribución resultante es exclusivamente de texto. La cuantización se ha realizado sobre los pesos en MLX 8-bit y el paquete completo ocupa 9,5 GB.

El modelo base pertenece a la familia qwen3_5, según las etiquetas del repositorio, y está pensado para generación de texto y conversación. La ventana de contexto declarada en la model card es de 256K tokens, lo que sitúa a esta conversión en el rango de modelos de contexto largo, aunque esa cifra corresponde a la configuración recomendada por hardware y no se detalla en la información disponible cómo se gestiona la memoria KV a esa longitud.

La relevancia de esta ficha es doble: por un lado, documenta una conversión MLX lista para `mlx-lm` en equipos Mac con memoria unificada; por otro, aporta métricas de fidelidad frente a BF16 (KL y top-1) que permiten evaluar la pérdida introducida por la cuantización a 8 bits. La licencia Apache 2.0 facilita su uso comercial, siempre que se respeten las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, segun etiquetas del repositorio); no se detalla en la model card |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Cloudflare/clairic-flash más allá de la etiqueta qwen3_5 y de la mención a una torre de visión y una cabeza de scoring en el modelo original, que esta conversión elimina. No se especifican el número de capas, la dimensión oculta, el tipo de atención ni si emplea mezcla de expertos. Tampoco se detallan los datos de entrenamiento: número de tokens, composición del corpus, fases de ajuste supervisado, RLHF o DPO. Todos estos datos deben considerarse no disponibles en esta ficha.

Lo que sí está documentado es el proceso de cuantización. Xylolabs convirtió los pesos del modelo de lenguaje a MLX 8-bit y publicó métricas de fidelidad frente a la versión BF16 en tres conjuntos de evaluación: WikiText-2, un conjunto de chat y un conjunto held-out. La tabla de precisión reporta divergencia KL y acuerdo top-1, lo que permite cuantificar la degradación introducida por la cuantización. No se describe ninguna innovación arquitectónica adicional (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Razonamiento y respuesta a instrucciones: el modelo base está orientado a tareas de texto general, aunque no se detallan capacidades específicas de razonamiento en la model card.
- Contexto largo: la configuración recomendada admite hasta 256K tokens de contexto en los equipos Mac listados.
- Solo texto: esta conversión elimina explícitamente la torre de visión y la cabeza de scoring del modelo original, por lo que no procesa imágenes ni ofrece puntuaciones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, audio, visión): no disponibles en esta conversión; la visión se ha eliminado.

## Casos de uso

- Resumen de documentos largos en local: con una ventana de 256K tokens, el modelo puede ingerir contratos, informes o expedientes completos en un solo prompt y generar un resumen en un Mac con memoria unificada suficiente, sin enviar datos a la nube.
- Asistente conversacional de escritorio: mediante `mlx_lm.chat`, se puede desplegar un chat multi-turno en un Mac Studio o MacBook con Apple Silicon, adecuado para prototipos y uso personal con requisitos de privacidad.
- Procesamiento por lotes de texto en estaciones Mac: `mlx_lm.generate` permite ejecutar tareas de extracción, clasificación o reescritura sobre grandes volúmenes de texto aprovechando la GPU integrada de los chips M-series.
- Análisis de facturas y documentos administrativos: la model card incluye un ejemplo explícito de resumen de factura ("Summarize the invoice: Northwind Supply..."), lo que sugiere su uso para extracción de datos estructurados de documentos comerciales.
- Desarrollo y pruebas sin conexión: al ser una conversión MLX de 9,5 GB, encaja en flujos de trabajo de investigación que necesitan un modelo de texto razonablemente capaz en un portátil o sobremesa Apple sin GPU dedicada.
- Evaluación de cuantización: las métricas KL y top-1 publicadas permiten usar este repositorio como referencia para estudiar el impacto de la cuantización 8-bit frente a BF16 en tareas de texto y chat.
- Base para ajuste fino ligero en MLX: al estar en formato MLX y con licencia Apache 2.0, puede servir como punto de partida para LoRA o adaptaciones locales en hardware Apple, siempre que se verifiquen los requisitos de memoria.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Lo que sí aporta son métricas de fidelidad de la cuantización frente a BF16:

| Conjunto | KL media | Acuerdo top-1 |
|---|---:|---:|
| WikiText-2 | 0,001655 | 98,848% |
| Chat | 0,004075 | 98,461% |
| Held-out | 0,000569 | 99,039% |

No se han publicado resultados de benchmarks de capacidad (razonamiento, código, matemáticas) en la información disponible.

## Requisitos de hardware

- Tamaño del paquete: 9,5 GB en 8-bit MLX, lo que determina el mínimo de memoria para cargar los pesos.
- Hardware recomendado por el autor (memoria unificada): Mac Studio M5 Max con 32, 40 o 48 GB; Mac Studio M5 Ultra con 96, 256 o 512 GB. En todos los casos se declara contexto de 256K.
- Cabe en GPU de consumo: no aplica en el sentido tradicional; está pensado para Apple Silicon con memoria unificada. No se documenta soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 (requisito explícito de la model card), mediante `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no publica mediciones de velocidad.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa posible es con el propio modelo base sin cuantizar:

| Modelo | Formato | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/clairic-flash-MLX-8bit | MLX 8-bit | 9,5 GB | 256K (segun hardware) | Apache 2.0 | Hugging Face |
| Cloudflare/clairic-flash | Original (BF16, con vision y scoring) | no disponible | no disponible | Apache 2.0 (segun este repo) | Hugging Face |

Para alternativas de la misma categoría (modelos de texto de contexto largo en formato MLX) no hay datos en la información disponible.

## Limitaciones y advertencias

- Solo texto: se han eliminado la torre de visión y la cabeza de scoring, por lo que no es equivalente funcionalmente al modelo base para tareas multimodales o de puntuación.
- Idiomas no declarados: no se especifica qué lenguas soporta, lo que impide garantizar calidad en castellano u otros idiomas sin evaluación previa.
- Sin benchmarks de capacidad: no hay datos de MMLU, HumanEval o GSM8K que permitan estimar su rendimiento real en razonamiento, código o matemáticas.
- Riesgo de alucinación: no se documentan medidas de mitigación ni evaluaciones de factualidad; como en cualquier modelo generativo, debe validarse la salida en producción.
- Sesgos: no se publica información sobre sesgos conocidos ni sobre la composición del corpus de entrenamiento.
- Dependencia de hardware y librería: requiere Apple Silicon y `mlx-lm==0.32.2`; no es portable a ecosistemas CUDA sin reconversión.
- Contexto largo y memoria: aunque se declara 256K, la memoria KV a esa longitud puede exceder la disponible en configuraciones de 32 GB; conviene validar en el hardware objetivo.
- Licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y verificarse las condiciones del modelo base Cloudflare/clairic-flash, que no se detallan aquí.
- Fecha de los datos: el repositorio se creó en noviembre de 2026 y se actualizó en diciembre de 2026; las versiones de librerías y el modelo base pueden haber cambiado desde entonces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Librería MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs citado en la model card (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfico de precisión KL: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Gráfico de acuerdo top-1: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit/resolve/main/accuracy-top1-dark.png
