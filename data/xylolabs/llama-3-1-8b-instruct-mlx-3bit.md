# Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit

## Resumen

Llama-3.1-8B-Instruct-MLX-3bit es una cuantizacion de 3 bits del modelo instructivo Llama 3.1 de 8B de parametros de Meta, publicada por Xylolabs en formato MLX para su ejecucion eficiente en Apple Silicon. El modelo base es un transformer autoregresivo con Grouped-Query Attention (GQA), afinado con SFT y RLHF, y con una ventana de contexto de 128 000 tokens. Esta version cuantizada reduce el peso total a 4,221 GB (4,20 bits efectivos por peso) mediante cuantizacion OBS/GPTQ con `group_size=64`.

La relevancia de esta ficha radica en que ofrece una alternativa de muy bajo consumo de memoria para equipos con recursos limitados, manteniendo la licencia Llama 3.1 Community License. El autor indica explicitamente que esta variante de 3 bits esta pensada para entornos con restricciones de memoria y recomienda la version de 4 bits (4,643 GB) cuando la memoria lo permita, ya que esta ultima obtiene una tasa de acierto de 6/7 frente a 5/7 de la version de 3 bits en la prueba de respuesta incluida en la model card.

Al tratarse de una cuantizacion derivada, hereda las capacidades del modelo original (generacion de texto, razonamiento, codigo, matematicas y soporte multilingue) pero con una degradacion medible en calidad: el KL de WikiText-2 pasa de 0,000373 en 8 bits a 0,098257 en 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con Grouped-Query Attention (GQA), derivado de Llama 3.1 |
| Parametros totales | 8B (modelo base); recuento sin verificar en el repo |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | 3-bit affine (g64) en atencion y MLP; 6-bit affine (g64) en `v_proj`; 8-bit affine (g64) en `embed_tokens` y `lm_head`; float16 en normas |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (segun model card del modelo base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Llama 3.1 8B Instruct es un transformer autoregresivo con Grouped-Query Attention, entrenado sobre mas de 15 billones de tokens de una mezcla de datos publicos en linea, con fecha de corte de conocimiento en diciembre de 2023. El ajuste instructivo se realizo mediante supervisado (SFT) y aprendizaje por refuerzo con retroalimentacion humana (RLHF) para alinear el modelo con preferencias de ayuda y seguridad.

Esta version concreta es una cuantizacion post-entrenamiento realizada con OBS/GPTQ y `group_size=64`, que asigna precision variable por grupo de modulos: las proyecciones de atencion y MLP usan 3 bits, la proyeccion de valor (`v_proj`) usa 6 bits y las capas de embedding y salida usan 8 bits. El resultado son 4,20 bits efectivos por peso y un tamano de 4,221 GB. El autor compara esta variante con su propia version de 4 bits (4,643 GB), que obtiene mejor fidelidad respecto al modelo BF16 de referencia.

## Capacidades

- Generacion de texto conversacional y de proposito general en modo instructivo.
- Razonamiento multi-paso y resolucion de problemas, con la degradacion propia de una cuantizacion de 3 bits.
- Generacion de codigo y matemáticas, heredadas del modelo base.
- Soporte multilingue en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y thai).
- Capacidad de mantener conversaciones multi-turno gracias a la ventana de contexto de 128 000 tokens del modelo base.
- El modelo base soporta tool calling y function calling; esta cuantizacion no documenta cambios en dichas capacidades, aunque la model card no las verifica explicitamente.
- Ejecucion eficiente en Apple Silicon mediante la libreria MLX (`mlx-lm`).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en equipos Apple Silicon con memoria unificada limitada, ya que el peso total es de 4,221 GB, lo que permite mantener conversaciones multi-turno sin depender de la nube.
- Prototipado rapido de aplicaciones de chat: al cargar en MLX con un unico comando y ocupar poco espacio, es adecuado para iterar sobre prompts y flujos conversacionales en un portatil antes de pasar a un modelo de mayor precision.
- Generacion de codigo en entornos con poca memoria: hereda las capacidades de codigo del modelo base, aunque el autor advierte que la fidelidad es menor que en 4 bits; es util para tareas de autocompletado y generacion de fragmentos en equipos con recursos restringidos.
- Analisis de documentos largos: la ventana de 128 000 tokens permite resumir o responder preguntas sobre documentos extensos, siempre que la memoria disponible soporte el contexto completo.
- Traduccion y atencion multilingue: los ocho idiomas soportados cubren casos de traduccion, clasificacion y generacion en idiomas europeos y de Asia meridional.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantizacion de 3 bits frente a 4 y 8 bits en tareas concretas, usando las metricas KL y top-1 publicadas por el autor como linea base.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo BF16 de referencia (`bos=128000`, `step=256`):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 | 6/7 |
| Xylolabs MLX 6-bit | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 | 6/7 |
| Xylolabs MLX 3-bit (esta ficha) | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 | 5/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,221 GB para los pesos en 3 bits, mas memoria adicional para el contexto y las activaciones; el consumo real depende de la longitud de la secuencia.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (chips M1, M2, M3 y M4 con memoria unificada). No esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada, aunque el contexto de 128 000 tokens exigira mas memoria.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), documentado en la model card; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Calidad (WikiText-2 top-1) | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| Xylolabs Llama-3.1-8B-Instruct-MLX-3bit | 8B | 128k | 4,221 GB | 86,02 % | Llama 3.1 Community | MLX safetensors |
| Xylolabs Llama-3.1-8B-Instruct-MLX-4bit | 8B | 128k | 4,643 GB | 88,53 % | Llama 3.1 Community | MLX safetensors |
| Xylolabs Llama-3.1-8B-Instruct-MLX-8bit | 8B | 128k | 8,532 GB | 99,15 % | Llama 3.1 Community | MLX safetensors |

La comparativa se limita a las variantes del mismo autor publicadas en la model card; no se dispone de datos de modelos rivales en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits introduce una degradacion medible: el KL de WikiText-2 es aproximadamente 263 veces mayor que en 8 bits y la tasa de acierto baja a 5/7 frente a 6/7 en 4 bits.
- El propio autor recomienda usar la version de 4 bits cuando la memoria lo permita; esta variante esta pensada para entornos con restricciones severas de memoria.
- Riesgo de alucinacion y errores de razonamiento incrementado respecto al modelo base BF16 por la perdida de precision.
- El modelo base tiene fecha de corte de conocimiento en diciembre de 2023, por lo que no conoce eventos posteriores.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y una politica de uso aceptable (`USE_POLICY.md`); es necesario revisar sus terminos antes de desplegar en produccion.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a GPU NVIDIA sin reconversion.
- La model card no documenta verificacion de capacidades de tool calling ni de agentes tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
