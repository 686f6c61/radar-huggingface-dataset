# Xylolabs/Qwen3-1.7B-MLX-4bit

## Resumen

Xylolabs/Qwen3-1.7B-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen3-1.7B de Alibaba Qwen, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer denso de 1.720.574.976 parametros con una ventana de contexto de 32K tokens, y esta cuantizacion reduce el peso de los pesos a aproximadamente 0,99 GB, lo que permite ejecutarlo en equipos con 16 GB de memoria unificada como un MacBook Air o un Mac mini.

La relevancia de esta ficha radica en que no es una cuantizacion generica: el autor emplea calibracion OBS (Optimal Brain Surgeon) basada en la matriz hessiana con una mezcla de precisiones 4-bit/6-bit/8-bit en capas lineales de tipo affine con grupo de 64, manteniendo normas, escalas y sesgos en BF16. Segun la model card, esto produce una divergencia KL media de 0,0898 frente a la referencia BF16 en WikiText-2 y una concordancia top-1 del 86,99%, con un rendimiento muy superior al de una cuantizacion 4-bit ingenua.

El modelo esta pensado para inferencia local en macOS con la libreria MLX, y el autor publica en paralelo una variante de 8 bits (1,83 GB) con divergencia KL de 0,00335 y concordancia top-1 del 97,28%, lo que permite elegir el compromiso entre tamano y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixto (4-bit/6-bit/8-bit affine, grupo de 64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-1.7B original: un transformer denso de 1.720.574.976 parametros con contexto de 32K tokens. Esta ficha no documenta los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, fases de RLHF o DPO), por lo que esos datos deben consultarse en la model card de Qwen/Qwen3-1.7B. Lo que si documenta esta ficha es el proceso de cuantizacion: cuantizacion de 4 bits con calibracion OBS (Optimal Brain Surgeon) basada en informacion de segundo orden (matriz hessiana), precision mixta 4-bit/6-bit/8-bit en las capas lineales affine con tamano de grupo 64, y mantenimiento de normas, escalas y sesgos en BF16 para preservar la estabilidad numerica.

La evaluacion de fidelidad se realiza calculando la divergencia KL media y la concordancia top-1 frente a la referencia BF16 sobre WikiText-2 y sobre prosa reservada (held-out). El autor publica tambien una variante de 8 bits como alternativa de mayor fidelidad, lo que permite comparar el coste de la cuantizacion agresiva. No se documentan innovaciones de decodificacion especulativa ni tecnicas de atencion lineal en esta ficha.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-1.7B.
- Razonamiento y matematicas a nivel de un modelo de 1.7B parametros (sin datos de benchmarks en esta ficha).
- Generacion de codigo, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no documentado en esta ficha; debe verificarse en la model card de Qwen3-1.7B.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta ficha.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio en la informacion proporcionada).
- Modo thinking: no documentado en esta ficha.
- Inferencia local en Apple Silicon mediante MLX, con contexto de 32K tokens.

## Casos de uso

- Asistente local en macOS: el modelo cabe en 0,99 GB y se ejecuta con `mlx_lm.generate` en un MacBook Air de 16 GB, lo que permite un asistente conversacional totalmente offline sin enviar datos a la nube.
- Prototipado rapido de aplicaciones de texto en Apple Silicon: al ser una cuantizacion 4-bit de un modelo de 1.7B, permite iterar sobre prompts y flujos conversacionales en un portatil sin GPU dedicada.
- Generacion de texto en herramientas de escritorio: integrable en apps nativas de macOS que necesiten resumir, reescribir o clasificar texto con contexto de hasta 32K tokens.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir contratos, articulos o transcripciones en una sola pasada, siempre que la fidelidad del 4-bit sea suficiente para la tarea.
- Educacion y experimentacion: util para investigadores que quieran estudiar el impacto de la cuantizacion OBS frente a la variante de 8 bits del mismo autor, comparando divergencia KL y concordancia top-1.
- Chatbot de bajo coste en dispositivos: al no requerir GPU ni conexion, es adecuado para demos en ferias, entornos air-gapped o pruebas de concepto con presupuesto cero.
- Generacion de codigo asistida en local: si el modelo base conserva sus capacidades de codigo, puede usarse como autocompletado o explicador de fragmentos en editores de macOS.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---|---|
| Tamano | 0,99 GB | 1,83 GB |
| WikiText-2 KL | 0,089789 | 0,003354675656048373 |
| WikiText-2 top-1 | 86,99% | 97,27941176470588% |
| Held-out KL | 0,085542 | 0,003279730046185895 |
| Held-out top-1 | 86,84% | 97,23529411764706% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 0,99 GB de pesos; con overhead de contexto y runtime, la model card indica que cabe en 16 GB de memoria unificada con contexto de 32K.
- Equipos recomendados segun la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra, desde 16 GB hasta 256 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta disenado para Apple Silicon, no para CUDA.
- Cabe en consumer GPU: no aplica en el sentido CUDA; cabe en cualquier Mac con chip Apple Silicon y al menos 16 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm.generate` (documentado en la model card); otras herramientas MLX no documentadas en esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1.720.574.976 | 32K | 0,99 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1.720.574.976 | 32K | 1,83 GB | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3-1.7B (BF16) | 1.720.574.976 | 32K | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye otros modelos de la misma categoria. No se dispone de datos de rendimiento en tareas para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: divergencia KL de 0,0898 y concordancia top-1 del 86,99% frente a BF16 en WikiText-2, lo que implica que aproximadamente el 13% de las predicciones top-1 difieren de la referencia.
- Para tareas sensibles a la fidelidad (razonamiento matematico, codigo, extraccion de datos), la variante de 8 bits del mismo autor ofrece una concordancia top-1 del 97,28% a cambio de 1,83 GB.
- Sesgos conocidos: no documentados en esta ficha; deben heredarse del modelo base Qwen3-1.7B.
- Riesgo de alucinacion: inherente a un modelo de 1.7B parametros; no se han publicado evaluaciones especificas en esta ficha.
- Limitaciones de idioma: el campo de idiomas no esta disponible, por lo que no se puede garantizar cobertura multilingue sin consultar el modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3-1.7B, que es la que rige el uso del modelo original.
- Dependencia de plataforma: el formato MLX solo es compatible con Apple Silicon; no es desplegable en CUDA, vLLM, llama.cpp ni Ollama sin conversion adicional.
- Fecha de creacion y actualizacion (diciembre de 2026) posterior a la fecha actual: conviene verificar la vigencia del repositorio antes de usarlo en produccion.
- El modelo tiene 68 descargas y 0 likes, lo que indica una adopcion muy baja y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Variante de 8 bits: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit/blob/main/BENCHMARKS.md
