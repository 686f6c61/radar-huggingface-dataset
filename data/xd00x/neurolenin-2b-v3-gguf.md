# xd00x/Neurolenin-2B-v3-GGUF

## Resumen

Neurolenin-2B-v3-GGUF es la distribucion en formato GGUF de Neurolenin 2B v3, un modelo de chat en ruso desarrollado por el usuario xd00x y afinado a partir de Qwen/Qwen3.5-2B. El proyecto explora como aplicar el estilo argumentativo de Vladimir Lenin a preguntas contemporaneas: las respuestas son interpretaciones generadas, no citas autenticas, y el propio autor advierte de que el modelo puede inventar hechos y tergiversar acontecimientos historicos.

El modelo se entrena con supervised fine-tuning y direct preference optimization sobre el dataset Neurolenin v3, con enfasis en responder a la peticion concreta, especialmente cuando el usuario corrige un dato o cambia la pregunta. El repositorio publica cuantizaciones GGUF (Q4_K_M de 1,57 GB y BF16 de 4,79 GB) para su uso en clientes de llama.cpp compatibles con Qwen3.5, con la plantilla de chat integrada y el modo de razonamiento desactivado.

Con 2.390.384.448 parametros (unos 2,39 B) y licencia Apache 2.0, es un modelo pequeno orientado a inferencia local en hardware de consumo, especializado en un unico idioma (ruso) y en un nicho estilistico muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 2.390.384.448 (~2,39 B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1,57 GB) y BF16 (4,79 GB) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de ~2,39 B de parametros, y se presenta unicamente como cuantizacion GGUF del checkpoint afinado. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, atencion, etc.), por lo que esos datos figuran como no disponibles.

El entrenamiento combino supervised fine-tuning y direct preference optimization sobre el dataset xd00x/Neurolenin-v3. El objetivo declarado fue mejorar la adherencia a la peticion del usuario, en particular en escenarios de correccion de hechos o cambio de pregunta. La evaluacion se hizo sobre 450 escenarios retenidos, con un modelo juez (Swift-Qwen4-35B) que puntuo 425 respuestas de v3 (Q4_K_M) como directas y sobre el tema, frente a 164 de v2. El propio autor senala que ese modelo juez tambien participo en la creacion de los datos de entrenamiento y que las puntuaciones miden relevancia, no exactitud factual, sin revision humana.

## Capacidades

- Generacion de texto conversacional en ruso, con plantilla de chat integrada.
- Estilo argumentativo inspirado en Vladimir Lenin aplicado a preguntas contemporaneas (interpretacion generada, no citas reales).
- Seguimiento de instrucciones y correccion de hechos cuando el usuario reformula o corrige la pregunta.
- Modo de razonamiento del modelo base (etiquetas think) disponible, aunque la recomendacion del autor es desactivarlo para chat cotidiano.
- Soporte de conversaciones multi-turno mediante la plantilla de chat de Qwen3.5.
- No se documentan capacidades de tool calling, vision, audio ni agentes.

## Casos de uso

- Chat conversacional en ruso con voz estilizada: el modelo responde a preguntas generales adoptando un registro argumentativo leninista, adecuado para proyectos divulgativos o experimentos de estilo.
- Simulacion historica y educativa: ilustrar como se estructuraria un argumento en la retorica de la epoca, siempre con verificacion posterior de los hechos citados.
- Evaluacion de modelos de rol y persona: util como caso de estudio de fine-tuning con DPO para imponer un estilo concreto sobre un modelo base pequeno.
- Inferencia local en equipos modestos: la cuantizacion Q4_K_M (1,57 GB) permite ejecutarlo en portatiles con GPU de gama media o incluso en CPU mediante llama.cpp.
- Prototipado de asistentes en ruso: base rapida para validar pipelines de chat antes de escalar a modelos mayores.
- Investigacion sobre adherencia a instrucciones: el enfasis del entrenamiento en correcciones del usuario lo hace interesante para estudiar seguimiento de cambios de pregunta.
- Generacion de borradores de texto argumentativo en ruso, con revision humana obligatoria por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es la comparacion interna descrita por el autor:

| Evaluacion | v3 (Q4_K_M) | v2 | Metodologia |
|---|---|---|---|
| Respuestas directas y sobre el tema (450 escenarios retenidos) | 425 | 164 | Juez automatico Swift-Qwen4-35B; mide relevancia, no exactitud factual; sin revision humana |

## Requisitos de hardware

- VRAM estimada en inferencia: ~1,6-2 GB con Q4_K_M; ~4,8-5,5 GB con BF16 (incluyendo overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas para Q4_K_M (GTX 1650, RTX 3050, RTX 4060, etc.); BF16 requiere 6-8 GB (RTX 3060, RTX 4060 Ti). En datacenter, A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas en Q4_K_M; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp y clientes compatibles con Qwen3.5 (LM Studio, Ollama mediante importacion de GGUF, koboldcpp). No se mencionan vLLM ni TGI para este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Neurolenin-2B-v3-GGUF | ~2,39 B | No disponible | Ruso | Apache 2.0 | GGUF | Fine-tune estilistico de Qwen3.5-2B con DPO |
| Qwen/Qwen3.5-2B (base) | ~2,39 B | No disponible | Multilingue | Apache 2.0 | Safetensors | Modelo base generalista, sin estilo especifico |
| Neurolenin 2B v2 | No disponible | No disponible | Ruso | No disponible | No disponible | Version anterior; 164/450 en la evaluacion del autor |

No se dispone de datos suficientes para comparar con otros modelos rusos de tamano similar (por ejemplo, variantes de 2-3 B afinadas en ruso), por lo que esa comparacion figura como no disponible.

## Limitaciones y advertencias

- Riesgo alto de alucinacion: el autor advierte explicitamente de que el modelo puede inventar hechos y tergiversar acontecimientos historicos.
- Las respuestas son interpretaciones generadas en el estilo de Lenin, no citas autenticas; no deben presentarse como textos historicos reales.
- Soporte linguistico limitado al ruso; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto no documentada en la model card; conviene verificar la del modelo base antes de usarlo en conversaciones largas.
- La evaluacion publicada mide relevancia con un juez automatico que participo en la generacion de datos, sin revision humana; no es una medida de calidad factual.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado con tematica historica y politica requiere revision y responsabilidad editorial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.
- El modo de razonamiento (etiquetas think) debe desactivarse segun el autor para chat cotidiano; su comportamiento con razonamiento activo no esta evaluado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xd00x/Neurolenin-2B-v3-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/xd00x/Neurolenin-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
