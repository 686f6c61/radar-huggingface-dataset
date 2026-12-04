# Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit

## Resumen

Sophon-Realtime-4B-Flash-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo adventists-ai/Sophon-Realtime-4B-Flash, un transformer de aproximadamente 4.022 millones de parametros orientado a generacion de texto conversacional. La publica Xylolabs, un estudio centrado en tecnicas de cuantizacion post-entrenamiento (BFP-GPTQ) para el ecosistema MLX, y se distribuye bajo licencia Apache 2.0.

El modelo base pertenece a la familia Qwen3 (segun los tags del repositorio), lo que lo situa en la estirpe de modelos densos de Alibaba con soporte conversacional. El interes de esta version concreta no esta en la arquitectura del modelo original, sino en la tecnica de cuantizacion aplicada: una mezcla de precisiones 4/6/8 bits calibrada con el metodo OBS (Optimal Brain Surgeon) basado en la matriz de Hessiana, con normas, escalas y sesgos mantenidos en BF16.

Es relevante ahora porque permite ejecutar un modelo de 4B parametros en equipos Apple con tan solo 16 GB de memoria unificada manteniendo una ventana de contexto de 32K tokens, con una degradacion medida frente a la referencia BF16 de KL 0,05 y un 88,9 % de acuerdo top-1 en WikiText-2. Es, por tanto, una opcion practica para desarrollo local en macOS sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, segun tags) |
| Parametros totales | 4.022.468.096 (aprox. 4,02 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit OBS con mezcla 4/6/8 bits, affine g=64; normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 2,3 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer denso de aproximadamente 4B parametros, etiquetado como perteneciente a la familia Qwen3. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; esos datos corresponden a la model card de adventists-ai/Sophon-Realtime-4B-Flash, no incluida aqui.

La innovacion tecnica de esta publicacion reside en la cuantizacion. Xylolabs aplica una cuantizacion post-entrenamiento con calibracion OBS (Optimal Brain Surgeon) basada en la matriz de Hessiana, asignando precision mixta de 4, 6 y 8 bits a los pesos lineales (grupo affine de tamano 64), mientras mantiene normas, escalas y sesgos en BF16. El autor publica tambien una variante de 8 bits (4,27 GB) como referencia de mayor fidelidad. La evaluacion de fidelidad se realiza mediante divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3 (no verificados de forma independiente en la informacion disponible).
- Ventana de contexto de 32K tokens, adecuada para conversaciones largas y documentos extensos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo cabe en un MacBook Air o Mac mini de 16 GB de memoria unificada con 32K de contexto, lo que permite desplegar un chatbot privado sin conexion a servicios en la nube.
- Prototipado rapido de aplicaciones de texto en Apple Silicon: con `mlx_lm.generate` se puede integrar en scripts y notebooks para iterar sobre prompts y flujos conversacionales sin infraestructura GPU.
- Procesamiento de documentos de longitud media: la ventana de 32K tokens permite resumir o extraer informacion de articulos, informes o transcripciones en una sola pasada.
- Desarrollo de asistentes de codigo en local: al heredar la base Qwen3, es plausible su uso para autocompletado y explicacion de fragmentos, aunque la calidad en codigo no esta verificada en la informacion disponible.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de la cuantizacion 4-bit OBS frente a la variante 8-bit del mismo autor en tareas propias.
- Educacion e investigacion en eficiencia de modelos: sirve como caso de estudio de calibracion Hessiana y precision mixta en el ecosistema MLX.
- Generacion de contenido offline en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 4,27 GB | 0,001425 | 97,81 % | 0,001437 | 98,25 % |
| MLX 4-bit OBS (4/6/8-bit mixto, g=64) | 2,32 GB | 0,050297 | 88,89 % | 0,055977 | 89,49 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en MacBook Air o Mac mini, con contexto de 32K segun el autor.
- Equipos compatibles segun la tabla del autor: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra, desde 16 GB hasta 256 GB de memoria unificada.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 16 GB de memoria unificada. No esta pensado para GPUs NVIDIA/AMD por el formato MLX.
- Despliegue: libreria MLX (`mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible (el formato MLX no es directamente compatible con ellos sin conversion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Sophon-Realtime-4B-Flash-MLX-4bit | 4,02 B | 32K | MLX safetensors 4-bit | Apache 2.0 | Cuantizacion OBS mixta 4/6/8 bits |
| Sophon-Realtime-4B-Flash-MLX-8bit | 4,02 B | 32K | MLX safetensors 8-bit | Apache 2.0 | Variante de mayor fidelidad, 4,27 GB |
| Sophon-Realtime-4B-Flash (base) | 4,02 B | no disponible | BF16 | Apache 2.0 | Referencia sin cuantizar |
| Qwen3 4B (familia base) | aprox. 4 B | no disponible | safetensors/GGUF | Apache 2.0 | Modelo original del que deriva la familia |

No se dispone de datos de rendimiento en tareas para comparar directamente con alternativas de otros autores; la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una degradacion medible: KL de 0,050 frente a 0,0014 en 8 bits y acuerdo top-1 del 88,9 % frente al 97,8 %, lo que puede afectar a tareas sensibles a la precision.
- Riesgo de alucinacion inherente a los modelos generativos de 4B; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (y posiblemente chino, por la base Qwen3) no esta verificado.
- El formato MLX limita el despliegue a Apple Silicon; no es portable directamente a CUDA sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base adventists-ai/Sophon-Realtime-4B-Flash antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni reportes independientes de calidad.
- No hay informacion sobre sesgos, datos de entrenamiento ni filtros de seguridad del modelo base.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Repositorio de la tecnica de cuantizacion (BFP-GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
