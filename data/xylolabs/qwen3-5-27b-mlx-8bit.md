# Xylolabs/Qwen3.5-27B-MLX-8bit

## Resumen

Qwen3.5-27B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3.5-27B, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base pertenece a la familia Qwen3.5 de Alibaba, con 26.895.993.856 parametros totales (aproximadamente 27B) y licencia Apache 2.0. Esta version concreta no es un modelo nuevo, sino una conversion cuantizada que reduce el peso de los pesos originales en BF16 a una representacion afina de 8 bits con grupos de 64 elementos, manteniendo normas, escalas y sesgos en BF16.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de ~27B parametros en equipos Apple Silicon con memoria unificada de 48 GB o superior, manteniendo una fidelidad muy alta respecto al modelo de referencia BF16. El autor reporta una divergencia KL media de 0.003420 y una coincidencia top-1 del 98,40% en WikiText-2, lo que indica una degradacion minima por la cuantizacion. El repositorio ocupa 28,6 GB.

El modelo se distribuye exclusivamente en formato MLX (safetensors), por lo que esta orientado a inferencia local en macOS mediante la libreria mlx_lm. No se han publicado en la informacion disponible datos sobre arquitectura interna, composicion del dataset de entrenamiento ni capacidades multilingues especificas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5, familia transformer de Qwen) |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit affine con grupos de 64 (g=64), normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 28,6 GB |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3.5-27B (commit 81a287ca) |
| Fecha de publicacion | 2026-12-03 |

## Arquitectura y entrenamiento

Esta ficha describe una cuantizacion, no un entrenamiento desde cero. El modelo base Qwen3.5-27B es un transformer de la familia Qwen3.5 desarrollado por Qwen (Alibaba), pero la informacion proporcionada no detalla su arquitectura interna (numero de capas, dimensiones de atencion, uso de MoE, atencion lineal u otras innovaciones). Tampoco se especifican los datos de entrenamiento del modelo base: numero de tokens, composicion del corpus, ni si hubo fases de RLHF, DPO o aprendizaje por refuerzo.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion. El autor aplica cuantizacion afina de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la precision numerica en las operaciones criticas. El resultado es un peso de 28,58 GB frente a los aproximadamente 54 GB que ocuparia el modelo en BF16. El autor valida la fidelidad comparando la distribucion de probabilidad del modelo cuantizado contra la referencia BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y un corpus de prosa reservado. Adicionalmente, se publica una variante de 4 bits con calibracion OBS (Hessian-based) y precision mixta (4/6/8 bits) que ocupa 15,49 GB, con peor fidelidad (KL 0,021178 en WikiText-2 y top-1 94,28%).

## Capacidades

- Generacion de texto conversacional y continuacion de texto, segun el pipeline declarado (text-generation) y la etiqueta conversational.
- Inferencia local en Apple Silicon mediante mlx_lm.
- Ventana de contexto de hasta 32K tokens segun la tabla de hardware del autor.
- Cuantizacion de 8 bits con fidelidad alta respecto a BF16 (98,40% de acuerdo top-1 en WikiText-2), lo que sugiere que las capacidades del modelo base se preservan en gran medida.
- Capacidades especificas del modelo base (razonamiento, codigo, matematicas, tool calling, agentes, vision, audio, modo thinking): no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Inferencia local en MacBook Pro o Mac mini con 48 GB de memoria unificada: el modelo cabe con contexto de 32K, lo que permite desplegar un asistente conversacional de ~27B parametros sin conexion a la nube ni GPU dedicada.
- Prototipado y evaluacion de modelos grandes en estaciones de trabajo Apple: investigadores que necesiten probar el comportamiento de Qwen3.5-27B antes de invertir en infraestructura GPU pueden usar esta version como aproximacion fiel al BF16 (KL 0,0034).
- Generacion de texto y continuacion en pipelines de procesamiento por lotes sobre macOS: al ejecutarse con mlx_lm, se integra en scripts de Python para tareas de resumen, reescritura o clasificacion de documentos.
- Desarrollo de aplicaciones de escritorio para macOS con IA embebida: al no requerir GPU NVIDIA ni servicios externos, el modelo puede empaquetarse en herramientas locales que procesen datos sensibles sin salir del equipo.
- Comparacion de fidelidad de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16, lo que permite usar esta version como referencia de 8 bits al evaluar otras cuantizaciones (4 bits, GGUF, etc.) del mismo modelo base.
- Servicio de inferencia en Mac Studio con 128 GB o 256 GB: permite atender peticiones concurrentes con contexto de 32K en un equipo de sobremesa, util para entornos de desarrollo o demos internas.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval):

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 28,58 GB | 15,49 GB |
| WikiText-2 KL | 0,003420 | 0,021178 |
| WikiText-2 top-1 | 98,40% | 94,28% |
| Held-out KL | 0,000993 | 0,022542 |
| Held-out top-1 | 98,67% | 94,14% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 48 GB para MacBook Pro o Mac mini con contexto de 32K.
- Equipos recomendados por el autor: MacBook Pro o Mac Studio con 64 GB, Mac Studio con 128 GB, Mac Studio Ultra con 256 GB.
- VRAM dedicada: no aplica; el modelo esta disenado para memoria unificada de Apple Silicon.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por el formato MLX de este repositorio.
- Despliegue: mlx_lm (comando `mlx_lm.generate --model Xylolabs/Qwen3.5-27B-MLX-8bit --prompt "Hello"`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan indicadas para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-8bit | ~26,9B | 32K | MLX safetensors 8-bit | apache-2.0 | KL 0,0034 / top-1 98,40% en WikiText-2 |
| Xylolabs/Qwen3.5-27B-MLX-4bit | ~26,9B | 32K | MLX safetensors 4-bit mixto | apache-2.0 | KL 0,0212 / top-1 94,28%; 15,49 GB |
| Qwen/Qwen3.5-27B (BF16) | ~26,9B | no disponible | safetensors BF16 | apache-2.0 | Referencia de fidelidad; ~54 GB estimados |

No se dispone de informacion sobre otras cuantizaciones (GGUF, AWQ, GPTQ) del mismo modelo base ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con la libreria MLX; no es compatible con CUDA, ROCm ni con motores de inferencia estandar como vLLM o llama.cpp.
- Requiere al menos 48 GB de memoria unificada, lo que excluye a la mayoria de portatiles Apple con configuraciones de 16 o 24 GB.
- La cuantizacion introduce una degradacion pequena pero no nula: 1,60% de desacuerdo top-1 en WikiText-2 y 1,33% en el corpus reservado frente a BF16.
- No se han publicado datos sobre sesgos, riesgo de alucinacion, rendimiento multilingue ni limitaciones especificas del modelo base en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de las metricas reportadas por el autor.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo base Qwen/Qwen3.5-27B antes de desplegarlo en produccion.
- El contexto maximo de 32K indicado por el autor puede variar segun la configuracion de memoria y la implementacion de mlx_lm.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
