# Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit

## Resumen

Qwen2.5-7B-Instruct-1M-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, publicada por Xylolabs. El modelo base es un transformer decoder-only denso de 7.615.616.512 parametros, ajustado para instrucciones y con una ventana de contexto extendida hasta 1 millon de tokens. Esta version concreta esta pensada para ejecutarse sobre Apple Silicon mediante la libreria MLX, lo que permite desplegar el modelo en Macs con memoria unificada sin necesidad de GPUs dedicadas.

La relevancia de esta ficha radica en que combina dos factores poco habituales: por un lado, la ventana de contexto de 1M tokens del modelo base, util para tareas de recuperacion y analisis de documentos largos; por otro, una cuantizacion agresiva a 4 bits (4.39 GB) que reduce los requisitos de memoria hasta hacerlo viable en equipos de 16 GB de memoria unificada. Xylolabs aplica una calibracion Hessian OBS con precision mixta (4/6/8 bits) y mantiene normas, escalas y sesgos en BF16 para preservar la fidelidad respecto al modelo original.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta acompanado de una version de 8 bits del mismo autor para escenarios donde prima mas la fidelidad que el ahorro de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (modelo base); 32K recomendados en la tabla de hardware del autor |
| Tipos de cuantizacion | 4 bits con precision mixta 4/6/8 bits (affine, grupo g=64), normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizacion integrada |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only denso de la familia Qwen2.5, con atencion por ventanas deslizantes combinada con atencion completa para extender el contexto hasta 1M tokens, y con RoPE ajustado para soportar secuencias largas. El ajuste de instrucciones del modelo original incluye datos de conversacion, razonamiento, codigo y matematicas, con tecnicas de alineacion habituales en la familia Qwen2.5 (SFT y preferencia). No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento ni de la composicion detallada del dataset.

La innovacion de esta publicacion concreta reside en la cuantizacion. Xylolabs aplica una calibracion Hessian OBS (Optimal Brain Surgeon) que asigna precision mixta de 4, 6 y 8 bits por capa o grupo, manteniendo en BF16 las normas, escalas y sesgos. El resultado son 4.39 GB de pesos con una divergencia KL media de 0.028371 frente a la referencia BF16 en WikiText-2 y una concordancia top-1 del 91.71%; en texto held-out, KL de 0.021682 y top-1 del 93.14%. La version de 8 bits del mismo autor alcanza KL de 0.001335 y top-1 del 97.58% en WikiText-2, sirviendo como referencia de fidelidad superior.

## Capacidades

- Generacion de texto conversacional multi-turno en el estilo instruct de Qwen2.5.
- Razonamiento, matematicas y generacion de codigo, heredados del modelo base.
- Ventana de contexto de hasta 1M tokens en el modelo original, con soporte practico recomendado de 32K en esta cuantizacion segun la tabla de hardware del autor.
- Soporte de tool calling y function calling propio de la familia Qwen2.5-Instruct (no verificado especificamente en esta cuantizacion).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base).
- Capacidades multilingues del modelo base (idiomas concretos no disponibles en la informacion proporcionada).
- Ejecucion nativa en Apple Silicon mediante MLX.

## Casos de uso

- Analisis de documentos largos en local: con la ventana de 1M tokens del modelo base y los 32K recomendados en esta cuantizacion, se puede procesar informes extensos, contratos o expedientes completos en una sola pasada sobre un Mac con 16-64 GB de memoria unificada.
- Asistente de desarrollo en portatil: generacion y explicacion de codigo directamente en un MacBook, sin conexion a la nube, aprovechando la licencia Apache 2.0 para integrarlo en herramientas internas.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo, desplegadas en una Mac mini o Mac Studio como backend ligero para prototipos y entornos de prueba.
- Resumen y extraccion de informacion de corpus extensos: pipelines de procesamiento por lotes de PDFs o transcripciones, donde el bajo consumo de memoria (4.39 GB de pesos) permite ejecutar el modelo junto a otras herramientas en el mismo equipo.
- Prototipado de agentes con tool calling: desarrollo y validacion de flujos de agente en local antes de migrar a infraestructura mayor, usando el soporte de function calling del modelo base.
- Investigacion y evaluacion de cuantizaciones: el repositorio incluye metricas de KL y top-1 frente a BF16, lo que lo convierte en una referencia util para estudiar el impacto de la cuantizacion 4-bit en modelos de 7B.
- Educacion y demos offline: ejecucion de un modelo instruct de 7B en equipos de gama de entrada Apple sin dependencia de servicios externos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL y concordancia top-1) frente a la referencia BF16, no benchmarks de tareas estandar como MMLU o HumanEval.

| Metrica | MLX 4-bit (este modelo) | MLX 8-bit (Xylolabs) |
|---|---:|---:|
| Tamano | 4.39 GB | 8.09 GB |
| WikiText-2 KL | 0.028371 | 0.001335 |
| WikiText-2 top-1 | 91.71% | 97.58% |
| Held-out KL | 0.021682 | 0.001089 |
| Held-out top-1 | 93.14% | 98.08% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4.39 GB de pesos en 4 bits; el autor recomienda al menos 16 GB de memoria unificada para el contexto de 32K.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra). No esta pensado para GPUs NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con 16 GB o mas de memoria unificada segun la tabla del autor.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), y herramientas compatibles con MLX. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI al estar en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit | 7.6B | 1M (32K recomendado) | MLX 4-bit (4.39 GB) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit | 7.6B | 1M (32K recomendado) | MLX 8-bit (8.09 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct-1M (base BF16) | 7.6B | 1M | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (sin 1M) | 7.6B | 128K | safetensors, GGUF, etc. | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: 91.71% de concordancia top-1 en WikiText-2 frente a BF16, lo que puede afectar a tareas sensibles a tokens exactos (codigo, matematicas, extraccion literal).
- El contexto recomendado en la tabla de hardware del autor es de 32K, muy por debajo de los 1M tokens del modelo base; usar ventanas mayores en esta cuantizacion puede degradar el rendimiento y agotar la memoria.
- El modelo esta en formato MLX y solo se ejecuta en Apple Silicon; no es portable a otros backends sin reconversion.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en tareas de conocimiento factual y contextos muy largos.
- Sesgos conocidos del modelo base Qwen2.5 no documentados en la informacion proporcionada; se recomienda evaluacion propia antes de produccion.
- Idiomas soportados no especificados en la model card; conviene validar el comportamiento en castellano antes de desplegarlo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la fidelidad de la cuantizacion en dominios distintos a los evaluados (WikiText-2 y prosa held-out).
- Comunidad y adopcion muy bajas (67 descargas, 0 likes en el momento de la consulta), lo que reduce el soporte y la validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
